# Key Terms: GitHub Integration

> The commands and concepts that connect your local repository to GitHub — pushing, pulling, cloning, the protocols that secure them, and the quality gates that protect the main branch.

---

## Glossary

### Origin
The conventional name for the primary remote repository when you connect a local Git repository to GitHub using `git remote add origin <url>`. Once set, the `-u` flag on the first push links local and remote branches, so future pushes require only `git push`.

### Git Push
A command that sends all local commits to the remote repository on GitHub, making your snapshots visible to collaborators. After the initial `git push -u origin main`, every subsequent push synchronises your local history with the cloud copy.

### Git Pull
A command that fetches the latest commits from GitHub and updates the local repository to match — essential when changes have been made on the remote (such as edits through the GitHub web interface) that do not yet exist on your machine.

### Git Clone
A command that downloads a complete repository from GitHub, including all files and the full commit history, onto your local machine. Used when joining a project for the first time or setting up on a new computer, after which `git pull` keeps the copy current.

### Secure Shell (SSH)
One of several authentication protocols available when cloning or pushing to GitHub, alongside **Hypertext Transfer Protocol Secure (HTTPS)** and the **GitHub Command-Line Interface (CLI)**. Each method secures the connection between your local machine and the remote repository.

### Branch Protection Rules
Repository settings on GitHub that enforce quality gates before any commit can be merged into a protected branch such as `main`. Common rules include requiring at least one pull request review, requiring all status checks to pass, and blocking direct pushes or force pushes — ensuring every change is vetted by both automated checks and human reviewers before it lands.

### Continuous Integration (CI)
The practice of automatically building and testing code every time changes are pushed or a pull request is opened, using a service such as GitHub Actions. CI catches bugs, formatting errors, and security vulnerabilities before they reach the main branch, providing a consistent safety net regardless of team workload or reviewer availability.

### GitHub Actions
GitHub's built-in automation platform, where workflows are defined as YAML files stored inside `.github/workflows/`. A workflow specifies a **trigger** (such as a `push` or `pull_request` event), one or more **jobs**, and the **steps** each job runs — for example, installing dependencies, running a test suite, or performing a security scan.

### Status Check
A pass-or-fail signal that an external service — most commonly a GitHub Actions workflow — reports back to a pull request. Branch protection rules can require specific status checks to pass before a merge is permitted, meaning a failing test suite automatically blocks the merge button regardless of how many reviewers have approved.

### Force Push
A push that rewrites the remote branch history rather than adding new commits on top of it. Useful for tidying up a personal feature branch, but destructive on shared branches because it discards commits that collaborators may have built upon. Branch protection rules routinely block force pushes to `main` to preserve shared history.

---

## How They Fit Together

```
            git clone ──────────────►  (first-time download)
LOCAL                                                          GITHUB
repository  ── git push ────────────►  origin  (your commits up)
            ◄── git pull ────────────  (their commits down)
```

> `origin` is just the **name** of the connection; SSH / HTTPS / CLI are the **methods** used to authenticate it.

---

## Citations

- arXiv: *An Insight into the Pull Requests of GitHub* (Rahman & Roy, 2018) — <https://arxiv.org/abs/1807.01853>
- arXiv: *On the impact of pull request decisions on future contributions* (2018) — <https://arxiv.org/abs/1812.06269>
- GitHub Docs: *Managing remote repositories* — <https://docs.github.com/en/get-started/git-basics/managing-remote-repositories>
- GitHub Docs: *Cloning a repository* — <https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository>
