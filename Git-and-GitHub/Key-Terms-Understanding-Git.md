# Key Terms: Understanding Git

> The core mental model — what Git is actually tracking, and the vocabulary everything else builds on.

---

## Glossary

### Version Control
A system that tracks every change made to files over time, storing each set of changes as a snapshot with a description, author, and timestamp — so teams can review history, revert mistakes, and collaborate without overwriting each other's work.

### Commit
A saved snapshot of your project at a specific point in time, containing a message describing what changed, who changed it, and a unique identifier called a **hash**. Commits form a chain where each one points back to the one before it.

### Repository
A folder that Git is tracking, containing your project files along with the complete history of every commit. On GitHub, a repository also serves as a collaborative hub where code is reviewed, issues are filed, and project history remains visible.

### Hash
A unique identifier automatically generated for every commit, serving as a permanent address that lets you reference, inspect, or revert to any specific snapshot in the project history. Displayed in shortened form in commands like `git log --oneline`.

### Remote
A copy of a Git repository hosted on a platform like GitHub, enabling access from anywhere and collaboration with others. The conventional name for your primary remote is **`origin`**, and connecting your local repository to a remote lets you push, pull, and clone across machines.

---

## Citations

- arXiv: *Improving Assignment Submission in Higher Education through a Git-Enabled System* (2025) — <https://arxiv.org/abs/2510.06363>
- arXiv: *How do Software Engineering Researchers Use GitHub?* (2023) — <https://arxiv.org/abs/2310.01566>
- GitHub Docs: *About Git* — <https://docs.github.com/en/get-started/using-git/about-git>
- GitHub Docs: *Git basics* — <https://docs.github.com/en/get-started/git-basics>
