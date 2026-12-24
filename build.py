"""Builds README.md from devices.json.

Run it after every change to devices.json. Edit the data or this template,
never README.md, because the next run overwrites it.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent

HEAD = """# No-subscription hardware

You bought the device. This list tells you what still works if you stop paying,
and which free software can replace the paid part.

**{count} devices.** Sources checked on {checked}. We have not tested these
replacements on real devices yet: what they do comes from each project's own page.

"""

TAIL = """
## No ready replacement

We found nothing you can install and use. If you know something, or want to build it, [open an issue](../../issues/new/choose).

| Device | Without paying |
|---|---|
{missing}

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
"""


def render(data):
    """Takes the content of devices.json and returns the README text."""
    parts = [HEAD.format(count=len(data["devices"]), checked=data["checked"])]
    category = None
    for d in data["devices"]:
        if d["category"] != category:
            category = d["category"]
            parts.append(
                f"\n## {category}\n\n"
                "| Device | Without paying | Free replacement | Before you install |\n"
                "|---|---|---|---|\n"
            )
        parts.append(
            f"| **{d['device']}** "
            f"| {d['without_paying']} [Source]({d['vendor']['url']}) "
            f"| [{d['replacement']}](https://github.com/{d['repo']}) "
            f"| {d['notes']} |\n"
        )
    missing = "\n".join(
        f"| **{d['device']}** | {d['without_paying']} [Source]({d['vendor']['url']}) |"
        for d in data["no_ready_replacement"]
    )
    return "".join(parts) + TAIL.format(missing=missing)


if __name__ == "__main__":
    data = json.loads((ROOT / "devices.json").read_text())
    (ROOT / "README.md").write_text(render(data))
