"""Generate the per-app privacy policy pages.

usage: python3 tools/build_privacy.py   (run from the repository root)

Each policy is written to <slug>-privacy-policy.html, the same path the old
site used, so links in existing store listings keep working.
"""
import html

UPDATED = "October 26, 2026"
CONTACT = "support@jamesmorrisstudios.us"
GOOGLE_PRIVACY = "https://policies.google.com/privacy"
GITHUB_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"

PLAY_GAMES = (
    "Google Play Games",
    f"""<p>If you are signed in to Google Play Games on your device, the app unlocks your
achievements and submits your scores to its leaderboards. That information is sent to and
stored by Google as part of your Play Games profile, and is handled under the
<a href="{GOOGLE_PRIVACY}">Google Privacy Policy</a>. You can manage your Play Games profile
and visibility in the Google Play Games settings.</p>""",
)

SHARING = (
    "Sharing",
    """<p>The share button opens Android's share sheet. Whatever you choose to share is sent
with the app you pick, under that app's own policy.</p>""",
)

APPS = [
    {
        "slug": "randomly-remindme",
        "name": "Randomly RemindMe",
        "updated": "December 28, 2026",
        "summary_extra": """ From version 3.0.0 it doesn't have
permission to use the internet.""",
        "stored": """<p>Your reminders, their messages, images and logs, and your settings are
stored on your device. Backups and exports are saved or shared only where you choose. When you
share something with another app, that app handles it under its own policy.</p>""",
        "removal": """The app's data is removed when you uninstall it. Backups and exports you
saved elsewhere stay until you delete them.</p>
    <p>""",
        "sections": [
            ("Images, sounds and backup files", """<p>The app only opens the images and backup
files you choose. To let you pick a sound for a reminder, it lists the notification, alarm and
ringtone sounds on your device. This stays on your device.</p>"""),
            ("Links", """<p>Some buttons open a web page or the app store in another app, such
as your browser. That site or app handles your visit under its own policy.</p>"""),
        ],
        "permissions": [
            ("Notifications, exact alarms and vibration", "to show reminders at their times"),
            ("Run at startup", "to reschedule reminders after the device restarts"),
            ("Keep the device awake", "to finish handling a reminder when it's due"),
        ],
        "after_permissions": [
            ("Older versions", """<p>Versions before 3.0.0 can use your location for
location-based reminders, load maps from OpenStreetMap, and download RSS feeds and reminder
packs you chose. They can also send an Android intent you set up to an automation app. Your
location is only checked on your device and isn't sent anywhere. Servers for maps, feeds and
reminder packs receive the normal information of a web request, such as your IP address. These
features were removed in version 3.0.0.</p>"""),
        ],
    },
    {
        "slug": "match-the-block",
        "name": "Match the Block",
        "kind": "an Android app and browser game",
        "updated": "December 20, 2026",
        "stored": """<p>Your game in progress, high scores, statistics and settings are stored
on your device.</p>""",
        "sections": [PLAY_GAMES, SHARING, (
            "Playing in a web browser",
            f"""<p>Match the Block can also be played in a web browser at
<a href="/match-the-block/play/">www.jamesmorrisstudios.us/match-the-block/play/</a>. The
browser version keeps your game in progress, high scores, statistics and settings only in
your browser's storage for this site, on your device. It also keeps a copy of the game's
own files so it can work offline. None of this is sent to James Morris Studios.</p>
    <p>The browser version has no Google Play Games, ads, analytics, accounts or tracking, and
loads nothing from other sites. Sharing uses your device's share sheet, or saves the
picture to your device if there isn't one, and goes only where you choose. If your browser
blocks storage, for example in some private windows, the game won't start.</p>
    <p>You can remove the browser version's data at any time by clearing this site's data in
your browser's settings.</p>
    <p>The site is hosted by GitHub Pages. Like any web host, GitHub receives the standard
information of a web request, such as your IP address, when your browser loads the game,
and handles it under the <a href="{GITHUB_PRIVACY}">GitHub General Privacy Statement</a>.</p>""",
        )],
        "permissions": [],
    },
    {
        "slug": "one-and-up",
        "name": "One &amp; Up",
        "kind": "an Android app and browser game",
        "updated": "December 20, 2026",
        "stored": """<p>Your game in progress, high scores, statistics and settings are stored
on your device.</p>""",
        "sections": [PLAY_GAMES, SHARING, (
            "Playing in a web browser",
            f"""<p>One &amp; Up can also be played in a web browser at
<a href="/one-and-up/play/">www.jamesmorrisstudios.us/one-and-up/play/</a>. The browser
version keeps your game in progress, total play time and finished games (score, highest edge,
rounds, duration and when you finished), and your settings (theme, text colour, sound effects
and music) only in your browser's storage for this site, on your device. It also keeps a copy
of the game's own files so it can work offline. It uses no cookies, and none of this is sent
to James Morris Studios.</p>
    <p>The browser version has no Google Play Games, ads, analytics, accounts or tracking, and
loads nothing from other sites. Links you tap in Help, such as rating the app, open in a new
tab, and Contact support opens your email app. Sharing uses your device's share sheet, or
saves the picture to your device if there isn't one, and goes only where you choose.</p>
    <p>You can remove the browser version's data at any time by clearing this site's data in
your browser's settings.</p>
    <p>The site is hosted by GitHub Pages. Like any web host, GitHub receives the standard
information of a web request, such as your IP address, when your browser loads the game,
and handles it under the <a href="{GITHUB_PRIVACY}">GitHub General Privacy Statement</a>.</p>""",
        )],
        "permissions": [],
    },
    {
        "slug": "bandit-five",
        "name": "BandIt Five",
        "kind": "an Android app and browser game",
        "updated": "December 20, 2026",
        "stored": """<p>Your game in progress, finished games and statistics, and settings are
stored on your device.</p>""",
        "sections": [PLAY_GAMES, SHARING, (
            "Playing in a web browser",
            f"""<p>BandIt can also be played in a web browser at
<a href="/bandit/play/">www.jamesmorrisstudios.us/bandit/play/</a>. The browser version keeps
your game in progress, finished games and statistics, and settings only in your browser's
storage for this site, on your device. It also keeps a copy of the game's own files so it
can work offline. None of this is sent to James Morris Studios.</p>
    <p>The browser version has no Google Play Games, ads, analytics, accounts or tracking, and
loads nothing from other sites. Sharing uses your device's share sheet, or saves the
picture to your device if there isn't one, and goes only where you choose. If your browser
blocks storage, for example in some private windows, the game won't start.</p>
    <p>You can remove the browser version's data at any time by clearing this site's data in
your browser's settings.</p>
    <p>The site is hosted by GitHub Pages. Like any web host, GitHub receives the standard
information of a web request, such as your IP address, when your browser loads the game,
and handles it under the <a href="{GITHUB_PRIVACY}">GitHub General Privacy Statement</a>.</p>""",
        )],
        "permissions": [],
    },
]

