# Installing and Using Git

## Where to Run Git: Browser, Cloud, or Local

You don't actually have to install anything to start using Git. Git can run in several places, and each option has different tradeoffs. The right one depends on the computer you're using, whether you have permission to install software on it, and how much patience you have for setup.

This reading walks through the four options, **lightest to heaviest**. Everything works on any of them.

---

## The Four Paths

### 1. Browser only — zero install
If you can open a website, you can use Git. GitHub provides two browser-based ways to edit code, commit changes, and open pull requests without installing anything:

- **The GitHub web interface.** On any repository, click any file, hit the pencil icon, edit, and commit. This is enough to complete every collaboration step in Module 2 of this course.
- **github.dev.** Press the `.` (period) key on any GitHub repository and a full Visual Studio Code editor opens in your browser. You can edit multiple files at once, search across the repo, and commit — all in the browser, all free, with no time limits. Or just change `github.com` to `github.dev` in the URL of any repo to do the same thing.

This path works on **any computer with a browser**, including school Chromebooks and locked-down work laptops.
**Tradeoff:** you can edit and commit, but you **can't run code** in this environment.

### 2. GitHub Codespaces — full dev environment in the cloud
A Codespace is a complete Linux development environment running on GitHub's servers, with Git already installed and a real terminal. You open it from any browser, and it behaves almost identically to a local VS Code install — except nothing is on your computer.

GitHub gives every personal account **120 core hours of free Codespaces time per month** (roughly 60 hours on the standard 2-core machine), plus **15 GB of storage**. That's enough to complete this course several times over.

**To start one:** on any repository, click the green **Code** button → **Codespaces** tab → **Create codespace on main**.

This is the path to take if installing Git locally hits any friction.

### 3. GitHub Desktop — local GUI, no terminal
If you want Git on your own machine but don't want to use the command line, **GitHub Desktop** is a free graphical app for macOS and Windows. It bundles Git inside it — you don't need to install Git separately. Cloning, committing, branching, and pushing are all buttons.

**Good middle path:** your work is local and offline-friendly, but you skip the terminal entirely.

### 4. Traditional local install — Git on the command line
You download Git from **git-scm.com**, install it, and run it from your terminal. It's the most flexible setup and what most professional developers use day to day, but it has the most setup friction — especially on Windows.

If options 1 through 3 work for your situation, you can skip this for now and come back later. The course material doesn't depend on which path you pick.

---

## A Simple Way to Decide

| Your situation | Take this path |
|----------------|----------------|
| No admin rights, or you're on a Chromebook | **github.dev** (Path 1) |
| You have a GitHub account + browser and want a real terminal | **Codespaces** (Path 2) |
| You want it on your laptop, but the command line is intimidating | **GitHub Desktop** (Path 3) |
| You're comfortable with terminals and want the full toolset | **Local install** (Path 4) |

You can also **mix paths**. Many learners start with github.dev for early modules, switch to Codespaces when they need a terminal, and install Git locally once they're hooked.

> The point is to get you using Git productively. Your environment is a means to that end, not the point of the work.

---

## Where to Start — Links

- **GitHub web-based editor (github.dev)** — press `.` on any repo, or swap `github.com` → `github.dev` in the URL.
  Docs: <https://docs.github.com/en/codespaces/the-githubdev-web-based-editor>
- **GitHub Codespaces** — Product page: <https://github.com/features/codespaces> ·
  Free tier & billing: <https://docs.github.com/en/billing/managing-billing-for-github-codespaces/about-billing-for-github-codespaces>
- **GitHub Desktop** — Download: <https://desktop.github.com/download/> ·
  Install guide: <https://docs.github.com/en/desktop/installing-and-authenticating-to-github-desktop/installing-github-desktop>
- **Git for the command line** — Download (macOS, Windows, Linux): <https://git-scm.com/downloads>
