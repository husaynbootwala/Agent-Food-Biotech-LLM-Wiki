---
name: wiki-version-control
description: "Git and private-GitHub version control for the LLM wiki (§10.1–§10.7): one-time setup, the pre-commit hook and permissions files, ingest branches, commits, merges, pushes, reverts and hook tests. Use before running any git command in this project, and whenever VERSION_CONTROL in CLAUDE.md §0 is git-github."
---

# Version control for the wiki

Used only when `VERSION_CONTROL` in CLAUDE.md §0 is `git-github`. Read all of it before setting up git, and at the
start of any session in which you will run a git command.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

## 10. Version control (only when `VERSION_CONTROL` is `git-github`)

Skip this whole section if `VERSION_CONTROL` is `off`. The setup is deliberately small: one git hook, git
rules added to the permissions file that init created, and one branch per ingest. It adds **no new
folders**. The hook lives in `tools/` next to `lint.py`, and the raw/ baseline stays in `wiki/log.md`.
The extraction layer (`EXTRACTION_DIR`, inside `wiki/`) is tracked like the pages: never gitignore it.

**What it achieves:**
- `raw/` cannot be changed through git.
- Every ingest is reviewed by the user before it reaches `main`.
- Nothing is committed, merged or pushed without the user's approval.
- A private GitHub repository holds an off-site copy.

### 10.1 Rules
1. **Approval for every history action.** Get the user's explicit approval before each git command that
   records, moves or publishes history: `commit`, `merge`, `push`, `switch`/`checkout`, `revert`,
   `stash`, `restore`, `remote`, `tag`, and branch deletion. Approval for one command does not cover the
   next. Read-only commands (`status`, `diff`, `log`, `show`, listing branches) and `git add wiki/...`
   need no approval.

   **The one exception is the batch approval (§10.4 step 1).** Sources arrive in batches of
   `INGEST_BATCH_SIZE` (§0). One approval at the start of a batch covers creating that batch's branch
   and every `extract:` and `ingest:` commit made on it, for the sources named in that batch. It covers
   nothing else: the merge, the push and any `revert`, `stash` or `restore` still need their own
   approval, and so does any commit that is not one of the batch's own `extract:`/`ingest:` pairs. The
   approval lapses when the batch is merged or abandoned. Anything that stops a batch (§10.4 step 4)
   suspends it until the user says to continue.

2. **Never rewrite or destroy history.** Never use:
   - `reset --hard`, `commit --amend`, `rebase`, `filter-branch`/`filter-repo`
   - `push --force` or `--force-with-lease`
   - `clean`, `checkout -- .`, `restore .`

   **Never bypass the hook:** no `--no-verify`/`-n`, no `git -c core.hooksPath=...`, and no unsetting
   `core.hooksPath`. To undo something, use `git revert`, which adds a new commit and keeps history.
3. **raw/ alarm.** If `git status` shows any change under `raw/` other than a new file, or the hook or
   lint reports a raw/ mismatch, **stop and tell the user**. Never "fix" raw/, and never commit around
   the problem.
4. **Private only.** The GitHub repository must be private. `raw/` usually holds documents the user may
   not redistribute.
5. **Checkpoint before risky work.** Before bulk cleanup, merging or deleting pages, removing a category
   or changing the schema, make sure the working tree is clean. If it isn't, propose a checkpoint commit
   first.
6. **The deny rules (§10.3) are a guard rail, not a security boundary.** Claude Code matches command
   text, so an unusually phrased command could slip past them. These rules and the hook are what
   actually protect the project.

