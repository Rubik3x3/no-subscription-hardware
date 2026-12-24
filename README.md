# No-subscription hardware

10 devices that want a subscription, what still works if you don't pay, and free
software that replaces some of the paid features.

I haven't tested these on real hardware. The information comes from the makers
and from each project, checked on 2026-12-24. The projects are not official, and
installing them can void your warranty. The date next to each project is its first
commit.

Use this information at your own risk. I'm not responsible for damaged devices or
lost warranties.

## Health trackers

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **WHOOP 4.0** | No new data is collected or synced, according to WHOOP's forum. [Source](https://www.community.whoop.com/t/whoop-membership-expired-even-after-i-bought-5-0/12493) | [OpenStrap](https://github.com/OpenStrap/edge), since Jun 2026 | Android and iOS. On WHOOP 5.0 and MG, users report missing data with firmware 50.43. The project says to keep the band off the official app. |
| **Oura Ring 4** | Three daily scores, battery and settings. You can still export your data as CSV. [Source](https://support.ouraring.com/hc/en-us/articles/4409086524819-Oura-Membership) | [Open Ring](https://github.com/busssard/OpenRing), since Oct 2026 | Android only. You need the ring's pairing key, which you get from an iPhone backup, a rooted Android or by resetting the ring. Its author has not tested it on Ring 3 and 5. |

## Sleep

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Eight Sleep Pod 3, 4 and 5** | Manual temperature from the app. [Source](https://www.eightsleep.com/terms-of-service/) | [Free Sleep](https://github.com/throwaway31265/free-sleep), since Jan 2025 | Schedules, alarms and temperature without internet. To install it you open the base and connect a $50 JTAG cable to the board, or solder three wires. You also need a $13 FTDI adapter. A firmware reset undoes it. Pod 1 and 2 are not supported. |

## Fitness machines

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Peloton Bike and Bike+** | Speed, cadence and resistance on the screen. No classes or workout history. [Source](https://www.onepeloton.com/membership) | [OpenPelo](https://github.com/doudar/Openpelo), since Dec 2024 | Installs other apps on the screen. It does not unlock Peloton classes. Streaming apps are untested on Peloton. |
| **NordicTrack and ProForm treadmills (iFIT)** | Manual mode and a few workouts. [Source](https://web.archive.org/web/20261002060333id_/https://www.nordictrack.com/au/ifit-faq) | [STRIDE](https://github.com/keranm/strideApp), since Jul 2026 | For FitPro 1 and FitPro 2 boards. It drives the motor, so read its [safety notes](https://github.com/keranm/strideApp/blob/HEAD/SAFETY.md). A factory reset brings iFIT back. |
| **Echelon Connect bikes** | Basic metrics in Freestyle mode, without saving them. [Source](https://support.echelonfit.com/kb/article/95-can-i-use-the-equipment-without-a-membership) | [QZ (qdomyos-zwift)](https://github.com/cagnulein/qdomyos-zwift), since Sep 2020 | Echelon's [July 2025 firmware](https://arstechnica.com/gadgets/2025/07/firmware-update-hinders-echelon-smart-home-gym-equipments-ability-to-work-offline/) broke QZ. The developer expects current versions to work, but not every bike is confirmed. |

## Home

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Futurehome Smarthub** | The app stops controlling devices, automations, modes and energy services. [Source](https://web.archive.org/web/20261219052956id_/https://support.futurehome.no/hc/en-no/articles/28158944965277-FAQ-Subscription) | [Futurehome add-on for Home Assistant](https://github.com/adrianjagielak/home-assistant-futurehome), since Jul 2025 | Needs Home Assistant and the hub's local API enabled. |

## Office

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Cisco Meraki MR33, MR42, MR52 and MR18 access points** | Without a valid license, it stops passing traffic to the internet (co-termination and per-device licenses). [Source](https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Meraki_Licensing_FAQs) | [OpenWrt](https://github.com/openwrt/openwrt), since Mar 2004 | Usually you have to open it and connect a serial cable. An MR33 with a bootloader from after September 2017 also needs a NAND programmer, which costs more than the device. See the [OpenWrt list](https://openwrt.org/toh/hwdata/meraki/start) and [these guides](https://github.com/halmartin/meraki-openwrt-docs). |
| **reMarkable 1, 2, Paper Pro and Paper Pro Move** | The tablet works. Files not opened in 50 days stop syncing to the cloud. [Source](https://support.remarkable.com/articles/Knowledge/Using-reMarkable-without-a-subscription) | [rmfakecloud](https://github.com/ddvk/rmfakecloud), since Mar 2020 | You host the server. Tested up to reMarkable software 3.27.1, so check before updating the tablet. |

## Making things

| Device | Without paying | Replacement | Notes |
|---|---|---|---|
| **Brother Skitch PP1 embroidery machine** | Works with the free app, which saves up to 20 designs. [Source](https://www.brother-usa.com/apps/sewing-embroidery/artspira/artspira-faqs/artspira-plus) | [ZigZag](https://github.com/simpsoka/zigzag), since Nov 2026 | Converts SVG files to stitches and sends them over Bluetooth. |

## Without a replacement

I found nothing ready to use for these.

| Device | Without paying |
|---|---|
| **Tonal** | Manual weight and a rep counter, only after the 12-month commitment. For Tonal 1 there are two early projects, [swolectl](https://github.com/d4l3k/swolectl) and [tonal-freedom](https://github.com/sedwardsnowden-hub/tonal-freedom). [Source](https://knowledge.tonal.com/kb/guide/en/basic-lift-your-experience-without-a-tonal-membership-2JUYS8Xaya/Steps/4189457) |
| **Tractive GPS pet trackers** | No live location. The plan pays for the SIM card inside. [Source](https://tractive.com/blog/en/tech/cat-gps-tracker-without-subscription) |
| **Ring cameras and doorbells** | Live view and alerts, no video history. [Source](https://ring.com/blog/home-security/ring-cameras-without-subscription) |

## Contributing

[Open an issue](../../issues/new/choose) with the device, the maker's page and the
project. If you tried one of these, include the model and firmware. Cracks and fake
serial numbers are not accepted.

`devices.json` has the data, with the exact sentence from each source. `check.py`
tells you when a sentence is gone from its source, or when a project is archived or
has had no changes for a year. Copies from archive.org never change, so check those
by hand.

```sh
python3 build.py
python3 check.py    # needs gh
python3 -m unittest
```
