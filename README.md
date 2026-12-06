# Offscreen

A radio for listening to films while you work. Available on the web and for Mac.

Choose a station and join whatever is playing. You hear the film's dialogue, music and background sounds, without a picture to watch or a queue to arrange. Everyone listening to the same station joins the same point in the programme.

**[Listen online](https://radio.maxpfennig.haus/)** · **[Mac downloads](https://github.com/mxpf/offscreen/releases)**

## Listening

Press the centre button to turn the radio on. The inner dial changes the volume; the outer ring sets a sleep timer of up to an hour. The wheel on the right changes stations. You can drag it, scroll over it or tap it. The controls also work with a keyboard.

Stations cover noir and mystery, comedy, drama and romance, musicals, science fiction and fantasy, and westerns. Repertory brings the films together in one station. Late Night Talk plays vintage Norm Nathan radio broadcasts. Browse the [film catalogue](docs/film-catalogue.md) or read about [Late Night Talk](docs/late-night-talk.md).

Films fade into one another. The sleep timer lowers the sound before switching the radio off. Day and night appearances follow your local time. If you choose to share your location, the sunrise button follows local sunrise and sunset instead; that calculation happens on your device.

## Away from the browser

The Mac app lives in the menu bar and keeps playing when you close its panel. It needs an internet connection and macOS 15.4 or later, on an Apple silicon or Intel Mac. It loads the same live radio as the website.

The Mac download is not notarized by Apple. Read the [Mac app guide](macos/README.md) for its installation and build notes.

An [Android version](android/README.md) is also being developed. It is a prototype, not an app currently listed on F-Droid.

## What this repository contains

This is the source code for the player, its film schedules and the companion apps. The website is made with ordinary web files and has no build step. The recordings are hosted separately and are not included here.

If you want to run or change the radio, the [technical reference](TECHNICAL.md) explains the files, audio hosting and checks. The [analytics guide](analytics/README.md) explains the daily totals collected by the optional reporting service. Those totals do not identify individual listeners.

## Credits and rights

Inspired by [Cinema Radio by Hiran Venugopalan](https://hiran.in/projects/cinema-radio/).

The application code uses the [GNU General Public License, version 3](LICENSE). Fonts, artwork and other components have their own terms, listed in [the license notes](NOTICE.md). The code's license does not grant permission to redistribute the film or broadcast recordings.
