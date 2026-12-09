---
name: changelog-entry
description: Write a changelog entry in docs/history/changelog.md for the changes on the current branch compared with its base branch, following the OFDS development handbook's changelog style guide. Use whenever asked to write, add, update or review a changelog entry, or to log a branch's or pull request's changes.
---

# Changelog entries

## The guidance

Read the OFDS development handbook's changelog style guide before writing the entry, and follow it. It takes precedence over the history of the changelog:

- Local copy: `../standard-development-handbook/docs/style/changelog_style_guide.md`, relative to the repository root.
- If that file doesn't exist, use the published page: https://ofds-standard-development-handbook.readthedocs.io/en/latest/style/changelog_style_guide/

Which content is normative is defined in the "Normative and non-normative content" section of `docs/governance/index.md`: the schemas and codelists under `schema/`, and `docs/reference/`, are normative; everything else is non-normative.

## Conventions from the changelog's history

The style guide doesn't cover these; the existing entries in `docs/history/changelog.md` do. Follow them unless they conflict with the guide.

### Where the entry goes

- **Iterative improvements** (the first section, with no version): non-normative changes merged into the branch of a version that has already been released, outside the release cycle. For example, #362 was merged into `0.4-dev` after 0.4.0 was released.
- **A version section**: changes merged into the development branch of a version that hasn't been released yet. The section's heading is `## X.Y.Z - YYYY-MM-DD` until release, with the version filled in if known (for example, `## 0.5.0 - YYYY-MM-DD`). The heading form comes from the history, not from Keep a Changelog's "Unreleased". If the section doesn't exist, add it between "Iterative improvements" and the latest release.
- If a normative change targets an already-released version's branch, don't log it as an iterative improvement: tell the user the change probably belongs on the next version's development branch.

### Subsections of a version section

Use the subsections of the latest release, in this order, and only those that have entries:

1. `### Data model and schemas`: changes to the schemas under `schema/` that change which data is valid or what it means, including titles and descriptions (0.3.0 and earlier called this `### Schema`).
2. `### Codelists`: changes to `schema/codelists/`.
3. `### Normative documentation`: changes to `docs/reference/` that readers will see and that don't just follow from a schema or codelist entry.
4. `### Non-normative documentation`: changes to other pages under `docs/` (primer, guidance and so on) and to examples.
5. `### Build`: changes to `manage.py`, `docs/conf.py`, requirements, tests and CI, where they warrant an entry; moves of files; and schema changes that serve the build rather than the data, such as custom `x-` keywords or a new `$schema` metaschema.

Each change goes in one subsection. Where a change has a build side and a reader-facing side, log each side once, in its own subsection: for example, "Generate the data model reference … in `manage.py pre-commit`" under Build, and only what readers see differently on the page under Normative documentation.

### Format of an item

- One item per pull request: `- [#NNN](https://github.com/Open-Telecoms-Data/open-fibre-data-standard/pull/NNN) - Description.`
- A pull request with several distinct changes in one subsection: end the link line with a colon and nest the changes as sub-items, as in #310 and #317. Group sub-items by entity where that helps (for example `Span:` then `Node:`).
- Several pull requests for one change: comma-separated links before the hyphen, as in `[#328](…), [#339](…) - …`.
- A pull request with changes in several subsections gets an item in each, as #319 does.
- Descriptions start with an imperative verb (Add, Remove, Replace, Rename, Clarify, Fix, Update, Disallow, Allow, Move), use sentence case and end with a full stop. The history isn't consistent about the full stop; use it.
- Name schema components the way the schema reference does: entities and definitions as `Span`, properties with their parent as `Span.cableType`, code values and property names in backticks, codelists by name without backticks (for example "the nodeType codelist").
- Say what changed and, where it isn't obvious, why it matters to publishers or users: "Add `wayleaves` to describe formal agreements that …", not "Add wayleaves".
- Keep Build items short: one clause naming what changed, as in "Generate CSV template and examples." or "Support PDF output." Don't list keywords, file paths or functions, and don't explain how or why: the pull request has the details, and the readers of this section are maintainers who can follow the link.

## Notes for this repository

- Describe changes to sources, not to derived files. Files that `python manage.py pre-commit` regenerates (see "Single source of truth, many derived files" in `AGENTS.md`) follow from a change to the schema, the example or generator code: log that change instead. A generator change that exists to change a generated reference page is a normative documentation change, described in terms of the page (for example "Add missing relations to the CSV publication format reference."), not of `manage.py`.
- Refactors of the schema that change neither the data nor the reference pages need no entry, not even under Build: for example, moving a sub-schema into its own definition and pointing `$ref`s at it, or replacing `"type": ["string"]` with `"type": "string"`. Check what the change does to the data and the docs, not just what it does to the schema file.
- Changes to tests, CI, `.gitignore`, `AGENTS.md`, `.claude/` and anything else that only affects contributors rarely warrant an entry. Commits with the `chore` scope don't warrant one, per the handbook's contributing page. Mention to the user what you left out and why.
- Merge commits from the base branch bring in changes that are already logged elsewhere: exclude them.

## Steps

1. Read the guidance above and `docs/history/changelog.md`.
2. Find the base branch and the pull request number. If `gh` is available, use `gh pr view --json number,baseRefName,title,body`. Otherwise, ask the user for both. Don't guess the base branch from the repository's default branch, which may be stale. Don't invent a pull request number: if the user doesn't have one yet, use `#XXX` in both the link text and the URL, and say so.
3. List the changes on the branch only: `git log --no-merges --format='%h %s%n%b' BASE..HEAD` and `git diff --stat BASE...HEAD`, then read the diff of each source file that changed (`git diff BASE...HEAD -- PATH`). Use the commit messages as hints, but describe what the diff does.
4. Decide where the entry goes (iterative improvements or a version section) from the base branch and whether its version has a dated heading in the changelog. Then sort each change into a subsection.
5. Write the items. Within "Data model and schemas" and "Codelists", insert each item in schema or codelist order: by the position of the first affected definition or property in `schema/data_formats/json/network-schema.json`, or of the codelist file in `schema/codelists/`. Everywhere else, append to the end of the subsection's list, to reduce merge conflicts. If the pull request already has an item in the subsection, extend that item rather than adding a second one.
6. Don't add a documentation item for documentation changes that directly correspond to a schema or codelist item. For non-normative pages, don't write "Improve primer." or similar: if the subsection already has an item for that page, add the pull request's link to it.
7. Edit `docs/history/changelog.md`, run `mdformat docs/history/changelog.md`, then show the user the entry and list the changes you left out and why.
8. Run the checks listed in `AGENTS.md` and report the results. If the user asks you to commit, use the `changelog` scope and the commit-message skill.
