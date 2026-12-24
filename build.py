"""Builds README.md from devices.json.

Run it after every change to devices.json. Edit the data or this template,
never README.md, because the next run overwrites it.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent

HEAD = """# No-subscription hardware

What {count} devices with a subscription still do if you don't pay, and free
software that replaces the paid part.

I haven't tested these on real hardware. The information comes from the makers
and from each project, checked on {checked}. None of them are official and they
can void the warranty. The date next to each project is its first commit.
"""

TAIL = """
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


def render(data):
    """Takes the content of devices.json and returns the README text."""
    parts = [HEAD.format(count=len(data["devices"]), checked=data["checked"])]
    category = None
    for d in data["devices"]:
        if d["category"] != category:
            category = d["category"]
            parts.append(
                f"\n## {category}\n\n"
                "| Device | Without paying | Replacement | Notes |\n"
                "|---|---|---|---|\n"
            )
        parts.append(
            f"| **{d['device']}** "
            f"| {d['without_paying']} [Source]({d['vendor']['url']}) "
            f"| [{d['replacement']}](https://github.com/{d['repo']}), since {d['since']} "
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
