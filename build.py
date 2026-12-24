# Writes README.md using the data in devices.json.
# Run it after changing devices.json. README.md is overwritten every time,
# so changes made there by hand are lost.

import json
from pathlib import Path

FOLDER = Path(__file__).parent

# Text above the tables. The words in braces are filled in by make_readme.
INTRO = """# No-subscription hardware

What {count} devices with a subscription still do if you don't pay, and free
software that replaces the paid part.

I haven't tested these on real hardware. The information comes from the makers
and from each project, checked on {checked}. None of them are official and they
can void the warranty. The date next to each project is its first commit.
"""

# Text below the tables.
ENDING = """
## Without a replacement

I found nothing ready to use for these.

| Device | Without paying |
|---|---|
{missing}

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
"""


# Receives one device and returns its row in the table.
def make_row(device):
    name = f"**{device['device']}**"
    without_paying = f"{device['without_paying']} [Source]({device['vendor']['url']})"
    project = f"[{device['replacement']}](https://github.com/{device['repo']})"
    replacement = f"{project}, since {device['since']}"
    return f"| {name} | {without_paying} | {replacement} | {device['notes']} |\n"


# Receives a device without a replacement. Its table only has two columns.
def make_short_row(device):
    name = f"**{device['device']}**"
    without_paying = f"{device['without_paying']} [Source]({device['vendor']['url']})"
    return f"| {name} | {without_paying} |"


# Receives everything in devices.json and returns the full text of the README.
def make_readme(data):
    text = INTRO.format(count=len(data["devices"]), checked=data["checked"])

    # Devices are already sorted by category in the file,
    # so a new table starts each time the category changes.
    current_category = ""
    for device in data["devices"]:
        if device["category"] != current_category:
            current_category = device["category"]
            text += f"\n## {current_category}\n\n"
            text += "| Device | Without paying | Replacement | Notes |\n"
            text += "|---|---|---|---|\n"
        text += make_row(device)

    short_rows = []
    for device in data["no_ready_replacement"]:
        short_rows.append(make_short_row(device))

    text += ENDING.format(missing="\n".join(short_rows))
    return text


if __name__ == "__main__":
    data = json.loads((FOLDER / "devices.json").read_text())
    (FOLDER / "README.md").write_text(make_readme(data))
