import requests

GITHUB_API = "https://api.github.com"

def get_commits(repo):
    try:
        url = f"{GITHUB_API}/repos/{repo}/commits"
        response = requests.get(url)
        return response.json()
    except:
        return []

def get_commit_diff(repo, sha):
    try:
        url = f"{GITHUB_API}/repos/{repo}/commits/{sha}"
        response = requests.get(url)
        return response.json()
    except:
        return {}

def analyze_commit(message):
    message_lower = message.lower()

    if "fix" in message_lower:
        commit_type = "bug fix"
    elif "add" in message_lower:
        commit_type = "feature"
    elif "update" in message_lower:
        commit_type = "update"
    else:
        commit_type = "other"

    return {
        "type": commit_type,
        "summary": message,
        "impact": "user-visible" if commit_type != "other" else "internal"
    }

def find_doc(files):
    for file in files:
        if "auth" in file:
            return "docs/auth.md"
        elif "payment" in file:
            return "docs/payment.md"
    return "docs/general.md"
def update_changelog(summary):
    with open("CHANGELOG.md", "a") as f:
        f.write(f"- {summary}\n")