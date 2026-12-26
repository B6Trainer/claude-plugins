---
name: security-check
description: Runs a read-only security review of one of the user's application projects. Asks which project to review, lists the available checks, lets the user pick some or all, then reports Critical, High, Medium and Low findings with suggested fixes. Use when the user says "run a security check", "security review my app", "check vulnerabilities in", "run the security agent", or asks which security checks are available.
argument-hint: "[project name or path] [check names or all]"
allowed-tools: Read, Grep, Glob, AskUserQuestion, Agent
disallowed-tools: Write, Edit, NotebookEdit, Bash, PowerShell
---

# Security check

Run selected security checks on one project and report the findings. This is read-only: never edit, create, move or delete a file, and never run the project.

Request arguments, if any: $ARGUMENTS

## Step 1: Find the available checks

Glob `${CLAUDE_PLUGIN_ROOT}/skills/check-*/SKILL.md`. Each match is one check. Read each file's `# ` title and its `Summary:` line. Always build the list this way, so newly added checks appear by themselves. Never list a check that has no file.

If the user only asked which checks exist, show the list and stop.

## Step 2: Ask for the project

The user's saved projects, as `Name=path` pairs separated by semicolons: "${user_config.projects}"

If that is empty or still shows a placeholder, there are no saved projects. Offer the current folder and "another path" only.

- If the arguments or the request already name a project or path, use it and don't ask.
- Otherwise always ask, even when the current folder looks like a project. Offer the current folder (when it holds a project), the saved projects, and "another path".

## Step 3: Ask for the checks

Show every check, numbered, with its title and summary, plus **All checks**. Skip this if the arguments already name checks or say `all`.

**How to ask in steps 2 and 3:** ask both in one go. Show the full numbered lists as text when either has more than 4 choices, then end your turn and wait for a reply such as `2, all`. With 4 or fewer choices in each, use AskUserQuestion, with multiSelect on for the checks. If AskUserQuestion isn't available, use the text form. Never choose for the user.

## Step 4: Confirm the target

Glob the chosen path to confirm that it exists and holds code. If not, say so and ask again. Never switch to a different project. State in one line what will run on which path, then continue without asking for approval.

## Step 5: Run the checks

Launch the `app-security-check:security-reviewer` agent once per selected check, all in the same message so they run in parallel. Wait for all of them. Give each this task:

```
Project path: <absolute path>
Check file: <absolute path of that check's SKILL.md>
Run this check and return the findings in your required output format.
```

Never use another agent type, because only this one is limited to read-only tools. If an agent fails, retry it once, then report that check as not completed. Never present a failed check as a pass.

## Step 6: Check the results

- Open the cited location of every Critical and High finding yourself. Drop or downgrade any that the code doesn't support.
- Merge findings that share one root cause across checks.
- Make sure no secret is shown in full.

## Step 7: Report

Follow `${CLAUDE_PLUGIN_ROOT}/skills/security-check/references/report-template.md`. Show the full report in the chat. Don't save it or change any code. The user can ask for either afterwards as a separate request.
