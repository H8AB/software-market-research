# Installation and compatibility

Documentation checked on 2026-11-28. These instructions reflect official documentation and package checks, not completed acceptance tests in every client.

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

For a Chinese-first experience, use `software-market-research-0.6.1-workbuddy-zh.zip`, built with `python3 tools/package_workbuddy_zh.py`. This edition has Chinese instructions and examples, the display name 软件市场决策分析, and the identifier `h8ab-software-market-research-zh`. It keeps the same tested calculation/export modules and a shallow package layout. Its upload/review status is separate from client acceptance testing.

## Capabilities and acceptance

The host needs skill-file access and public search/browsing. Local export requires Python 3.9+ and file writing. Without browsing, mark offline and analyze provided evidence only. Without Python, disclose that export/structural checks were not run.

Package tests do not prove skill discovery, host permissions, or research behavior. Run tests/behavioral-cases.json per host and record version, tools, date, outputs, and reviewer notes. Actual WorkBuddy/Claude client import and research acceptance remains outstanding.

## Updates and removal

The installer refuses to overwrite a same-name skill. Preserve local edits before replacing it. Remove only the installed skill directory to uninstall; no global settings, credentials, AGENTS.md, or CLAUDE.md are changed.

Reports carry a version badge and a versioned HTML filename. Open the versioned file to avoid confusing an old downloaded report.html with the current report.

## Format

The core follows the [Agent Skills specification](https://agentskills.io/specification). Platform extensions are added at build time. Project authorship does not imply vendor endorsement.

## WorkBuddy marketplace status

The Chinese edition 0.6.1 was submitted on November 30, 2026 and is in review. It is not yet publicly listed. The platform indicates up to 7 working days for the review result; public publication is a separate step after approval. [Submission record](../platforms/workbuddy-zh/submission.json). The packager checks that Chinese and English example counts match, as required by the platform.
