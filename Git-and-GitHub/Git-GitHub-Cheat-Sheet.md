# Git & GitHub Cheat Sheet

> A practical, copy-paste reference for setting up a repository and getting your work onto GitHub — from first commit to day-to-day pushing and pulling.

---

## Table of Contents

- [0. One-Time Setup](#0-one-time-setup)
- [1. Starting a Repository](#1-starting-a-repository)
- [2. The Core Loop — Commit & Push](#2-the-core-loop--commit--push)
- [3. Checking What's Going On](#3-checking-whats-going-on)
- [4. Branches](#4-branches)
- [5. Getting Other People's Changes](#5-getting-other-peoples-changes)
- [6. Undoing Things](#6-undoing-things)
- [7. .gitignore](#7-gitignore)
- [8. The Typical Day, Start to Finish](#8-the-typical-day-start-to-finish)
- [Quick Command Reference](#quick-command-reference)

---

## 0. One-Time Setup

Do this once per machine. It stamps your name and email onto every commit.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# Make 'main' the default branch name for new repos
git config --global init.defaultBranch main

# Check what's currently set
git config --list
```

**Authentication to GitHub** — modern GitHub does **not** accept your account password from the command line. Use one of:

- **HTTPS + Personal Access Token (PAT):** when Git prompts for a password, paste a token instead. Create one at GitHub → *Settings → Developer settings → Personal access tokens*.
- **SSH keys:** generate a key, add the public key to GitHub → *Settings → SSH and GPG keys*.

```bash
# Generate an SSH key (press Enter through the prompts)
ssh-keygen -t ed25519 -C "you@example.com"

# Copy the PUBLIC key to paste into GitHub
#   Windows (PowerShell):  Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub
#   macOS/Linux:           cat ~/.ssh/id_ed25519.pub

# Test the connection
ssh -T git@github.com
```

---

## 1. Starting a Repository

There are two starting points: you have a folder already, or you have a GitHub repo already.

### Path A — Local folder first, push to GitHub after

```bash
cd my-project           # go into your project folder
git init                # start tracking this folder with Git
git add .               # stage every file
git commit -m "Initial commit"
```

Now create an **empty** repo on GitHub (no README), then connect and push:

```bash
git remote add origin https://github.com/USERNAME/REPO.git
git branch -M main      # ensure the branch is called 'main'
git push -u origin main # push and remember this remote+branch
```

> `-u` (short for `--set-upstream`) links your local `main` to `origin/main`, so future pushes/pulls are just `git push` / `git pull`.

### Path B — GitHub repo first, clone it down

```bash
git clone https://github.com/USERNAME/REPO.git
cd REPO
# ...make changes, then commit & push as normal (see section 2)
```

Cloning automatically sets up `origin` and the upstream branch for you.

---

## 2. The Core Loop — Commit & Push

This is the cycle you'll repeat all day. **Edit → stage → commit → push.**

```bash
# 1. See what changed
git status

# 2. Stage the changes you want in this commit
git add file1.py file2.md   # specific files
git add .                   # everything that changed

# 3. Save a snapshot with a message
git commit -m "Add login form validation"

# 4. Send it to GitHub
git push
```

### Staging tips

```bash
git add -A          # stage everything, including deletions
git add -p          # interactively pick which chunks to stage
git restore --staged file.py   # un-stage a file (keeps your edits)
```

### Writing good commit messages

- Use the **imperative mood**: "Add", "Fix", "Remove" — not "Added"/"Fixing".
- Keep the first line short (~50 chars); add a blank line + detail if needed.

```bash
git commit -m "Fix crash when user list is empty" -m "The loop assumed at least one user; now guarded with a length check."
```

### Shortcut: stage tracked files and commit in one step

```bash
git commit -am "Update README"   # -a stages already-tracked files (NOT new files)
```

---

## 3. Checking What's Going On

```bash
git status              # what's staged, unstaged, untracked
git log                 # full commit history
git log --oneline       # one line per commit — fast scan
git log --oneline --graph --all   # visualise branches
git diff                # unstaged changes vs last commit
git diff --staged       # staged changes vs last commit
git show <hash>         # everything about one specific commit
```

---

## 4. Branches

Branches let you work on something without touching `main` until it's ready.

```bash
git branch                      # list branches (* marks current)
git switch -c feature-login     # create AND switch to a new branch
git switch main                 # switch to an existing branch

# (older syntax, still works)
git checkout -b feature-login
git checkout main
```

Push a new branch to GitHub the first time:

```bash
git push -u origin feature-login
```

### Merging a branch back into main

```bash
git switch main
git merge feature-login
git push
```

> In team settings you usually **don't** merge locally — you push the branch and open a **Pull Request** on GitHub so others can review it first.

```bash
git branch -d feature-login     # delete the branch locally once merged
```

---

## 5. Getting Other People's Changes

```bash
git pull                # fetch from GitHub AND merge into your branch
git fetch               # download changes but DON'T merge yet
git pull origin main    # be explicit about remote + branch
```

> Habit worth building: `git pull` **before** you start work each session, so you're building on the latest version and avoid conflicts.

---

## 6. Undoing Things

Pick the tool based on whether the work is committed and whether it's been pushed.

```bash
# Discard changes in a file you haven't committed yet
git restore file.py

# Un-stage a file (keep the edits)
git restore --staged file.py

# Change the LAST commit's message (only if NOT pushed yet)
git commit --amend -m "Better message"

# Safely undo a commit that's ALREADY on GitHub (creates a new reversing commit)
git revert <hash>

# Move the branch pointer back (local history rewrite — use with care)
git reset --soft  <hash>   # keep changes staged
git reset --mixed <hash>   # keep changes, un-staged (default)
git reset --hard  <hash>   # discard commits AND changes — destructive
```

> **Rule of thumb:** if it's already pushed, prefer `git revert`. Save `git reset --hard` for local-only cleanup you're sure about. See [Local Git Workflows](./Key-Terms-Local-Git-Workflows.md) for the full breakdown.

---

## 7. .gitignore

A `.gitignore` file tells Git which files to **never** track — secrets, dependencies, build output, OS junk. Create it in the repo root.

```gitignore
# Dependencies
node_modules/
venv/
__pycache__/

# Secrets & environment
.env
*.key

# Build output
dist/
build/

# OS / editor noise
.DS_Store
Thumbs.db
.vscode/
```

> If a file was committed **before** you ignored it, Git keeps tracking it. Stop tracking it (while keeping it on disk) with:
> ```bash
> git rm --cached path/to/file
> ```

---

## 8. The Typical Day, Start to Finish

```bash
git pull                          # 1. get the latest
git switch -c fix-header-bug      # 2. branch for your task

# ...edit files...

git status                        # 3. see what changed
git add .                         # 4. stage
git commit -m "Fix overlapping header on mobile"   # 5. commit
git push -u origin fix-header-bug # 6. push the branch to GitHub
# 7. open a Pull Request on github.com and request review
```

---

## Quick Command Reference

| Goal | Command |
|------|---------|
| Start tracking a folder | `git init` |
| Copy a GitHub repo locally | `git clone <url>` |
| Connect to a GitHub remote | `git remote add origin <url>` |
| See current state | `git status` |
| Stage a file / everything | `git add <file>` / `git add .` |
| Save a snapshot | `git commit -m "message"` |
| Upload to GitHub | `git push` |
| Download + merge from GitHub | `git pull` |
| View history (compact) | `git log --oneline` |
| New branch + switch to it | `git switch -c <name>` |
| Switch branches | `git switch <name>` |
| Merge a branch into current | `git merge <name>` |
| Undo a pushed commit safely | `git revert <hash>` |
| Discard uncommitted file edits | `git restore <file>` |
| Un-stage a file | `git restore --staged <file>` |

---

### Sources

- GitHub Docs: *Git basics* — <https://docs.github.com/en/get-started/git-basics>
- GitHub Docs: *Quickstart for repositories* — <https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories>
- GitHub Docs: *Connecting to GitHub with SSH* — <https://docs.github.com/en/authentication/connecting-to-github-with-ssh>
- Git Reference Manual — <https://git-scm.com/docs>
