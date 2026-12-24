"""Checks that the sources in devices.json still say what the list claims.

Run it by hand before publishing changes. It needs the GitHub CLI (gh), logged in.
Exits with an error if something has to be reviewed.
"""
import html
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).parent
# Several makers answer 403 to anything that does not look like a browser.
AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/140 Safari/537.36"


def plain(text):
    """Reduces HTML or Markdown to lowercase words so a quote matches in both."""
    text = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", text)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("’", "'")
    return " ".join(re.sub(r"[*`>¹²³]", " ", text).lower().split())


def check_source(name, source):
    """Returns a problem as text, or None if the quote is still on the page."""
    # curl instead of urllib: some of these sites reject Python's connections.
    page = subprocess.run(
        ["curl", "-sL", "--compressed", "-m", "40", "--retry", "2", "-A", AGENT,
         "-w", "\n%{http_code}", source["url"]],
        capture_output=True,
    ).stdout.decode("utf-8", "replace")
    body, _, status = page.rpartition("\n")
    if plain(source["quote"]) in plain(body):
        return None
    reason = "quote not found" if status == "200" else f"could not open (HTTP {status})"
    return f"{name}: {reason}: {source['url']}"


def check_repo(name, repo):
    """Returns a problem as text, or None if the project is still maintained."""
    result = subprocess.run(["gh", "api", f"repos/{repo}"], capture_output=True, text=True)
    if result.returncode:
        return f"{name}: could not read repository {repo}"
    info = json.loads(result.stdout)
    if info["archived"]:
        return f"{name}: {repo} is archived"
    if info["full_name"].lower() != repo.lower():
        return f"{name}: {repo} moved to {info['full_name']}"
    pushed = datetime.fromisoformat(info["pushed_at"])
    if datetime.now(timezone.utc) - pushed > timedelta(days=365):
        return f"{name}: {repo} has no commits since {pushed:%Y-%m-%d}"
    return None


def main():
    data = json.loads((ROOT / "devices.json").read_text())
    jobs = []
    for d in data["devices"]:
        jobs.append((check_source, d["device"], d["vendor"]))
        jobs.append((check_source, d["device"], d["proof"]))
        jobs.append((check_repo, d["device"], d["repo"]))
    for d in data["no_ready_replacement"]:
        jobs.append((check_source, d["device"], d["vendor"]))
    with ThreadPoolExecutor(8) as pool:
        problems = [p for p in pool.map(lambda job: job[0](*job[1:]), jobs) if p]
    print("\n".join(problems))
    print(f"{len(jobs) - len(problems)} of {len(jobs)} checks passed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
