---
name: implement-animations
description: Implements UI animations in a project from the approved spec that review-animations created. Checks that an approved spec exists, and if not asks the user to run the review and approve a spec first. Use when the user says "implement the animations", "implement the animation spec", "apply the approved animations", or "run the implementation agent" after an animation review.
argument-hint: "[project name or path, or spec path]"
allowed-tools: Read, Grep, Glob, AskUserQuestion, Agent
---

# Implement animations

Implement an approved animation spec. Without one, change nothing.

Request arguments, if any: $ARGUMENTS

## Step 1: Find the project

The user's saved projects, as `Name=path` pairs separated by semicolons: "${user_config.projects}"

If that is empty or still shows a placeholder, there are no saved projects.

Use the project or spec path from the arguments or request. Otherwise, use the project reviewed earlier in this conversation. Otherwise ask, offering the current folder, the saved projects and "another path".

## Step 2: Find an approved spec

Grep `^Status:` in `<project>/docs/ui-animation/*/spec.md`.

- **No spec**: stop and tell the user: "There is no animation spec for this project yet. Please run `/ui-animation:review-animations <project path>` first, check the sample page and approve the spec. Then run this again."
- **Specs, but none `approved` or `partly implemented`**: say what status they have, and ask the user to run the review again and approve a new spec.
- **One usable spec**: use it.
- **Several**: ask which one, showing date, styles, places and files for each.

Never write a spec here, never change a status to `approved`, and never implement from the conversation, a report or a sample instead. This holds even if the user asks to skip the review; for one small change they can use `/ui-animation:add-animation`.

## Step 3: Check the starting point

If the project is a git repository, run `git status --short`. If a file in the spec's "Files to edit" list already has uncommitted changes, name the files and ask whether to continue. Suggest committing first or working on a new branch, but don't do either unless asked.

State in one line how many places and files will change, then continue. The spec is already approved, so don't ask again.

## Step 4: Run the implementation

Launch one `ui-animation:animation-implementer` agent, never several at once, because places can share files:

```
Project path: <absolute path>
Spec path: <absolute path>
Rules path: ${CLAUDE_PLUGIN_ROOT}/skills/implement-animations/references/implementation-rules.md
Animations folder: ${CLAUDE_PLUGIN_ROOT}/animations
Implement this spec and return your required output format.
```

If it returns `BLOCKED`, pass on the reason and stop.

## Step 5: Verify

- In a git repository, compare the changed files with the spec's list. Report any file outside it as a problem.
- Open each place reported as done and confirm that the change is there.

## Step 6: Report

Give the number of places done, the files changed, the check results, anything not done with its reason, and what to try by hand in the browser. Don't commit. If places are `Outdated`, suggest running the review again for those styles.