### 10.2 One-time setup (during init, or later once the §0 change is approved and logged; with the user's approval)
1. **Prerequisites. Check them and stop if any fails:**
   - **Not in a synced folder.** The project folder must not be inside a cloud-synced folder (OneDrive,
     Dropbox, Google Drive, iCloud). Sync tools can corrupt the `.git` folder. Check the full path:
     Windows often moves Desktop and Documents into OneDrive (the path then contains `OneDrive`). If it is
     synced, tell the user to move the project and do not set up git.
   - **Not already in a repository.** `git rev-parse --show-toplevel` must fail (no repository here or in
     a parent folder).
   - **Git is installed** (`git --version`), and so is Python (needed by the hook to run lint).
   - **Commit identity.** Ask the user which name and email to use for commits.
   - **File sizes and Git LFS.** Decide before the first commit, because adding LFS later means
     rewriting history. Ask the user, giving these numbers:
     - any file in `raw/` over 50 MB (GitHub rejects files over 100 MB);
     - the size of the extraction layer so far (`du -sh wiki/extracted`) and its average per source.
       Rendered figures at 200–300 dpi are typically a few MB per source; the repository grows with
       every source, and every re-extraction adds the old images to history for good.
     - **Options:** plain git (simplest; fine while the repository stays under ~1 GB); or LFS for
       `raw/*.pdf` and `wiki/extracted/**/*.png` (keeps clones small, but needs `git lfs install` on
       every machine and uses GitHub's LFS storage and bandwidth quota). Text files (`.md`, `.csv`) are
       never put in LFS, so diffs stay readable.
     - With LFS: run `git lfs install` and `git lfs track "raw/*.pdf" "wiki/extracted/**/*.png"` before
       the first `git add`, and commit `.gitattributes` with the first commit.
2. **Configure the repository:**
   ```
   git init -b main
   git config core.autocrlf false
   git config core.hooksPath tools
   git config user.name "<name the user gave>"
   git config user.email "<email the user gave>"
   ```
3. **Create the files** in §10.3, copied exactly: `.gitignore`, `.gitattributes` and `tools/pre-commit`.
   **Merge** the §10.3 rules into the existing `.claude/settings.json` (init created it with the raw/ deny
   rules, §8.0): keep every existing rule and add the missing ones; if the file is missing, create it
   with both sets. On macOS/Linux, also run `chmod +x tools/pre-commit`.
   After the first `git add`, run `git update-index --chmod=+x tools/pre-commit` so the file is stored
   as executable.
4. **Test the hook (§10.6)** in a scratchpad copy of the project, never in the project itself.
5. **First commit.**
   - It requires the `init` log entry with the raw/ baseline (§8.0 step 4, `wiki-init`), because the hook checks raw/
     against it.
   - Run `git add -A` and `git status`, then show the user the full list of files to be committed.
   - On approval: `git commit -m "chore: initial setup (schema, tools, raw sources)"`.
6. **Connect the private GitHub repository** (§10.5).
7. **Log an `update` entry** describing the setup.

### 10.3 Files

**`.gitignore`**
```
# Python and environments
__pycache__/
*.pyc
.venv/
venv/
tmp/
# OS and editor files
.DS_Store
Thumbs.db
desktop.ini
.vscode/
.idea/
*.swp
*~
# Personal settings and viewer state (changes constantly, would clutter every diff)
.claude/settings.local.json
wiki/.obsidian/workspace.json
wiki/.obsidian/workspace-mobile.json
# Never add wiki/extracted/ (the extraction layer is tracked) or *.png / *.csv patterns here.
```

**`.gitattributes`.** Text files are stored with LF line endings on every platform; binaries are never
altered. LF matters most for `tools/pre-commit`: a shell script with Windows line endings fails to run.
```
* text=auto eol=lf
*.csv text eol=lf
*.pdf binary
*.png binary
*.jpg binary
*.jpeg binary
*.gif binary
*.tif binary
*.tiff binary
*.webp binary
*.docx binary
*.xlsx binary
*.pptx binary
```
With LFS (§10.2), `git lfs track` appends its own lines here; keep them.

**`.claude/settings.json`.** Claude Code permissions. Rules are checked in the order deny, ask, allow.
Anything not listed prompts the user as usual. Init (§8.0) already created this file with the raw/ deny
rules; merge the rules below into it and keep the init rules.
```json
{
  "permissions": {
    "allow": [
      "Bash(git status *)", "Bash(git diff *)", "Bash(git log *)", "Bash(git show *)",
      "Bash(git branch)", "Bash(git branch --list *)", "Bash(git branch -a)", "Bash(git branch -v)",
      "Bash(git add wiki/*)", "Bash(python tools/lint.py *)"
    ],
    "ask": [
      "Bash(git commit *)", "Bash(git merge *)", "Bash(git push *)", "Bash(git switch *)",
      "Bash(git checkout *)", "Bash(git revert *)", "Bash(git stash *)", "Bash(git restore *)",
      "Bash(git remote *)", "Bash(git tag *)", "Bash(git branch -d *)", "Bash(git branch -D *)",
      "Bash(git add *raw/*)", "Bash(git add .)", "Bash(git add -A*)"
    ],
    "deny": [
      "Edit(/raw/**)",
      "Bash(rm *raw/*)", "Bash(mv *raw/*)",
      "Bash(git reset --hard*)", "Bash(git rebase *)", "Bash(git filter-branch *)", "Bash(git filter-repo *)",
      "Bash(git push --force*)", "Bash(git push *--force*)", "Bash(git push -f*)", "Bash(git push * -f*)",
      "Bash(git commit *--no-verify*)", "Bash(git commit -n*)", "Bash(git commit * -n*)",
      "Bash(git commit *--amend*)",
      "Bash(git clean *)", "Bash(git checkout -- .)", "Bash(git restore .)",
      "Bash(git checkout *raw/*)", "Bash(git restore *raw/*)",
      "Bash(git -c *)"
    ]
  }
}
```
Notes on these rules:
- **Path anchoring.** `Edit(/raw/**)` is anchored to the project folder. It also covers the Write tool:
  Claude Code checks file writes against `Edit` rules, and a `Write(...)` path rule is never consulted.
- **Windows.** Claude Code's PowerShell tool is not covered by `Bash(...)` rules.
  - Add a `PowerShell(...)` copy of every `Bash(git ...)` rule above, in the same list.
  - Also deny `PowerShell(Remove-Item *raw*)`, `PowerShell(Move-Item *raw*)` and
    `PowerShell(Rename-Item *raw*)`.
  - Without at least one `PowerShell(...)` rule, Bash deny rules turn the PowerShell tool off entirely.
- **Checking the rules.** After creating the file, start a new session and run `/permissions` to confirm
  that no rule was rejected as malformed.

**`tools/pre-commit`.** The git hook, active once `core.hooksPath` is `tools`. It must use LF line endings.
```sh
#!/bin/sh
# Git pre-commit hook for an LLM wiki (wiki-version-control skill, §10). It is only active once version control is
# set up with:  git config core.hooksPath tools
#
# Blocks the commit if:
#   1. an existing file in raw/ is modified, renamed or deleted (adding new files is allowed);
#   2. a raw/ file no longer matches its baseline in wiki/log.md, or a NEW raw/ file being
#      committed has no baseline line in the log yet (checked with tools/lint.py --only raw);
#   3. a staged file is larger than 50 MB (GitHub rejects files over 100 MB);
#   4. wiki lint reports an error (exit 1) or a setup problem (exit 2).
# Lint WARNINGS are printed and never block: `derived`, `uncited` and `units` are heuristics, so a
# warning needs judgment rather than an automatic stop. Errors are unambiguous (a miscount, a broken
# link, a missing Profile row) and there is no good reason to commit one.
# Note that lint reads the WORKING TREE, not the staged index. Half-finished pages in the working tree
# can therefore block a commit of something unrelated; finish them, or stage and commit the pages
# together with the rest of the step as §10.4 does.
# Emergency bypass (for the user only, rarely needed; the agent never uses it):
#   git commit --no-verify, then run python tools/lint.py yourself.

blocked=0
say() { echo "pre-commit: $*" >&2; }

# 1. raw/ is immutable: only additions (status A) may be staged.
bad=$(git -c core.quotePath=false diff --cached --name-status --no-renames -- raw/ | grep -v '^A')
if [ -n "$bad" ]; then
  say "BLOCKED: existing files in raw/ are changed or deleted (raw/ is read-only):"
  printf '%s\n' "$bad" | sed 's/^/    /' >&2
  blocked=1
fi

# Find a Python that actually runs (skips Windows Store stubs).
PY=""
for c in python3 python py; do
  if "$c" -c "import sys" >/dev/null 2>&1; then PY=$c; break; fi
done

if [ -z "$PY" ]; then
  say "WARNING: Python not found, so the raw/ baseline check and wiki lint were skipped."
else
  # 2. raw/ files against the baseline recorded in wiki/log.md.
  raw_out=$("$PY" tools/lint.py --only raw 2>&1)
  if [ $? -eq 2 ]; then
    say "BLOCKED: lint setup error:"; printf '%s\n' "$raw_out" | sed 's/^/    /' >&2
    blocked=1
  fi
  changed=$(printf '%s\n' "$raw_out" | grep -E 'CHANGED since baseline|missing from raw/|no raw/ baseline')
  if [ -n "$changed" ]; then
    say "BLOCKED: raw/ does not match the baseline in wiki/log.md:"
    printf '%s\n' "$changed" | sed 's/^ *- /    /' >&2
    blocked=1
  fi
  staged_new=$(git -c core.quotePath=false diff --cached --name-only --diff-filter=A -- raw/ | sed 's|^raw/||')
  unrecorded=$(printf '%s\n' "$raw_out" | grep 'not in the log baseline' | sed 's/^ *- //; s/: in raw\/ but not in the log baseline.*$//')
  while IFS= read -r name; do
    [ -z "$name" ] && continue
    if printf '%s\n' "$staged_new" | grep -Fxq "$name"; then
      say "BLOCKED: new raw/ file '$name' has no baseline line in wiki/log.md (record it in the ingest entry)."
      blocked=1
    else
      say "note: raw/$name is new and not yet ingested (not part of this commit)."
    fi
  done <<EOF
$unrecorded
EOF
fi

# 3. No staged file over 50 MB (files tracked by Git LFS are staged as small pointers and pass).
limit=52428800
staged=$(git -c core.quotePath=false diff --cached --name-only --diff-filter=AM)
while IFS= read -r f; do
  [ -z "$f" ] && continue
  size=$(git cat-file -s ":$f" 2>/dev/null)
  if [ "${size:-0}" -gt "$limit" ]; then
    say "BLOCKED: '$f' is $size bytes (over 50 MB). Use Git LFS for it or leave it out."
    blocked=1
  fi
done <<EOF
$staged
EOF

# 4. Wiki lint: errors block, warnings are printed only.
if [ -n "$PY" ]; then
  lint_out=$("$PY" tools/lint.py --summary 2>&1)
  lint_rc=$?
  fails=$(printf '%s\n' "$lint_out" | grep -E '^\[FAIL\]')
  warns=$(printf '%s\n' "$lint_out" | grep -E '^\[WARN\]')
  if [ -n "$warns" ]; then
    say "wiki lint warnings (not blocking; these need judgment, not a mechanical fix):"
    printf '%s\n' "$warns" | sed 's/^/    /' >&2
  fi
  # Any non-zero exit blocks. Do not test for exit 2 to tell a setup error from a check error:
  # lint.py reports setup errors with sys.exit("<message>"), which exits 1, so the documented
  # "2 = setup problem" never actually occurs. A setup error prints no [FAIL] line, so when there is
  # none, show the whole output instead.
  if [ "$lint_rc" -ne 0 ]; then
    if [ -n "$fails" ]; then
      say "BLOCKED: wiki lint reports errors (run python tools/lint.py for details):"
      printf '%s\n' "$fails" | sed 's/^/    /' >&2
    else
      say "BLOCKED: wiki lint did not complete (run python tools/lint.py for details):"
      printf '%s\n' "$lint_out" | sed 's/^/    /' >&2
    fi
    blocked=1
  fi
fi

if [ "$blocked" -ne 0 ]; then
  say "commit blocked. Nothing was committed."
  exit 1
fi
exit 0
```
The hook depends on the message wording of `tools/lint.py`'s raw check (§8.4 in `wiki-lint`, maintaining the script).
Git for Windows runs the hook with its bundled shell, so it works on Windows, macOS and Linux.

### 10.4 Everyday workflow

**Ingesting a batch of sources** (wraps §8.1 in `wiki-ingest`). Sources arrive in batches of
`INGEST_BATCH_SIZE` (§0). One branch, one merge and one push per batch; one `extract:` and one
`ingest:` commit per source. With `INGEST_BATCH_SIZE = 1` this is the one-source-per-branch workflow.

1. **Open the batch.** Check that `main` is clean (`git status`). Record the batch's `raw/` baseline:
   for every file of the batch that is new since the last baseline, compute its SHA-256 and size and
   write them in one `update` log entry (§8.2 in `wiki-maintenance`), so lint's `raw` check is clean
   from the first commit and the pre-commit hook accepts each source as it is staged.
   **Do this before any commit at all, not just before the batch's own commits.** An unrecorded file in
   `raw/` is a lint `raw` error, and since the hook blocks on lint errors it blocks *every* commit while
   one is present — including an unrelated `lint:` or `fix:` commit on `main`. So the moment new sources
   are dropped into `raw/`, the repository is closed to commits until their baseline lines are in the
   log. The remedy is the log entry, never working around the check. Then ask for the
   **batch approval** (§10.1 rule 1), naming the sources it covers, and on approval run
   `git switch -c ingest/batch-<YYYY-MM-DD>` (append `-b`, `-c` … if the day already has a batch).
2. **For each source in turn,** run §8.1 steps 1–10 and make its two commits. The batch approval covers
   both, so do not stop for approval; report each commit in one line as you make it.
   - After §8.1 step 1, stage only that source's extraction folder, the log and, if it is a new file,
     its PDF (`git add wiki/extracted/<slug>/ wiki/log.md "raw/<file>"`), show the file list and sizes
     (`git diff --cached --stat`) and commit:
     - Subject: `extract: <source-slug> (N figures, M tables)`.
     - Body: tools used; the audit counts; open gaps.
   - After §8.1 step 10, review as in step 3, then `git add wiki/` and commit:
     - Subject: `ingest: <source-slug> (N created, M updated)`, imperative and at most 72 characters.
     - Body: one line each for pages created, pages updated, contradictions added and image coverage.
3. **Review each source before its `ingest:` commit.** Run:
   ```
   git diff --cached --name-status          # A = page created, M = page updated, D = deleted
   git diff --cached --numstat -- wiki/     # lines added / removed per page
   ```
   Show the user:
   - the pages created and the pages updated, with counts;
   - **every existing page that lost lines**, with the reason for each removal. Under "merge, don't
     overwrite" (CLAUDE.md §2 rule 4), an ingest should mostly add. Removed or substantially shortened
     content suggests information loss and must be called out.
   - any change under `wiki/extracted/` at this stage: that source's extraction was already committed,
     so a change here is a correction and must be explained (or moved to its own `extract:` commit).
4. **Stop the batch** and ask the user before going on if any of this happens: an existing page loses
   sourced content; lint reports an error that is not fixed; the raw/ alarm fires (§10.1 rule 3); or a
   source turns out to duplicate or version one already in the wiki (§8.2). Work already committed
   stays on the branch.
5. **Review the whole batch** when the last source is done:
   ```
   git log --oneline main..ingest/batch-<date>
   git diff --stat main...ingest/batch-<date>
   ```
   Show the user the per-source totals and the batch total, and run a full lint.

   **Then review the pages the batch touched, not the whole wiki** (§8.7 in `wiki-lint`). The list is
   `git diff --name-only main...ingest/batch-<date> -- wiki/entities wiki/sources`. Defects cluster
   there: of the ~125 found by the full-wiki review of 2026-10-26, every stale Profile and every
   miscount was on a page that batch had touched. A per-batch review costs roughly a fifth of a full
   sweep and catches the same classes while they are still cheap to fix.
6. **Merge into main** on approval, keeping every commit of the batch visible as one unit:
   ```
   git switch main
   git merge --no-ff ingest/batch-<date> -m "merge: ingest batch <date> (<slug>, <slug>, …)"
   ```
   The same approval covers deleting the branch afterwards (`git branch -d ingest/batch-<date>`).
7. **Push** on approval: `git push origin main`.

A batch may be merged short of `INGEST_BATCH_SIZE` — if the user says to stop, or if step 4 stopped it
and they choose not to continue. Never hold a finished batch back waiting for more sources.

**Other changes:**
- **Commit types:**
  - `extract:` a new or rebuilt extraction folder (never mixed with page changes)
  - `lint:` fixes after a lint pass
  - `fix:` corrections to content
  - `cleanup:` deleting stubs, tidying
  - `refactor:` merging, splitting or renaming pages
  - `schema:` changes to `CLAUDE.md`, `.claude/skills/` or `tools/`
- **Schema changes are committed separately** from content changes.
- **Small changes** (`lint`, `fix`) may be committed directly on `main`, with approval.
- **Larger or risky work** (`refactor`, `cleanup` of many pages, schema changes) goes on a branch
  `change/<short-name>`. Review and merge it the same way as an ingest.
- **Experiments** (trial schemas, alternative ingest orders) go on `experiment/<name>` and are never
  merged without the user's approval.

**Log and git:**
- Each commit's subject names the same operation as its `wiki/log.md` entry (e.g. log
  `## [YYYY-MM-DD] extract | <title>` and commit `extract: <source-slug> ...`; log
  `## [YYYY-MM-DD] ingest | <title>` and commit `ingest: <source-slug> ...`). The log says what was
  intended and why; git records exactly what changed. `git log --grep "<source-slug>"` finds the commits
  for an operation.