REMOVAL = "This information is removed when you uninstall the app. "

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="icon" href="/favicon.png">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <header>
    <a class="home" href="/">James Morris Studios</a>
  </header>

  <main>
    <h1>Privacy Policy for {name}</h1>
    <p class="muted">Last updated: {updated}</p>

    <p>This policy explains how {name}, {kind} by James Morris Studios, handles your
information.</p>

    <h2>Summary</h2>
    <p>James Morris Studios does not collect, store, sell or share any personal information
from {name}. The app has no ads, analytics or tracking.{summary_extra}</p>

    <h2>Information stored on your device</h2>
    {stored}
    <p>{removal}If Android backup is turned
on for your device, Android may include the app's data in your device backup in your
Google account and restore it when you reinstall the app or set up a new device. That
backup is handled by Google under the
<a href="{google_privacy}">Google Privacy Policy</a>, and you can turn it off in your
device's backup settings. James Morris Studios never receives this data.</p>
{sections}
    <h2>Permissions</h2>
{permissions}
{after_permissions}
    <h2>Children</h2>
    <p>Because the app does not collect personal information, it does not knowingly collect
information from children.</p>

    <h2>Changes to this policy</h2>
    <p>If this policy changes, the updated version will be posted on this page with a new
date.</p>

    <h2>Contact</h2>
    <p>Questions about this policy can be sent to
<a href="mailto:{contact}">{contact}</a>.</p>
  </main>

  <footer>
    <a href="/">James Morris Studios</a>
  </footer>
</body>
</html>
"""


def render_sections(sections):
    return "".join(f"\n    <h2>{title}</h2>\n    {body}\n" for title, body in sections)


def main():
    for app in APPS:
        if app["permissions"]:
            items = "\n".join(
                f"      <li><strong>{html.escape(name)}</strong>: {html.escape(why)}</li>"
                for name, why in app["permissions"]
            )
            permissions = f"    <ul>\n{items}\n    </ul>"
        else:
            permissions = "    <p>The app does not request any device permissions.</p>"
        page = PAGE.format(
            title=f"Privacy Policy - {app['name']}",
            name=app["name"],
            updated=app.get("updated", UPDATED),
            kind=app.get("kind", "an Android app"),
            stored=app["stored"],
            summary_extra=app.get("summary_extra", ""),
            removal=app.get("removal", REMOVAL),
            sections=render_sections(app["sections"]),
            permissions=permissions,
            after_permissions=render_sections(app.get("after_permissions", [])),
            contact=CONTACT,
            google_privacy=GOOGLE_PRIVACY,
        )
        path = f"{app['slug']}-privacy-policy.html"
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        print("wrote", path)


if __name__ == "__main__":
    main()
