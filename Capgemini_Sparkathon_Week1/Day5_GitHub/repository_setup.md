# Day 5 – GitHub Repository and Baseline Record

## Suggested repository name
`Capgemini-Sparkathon-Week1`

## Create the first local commit
Run from the root folder of this project:

```powershell
git init
git add .
git status
git commit -m "Week 1: programming baseline and Python fundamentals"
```

## Create and connect the GitHub repository
1. Sign in to the GitHub account that should own this project.
2. Create a new repository named `Capgemini-Sparkathon-Week1`.
3. Copy its HTTPS or SSH URL from GitHub.
4. Connect and push:

```powershell
git remote add origin <PASTE-REPOSITORY-URL-HERE>
git branch -M main
git push -u origin main
```

Replace the placeholder with the repository URL copied from your GitHub page.

## Check the configured commit identity
```powershell
git config user.name
git config user.email
```

This shows the author name/email configured for commits. It does not guarantee which GitHub account is authenticated for pushing. Confirm the correct account is signed in before the push.

## Record the repository details
- Repository URL: [Paste after successful push]
- Default branch: `main`
- First commit: [Record commit message or short hash]
- Push verified: [Yes/No]

Do not mark the repository as published until you can open it on GitHub and see the uploaded files.
