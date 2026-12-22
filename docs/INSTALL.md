# Installation and compatibility

Documentation checked on 2026-11-28. These instructions reflect official documentation and package checks, not completed acceptance tests in every client.

## Already have the project?

To read an example, open [English HTML](../examples/uptime-report/report.en.html) or [中文 HTML](../examples/uptime-report/report.zh-CN.html) locally. To try a question in a file-aware agent, point it to [SKILL.md](../skills/software-market-research/SKILL.md) and name the product idea. For persistent setup, choose just the section for your host below.

## Codex

~~~sh
python3 tools/install.py codex --project /path/to/project
~~~

This copies the skill into .agents/skills/software-market-research in the selected project. Start a new session and invoke $software-market-research or ask naturally. [Official documentation](https://learn.chatgpt.com/docs/build-skills).

## Claude Code

~~~sh
python3 tools/install.py claude --project /path/to/project
~~~

The target is .claude/skills/software-market-research. Start a new session and invoke /software-market-research or ask naturally. [Official documentation](https://code.claude.com/docs/en/skills).

## Claude custom-skill upload

Build packages with python3 tools/package_skill.py. Upload the standard ZIP in the account's custom-skill interface and enable it. The ZIP contains one top-level skill folder with SKILL.md and resources.

Availability and labels depend on client and organization settings. A Claude Code local folder and an account-uploaded skill are distinct installation routes. [Create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [use skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## WorkBuddy

Use the WorkBuddy ZIP. It adds the documented localized display names, descriptions, version, author, and reference entry points to the same canonical skill.

Use the current client/open-platform custom-skill creation or upload flow. Do not assume an undocumented local directory or a marketplace listing. Chinese fields in this generated adapter are intentional platform metadata; the project and skill instructions remain English-first. [Official documentation](https://open.workbuddy.cn/docs/skill).

For Chinese instructions and examples, run `python3 tools/package_workbuddy_zh.py`. The portable ZIP and its manifest appear in `dist/share/`. The optional `--share` flag has the same effect. This package uses the neutral name `software-market-research-zh`. Use it for review or a standalone installation. An existing listing needs its own identifier.

| Purpose | ZIP suffix | Manifest | Destination |
| --- | --- | --- | --- |
| Standalone use | `-workbuddy-zh-share.zip` | `workbuddy-zh-share-manifest.json` | `dist/share/` by default |
| Registered upgrade | `-workbuddy-zh-upgrade.zip` | `workbuddy-zh-upgrade-manifest.json` | Empty private directory outside the checkout |

The default build checks `dist/share/` and its parent for unexpected files, renamed ZIPs and extra folders. The project's standard, WorkBuddy and report packages can coexist with the portable pair. Companion ZIP checks use their filenames and member paths. Only the selected Chinese ZIP and manifest are compared byte for byte. Private checks require a directory containing only that pair.

If a check fails, preserve the old files. Use a fresh output directory and stop any downstream job until verification succeeds. Never upload the whole folder.

~~~sh
python3 tools/package_workbuddy_zh.py --share --out runs/portable
python3 tools/package_workbuddy_zh.py --share --out runs/portable --check
~~~

For the default folder, use `python3 tools/package_workbuddy_zh.py --check`. The check compares the expected bytes and manifest against this checkout without writing. Use the same build environment. A failed check, an unlabelled ZIP or a missing manifest means the artifact is unsuitable for distribution. Select only the file printed by the successful command.

## Capabilities and acceptance

The host needs skill-file access and public search/browsing. Local export requires Python 3.9+ and file writing. Without browsing, mark offline and analyze provided evidence only. Without Python, disclose that export/structural checks were not run.

Package tests do not prove skill discovery, host permissions, or research behavior. Run tests/behavioral-cases.json per host and record version, tools, date, outputs, and reviewer notes. Actual WorkBuddy/Claude client import and research acceptance remains outstanding.

## Updates and removal

The installer refuses to overwrite a same-name skill. Preserve local edits before replacing it. Remove only the installed skill directory to uninstall; no global settings, credentials, AGENTS.md, or CLAUDE.md are changed.

The version badge identifies the renderer. The date identifies the research. In this repository, unversioned HTML files are current and report-v*.html files are historical. For a new export, use the HTML path printed in `report`.

## Format

The core follows the [Agent Skills specification](https://agentskills.io/specification). Platform extensions are added at build time. Project authorship does not imply vendor endorsement.

## Updating an existing WorkBuddy listing

Only maintainers upgrading a registered installation need this step. Keep its original registration JSON in a private directory outside this checkout. Use an empty, separate output directory outside the checkout and outside any shared folder.

~~~sh
python3 tools/package_workbuddy_zh.py --registration ../private/registration.json --out ../private/upgrade
python3 tools/package_workbuddy_zh.py --registration ../private/registration.json --out ../private/upgrade --check
~~~

The input must identify WorkBuddy in `platform`, include the existing `skill_id`, and provide the exact registered `name` ending in `-software-market-research-zh`. Only the name passes into the folder, skill header, invocation prompt and manifest. The packager uses the current skill version. It never uploads anything. Keep the upgrade ZIP and manifest private.

Replace any job that collects the old fixed path or searches ZIPs by wildcard. Require a successful private check, use its exact output path and verify that the manifest has `purpose` set to `upgrade` and the original registered name. Check the version against the platform before attempting an update. Local checks cannot confirm marketplace acceptance or the current listing status.
