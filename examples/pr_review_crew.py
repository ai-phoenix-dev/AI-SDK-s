"""
PR Review Crew — a CrewAI example for the AI Phoenix CrewAI Starterpack.

WHAT THIS DEMONSTRATES
----------------------
A three-agent crew that turns a raw git diff into a PR description plus a
skeptical risk review. It is a teaching example, so it leans on four CrewAI
ideas worth learning:

  1. Role specialisation — each agent has one job (analyse, write, review)
     rather than one mega-prompt trying to do everything.
  2. Task context chaining — `context=[...]` feeds one task's output into the
     next, so the writer sees the analysis and the reviewer sees both.
  3. Model mixing — a cheap model does the bulk grunt-work while a stronger
     (pricier) model handles the writing and the judgement call. This is the
     main cost lever in multi-agent systems.
  4. An adversarial reviewer — a deliberately grumpy persona whose job is to
     find problems, not to be agreeable. Useful as a final quality gate.

This is an EXAMPLE, not production code: no retries, no CLI framework, no
config system. Readability beats robustness here.

HOW TO RUN
----------
    pip install crewai python-dotenv
    export ANTHROPIC_API_KEY="sk-ant-..."   # or put it in a .env file
    cd <a git repo with at least one commit>
    python examples/pr_review_crew.py

PREREQUISITES
-------------
  * crewai and python-dotenv installed (see above).
  * ANTHROPIC_API_KEY set in the environment, or present in a .env file.
  * Run from inside a git repository that has commits to diff.

Output is printed to the terminal and written to pr_review_output.md.
"""

import os
import subprocess
import sys

# python-dotenv is optional — if a .env file is present, load it so the
# ANTHROPIC_API_KEY lands in the environment. If the package isn't installed,
# we just rely on a real environment variable.
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from crewai import Agent, Task, Crew, LLM, Process

MAX_DIFF_CHARS = 15_000  # keep token costs sane for a demo


def get_diff() -> str:
    """Fetch a git diff in plain Python before the crew runs.

    We deliberately do NOT build a custom CrewAI tool for this — the diff is
    static input, so it's simpler to fetch it up front and drop it into the
    first task's description. Prefer the branch diff; fall back to the last
    commit; give up gracefully if there's nothing to review.
    """
    # Preferred: everything on this branch since it diverged from main.
    try:
        diff = subprocess.run(
            ["git", "diff", "main...HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout
        if diff.strip():
            return diff
    except subprocess.CalledProcessError:
        pass  # e.g. no `main` branch — fall through to the fallback

    # Fallback: just the most recent commit.
    print("No 'main...HEAD' diff found — falling back to `git diff HEAD~1`.")
    try:
        diff = subprocess.run(
            ["git", "diff", "HEAD~1"],
            capture_output=True, text=True, check=True,
        ).stdout
    except subprocess.CalledProcessError:
        diff = ""

    return diff


# ── Model setup ─────────────────────────────────────────────────────
# Model mixing is the teaching point here: the Diff Analyst does high-volume,
# mechanical work (reading a potentially large diff), so it runs on cheap, fast
# Haiku. The PR Writer and Senior Reviewer produce the polished, judgement-heavy
# output that the user actually reads, so they get the stronger Sonnet model.
# max_tokens is REQUIRED for Anthropic models via CrewAI/LiteLLM.
cheap_llm = LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.2, max_tokens=4096)
strong_llm = LLM(model="anthropic/claude-sonnet-4-6", temperature=0.4, max_tokens=4096)


def build_crew(diff: str) -> Crew:
    """Wire up the three agents and their chained tasks."""

    # Agent 1 — mechanical analysis on the cheap model.
    analyst = Agent(
        role="Diff Analyst",
        goal="Produce a precise, structured summary of what a git diff changes",
        backstory="A meticulous engineer who reads diffs for a living and misses nothing.",
        llm=cheap_llm,
        verbose=True,
    )

    # Agent 2 — turns the analysis into a human-facing PR description.
    writer = Agent(
        role="PR Writer",
        goal="Write a clear, well-structured pull-request description in markdown",
        backstory="A developer-advocate type who writes PRs other people enjoy reviewing.",
        llm=strong_llm,
        verbose=True,
    )

    # Agent 3 — the grumpy gate. Fun persona, professional output.
    reviewer = Agent(
        role="Senior Reviewer",
        goal="Find every real problem in a change before it merges",
        backstory=(
            "A grizzled staff engineer who has been burned by 'tiny' PRs one too "
            "many times. Skeptical by default, allergic to untested code and "
            "scope creep — but fair, and quick to say LGTM when the work earns it."
        ),
        llm=strong_llm,
        verbose=True,
    )

    # Task 1 — analyse the raw diff (passed straight into the description).
    analyse_task = Task(
        description=(
            "Analyse the following git diff. Identify every file changed and, for "
            "each, classify the change (feature / fix / refactor / docs / test / "
            "config). Call out anything notable: deleted code, dependency changes, "
            "config edits, or generated files.\n\n"
            f"--- GIT DIFF ---\n{diff}\n--- END DIFF ---"
        ),
        expected_output=(
            "A structured summary: a per-file list with each file's change type and "
            "a one-line note, followed by a short 'Notable' section."
        ),
        agent=analyst,
    )

    # Task 2 — write the PR description. context = the analyst's output.
    write_task = Task(
        description=(
            "Using the analyst's summary, write a pull-request description in markdown."
        ),
        expected_output=(
            "Markdown with: a '# <title>' line, a '## Summary' paragraph, a "
            "'## Changes' bullet list, and a '## Testing notes' section."
        ),
        agent=writer,
        context=[analyse_task],  # the writer sees the analysis
    )

    # Task 3 — the review. context = BOTH prior outputs.
    review_task = Task(
        description=(
            "Critically review this change using the analyst's summary and the "
            "drafted PR description. Flag risky changes, missing tests, files that "
            "look unrelated to the stated purpose, and anything that should block "
            "the merge. Be skeptical but fair."
        ),
        expected_output=(
            "A markdown review of concerns (most serious first). MUST end with a "
            "single verdict line, exactly one of:\n"
            "  'VERDICT: LGTM'\n"
            "  'VERDICT: NEEDS WORK — <one-line reason>'"
        ),
        agent=reviewer,
        context=[analyse_task, write_task],  # the reviewer sees everything
    )

    # Sequential process: tasks run in order, each waiting on its context.
    return Crew(
        agents=[analyst, writer, reviewer],
        tasks=[analyse_task, write_task, review_task],
        process=Process.sequential,
        verbose=True,
    )


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is not set. Export it or add it to a .env file.")

    diff = get_diff()
    if not diff.strip():
        sys.exit("No changes to review (empty git diff). Make a commit and try again.")

    if len(diff) > MAX_DIFF_CHARS:
        print(f"Diff is {len(diff)} chars — truncating to {MAX_DIFF_CHARS} to limit token cost.")
        diff = diff[:MAX_DIFF_CHARS] + "\n\n[... diff truncated for this demo ...]"

    crew = build_crew(diff)
    crew.kickoff()  # runs all three tasks; per-task output is on task.output

    # Pull the two reader-facing outputs straight off their tasks.
    pr_description = crew.tasks[1].output.raw
    review = crew.tasks[2].output.raw

    report = f"{pr_description}\n\n---\n\n# Senior Review\n\n{review}\n"
    print("\n" + "=" * 70 + "\n" + report)

    with open("pr_review_output.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("=" * 70 + "\nWritten to pr_review_output.md")


if __name__ == "__main__":
    main()
