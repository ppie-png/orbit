# Coordinating work on Orbit

Use the [task form](.github/ISSUE_TEMPLATE/orbit-task.yml) to agree on a goal, file boundaries and a test. Give each writing agent the issue link in its own tool. A role in the form does not start an agent or grant access.

```mermaid
flowchart TD
    A["Maintainer sets the goal"] --> B["Codex defines tasks and shared interfaces"]
    B --> C["Claude Code · logic PR"]
    B --> D["Antigravity · interface PR"]
    C --> E["GitHub checks on each PR"]
    D --> E
    E --> F["Grok reviews each diff and test evidence"]
    F --> G{"Checks green and findings resolved?"}
    G -->|No| H["Author updates the same branch"]
    H --> E
    G -->|Yes| I["Maintainer reviews and merges one PR at a time"]
```

## From issue to merge

1. **Plan.** Codex splits the goal into independently testable issues. Agree on shared types and settings first. Land any shared file change separately before parallel work starts. A small task can use just one lane.
2. **Implement.** Start each issue in a separate checkout or worktree from current `main`. Use a lowercase slug with hyphens. Record the branch in the issue. If a change needs a file owned by another task, agree on a new scope before editing it.
3. **Verify.** Open a pull request with a separate line such as `Closes #12`. Include the actual commands, results, untested paths and any redacted UI evidence. Ask Grok to review the latest diff read-only. Where Grok is unavailable, the maintainer performs the same review. Never treat missing evidence as a pass.
4. **Decide.** The author fixes blocking findings on the original branch. Rerun checks and review the new diff. Only the maintainer merges after checking scope, test evidence and resolved findings. Update remaining branches from main and retest before each subsequent merge. If a regression slips through, revert the affected PR and reopen its issue.

| Role | Example branch or input | Output |
| --- | --- | --- |
| Codex | `codex/1-team-workflow` | Task boundaries, integration checks and shared changes |
| Claude Code | `claude/12-provider-choice` | Logic, validation and unit tests |
| Google Antigravity | `antigravity/13-setup-screen` | Setup UI, keyboard navigation and UI tests |
| Grok Bot | Latest PR diff and test results | Findings with file, impact and reproduction steps, or an explicit clean review with limits |

The issue numbers for the setup screen are illustrative. Start the tools manually with the issue or PR link unless a trusted integration has been configured separately. Keep the reviewer read-only. Do not put credentials in prompts, issues, logs or commits.

## Pilot · first-run setup

Use this example in the repository containing the Windows application source. Keep private code and user settings out of the public distribution repository.

- **Codex** specifies how to represent local AI, Gemini and AI off, including what happens when the user goes back. Agree on the interface before assigning the two tasks.
- **Claude Code** tests the choice logic with fake providers. With AI off, the app must not call a provider. Missing credentials must not be logged or sent.
- **Antigravity** uses a stub for that interface and tests keyboard selection, back and next. Verify that a user can finish setup without an API key when AI is off.
- **Grok** checks the two diffs against the agreed interface, flags coverage gaps and requests a combined Windows test. The maintainer verifies the integrated flow on a clean test profile before release.

## What runs automatically

The Orbit pull request workflow checks local README images, runs its own tests and checks the branch format and matching issue reference for the three agent prefixes. Other branch names still get the documentation checks. A reference is checked for syntax and number only. Verify the actual issue and owner manually.

Run locally from the repository root with Python 3.10 or later.

```sh
python -m unittest discover -s .github/checks
python .github/checks/orbit.py
```

These checks do not build the Windows application. The human merge rule is a project convention until the maintainer configures GitHub rules. After the first successful run, the maintainer can require pull requests and the **Orbit checks** status on main. Require an independent approval only if another eligible reviewer is available.
