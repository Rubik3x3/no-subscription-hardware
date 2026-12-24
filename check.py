# Checks that devices.json is still true.
# Opens each source and looks for the sentence that was copied from it.
# Also checks that each project is still maintained.
# Run it before publishing changes. It needs gh (GitHub CLI) with a session open.

import html
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

FOLDER = Path(__file__).parent

# Some makers block programs, so we say we are a normal browser.
BROWSER = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/140 Safari/537.36"


# Removes the formatting of a page and leaves only its words in lowercase.
# The same sentence can have bold, links or line breaks in the original page,
# and without this it would not match the one we saved.
def only_words(text):
    # Code inside the page, which is not visible text
    text = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", text)
    # HTML tags like <p> or <b>
    text = re.sub(r"<[^>]+>", " ", text)
    # HTML symbols, for example &amp; becomes &
    text = html.unescape(text)
    # Markdown links, [text](address) becomes text
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    # Markdown symbols and footnote numbers
    text = re.sub(r"[*`>¹²³]", " ", text)
    # Some pages use curved apostrophes
    text = text.replace("’", "'")
    # Joins everything with single spaces
    return " ".join(text.lower().split())


# Opens the page of a source and looks for its sentence.
# Returns the problem found, or an empty text if everything is fine.
def check_source(source):
    # We use curl because some of these pages reject Python
    command = ["curl", "--silent", "--location", "--compressed"]
    command += ["--max-time", "40", "--retry", "2"]
    command += ["--user-agent", BROWSER]
    # Adds the response code in a last line, for example 200 or 404
    command += ["--write-out", "\n%{http_code}"]
    command += [source["url"]]

    result = subprocess.run(command, capture_output=True)
    output = result.stdout.decode("utf-8", "replace")
    # The code is after the last line break, the page is everything before it
    page, _, code = output.rpartition("\n")

    if only_words(source["quote"]) in only_words(page):
        return ""
    if code != "200":
        return f"could not open {source['url']} (code {code})"
    return f"the sentence is no longer in {source['url']}"


# Asks GitHub about a project, for example "simpsoka/zigzag".
# Returns the problem found, or an empty text if everything is fine.
def check_project(repo):
    command = ["gh", "api", f"repos/{repo}"]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        return f"could not check {repo}, {result.stderr.strip()}"

    project = json.loads(result.stdout)
    if project["archived"]:
        return f"{repo} is archived"
    if project["full_name"].lower() != repo.lower():
        return f"{repo} is now called {project['full_name']}"

    # Python older than 3.11 does not understand the Z at the end of the date
    last_change = datetime.fromisoformat(project["pushed_at"].replace("Z", "+00:00"))
    one_year_ago = datetime.now(timezone.utc) - timedelta(days=365)
    if last_change < one_year_ago:
        return f"{repo} has had no changes for a year"
    return ""


# Does all the checks of one device and returns the list of problems.
def check_device(device):
    results = [check_source(device["vendor"])]

    # Devices without a replacement don't have a project to check
    if "repo" in device:
        results.append(check_source(device["project_source"]))
        results.append(check_project(device["repo"]))

    problems = []
    for result in results:
        if result != "":
            problems.append(f"{device['device']}: {result}")
    return problems


def main():
    data = json.loads((FOLDER / "devices.json").read_text())
    devices = data["devices"] + data["no_ready_replacement"]

    # Checks 8 devices at the same time to wait less
    with ThreadPoolExecutor(8) as workers:
        results = list(workers.map(check_device, devices))

    total = 0
    for problems in results:
        for problem in problems:
            print(problem)
            total += 1

    print(f"{len(devices)} devices checked, {total} problems")

    # Ending with 1 tells the terminal that something failed
    if total > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
