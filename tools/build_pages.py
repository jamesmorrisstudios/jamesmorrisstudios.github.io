"""Generate the per-app store pages, <dir>/index.html.

usage: python3 tools/build_pages.py   (run from the repository root)

Each game's web build (a PWA) lives in <dir>/play/ and is delivered by the game's own
repository; this script never writes there. The "Play in your browser" button is shown
only when <dir>/play/index.html exists, so re-run this script after a web build lands.

The privacy policy pages are separate (tools/build_privacy.py) and keep their URLs.
"""
import html
import os

PLAY_URL = "https://play.google.com/store/apps/details?id={}"

APPS = [
    {
        "dir": "bandit",
        "name": "BandIt",
        "store_name": "BandIt Five in a Row",
        "package": "com.jamesmorristudios.bandit",
        "icon": "/images/bandit-five.png",
        "privacy": "/bandit-five-privacy-policy.html",
        "tagline": "Play cards to claim squares and make rows of five.",
        "about": [
            """Every square on the 10&times;10 board shows a card. Play a card from your hand
to claim a matching square, and get five in a row across, down or diagonally to make a
BandIt, which can't be broken. Wilds go anywhere and Pulls knock an opponent off the
board, so plan ahead.""",
            """Play against the computer or pass the device around with friends, in teams of
two or four players.""",
        ],
        "features": [
            "2 or 4 players: you against the computer, or local guests with pass and play",
            "Three computer levels: Easy, Medium and Hard",
            "Normal games to two BandIts, or quick games to one",
            "Stats from your finished games: wins, streaks, play time and recent games",
            "Light and dark themes, with Material You colours on Android",
            "Achievements and leaderboards with Google Play Games (Android app)",
        ],
        "screenshots": [
            ("/images/bandit/screen-1.webp", "The welcome screen with a game partway through and a New Game button"),
            ("/images/bandit/screen-2.webp", "A game in progress: the 10 by 10 card board with a BandIt marked, and your hand of six cards"),
            ("/images/bandit/screen-3.webp", "Setting up a new game: players, computer level and game length"),
            ("/images/bandit/screen-4.webp", "The results screen showing the final board and each team's BandIts"),
        ],
        "screen_size": (540, 960),
    },
]

# Google's official badge, unmodified (images/google-play-badge.png, downloaded from
# play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png).
# Its built-in transparent margin is the required clear space (a quarter of the badge's
# height), so don't trim it. Shown at a width where the badge itself is well over the
# 28px minimum height.
TRADEMARK = """    <p class="legal">Google Play and the Google Play logo are trademarks of Google LLC.</p>
"""

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="/favicon.png">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <header>
    <a class="home" href="/">James Morris Studios</a>
  </header>

  <main>
    <div class="app-hero">
      <img src="{icon}" alt="" width="96" height="96">
      <div>
        <h1>{name}</h1>
        <p class="muted">{tagline}</p>
      </div>
    </div>

    <div class="actions">
{actions}
    </div>

    <ul class="screens" aria-label="Screenshots">
{screens}
    </ul>

    <h2>About</h2>
{about}

    <h2>Features</h2>
    <ul>
{features}
    </ul>

    <p class="links"><a href="{privacy}">Privacy policy</a></p>
  </main>

  <footer>
    Contact: <a href="mailto:support@jamesmorrisstudios.us">support@jamesmorrisstudios.us</a>
{trademark}  </footer>
</body>
</html>
"""


def main():
    for app in APPS:
        actions = [
            f'      <a class="play-badge" href="{PLAY_URL.format(app["package"])}">'
            f'<img src="/images/google-play-badge.png" alt="Get it on Google Play" width="646" height="250"></a>'
        ]
        if os.path.exists(os.path.join(app["dir"], "play", "index.html")):
            actions.append(f'      <a class="button secondary" href="/{app["dir"]}/play/">Play in your browser</a>')
        w, h = app["screen_size"]
        screens = "\n".join(
            f'      <li><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></li>'
            for src, alt in app["screenshots"]
        )
        about = "\n".join(f"    <p>{p}</p>" for p in app["about"])
        features = "\n".join(f"      <li>{html.escape(f)}</li>" for f in app["features"])
        page = PAGE.format(
            title=f"{app['name']} - James Morris Studios",
            description=html.escape(f"{app['store_name']} for Android. {app['tagline']}"),
            icon=app["icon"],
            name=app["name"],
            tagline=app["tagline"],
            actions="\n".join(actions),
            screens=screens,
            about=about,
            features=features,
            privacy=app["privacy"],
            trademark=TRADEMARK if app["package"] else "",
        )
        os.makedirs(app["dir"], exist_ok=True)
        path = os.path.join(app["dir"], "index.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        print("wrote", path)


if __name__ == "__main__":
    main()
