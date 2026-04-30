from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services import get_commits, get_commit_diff, find_doc, update_changelog
from ai_service import analyze_commit_ai
from db import save_approval, get_approvals

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Doc System Running 🚀"}

@app.get("/process/{owner}/{repo}")
def process(owner: str, repo: str):
    repo_name = f"{owner}/{repo}"
    commits = get_commits(repo_name)

    results = []

    for c in commits[:3]:
        try:
            sha = c["sha"]
            message = c["commit"]["message"]

            diff = get_commit_diff(repo_name, sha)

            files = []
            if "files" in diff:
                files = [f["filename"] for f in diff["files"]]

            ai_result = analyze_commit_ai(message, str(diff))
            doc = find_doc(files)

            update_changelog(message)

            results.append({
                "commit": sha,
                "analysis": ai_result,
                "doc": doc
            })

        except:
            continue

    return results


@app.post("/approve")
def approve(data: dict):
    save_approval(data)
    return {"status": "approved"}


@app.get("/approvals")
def approvals():
    return get_approvals()