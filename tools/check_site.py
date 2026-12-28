"""Checks run on every pull request (see .github/workflows/check.yml).

usage: python3 tools/check_site.py [--base <sha>] [--head-ref <branch name>]
       (run from the repository root; without --base only the whole-site checks run)

Whole-site checks:
  - every path in tools/protected-paths.txt still exists (Google Play listings link to
    the privacy policies, so they must never move);
  - every web build in <app>/play/ is a self-contained PWA: manifest.webmanifest with
    id, start_url and scope inside /<app>/play/, sw.js and BUILD.txt present, no source
    maps, no file over 50 MB;
  - no service worker or web manifest anywhere outside an <app>/play/ folder;
  - every local link (href/src) in the site's own pages points at a file that exists.

Pull request scope checks (with --base and --head-ref):
  - a web build PR comes from a branch named <app>-play-<version>-<sha> (what the game
    repos' publish scripts create) and changes only files under <app>/play/, including
    <app>/play/BUILD.txt;
  - any other PR leaves every <app>/play/ folder alone.
"""
import argparse
import html.parser
import json
import os
import re
import subprocess
import sys
from urllib.parse import urljoin, urlsplit, unquote

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages  # noqa: E402  (the app list lives there)

APP_DIRS = [app["dir"] for app in build_pages.APPS]
PROTECTED = "tools/protected-paths.txt"
MAX_FILE_BYTES = 50 * 1024 * 1024
ORIGIN = "https://www.jamesmorrisstudios.us"

errors = []


def fail(msg):
    errors.append(msg)


def check_protected():
    with open(PROTECTED, encoding="utf-8") as f:
        paths = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    for p in paths:
        if not os.path.isfile(p):
            fail(f"{p} is missing. It is a protected URL (linked from Google Play or an app); "
                 f"it must not be removed or renamed.")
    # Every generated policy must be on the protected list, so a new app's policy is
    # protected from the day it is added.
    for name in sorted(os.listdir(".")):
        if name.endswith("-privacy-policy.html") and name not in paths:
            fail(f"{name} is not listed in {PROTECTED}; add it so its URL stays protected.")


def play_dirs():
    for app in APP_DIRS:
        d = os.path.join(app, "play")
        if os.path.isdir(d):
            yield app, d


def within(url, prefix):
    return urlsplit(url).netloc == urlsplit(ORIGIN).netloc and urlsplit(url).path.startswith(prefix)


def check_play(app, d):
    prefix = f"/{app}/play/"
    manifest_path = os.path.join(d, "manifest.webmanifest")
    for required in ("index.html", "sw.js", "BUILD.txt", "manifest.webmanifest"):
        if not os.path.isfile(os.path.join(d, required)):
            fail(f"{d}/{required} is missing.")
    if os.path.isfile(manifest_path):
        try:
            with open(manifest_path, encoding="utf-8") as f:
                manifest = json.load(f)
        except ValueError as e:
            fail(f"{manifest_path} is not valid JSON: {e}")
            manifest = None
        if manifest is not None:
            manifest_url = ORIGIN + prefix + "manifest.webmanifest"
            start = urljoin(manifest_url, manifest.get("start_url", "."))
            scope = urljoin(manifest_url, manifest.get("scope", "."))
            ident = urljoin(start, manifest["id"]) if "id" in manifest else start
            for name, url in (("start_url", start), ("scope", scope), ("id", ident)):
                if not within(url, prefix):
                    fail(f"{manifest_path}: {name} resolves to {url}, outside {prefix}.")
            if not urlsplit(start).path.startswith(urlsplit(scope).path):
                fail(f"{manifest_path}: start_url {start} is outside scope {scope}.")
    build_txt = os.path.join(d, "BUILD.txt")
    if os.path.isfile(build_txt):
        with open(build_txt, encoding="utf-8") as f:
            lines = f.read().splitlines()
        pattern = [r".+ \S+", r"\S+ commit [0-9a-f]{40}", r"built \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"]
        if len(lines) != 3 or not all(re.fullmatch(p, l) for p, l in zip(pattern, lines)):
            fail(f"{build_txt} should be three lines: '<App> <version>', "
                 f"'<repo> commit <40-hex sha>', 'built <UTC ISO-8601>'.")
    for root, _, files in os.walk(d):
        for name in files:
            p = os.path.join(root, name)
            if name.endswith(".map"):
                fail(f"{p}: source maps don't belong in a published build.")
            if os.path.getsize(p) > MAX_FILE_BYTES:
                fail(f"{p} is over 50 MB.")


