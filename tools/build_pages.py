"""Generate the per-app store pages, <dir>/index.html.

usage: python3 tools/build_pages.py   (run from the repository root)

Each game's web build (a PWA) lives in <dir>/play/ and is delivered by the game's own
repository; this script never writes there. The "Play in your browser" button is shown
when an app has "web": True. Turn it on in a site PR after the app's first build PR is
merged; tools/check_site.py fails the link check if it's on before the build exists.

The privacy policy pages are separate (tools/build_privacy.py) and keep their URLs.

Screenshots are never edited after they're taken: no cropping, resizing, converting or
retouching. Copy the captured files into images/<dir>/ byte for byte and give their real
pixel size as "screen_size"; style.css sets the size they're shown at.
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
        "web": True,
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
            ("/images/bandit/1-welcome.png", "The welcome screen with a game partway through and a New Game button"),
            ("/images/bandit/2-play.png", "A game in progress: the 10 by 10 card board with a BandIt marked, and your hand of six cards"),
            ("/images/bandit/3-new-game.png", "Setting up a new game: players, computer level and game length"),
            ("/images/bandit/4-results.png", "The results screen showing the final board and each team's BandIts"),
        ],
        "screen_size": (1080, 1920),
    },
    {
        "dir": "one-and-up",
        "name": "One & Up",
        "store_name": "One & Up",
        "package": "com.jamesmorrisstudios.oneandup",
        "web": True,
        "icon": "/images/one-and-up.png",
        "privacy": "/one-and-up-privacy-policy.html",
        "tagline": "Slide and merge numbers to grow all four sides of the board.",
        "about": [
            """Swipe to slide the numbered blocks in the middle of the board. When a block
meets one of the same number it merges and goes up by one, and that includes the fixed
blocks around the edges, which only ever grow.""",
            """Each side scores for how much its blocks have grown, and the four sides
multiply together, with the weakest side dragging the others down, so growing them evenly
scores far more than building up one. Keep going until the middle fills up, and try to
reach 150,000.""",
        ],
        "features": [
            "A 6×6 board: a 4×4 sliding centre inside four growing edges",
            "Swipe, or tap an edge, to slide",
            "Your top 10 games and total play time",
            "Light and dark themes, with Material You colours on Android",
            "Achievements and leaderboards with Google Play Games (Android app)",
            "No ads and no in-app purchases",
        ],
        "screenshots": [
            ("/images/one-and-up/1-play.png", "A game in progress: coloured number blocks in the middle of the board, red edges numbered 3 to 10, a score of 69,300 and a top score of 256,036"),
            ("/images/one-and-up/2-play-dark.png", "A game in the dark theme: the middle of the board is nearly full, and the score is 116,883"),
            ("/images/one-and-up/3-high-scores.png", "High Scores: total play time above the top games, each with its score, date, top block and rounds"),
            ("/images/one-and-up/4-game-over.png", "The Game Over screen with a new top score of 256,036, and Try Again over the board"),
        ],
        "screen_size": (1080, 1920),
    },
    {
        "dir": "match-the-block",
        "name": "Match the Block",
        "store_name": "Match the Block",
        "package": "com.jamesmorrisstudios.matchblocks",
        "web": True,
        "icon": "/images/match-the-block.png",
        "privacy": "/match-the-block-privacy-policy.html",
        "tagline": "Tap every block of the target colour before time runs out.",
        "about": [
            """A 5&times;5 board of coloured blocks and a new target colour every round. Tap
the blocks that match, as fast as you can: each tap in a round scores more than the last,
and clearing every block of the colour is a combo. Tap the wrong colour, or let a round
run out without a tap, and the game is over.""",
            """Every few rounds the pace picks up. Combos earn diamonds, and diamonds buy the
