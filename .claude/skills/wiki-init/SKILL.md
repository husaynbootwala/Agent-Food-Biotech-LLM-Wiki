---
name: wiki-init
description: "First-run setup of a new LLM wiki (§8.0): confirm the CLAUDE.md §0 configuration with the user, inventory and fingerprint raw/, create wiki/ and its meta pages, log init. Use when wiki/ does not exist yet, or when the user asks to initialise or start a new wiki."
---

# Init: setting up a new wiki

Load the `wiki-page-format` skill first if it isn't loaded yet: it has the page templates and
conventions this workflow uses.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

### 8.0 Init (first run in a new project)
0. **Get today's date** from the system (`date`); use it for every date written during init.
1. **Confirm the configuration:** read §0. If it still describes another project, or any value is unclear
   (topic, source types, categories, category fields, vocabularies, people policy, slug pattern, locator
   style, extraction settings), ask the user. Show the final §0 for approval. Do not ingest anything
   before approval.
2. **Inventory `raw/`:** list the files and their types, then check:
   - **No `raw/`, or it's empty:** ask the user to create it and add the source documents. Never create
     or fill it yourself.
   - **Subfolders in `raw/`:** ask the user to move their files to the top of `raw/` (§4).
   - **A type isn't in `SOURCE_TYPES`:** ask the user.
   - **A file looks off-topic** for `TOPIC`: ask the user whether to ingest it.
   - **Two files look like the same work** (duplicates or versions): handle them per §8.2.

   Record each file's SHA-256 hash and size in bytes (skipping system files, §4). This is the
   **raw baseline**.
3. **Create `wiki/`:** create `sources/`, `entities/` and `EXTRACTION_DIR`, plus `index.md`, `log.md`
   and `contradictions.md` from the templates in §6.4.
4. **Protect `raw/`:** create `.claude/settings.json` with the deny rules below (merge them in if the
   file already exists; never drop existing rules). Tell the user to start a new session and run
   `/permissions` to confirm no rule was rejected as malformed.
   ```json
   {
     "permissions": {
       "deny": [
         "Edit(/raw/**)",
         "Bash(rm *raw/*)", "Bash(mv *raw/*)", "Bash(cp * raw/*)", "Bash(* > raw/*)", "Bash(* >> raw/*)",
         "Bash(touch raw/*)", "Bash(sed -i* raw/*)",
         "PowerShell(Remove-Item *raw*)", "PowerShell(Move-Item *raw*)", "PowerShell(Rename-Item *raw*)",
         "PowerShell(Copy-Item * *raw*)", "PowerShell(Set-Content *raw*)", "PowerShell(Add-Content *raw*)",
         "PowerShell(Out-File *raw*)", "PowerShell(Clear-Content *raw*)", "PowerShell(New-Item *raw*)"
       ]
     }
   }
   ```
   `Edit(/raw/**)` is anchored to the project folder and also covers the Write tool. These rules are a
   guard rail, not a security boundary (command text is matched literally); hard rule 1 is what protects
   `raw/`. With version control, §10.3 adds the git rules to this file.
5. **Log `init`:** the first log entry is `init`, listing the approved §0 values and the raw baseline.
6. **Extraction tools:** check which `EXTRACTION_TOOLS` are available. With the user's approval, create
   `TOOLS_ENV` and install the layout tools there (CLAUDE.md §3). Record the tool versions in the
   `init` entry or a following `update` entry.
7. **Plan the ingest order:** usually chronological by source date, so later sources merge into pages
   earlier ones created. Then ingest each source with §8.1.
8. **Version control:** if `VERSION_CONTROL` is `git-github`, set it up with the
   `wiki-version-control` skill (§10.2) after step 5 and before the first ingest.

## Help for step 1: choosing categories

**Example categories for other domains** (for illustration only, not used here): history wiki with
`event, place, organization, artifact, concept, period`; cooking wiki with `ingredient, technique,
dish, tool, cuisine`; legal wiki with `statute, case, doctrine, court, concept`.

## Viewer tips to pass on to the user

- **Graph view (optional):** to hide the hub pages in Obsidian's graph, set its filter to
  `-file:index -file:log` (stored in `wiki/.obsidian/graph.json`; edit that file only while Obsidian is
  closed). If another filename contains "index" or "log", use a regex such as `-file:/^log$/` instead.
  Never move the meta pages to declutter the graph. To hide the extraction layer from the graph too, add
  `-path:extracted`. It stays searchable, which is useful for finding exact wording in a source.
