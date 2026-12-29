import datetime
import json
import os
import urllib.request

USER = os.environ["GH_USER"]
TOKEN = os.environ["GH_TOKEN"]
DAY = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)).date()

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      commitContributionsByRepository(maxRepositories: 5) {
        repository { nameWithOwner }
      }
    }
  }
}
"""


def fetch():
    body = json.dumps({
        "query": QUERY,
        "variables": {
            "login": USER,
            "from": f"{DAY}T00:00:00Z",
            "to": f"{DAY}T23:59:59Z",
        },
    }).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)["data"]["user"]["contributionsCollection"]


def render(c):
    commits = c["totalCommitContributions"]
    prs = c["totalPullRequestContributions"]
    issues = c["totalIssueContributions"]
    reviews = c["totalPullRequestReviewContributions"]
    repos = [e["repository"]["nameWithOwner"].split("/")[-1] for e in c["commitContributionsByRepository"]]
    if commits + prs + issues + reviews == 0:
        return f"- **{DAY}** — quiet day (0 contributions)"
    parts = []
    if commits:
        suffix = f" ({', '.join(repos)})" if repos else ""
        parts.append(f"{commits} commits{suffix}")
    if prs:
        parts.append(f"{prs} PRs")
    if issues:
        parts.append(f"{issues} issues")
    if reviews:
        parts.append(f"{reviews} reviews")
    return f"- **{DAY}** — " + " · ".join(parts)


def update(line):
    path = "ACTIVITY.md"
    if os.path.exists(path):
        lines = open(path, encoding="utf-8").read().splitlines()
    else:
        lines = [
            "# Daily Activity",
            "",
            "Real GitHub contribution counts per UTC day (commits, PRs, issues, reviews).",
            "",
        ]
    if any(l.startswith(f"- **{DAY}**") for l in lines):
        print(f"{DAY} already recorded")
        return
    idx = next((i for i, l in enumerate(lines) if l.startswith("- **")), len(lines))
    lines.insert(idx, line)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip("\n") + "\n")
    print(line)


update(render(fetch()))
