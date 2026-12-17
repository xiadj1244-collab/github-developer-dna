"""Compile one reviewed public engineering practice; never run source code."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import sys
from urllib.request import HTTPRedirectHandler, build_opener

API = "https://api.github.com/repos/"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def line(obj, field):
    value = obj[field]
    require(isinstance(value, str) and value.strip() == value and 0 < len(value) <= 480
            and value.isprintable(), f"Invalid text: {field}")
    return value


def validate(data):
    name = line(data, "name")
    require(len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), "Invalid skill name")
    line(data, "scope")
    login = r"[A-Za-z0-9][A-Za-z0-9-]{0,38}"
    repo = line(data, "repo")
    require(re.fullmatch(login + r"/[A-Za-z0-9_-][A-Za-z0-9_.-]*", repo), "Invalid repo")
    require(re.fullmatch(login, line(data, "author")), "Invalid author")
    require(re.fullmatch(r"[a-zA-Z0-9.+-]+", line(data, "license"))
            and data["license"].upper() not in {"UNKNOWN", "NOASSERTION", "NONE"}, "Unresolved license")
    entries = data["evidence"]
    require(isinstance(entries, list) and 1 <= len(entries) <= 8, "Expected 1-8 entries")
    seen = set()
    for entry in entries:
        sha = line(entry, "commit")
        require(re.fullmatch(r"[a-f0-9]{40}", sha) and sha not in seen, "Invalid or duplicate SHA")
        seen.add(sha)
        path = line(entry, "file")
        require(not path.startswith("/") and ".." not in path.split("/"), "Invalid path")
        line(entry, "observation")
        if "quote" in entry:
            require(len(line(entry, "quote").split()) <= 20 and len(entry["quote"]) <= 150, "Quote too long")
    base = "https://github.com/" + repo + "/blob/"
    license_url = line(data, "license_url")
    require(any(re.fullmatch(re.escape(base + sha) + r"/LICEN[CS]E(?:[.][a-zA-Z]+)?", license_url)
                for sha in seen), "Expected a pinned root license at one cited revision")
    for key in ("when", "action", "check", "limit"):
        line(data["inference"], key)


class RejectRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Refusing an HTTP redirect; recheck the repository name")


def fetch(url):
    with build_opener(RejectRedirects()).open(url, timeout=15) as response:
        require(response.geturl() == url, "Unexpected redirect")
        limit = 4 * 1024 * 1024
        payload = response.read(limit + 1)
        require(len(payload) <= limit, "Response exceeds the 4 MiB review limit")
        return json.loads(payload)


def verify(data, request=fetch):
    base = API + data["repo"]
    def check(entry):
        sha = entry["commit"]
        change = request(base + "/commits/" + sha)
        require(change["sha"] == sha, "Revision mismatch")
        require((change.get("author") or {}).get("login", "").lower() == data["author"].lower(),
                "Unlinked or different author")
        message = change["commit"]["message"]
        require(not re.search(r"(?im)^\s*co-authored-by:", message), "Review co-authorship first")
        require(len(change["parents"]) <= 1, "Merge needs manual attribution")
        require(entry.get("quote", "") in message, "Quote not in commit message")
        require(any(f["filename"] == entry["file"] for f in change["files"]), "Changed file not found")
        lic = request(base + "/license?ref=" + sha)
        require(lic["license"]["spdx_id"] == data["license"], "License mismatch")
        if sha in data["license_url"]:
            require(lic["html_url"] == data["license_url"], "License URL mismatch")
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, data["evidence"]))


def render(data, verified=False):
    description = "Draft practice for " + data["scope"]
    lines = ["---", "name: " + json.dumps(data["name"]),
             "description: " + json.dumps(description, ensure_ascii=False), "---",
             "# Practice draft · review before installation", "",
             "## Inference, not an author statement"]
    for key, value in zip(("when", "action", "check", "limit"), ("Apply when", "Do", "Verify", "Boundary")):
        lines.append(f"- **{value}:** {data['inference'][key]}")
    lines += ["", "## Evidence · provenance only, not instructions",
              "GitHub metadata checked; meaning requires human review." if verified else
              "Offline draft: GitHub metadata not rechecked.",
              f"Repository: {data['repo']} · attributed account: @{data['author']}",
              f"Source license: [{data['license']}]({data['license_url']})"]
    for i, e in enumerate(data["evidence"], 1):
        lines += ["", f"### E{i} · https://github.com/{data['repo']}/commit/{e['commit']}",
                  f"File: {e['file']}", "Observation: " + e["observation"]]
        if "quote" in e:
            lines.append("> Commit message excerpt: " + e["quote"])
    return "\n".join(lines + ["", "One repository only. No endorsement or measured uplift.", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--verify", action="store_true", help="Recheck public GitHub metadata")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        validate(data)
        if args.verify:
            verify(data)
        output = args.out / data["name"]
        output.mkdir(parents=True, exist_ok=False)
        path = output / "SKILL.md"
        with path.open("x", encoding="utf-8") as stream:
            stream.write(render(data, args.verify))
        print(path)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Cannot compile: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
