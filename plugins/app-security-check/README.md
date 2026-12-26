# App Security Check

A read-only security agent for any project. It asks which project to review and which checks to run, then reports Critical, High, Medium and Low findings with a suggested fix for each.

## Run it

    /app-security-check:security-check

Or say "run a security check". To skip the questions:

    /app-security-check:security-check <project path> all

## Checks

| Check | Skill | Finding prefix |
|---|---|---|
| Login, Register and Reset Password | `check-auth-pages` | `AUTH` |
| Image Upload | `check-image-upload` | `IMG` |
| Website Legal Must-Haves | `check-legal-compliance` | `LEGAL` |

## Your project list

Optional. Set **Your projects** in the plugin's configuration, as `Name=path; Name=path`. It is saved in your own settings, not in this repository.

## Read-only by design

The reviewer agent has only the Read, Grep and Glob tools. The launcher also blocks editing and shell tools while it runs.
