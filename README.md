# Python Project Setup, Git, and GitHub Workflow

**Name:** Amino Abdiaziz Mohamed  
**Project Name:** `aheen_day_2`  

## Overview
This repository (`aheen_day_2`) demonstrates setting up a Python project, tracking changes with Git, and pushing the repository to GitHub.

## Repository Structure
* `main.py` — Starter Python script with greeting and addition functions.
* `.gitignore` — Excludes Python cache (`__pycache__/`, `*.pyc`) and virtual environment files.
* `README.md` — Project documentation and Git workflow log.

## Git & GitHub Workflow Commands Used
```bash
mkdir aheen_day_2
cd aheen_day_2
git init
git branch -M main
git add .gitignore main.py README.md
git commit -m "Initial commit: setup Python project aheen_day_2"
git remote add origin [https://github.com/aaminoabdiaziiz61-alt/aheen_day_2.git](https://github.com/aaminoabdiaziiz61-alt/aheen_day_2.git)
git push -u origin main
