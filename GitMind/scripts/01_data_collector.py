# scripts/01_data_collector.py

import os
from github import Github

# --- 1. SETUP ---
# You should set this token as an environment variable (e.g., GITHUB_PAT)
# In PowerShell: $env:GITHUB_PAT="YOUR_TOKEN_HERE"
# In your script:
GITHUB_TOKEN = os.environ.get("GITHUB_PAT")
if not GITHUB_TOKEN:
    raise ValueError("GitHub PAT not found. Set the GITHUB_PAT environment variable.")

g = Github(GITHUB_TOKEN)
user = g.get_user() # Assumes you want to analyze your own public/private repos
repo_list = []

# Define a list of file paths/names to prioritize for content extraction
PRIORITY_FILES = [
    "README.md",
    "requirements.txt",
    "package.json",
    "setup.py",
    "environment.yml"
]

# --- 2. DATA EXTRACTION ---
print(f"Collecting data from {user.login}'s repositories...")

for repo in user.get_repos():
    if repo.size == 0:
        continue # Skip empty repos

    project_text = []
    
    # 2a. Start with the repo description
    project_text.append(repo.description if repo.description else "")

    # 2b. Fetch content from priority files
    for file_name in PRIORITY_FILES:
        try:
            # Use get_contents to fetch file content
            content_file = repo.get_contents(file_name)
            # Decode the file content from Base64 (standard for GitHub API)
            content = content_file.decoded_content.decode('utf-8')
            project_text.append(content)
        except:
            # File not found or other API error, just skip it
            continue

    # Combine all text into one "document"
    full_document = " ".join(project_text)
    
    repo_list.append({
        'repo_name': repo.name,
        'full_document': full_document,
        'label': 'UNLABELED' # Placeholder for manual labeling
    })

# --- 3. SAVE THE DATA ---
# This part saves the raw data which you will manually label next.
import pandas as pd
df = pd.DataFrame(repo_list)
output_path = "data/raw_repo_data.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df.to_csv(output_path, index=False)

print(f"\nSuccessfully collected and saved {len(df)} repositories to {output_path}")

# You can now proceed to manually open 'data/raw_repo_data.csv' and fill the 'label' column!