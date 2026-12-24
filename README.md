# No-subscription hardware

What 14 devices with a subscription still do if you don't pay, and free
software that replaces the paid part.

I haven't tested these on real hardware. The information comes from the makers
and from each project, checked on 2026-12-24. None of them are official and they
can void the warranty. The date next to each project is its first commit.

## Health trackers

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **WHOOP 4.0** | No new data is collected or synced. [Source](https://www.community.whoop.com/t/whoop-membership-expired-even-after-i-bought-5-0/12493.md) | [OpenStrap](https://github.com/OpenStrap/edge), since Jun 2026 | Android and iOS. Users report that firmware 50.43 on WHOOP 5.0 and MG blocks it. |
| **Oura Ring 4** | Three daily scores, battery and settings. You can still export your data as CSV. [Source](https://support.ouraring.com/hc/en-us/articles/4409086524819-Oura-Membership) | [Open Ring](https://github.com/busssard/OpenRing), since Oct 2026 | Android only. You need the ring's pairing key. Its author has not tested it on Ring 3 and 5. |

## Sleep

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Eight Sleep Pod 3, 4 and 5** | Manual temperature from the app. [Source](https://www.eightsleep.com/terms-of-service/) | [Free Sleep](https://github.com/throwaway31265/free-sleep), since Jan 2025 | Schedules, alarms and temperature without internet. To install it you open the base and connect a cable to the board. A firmware reset undoes it. Pod 1 and 2 are not supported. |

## Fitness machines

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Peloton Bike and Bike+** | No classes or connected features on the touchscreen. [Source](https://www.onepeloton.com/membership) | [OpenPelo](https://github.com/doudar/Openpelo), since Dec 2024 | Installs other apps on the screen. Peloton classes stay locked. |
| **NordicTrack and ProForm treadmills (iFIT)** | Manual mode and a few workouts. [Source](https://web.archive.org/web/20261002060333id_/https://www.nordictrack.com/au/ifit-faq) | [STRIDE](https://github.com/keranm/strideApp), since Jul 2026 | For FitPro 1 and FitPro 2 boards. It drives the motor, so read its [safety notes](https://github.com/keranm/strideApp/blob/HEAD/SAFETY.md). A factory reset brings iFIT back. |
| **Hydrow Origin rower** | Live metrics. No workout videos, music or saved progress. [Source](https://web.archive.org/web/20260809040125id_/https://hydrow.com/blog/can-you-use-hydrow-without-a-subscription-or-membership/) | [Catch](https://github.com/obelisk79/catch), since Oct 2026 | The tablet has to be rooted. |
| **Echelon Connect bikes** | Basic metrics in Freestyle mode, without saving them. [Source](https://support.echelonfit.com/kb/article/95-can-i-use-the-equipment-without-a-membership) | [QZ (qdomyos-zwift)](https://github.com/cagnulein/qdomyos-zwift), since Sep 2020 | Echelon's [July 2025 firmware](https://pipedot.org/6YX2Q) broke it. The developer expects current versions to work, but not every bike is confirmed. |

## Home

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Futurehome Smarthub** | The app stops controlling devices, automations, modes and energy services. [Source](https://web.archive.org/web/20261219052956id_/https://support.futurehome.no/hc/en-no/articles/28158944965277-FAQ-Subscription) | [Futurehome add-on for Home Assistant](https://github.com/adrianjagielak/home-assistant-futurehome), since Jul 2025 | Needs Home Assistant and the hub's local API enabled. |
| **Arlo Ultra, Pro 2, Essential Spotlight and Arlo doorbells** | Live view and basic motion alerts. [Source](https://us.arlo.com/pages/arlo-secure) | [Arlo Cam API](https://github.com/brianschrameck/arlo-cam-api), since Dec 2020 | Takes the place of the base station so you can record with your own software. The Arlo app stops working with those cameras. The repo has no license. |

## Office

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Cisco Meraki MR33, MR42, MR52 and MR18 access points** | With co-termination and per-device licenses, it stops passing traffic to the internet. [Source](https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Meraki_Licensing_FAQs) | [OpenWrt](https://github.com/openwrt/openwrt), since Mar 2004 | The device has to be opened to flash it. [Guides](https://github.com/halmartin/meraki-openwrt-docs). |
| **reMarkable 1, 2, Paper Pro and Paper Pro Move** | The tablet works. Files not opened in 50 days stop syncing to the cloud. [Source](https://support.remarkable.com/articles/Knowledge/Using-reMarkable-without-a-subscription) | [rmfakecloud](https://github.com/ddvk/rmfakecloud), since Mar 2020 | You host the server. Check the supported software version before updating the tablet. |
| **Plaud Note, Note Pro and NotePin** | 300 minutes of transcription per month. [Source](https://www.plaud.ai/blogs/news/introducing-the-starter-plan-free-300-minutes-of-gpt-4o-transcription-summarization-each-month) | [Riffado (formerly OpenPlaud)](https://github.com/riffado/riffado), since Nov 2025 | Transcribes in the browser or with your own API key. Recordings still go through Plaud's cloud. |

## Making things

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Glowforge Basic, Plus and Pro** | The laser works, without the design tools and the catalog. [Source](https://support.glowforge.com/hc/en-us/articles/4605387818267-glowforge-premium-account-faq) | [ForgeFIRM](https://github.com/openglow-org/forgefirm), since Apr 2020 | Beta. Installed through a serial console, and you can go back to the original firmware. Read the [safety page](https://docs.forgefirm.org/safety/). |
| **Brother Skitch PP1 embroidery machine** | It works with the free app, with up to 20 saved designs. [Source](https://www.brother-usa.com/apps/sewing-embroidery/artspira/artspira-faqs/artspira-plus) | [ZigZag](https://github.com/simpsoka/zigzag), since Nov 2026 | Converts SVG files to stitches and sends them over Bluetooth. |

## Without a replacement

I found nothing ready to use for these.

| Device | Without paying |
|---|---|
| **Tonal** | Manual weight and a rep counter. For Tonal 1 there are two early projects, [swolectl](https://github.com/d4l3k/swolectl) and [tonal-freedom](https://github.com/sedwardsnowden-hub/tonal-freedom). [Source](https://knowledge.tonal.com/kb/guide/en/basic-lift-your-experience-without-a-tonal-membership-2JUYS8Xaya/Steps/4189457) |
| **Tractive GPS pet trackers** | No location. The plan pays for the SIM card inside. [Source](https://web.archive.org/web/20261209061616id_/https://help.tractive.com/hc/en-us/articles/17498507643922-Why-do-I-need-a-Subscription-Plan) |
| **Ring cameras and doorbells** | Live view and alerts, no video history. [Source](https://ring.com/blog/home-security/ring-cameras-without-subscription) |

## Contributing

[Open an issue](../../issues/new/choose) with the device, the maker's page and the
project. If you tried one of these, include the model and firmware. Cracks and fake
serial numbers are not accepted.

`devices.json` has the data, with the exact sentence from each source. `check.py`
tells you when a source no longer says it or a project was abandoned.

```sh
python3 build.py
python3 check.py    # needs gh
python3 -m unittest
```