def is_play_path(p):
    parts = p.split("/")
    return len(parts) > 2 and parts[1] == "play" and parts[0] in APP_DIRS


def site_files():
    for root, dirs, files in os.walk("."):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        rel = os.path.relpath(root, ".")
        rel = "" if rel == "." else rel.replace(os.sep, "/") + "/"
        for name in files:
            p = rel + name
            if not is_play_path(p):
                yield p


def check_no_stray_pwa():
    for p in site_files():
        base = p.rsplit("/", 1)[-1]
        if base in ("sw.js", "service-worker.js") or base.endswith(".webmanifest"):
            fail(f"{p}: service workers and web manifests belong only in <app>/play/.")


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v)


def target_exists(path):
    path = unquote(path).lstrip("/")
    if path == "" or path.endswith("/"):
        path += "index.html"
    return os.path.isfile(path) or os.path.isfile(path + "/index.html")


def check_links():
    for p in site_files():
        if not p.endswith(".html"):
            continue
        parser = Links()
        with open(p, encoding="utf-8") as f:
            parser.feed(f.read())
        page_url = ORIGIN + "/" + p
        for link in parser.links:
            url = urljoin(page_url, link)
            parts = urlsplit(url)
            if parts.scheme not in ("http", "https") or parts.netloc != urlsplit(ORIGIN).netloc:
                continue
            if not target_exists(parts.path):
                fail(f"{p}: broken link {link}")


def changed_files(base):
    out = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", f"{base}...HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout
    return [line for line in out.splitlines() if line]


def resolve_base(base):
    """In GitHub Actions, HEAD is the PR's merge commit (base branch tip + PR), but the event's
    pull_request.base.sha is not updated when the base branch moves. Diffing that stale sha
    against the merge commit would count everything merged to main since as part of this PR.
    So in a pull_request run, compare against the current tip of the base branch instead."""
    ref = os.environ.get("GITHUB_BASE_REF")
    if os.environ.get("GITHUB_ACTIONS") and ref:
        tip = f"refs/remotes/origin/{ref}"
        ok = subprocess.run(["git", "rev-parse", "--verify", "--quiet", tip],
                            capture_output=True).returncode == 0
        if ok:
            return tip
    return base


def check_scope(base, head_ref):
    files = changed_files(resolve_base(base))
    m = re.match(r"^([a-z0-9-]+?)-play-", head_ref or "")
    app = m.group(1) if m and m.group(1) in APP_DIRS else None
    if app:
        prefix = f"{app}/play/"
        outside = [f for f in files if not f.startswith(prefix)]
        for f in outside:
            fail(f"{f}: a web build PR (branch {head_ref}) may only change {prefix}.")
        if f"{prefix}BUILD.txt" not in files:
            fail(f"{prefix}BUILD.txt is unchanged; each build PR updates it (version and commit).")
    else:
        for f in files:
            if is_play_path(f):
                fail(f"{f}: web builds are changed only by a PR from an <app>-play-* branch "
                     f"(the game repo's publish script), not by {head_ref or 'this branch'}.")
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="base commit of the pull request")
    ap.add_argument("--head-ref", help="the pull request's branch name")
    args = ap.parse_args()

    check_protected()
    for app, d in play_dirs():
        check_play(app, d)
    check_no_stray_pwa()
    check_links()
    if args.base:
        files = check_scope(args.base, args.head_ref)
        print(f"{len(files)} changed file(s) checked for scope.")

    if errors:
        for e in errors:
            print(f"::error::{e}" if os.environ.get("GITHUB_ACTIONS") else f"error: {e}")
        print(f"{len(errors)} problem(s) found.")
        return 1
    print("Site checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