turtle, which slows the game down when it gets too fast.""",
        ],
        "features": [
            "Quick rounds that speed up as you go",
            "Combos and streaks that earn diamonds, and a turtle to slow things down",
            "Your game in progress is saved, so you can pause and come back",
            "Your top 10 games, total play time and longest game",
            "Light and dark themes, with Material You colours on Android",
            "Achievements and leaderboards with Google Play Games (Android app)",
            "No ads and no in-app purchases",
        ],
        "screenshots": [
            ("/images/match-the-block/1-play.png", "A game in progress in the light theme: the target colour fills the score panel, with the score, combo streak, diamonds and the turtle, above a 5 by 5 board of coloured blocks"),
            ("/images/match-the-block/2-play-dark.png", "The same game screen in the dark theme, with pink as the target colour"),
            ("/images/match-the-block/3-game-over.png", "The Game Over screen at 18,650 points, with Try Again over the board"),
            ("/images/match-the-block/4-high-scores.png", "High Scores: total play time and longest game above the top games, each with its score, date and length"),
        ],
        "screen_size": (1080, 1920),
    },
    {
        "dir": "randomly-remindme",
        "name": "Randomly RemindMe",
        "store_name": "Randomly RemindMe",
        "package": "jamesmorrisstudios.com.randremind",
        "pro": ("Randomly RemindMe Pro on Google Play", "jamesmorrisstudios.com.randremind.donate"),
        "web": False,
        "icon": "/images/randomly-remindme.png",
        "howto": "/randomly-remindme-howto.html",
        "privacy": "/randomly-remindme-privacy-policy.html",
        "tagline": "Reminders that arrive at random times through the day.",
        "about": [
            """Trouble drinking enough water during the day? Want a nudge to step away from
the screen now and then? Set up as many reminders as you like, and each one arrives at
random times within the hours you choose, so they are harder to tune out.""",
            """Run them every day or only on the days you pick, give each reminder its own
text and sound, and snooze, complete or dismiss them straight from the notification.""",
            "Needs Android 8.0 or newer.",
        ],
        "features": [
            "Any number of reminders, each set up on its own",
            "Start and end times, and how many reminders during the day",
            "Random times within those hours, or specific times, or every few minutes or hours",
            "Choose which days of the week each reminder runs",
            "Your own notification text, tone and vibration",
            "Snooze, complete or dismiss from the notification",
            "A history of when each reminder was shown, completed or dismissed",
            "Back up your reminders to a file and restore them",
        ],
        "screenshots": [
            ("/images/randomly-remindme/1-reminders.png", "All your reminders, and when each one comes next: a list of four reminders with their next date and time and an on/off switch"),
            ("/images/randomly-remindme/2-notification.png", "A Stand up and stretch notification over the list of reminders, with Dismiss, Snooze and Complete buttons"),
            ("/images/randomly-remindme/3-when.png", "Choosing when a reminder arrives: days of the week, random times, start and end times, and how many reminders"),
            ("/images/randomly-remindme/4-messages.png", "Editing a reminder: its title, note, picture and messages"),
            ("/images/randomly-remindme/5-snooze.png", "Sound, vibration and snooze settings for a reminder"),
        ],
        "screen_size": (1080, 1920),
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

{actions}
{screens}
    <h2>About</h2>
{about}

    <h2>Features</h2>
    <ul>
{features}
    </ul>

    <p class="links">{howto}<a href="{privacy}">Privacy policy</a></p>
  </main>

  <footer>
    Contact: <a href="mailto:support@jamesmorrisstudios.us">support@jamesmorrisstudios.us</a>
{trademark}  </footer>
</body>
</html>
"""


def main():
    for app in APPS:
        actions = []
        if app["package"]:
            actions.append(
                f'      <a class="play-badge" href="{PLAY_URL.format(app["package"])}">'
                f'<img src="/images/google-play-badge.png" alt="Get it on Google Play" width="646" height="250"></a>'
            )
        if app.get("pro"):
            label, package = app["pro"]
            actions.append(f'      <a href="{PLAY_URL.format(package)}">{html.escape(label)}</a>')
        if app["web"]:
            actions.append(f'      <a class="button secondary" href="/{app["dir"]}/play/">Play in your browser</a>')
        w, h = app["screen_size"]
        screens = "\n".join(
            f'      <li><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></li>'
            for src, alt in app["screenshots"]
        )
        if screens:
            screens = f'    <ul class="screens" aria-label="Screenshots">\n{screens}\n    </ul>\n'

        about = "\n".join(f"    <p>{p}</p>" for p in app["about"])
        features = "\n".join(f"      <li>{html.escape(f)}</li>" for f in app["features"])
        page = PAGE.format(
            title=html.escape(f"{app['name']} - James Morris Studios"),
            description=html.escape(f"{app['store_name']} for Android. {app['tagline']}"),
            icon=app["icon"],
            name=html.escape(app["name"]),
            tagline=app["tagline"],
            actions=f'    <div class="actions">\n{chr(10).join(actions)}\n    </div>\n' if actions else "",
            screens=screens,
            about=about,
            features=features,
            howto=f'<a href="{app["howto"]}">How to use the app</a>\n      ' if app.get("howto") else "",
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
