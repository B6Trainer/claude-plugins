# claude-plugins

Claude plugins by Balamohan Krishnan

Reusable Claude Code plugins for all our projects. This repository is a plugin marketplace named `b6-plugins`.

| Plugin | What it does |
|---|---|
| [app-security-check](plugins/app-security-check) | Read-only security review with selectable checks |
| [ui-animation](plugins/ui-animation) | Reviews a project for places to use ten UI micro-interactions, then implements the approved spec |

## Install (once per person)

If the repository is private, get read access first, then run `gh auth login` and `gh auth setup-git`.

In Claude Code:

    /plugin marketplace add B6Trainer/claude-plugins
    /plugin install app-security-check@b6-plugins
    /plugin install ui-animation@b6-plugins

Choose **user scope** to have it in every project. Then turn on auto-update: `/plugin` > **Marketplaces** > `b6-plugins`.

## Update by hand

    claude plugin marketplace update b6-plugins
    claude plugin update app-security-check@b6-plugins
    claude plugin update ui-animation@b6-plugins

## Offer it in a project

Merge [examples/project-settings.json](examples/project-settings.json) into that project's `.claude/settings.json` and commit it. Teammates who trust the folder get the marketplace registered, then run:

    claude plugin install app-security-check@b6-plugins --scope project

## Add a security check

1. Create a branch.
2. Copy `templates/check-template` to `plugins/app-security-check/skills/check-<name>`.
3. Replace every `CHANGE-ME`, and choose a finding prefix no other check uses.
4. Add the check to the table in the plugin's README.
5. Raise `version` in `plugins/app-security-check/.claude-plugin/plugin.json`. **Without this, nobody receives the change.**
6. Test your branch: `claude --plugin-dir plugins/app-security-check`
7. Run `python3 scripts/check_repo.py`, then open a pull request.

The menu finds new checks by folder name. The agent and launcher don't change.

## Add another plugin

Create `plugins/<plugin-name>/` with its own `.claude-plugin/plugin.json`, then add an entry to `.claude-plugin/marketplace.json` using the same name. Add a validate step for it in `.github/workflows/validate.yml`.

## Naming

Lowercase letters and hyphens only, with no project names.

| Level | Pattern | Example |
|---|---|---|
| Plugin | `<area>-<purpose>` | `app-security-check` |
| Agent | `<subject>-<role>` | `security-reviewer` |
| Skill (action) | `<verb>-<object>` | `write-post` |
| Skill (part of a set) | `<set>-<topic>` | `check-auth-pages` |

## Rules

- Never commit secrets, client names, personal project paths or security reports here.
- Reviewer agents stay read-only. Name them `<subject>-reviewer`. The validation workflow fails if one gains another tool.
- Don't rename a published plugin. It breaks existing installs.

## License

[MIT](LICENSE)
