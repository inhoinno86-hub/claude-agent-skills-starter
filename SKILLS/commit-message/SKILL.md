---
name: commit-message
description: Turn a staged diff (or a described change) into a conventional-commit message whose body explains why, behavior changes, and test evidence. Use before committing, or when asked to write/improve a commit message.
---

# commit-message

## When to use

- Before `git commit`, when the staged diff exists but the message is still "fix stuff".
- When a reviewer asks "why was this change made?" and the commit message doesn't say.
- Not for release notes or PR descriptions — those summarize many commits; this is one commit.

## Procedure

1. Read the actual diff (`git diff --cached`, or the diff you were given). Never write the message from the branch name or the ticket title alone.
2. If the diff mixes unrelated changes (e.g. a feature plus a formatting sweep), say so first and propose splitting into separate commits. Write one message per logical change.
3. Pick the type from what the diff does, not what you wish it did:
   - `feat` new user-visible behavior · `fix` bug fix · `refactor` no behavior change
   - `test` tests only · `docs` docs only · `chore` build/tooling/deps · `perf` performance
4. Scope = the module or area most files belong to (omit if the change is repo-wide).
5. Summary: imperative mood, ≤72 characters, no trailing period. It should complete "this commit will …".
6. Body: explain **why**, then anything a future reader needs:
   - the problem or motivation (1–2 lines),
   - behavior changes, migration steps, or config changes, if any,
   - test evidence: the command you ran and its result — or state plainly "not run" and why. Never invent a passing test.
7. Mark breaking changes with `!` after the type/scope and a `BREAKING CHANGE:` footer describing what breaks and how to migrate.
8. Reference issues in a footer (`Refs: #123`) only if the number was given or is in the diff/branch. Never guess an issue number.

## Output format

```
<type>(<scope>): <imperative summary, ≤72 chars>

<why — the problem this solves, 1–2 lines>
- <behavior change / migration note, if any>
- <test evidence: command + result, or "not run: <reason>">

Refs: #<issue>            (only if known)
```

If the diff should be split, output the split proposal first, then one message block per proposed commit.

## Rules

- No secrets, tokens, internal URLs, or personal data in the message.
- Don't claim tests passed, benchmarks improved, or bugs fixed unless the evidence is in front of you.
- Match the repository's existing convention if its recent commit history clearly uses a different format; say that you did.
