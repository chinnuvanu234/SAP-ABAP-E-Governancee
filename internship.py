import os
from github import Github, GithubException

# --- Configuration ---
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "your_personal_access_token_here")
REPO_NAME = "your-username/your-repo-name"  # e.g., "rahul/sap-abap-egov-internship"
BRANCH = "main"

# Map local file paths to target paths in your GitHub repo
FILES_TO_UPLOAD = {
    "Week1_Project_Plan.docx": "Week1/Week1_Project_Plan.docx",
    "Week2_Modular_ABAP_Design.docx": "Week2/Week2_Modular_ABAP_Design.docx",
    "Week3_Data_Reporting_Analytics.docx": "Week3/Week3_Data_Reporting_Analytics.docx",
    "Week4_Testing_Debugging_Optimization.docx": "Week4/Week4_Testing_Debugging_Optimization.docx",
    "Week5_Comprehensive_Project_Manual.docx": "Week5/Week5_Comprehensive_Project_Manual.docx",
}


def upload_files():
    g = Github(GITHUB_TOKEN)
    repo = g.get_repo(REPO_NAME)

    for local_path, repo_path in FILES_TO_UPLOAD.items():
        if not os.path.exists(local_path):
            print(f"Skipped (not found): {local_path}")
            continue

        with open(local_path, "rb") as f:
            content = f.read()

        commit_msg = f"Upload {os.path.basename(repo_path)}"

        try:
            # Update file if it already exists
            existing = repo.get_contents(repo_path, ref=BRANCH)
            repo.update_file(
                path=repo_path,
                message=commit_msg,
                content=content,
                sha=existing.sha,
                branch=BRANCH,
            )
            print(f"Updated: {repo_path}")
        except GithubException as e:
            if e.status == 404:
                # Create file if it does not exist
                repo.create_file(
                    path=repo_path,
                    message=commit_msg,
                    content=content,
                    branch=BRANCH,
                )
                print(f"Created: {repo_path}")
            else:
                print(f"Error uploading {repo_path}: {e}")


if __name__ == "__main__":
    upload_files()