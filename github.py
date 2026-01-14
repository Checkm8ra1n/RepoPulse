import requests
from datetime import datetime

API = "https://api.github.com"

def parse_repo(url):
    parts = url.rstrip("/").split("/")
    return parts[-2], parts[-1]

def get_latest_release(owner, repo):
    r = requests.get(f"{API}/repos/{owner}/{repo}/releases/latest")
    if r.status_code != 200:
        return None
    data = r.json()
    return {
        "tag": data["tag_name"],
        "published": data["published_at"]
    }

def get_last_successful_action(owner, repo):
    r = requests.get(f"{API}/repos/{owner}/{repo}/actions/runs")
    if r.status_code != 200:
        return None

    for run in r.json().get("workflow_runs", []):
        if run["conclusion"] == "success":
            return run["updated_at"]
    return None

def get_repo_status(url):
    owner, repo = parse_repo(url)

    return {
        "owner": owner,
        "repo": repo,
        "release": get_latest_release(owner, repo),
        "action": get_last_successful_action(owner, repo)
    }
