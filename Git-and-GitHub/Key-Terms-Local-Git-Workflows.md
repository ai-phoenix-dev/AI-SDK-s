# Key Terms: Local Git Workflows

> The everyday commands for building commits and undoing mistakes — and how each maps to VS Code's source control panel.

---

## Glossary

### Staging
The process of selecting specific file changes to include in the next commit using `git add` or the VS Code source control **plus** icon. Staged files move into a holding area so you can build deliberate, well-described commits rather than saving everything at once.

### Git Restore
A command that discards uncommitted changes in a working file, reverting it to the last committed version. Safe to use before staging because nothing has been recorded yet. The equivalent action in VS Code is the **discard-changes** button in the source control panel.

### Git Revert
A safe undo command that creates a **new** commit which reverses the changes from a previous commit while preserving the original in history. Recommended for undoing work that has **already been pushed** to GitHub, because it keeps the commit history honest and intact.

### Git Reset
A command that moves the branch pointer backward, removing commits from history in three modes:

| Mode | Effect |
|------|--------|
| `--soft` | Keeps changes **staged**. |
| `--mixed` *(default)* | **Unstages** but preserves file changes. |
| `--hard` | **Permanently discards** both the commits and the file modifications. |

### Git Log
A command that displays the chain of commits in a repository, showing each commit's hash, author, timestamp, and message. The `--oneline` flag condenses output to one line per commit for fast scanning, and every commit's full details remain available for deeper inspection.

---

## Quick Reference: Revert vs. Reset

- **Already pushed?** Use `git revert` — it's safe for shared history.
- **Local only, and you want it gone?** `git reset` rewinds the pointer (choose the mode by how much you want to keep).

---

## Citations

- arXiv: *Operation-based Refactoring-aware Merging: An Empirical Evaluation* (Ellis, Nadi, & Dig, 2021) — <https://arxiv.org/abs/2112.10370>
- arXiv: *DeepMerge: Learning to Merge Programs* (2021) — <https://arxiv.org/abs/2105.07569>
- GitHub Docs: *Quickstart for repositories* — <https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories>
- GitHub Docs: *Creating a new repository* — <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>
