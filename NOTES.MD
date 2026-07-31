# Create the room and apply security (Lock the Doors Before you Invite Guests)

1. The Room (mkdir & Folder Structure): Build the physical space where your tools will live.

2. The Safe / Security (.env & .gitignore): Before you bring any sensitive documents or keys into the room, install the lock and tell the security system (Git) to ignore the safe. Never commit secrets.

3. The Hazmat Suit (venv): Set up your isolated working environment so your dependencies don't mess up your computer's global system.

4. The Tools (pip install): Bring in your specific instruments (like requests).

5. The Blueprint & Execution (weather_pipeline.py): Finally, start building the actual machine.

# Reviewing Your Step-by-Step Order
Let's check your checklist against the ideal professional flow:

Create folder & open terminal (weather-api-pipeline) — Done!

Create virtual environment (python -m venv venv) — Done!

Activate virtual environment (source venv/Scripts/activate) — Done!

Create and configure .gitignore FIRST (before installing packages or writing code, to protect your .env) — Do this right now!

Create your .env file and add your API key placeholder.

Install your libraries (pip install requests) — (Note: logging and sqlite3 are built directly into Python's standard library, so you don't need to pip install them! You just import them).

Write your weather_pipeline.py logic.

# Quick Note on Libraries:
requests: Needs to be installed via ( pip install requests ) because it's a third-party package.

logging and sqlite3: Built-in! Python comes with them out of the box.

# Upload project in Github 
git init
git add .
git commit -m "chore: initial project setup, gitignore, and dependencies"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main

# ISSUE: .env is still showing on github repo
- Make sure the .gitignore is set in your root folder not inside venv or any folder

# Remove .env file and .gitignore in github memory

1. Stop tracking the .env file entirely (without deleting it from your computer)
git rm --cached .env

2. Add your .gitignore file just to make sure it's staged
git add .gitignore

3. Commit the change explaining that we removed the env file from tracking
git commit -m "fix: remove tracked .env file and enforce gitignore"

4. Push the fix to your remote branch
git push origin feature/pipeline-logic

# note: 
1. git rm --cached .env (Used for single files)
- git rm: Tells Git to remove a file.
- --cached: This is the magic flag. It tells Git: "Remove this file from your tracking memory and from GitHub, but leave the actual file alone on my computer." (Without --cached, Git would delete the file entirely off your hard drive, which you don't want for your .env).
2. git rm --cached .env (Used for single files)
-r stands for recursive: Because venv is a folder containing hundreds of other subfolders and files inside it, Git needs the -r flag to go inside the directory recursively and untrack everything nested inside it. If you try to remove a folder in Git without -r, Git will throw an error saying it's a directory.