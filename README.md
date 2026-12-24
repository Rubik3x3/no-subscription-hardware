# No-subscription hardware

You bought the device. This list tells you what still works if you stop paying,
and which free software can replace the paid part.

**14 devices.** Sources checked on 2026-12-24. We have not tested these
replacements on real devices yet: what they do comes from each project's own page.


## Health trackers

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **WHOOP 4.0** | No new data is collected or synced. [Source](https://www.community.whoop.com/t/whoop-membership-expired-even-after-i-bought-5-0/12493.md) | [OpenStrap](https://github.com/OpenStrap/edge) | Android and iOS. On WHOOP 5.0 and MG, users report that recent firmware (50.43.x) stops third-party apps from reading data. Keep the band away from the official app if you plan to switch. |
| **Oura Ring 4** | Three daily scores, battery level and settings. No detailed data in the app; CSV export still works. [Source](https://support.ouraring.com/hc/en-us/articles/4409086524819-Oura-Membership) | [Open Ring](https://github.com/busssard/OpenRing) | Android only. Needs the ring's pairing key. Ring 3 and Ring 5 should work but the author has not tested them. Ring Gen 2 never needed a membership. |

## Sleep

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **Eight Sleep Pod 3, 4 and 5** | Manual temperature from the app. Most other features are off. [Source](https://www.eightsleep.com/terms-of-service/) | [Free Sleep](https://github.com/throwaway31265/free-sleep) | You open the base and connect a cable to its circuit board to install it. After that, schedules, alarms and temperature work without internet. A firmware reset undoes it. Of the biometrics, only heart rate has been validated. Not for Pod 1 or 2. |

## Fitness machines

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **Peloton Bike and Bike+** | The touchscreen needs the membership for classes and connected features. [Source](https://www.onepeloton.com/membership) | [OpenPelo](https://github.com/doudar/Openpelo) | Installs other apps on the Peloton screen from a computer. It does not unlock Peloton classes. What works depends on the tablet model and firmware. |
| **NordicTrack and ProForm treadmills (iFIT)** | Manual mode and a limited number of workouts. [Source](https://web.archive.org/web/20261002060333id_/https://www.nordictrack.com/au/ifit-faq) | [STRIDE](https://github.com/keranm/strideApp) | It controls a motor: read the project's SAFETY.md first. Works with FitPro 1 and FitPro 2 boards; check your model in its list. A factory reset brings iFIT back. |
| **Hydrow Origin rower** | Live metrics. No workout videos, no music and no saved progress. [Source](https://web.archive.org/web/20260809040125id_/https://hydrow.com/blog/can-you-use-hydrow-without-a-subscription-or-membership/) | [Catch](https://github.com/obelisk79/catch) | You have to root the tablet. New project with very few users. |
| **Echelon Connect bikes** | Freestyle mode with basic metrics. Workout statistics are not stored. [Source](https://support.echelonfit.com/kb/article/95-can-i-use-the-equipment-without-a-membership) | [QZ (qdomyos-zwift)](https://github.com/cagnulein/qdomyos-zwift) | A [July 2025 firmware update](https://pipedot.org/6YX2Q) from Echelon broke QZ. The developer says current QZ versions should work with it, but not every bike has been confirmed. |

## Home

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **Futurehome Smarthub** | The app no longer controls devices, automations, modes or energy services. [Source](https://web.archive.org/web/20261219052956id_/https://support.futurehome.no/hc/en-no/articles/28158944965277-FAQ-Subscription) | [Futurehome add-on for Home Assistant](https://github.com/adrianjagielak/home-assistant-futurehome) | Needs Home Assistant and the hub's local API turned on. The project suggests blocking the hub's internet access so an update cannot break it. |
| **Arlo Ultra, Pro 2, Essential Spotlight and Arlo doorbells** | Live view and basic motion alerts. [Source](https://us.arlo.com/pages/arlo-secure) | [Arlo Cam API](https://github.com/brianschrameck/arlo-cam-api) | Acts as the Arlo base station, so you can record with your own software. The Arlo app stops working with those cameras. The repo has no license file. |

## Office

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **Cisco Meraki MR33, MR42, MR52 and MR18 access points** | Under co-termination and per-device licenses, the hardware stops passing traffic to the internet. [Source](https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Meraki_Licensing_FAQs) | [OpenWrt](https://github.com/openwrt/openwrt) | Flashing usually means opening the device and using a serial or chip programmer. See [these guides](https://github.com/halmartin/meraki-openwrt-docs). Many recent models have secure boot, which may block it. |
| **reMarkable 1, 2, Paper Pro and Paper Pro Move** | The tablet works. Files not opened in 50 days stop syncing to the cloud. [Source](https://support.remarkable.com/articles/Knowledge/Using-reMarkable-without-a-subscription) | [rmfakecloud](https://github.com/ddvk/rmfakecloud) | You host the server. Check which reMarkable software version it supports before updating the tablet. No handwriting search. |
| **Plaud Note, Note Pro and NotePin** | 300 minutes of transcription a month. [Source](https://www.plaud.ai/blogs/news/introducing-the-starter-plan-free-300-minutes-of-gpt-4o-transcription-summarization-each-month) | [Riffado (formerly OpenPlaud)](https://github.com/riffado/riffado) | Transcribes in the browser for free or with your own API key. Recordings still go through Plaud's cloud, so you need a Plaud account. |

## Making things

| Device | Without paying | Free replacement | Before you install |
|---|---|---|---|
| **Glowforge Basic, Plus and Pro** | The laser works. You lose the design tools and the catalog. [Source](https://support.glowforge.com/hc/en-us/articles/4605387818267-glowforge-premium-account-faq) | [ForgeFIRM](https://github.com/openglow-org/forgefirm) | Beta firmware for a laser: read [its safety page](https://docs.forgefirm.org/safety/) first. You install it through a serial console, and can go back to the factory firmware. Runs the machine without Glowforge's servers. You prepare designs in other software. |
| **Brother Skitch PP1 embroidery machine** | The machine works with the free app, which stores up to 20 of your designs. Artspira+ adds storage, designs and editing tools. [Source](https://www.brother-usa.com/apps/sewing-embroidery/artspira/artspira-faqs/artspira-plus) | [ZigZag](https://github.com/simpsoka/zigzag) | Turns SVG files into stitches and sends them to the machine without Artspira. |

## No ready replacement

We found nothing you can install and use. If you know something, or want to build it, [open an issue](../../issues/new/choose).

| Device | Without paying |
|---|---|
| **Tonal** | Basic Lift mode: manual weight and a rep counter. Two early projects exist for Tonal 1, neither of them a finished app: [swolectl](https://github.com/d4l3k/swolectl) drives the motor from Python and [tonal-freedom](https://github.com/sedwardsnowden-hub/tonal-freedom) opens up its tablet. [Source](https://knowledge.tonal.com/kb/guide/en/basic-lift-your-experience-without-a-tonal-membership-2JUYS8Xaya/Steps/4189457) |
| **Tractive GPS pet trackers** | The plan pays for the built-in SIM card that sends the location. [Source](https://web.archive.org/web/20261209061616id_/https://help.tractive.com/hc/en-us/articles/17498507643922-Why-do-I-need-a-Subscription-Plan) |
| **Ring cameras and doorbells** | Live view and alerts, no video history. The author of [ring-mqtt](https://github.com/tsightler/ring-mqtt) knows of no way to control them locally. [Source](https://ring.com/blog/home-security/ring-cameras-without-subscription) |

## How entries are checked

Every entry stores two sentences copied word for word: one from the maker, about
what you get without paying, and one from the replacement, about the device it
supports. `check.py` looks for both sentences on their pages and flags the ones
that changed. It also flags replacements that are archived or have had no commits
in a year.

Some makers block automated visits. Those entries link to a dated copy in the
Internet Archive.

## What is not listed

- Cracked apps, fake serial numbers, or anything that unlocks a paid service.
- Tools that only work with a paid plan.
- Devices whose maker's terms we could not read.

## Before you install anything

These projects are not made or supported by the device makers. They can void your
warranty, and an update from the maker can break them.

## Contributing

[Open an issue](../../issues/new/choose) to add a device, fix an entry, or tell us
that you tried a replacement and how it went.

To edit the list yourself, change `devices.json` and run:

```sh
python3 build.py        # writes README.md
python3 check.py        # checks every source, needs the GitHub CLI (gh)
python3 -m unittest     # tests
```
