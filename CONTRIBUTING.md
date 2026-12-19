# Orbit · four parallel pull requests

Choose one issue per independent change. For each issue specify the allowed files, the user-visible result, a reproducible test and a reviewer. Settle shared interfaces and shared files before parallel edits. Use only a repository authorized for the work. Keep private application code and user profiles out of the public distribution repository.

```mermaid
flowchart TD
    A["Agree on scope and one base commit"] --> B["Claude A · story grouping"]
    A --> C["Claude B · AI behavior"]
    A --> D["Codex · updates"]
    A --> E["Gemini · interface"]
    B --> F["Four separate PRs with checks and cross-review"]
    C --> F
    D --> F
    E --> F
    F --> G["Test all four together in a temporary worktree"]
    G --> H{"Checks pass and findings resolved?"}
    H -->|No| I["Author fixes the original branch"]
    I --> F
    H -->|Yes| J["Maintainer merges one PR and retests the rest"]
```

## Set up the four sessions

The application examples below belong in the repository containing the source. Use real issue numbers from that repository. Use a short lowercase slug with hyphens. Both Claude sessions need independent working directories and prompts.

| Session | Example branch | Example task | Reviewed by |
| --- | --- | --- | --- |
| Claude A | `claude-a/11-stories` | Distinguish duplicate stories from new developments | Codex |
| Claude B | `claude-b/12-ai` | Exercise AI choices with fake services | Gemini |
| Codex | `codex/13-updates` | Test update detection offline | Claude A |
| Gemini | `gemini/14-ui` | Test keyboard navigation during setup | Claude B |

1. Check the target repository and start from the same clean, current main commit. Create one worktree per issue, for example `git worktree add -b claude-a/11-stories ../orbit-claude-a main`. Repeat with the correct branch and unique folder for each session. Open each folder separately in the matching tool. An issue or branch name alone does not start a session.
2. Keep changes inside the listed paths. If ownership overlaps, agree on a handoff first. Do not copy secrets, .env files, user data or local build output into Git. Review staged paths before committing.
3. Open one PR per task against main. Include a standalone line like `Closes #11`, actual test results, skipped checks and reasons. A paired review is read-only. Report findings with file, impact and reproduction steps. The author fixes the same branch and requests a fresh review. Sessions sharing a GitHub identity do not count as independent GitHub approvals.
4. Have Codex combine the exact reviewed commits locally in a separate disposable worktree and run the complete suite. Do not push this combined branch. If a conflict occurs, fix it on the responsible task branch, review and retest. Never force-push or merge directly from an agent session.
5. The maintainer merges one green PR at a time, updates the remaining branches from main and repeats checks on changed commits. Verify the integrated result before release. Human approval is a convention unless repository rules enforce it.

## Automated checks

The read-only Orbit workflow checks README images and runs unit tests. For the four prefixes above it also checks the branch format and matching issue number in the PR body. Reviewers verify the issue exists and matches the scope. Other contributors still receive the documentation checks.

From the root with Python 3.10 or later, run these commands.

```sh
python -m unittest discover -s .github/checks
python .github/checks/orbit.py
```

These checks do not build the Windows application, launch any assistant or publish a release.
