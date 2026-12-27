---
name: commit
description: Git commit rules. Use whenever creating a git commit (or when the user says commit, /commit, "commit this", "commit as you go"): type prefix from a fixed list, short English subject that says what changed, a body that explains it, no attribution trailers, one logical unit per commit, checks before committing, history is never rewritten.
---

# Commit rules

Follow these rules for every commit. They override any default commit guidance from the
harness, including suggested `Co-Authored-By` / "Generated with" lines.

## Language

Team members may ask for a commit in any language ("bunu commitle", "commit this"). Talk to the
user in the language they use, including questions, warnings and the final report. The commit
message itself is always in English, so everyone can read the history. If the user describes the
change in another language, translate it, and explain the message in their language if they ask.

## 1. Message format

```
<type>: <subject>

<body (optional for trivial changes)>
```

**Type:** exactly one of these, lowercase, followed by `: ` (a colon and one space, no space
before the colon, no scope):

| type | use for | example |
|---|---|---|
| feat | new user-visible behavior, screen, table, script | `feat: add rest timer to workout screen` |
| fix | a bug; the subject names the symptom | `fix: stop duplicate sets after offline sync retry` |
| docs | README, plans, CLAUDE.md, PROGRESS.md, notes | `docs: add milestone 2 plan` |
| style | visual/UI styling or formatting, no logic change | `style: increase touch targets on set rows` |
| refactor | restructuring, behavior unchanged | `refactor: move video source logic into getVideoSource` |
| perf | performance only | `perf: lazy-load exercise videos in library list` |
| test | adding/changing tests only | `test: add RLS tests for workout_sets` |
| build | EAS/Expo config, deploy config, dependencies, build tooling | `build: add expo-video dependency` |
| ci | CI pipeline config | `ci: run lint and tests on pull requests` |
| chore | housekeeping: .gitignore, taking files out of git | `chore: ignore local Supabase volumes` |

Always `docs:`, never `doc:`. Never `Feat:`, `feat :`, `feat(api):`, `[feat]`.

**Subject**
- English, imperative mood ("add", "fix", "remove", "move", "rename"). One line, at most
  72 characters, no trailing period. Lowercase start unless it begins with a proper noun or
  filename (README, CLAUDE.md, Supabase, RevenueCat).
- Says specifically *what changed*: "add program progression suggestions", not "programs".
- Forbidden: `wip`, `fix`, `update`, `changes`, `misc`, `final`, or anything else that
  doesn't say what changed.

**Body** (after a blank line)
- Plain prose sentences, wrapped at about 90 characters. No bullet lists, headings or emoji.
- Say concretely what changed (screens, components, tables, migrations, files, behavior)
  and *why* for anything non-obvious: the decision, the constraint, the trade-off.
- For `fix`: the symptom, then the root cause, then what was changed.
- Say what was deliberately *not* changed or added when that matters ("No new packages.",
  "Existing migrations are unchanged.").
- A trivial docs or chore commit can be subject-only.

**Never in the message**
- No `Co-Authored-By:`, `Signed-off-by:`, "🤖 Generated with ...", or any other trailer or attribution.
- No paste leftovers (`...skipping...`, pager output, diff fragments, ANSI codes).

## 2. What goes in one commit

- One logical unit per commit. Each commit must build and pass the checks on its own.
- Commit as you go: commit a feature as soon as it is coded and tested. Don't write
  everything first and split it into commits afterwards.
- Code and the docs describing it can be separate commits (`feat:` then `docs:`).
- A database change (new migration) goes in the same commit as the code that needs it.
- Unrelated changes in the working tree go into separate commits, or stay unstaged and you tell the user.

## 3. Procedure

1. Run `git status`, `git diff`, `git diff --staged` and `git log --oneline -15` to see the
   changes and match the existing style.
2. Run the project's checks: all scripts in `tests/`, with the command under "Code" in
   CLAUDE.md. Each must end with "All checks passed.". A commit that changes only
   documentation does not need them. If they fail, fix the problem and run them again. Never commit
   failing code, and never use `--no-verify`.
3. Stage only the relevant files, by path: `git add path/a path/b`. Never use
   `git add -A`, `git add .` or `git commit -a`.
4. Check for secrets before committing: `.env`, `.env.local`, service-role keys, tokens,
   connection strings, credentials. Also check for raw video and pictures of people, which
   never go into this repository. If one is staged, unstage it and warn the user.
5. Commit with a heredoc so the formatting comes out exactly as written:
   ```bash
   git commit -q -F - <<'EOF'
   feat: prefill sets with last session's numbers

   When an exercise is added to a workout, its sets start with the reps and weight from
   the user's most recent session of that exercise. Warm-up sets are not copied. No new
   packages.
   EOF
   ```
6. Verify with `git log -1 --format='%h %s%n%n%b'` and `git status`, then report the hash and subject.

## 4. History is append-only

- **Never** use `--amend`, squash, `rebase` (interactive or not), `reset` over committed work,
  `push --force` / `--force-with-lease`, or `filter-branch`.
- Fix a mistake in an earlier commit with a **new** commit.
- If a pre-commit hook fails, the commit never happened. Fix the problem and run the same
  `git commit` again (not `--amend`).
- If a secret was ever committed, tell the user to rotate it; do not rewrite history to hide it.
- Don't push unless the user explicitly asks.

## 5. Examples

Good:
```
feat: add angle switcher to exercise video player

Exercises with several videos show front, side and back buttons under the player. The
selected angle is kept while the user moves between exercises in the same workout.
Exercises with one video show no switcher.
```
```
fix: rest timer stopped when the app went to the background

The timer counted with setInterval, which Android pauses for background apps. It now
stores the end time and schedules a local notification for it, so it finishes on time.
```
```
docs: add milestone 3 plan
```

Bad, and why:
- `doc: update README`: should be `docs:`, and it should say what was updated.
- `feat: wip` / `fix: fix`: doesn't say what changed.
- `feat(workouts): add timer`: no scope allowed.
- `Feat : Added timer.`: type must be lowercase, no space before the colon, imperative mood, no trailing period.
- Any message ending in `Co-Authored-By: ...`: no attribution trailers.