- Do not write commit hashes into the log. That would need yet another commit.

**Undoing.** To undo a whole merged batch, propose `git revert -m 1 <merge-commit>`: this reverses
every source in it. To undo **one source** of a merged batch, revert that source's own two commits
instead, newest first: `git revert <ingest-commit> <extract-commit>`. Either way the revert adds new
commits without rewriting history, and is logged as an `update` entry. Reverting one source can leave
later sources of the same batch linking to pages it created, so run lint afterwards and fix what it
reports. A revert keeps the old figures in history; with plain git, the repository does not shrink.

### 10.5 Private GitHub repository
1. The user creates an **empty, private** repository on GitHub (github.com/new). They choose a name, set
   it to **Private**, and add **no** README, .gitignore or license.
   - Alternative, if the GitHub CLI is installed and signed in:
     `gh repo create <name> --private --source=. --remote=origin`.
2. Connect it and make the first push (with the user's approval):
   ```
   git remote add origin https://github.com/<user>/<name>.git
   git push -u origin main
   ```
   - Sign-in: on Windows, Git Credential Manager (bundled with Git for Windows) opens a browser sign-in
     the first time.
   - On macOS/Linux, use `gh auth login` or an SSH key.
3. After that, push `main` after each approved merge (§10.4 step 6). Pushing ingest branches is optional.

### 10.6 Testing the hook
Copy the project (`CLAUDE.md`, `.claude/`, `raw/`, `wiki/` including `wiki/extracted/`, `tools/`) into
the scratchpad. Initialise git there with the §10.2 settings, a throwaway identity and the §10.3 files.
Then check each case (`git reset -q` and restore the copy between cases):

| Case | Expected |
|---|---|
| First commit of the copy (log has the raw baseline) | passes |
| Modify a raw file and stage it | blocked |
| Modify a raw file without staging it; commit a wiki edit | blocked (lint raw check) |
| `git rm` a raw file / `git mv` a raw file | blocked |
| Add a new raw file without a log baseline line | blocked |
| New raw file present but not staged; commit a wiki edit | blocked (lint `raw` error) |
| Add a new raw file plus a log line `` `file`: <sha256>, <bytes> `` | passes |
| Stage a file over 50 MB | blocked |
| Stage a new extraction folder (figures and CSVs) with its log entry | passes |
| `git check-ignore -v wiki/extracted/<slug>/figures/fig-1.png` | no output (not ignored) |
| Add a link to a page that does not exist, and stage it | blocked (lint error) |
| Add an uncited Key Details bullet, and stage it | passes, with the warning printed |
| Rename `CLAUDE.md` away so lint cannot run, and stage a wiki edit | blocked ("did not complete") |

The last three test the lint gate of section 4. Check that the warning case really **passes**: a hook
that blocks on warnings as well would stop legitimate commits, because `derived`, `uncited` and `units`
are heuristics that report findings needing judgment.

Never run these tests in the real project, and never modify the real `raw/`.

### 10.7 Commands for the user
| Task | Command |
|---|---|
| What has changed? | `git status`, then `git diff --stat` |
| Review an ingest batch | `git diff --stat main...ingest/batch-<date>`, then `git diff main...ingest/batch-<date> -- wiki/entities` |
| Merge an ingest batch | `git switch main`, then `git merge --no-ff ingest/batch-<date>` |
| Undo a merged ingest | `git log --oneline --merges` to find it, then `git revert -m 1 <hash>` |
| Compare two branches | `git diff --stat <branch-a>...<branch-b>` |
| History of one page | `git log --follow -p -- wiki/entities/<page>.md` |
| Back up to GitHub | `git push` |
| Emergency hook bypass (you only, rare; the agent never does this) | `git commit --no-verify`, then run `python tools/lint.py` and check raw/ |
