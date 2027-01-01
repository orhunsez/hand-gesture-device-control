# Instructions for Claude

CENG391 term project of group G19: a webcam system that recognises five hand poses and two swipes. MediaPipe finds 21 hand points; everything after that is our own code. Four people work on it at the same time on different computers, each with their own Claude session. GitHub is the only thing these sessions share.

Roles and current status are loaded here:

@docs/ROLES.md

@docs/STATUS.md

## Start of a session

1. Find out who you are working for: Abidin, Orhun, Berzan or Murathan. If they have not said, ask. Do not guess from the computer or the Git name.
2. Run `git config push.autoSetupRemote true`, so that a plain `git push` also works on a new branch. Then run `git status` and `git fetch`. If the working copy is clean, update `main` with `git pull --ff-only`. If it is not clean, tell the user and do not discard anything.
3. Read that person's section in `docs/TASKS.md`: the table and the details of the task.
4. Check that nobody has started the task and that the tasks it waits for are done: look at `docs/TASKS.md` on the newest `main`.
5. Say which task is next and when it is due. If the user asked you to start coding, start with it.

## Where to look

| Question | File |
|---|---|
| What do I do, until when, and when is it done? | `docs/TASKS.md` |
| Why this change, and which lecture is it from? | `docs/COURSE_ALIGNMENT_PLAN.md` (changes 1 to 10) |
| How do I record, test or do an official run? | `docs/RUNBOOK.md`. Read it before you do any of these. |
| What is in each folder and file? | `README.md` |
| What does a report section still need? | `docs/report/`, the "Gaps" list of each file |
| What does a lecture say? | `lectures_md/` (text of the slides; the pictures are missing) |

If files disagree: the Word plan in `docs/` decides owners, dates and scope, and `docs/TASKS.md` decides the status of a task. Older texts such as `TEAM_BRIEF_methodology.md` and `docs/REPORT_OUTLINE.md` are background only.

## Working in parallel

- Do not open a new branch for every task. Open one only for a meaningful part of the work, such as a whole feature or several related tasks, and keep using it until that part is finished. Name it `<name>/<topic>`, for example `orhun/live-demo`. Small changes can go straight to `main`.
- Before you push to `main` or merge into it, get the newest `main` and run all tests. Delete a branch after it is merged.
- Everyone pushes and merges their own code. Nobody has to wait for a review or an approval. A pull request is optional.
- Merge with a merge commit, never with squash or rebase. Never force-push `main`.
- Nobody leads the group. Your user decides about their own part. Never tell them to ask Orhun or anyone else for permission.
- Change mainly files that your user owns (see the table in the roles above). If a task needs someone else's file, make the change, keep it small, and tell the user to let the owner know. They do not have to wait for an answer. The "Rules that protect the results" below still count.
- `recognition/static_classifier.py` is changed by tasks 3.5 and 4.5. Do 3.5 first.
- When a task starts or ends, change its status in `docs/TASKS.md`, only in that row. Push the start status to `main` right away, so the others can see that the task is taken. Update your user's own lines in `docs/STATUS.md` in the same way.
- A task is done only when its "Done when" line is true. Check it and show the output.
- Do not edit the Word files unless the user asks. Git cannot merge them.

## Code

- Windows, Python 3.13. Run everything from the project folder with `.venv\Scripts\python.exe`. If `.venv` is missing, follow "One-time setup" in the runbook.
- `requirements.txt` has exact versions, and everyone uses the same ones. Do not upgrade a library on your own. If your `.venv` has another Python or other versions, make it again with "One-time setup" in the runbook.
- Tests are plain scripts, not pytest. Run all of them before every push to `main` and every merge; each must end with "All checks passed.":

  ```
  Get-ChildItem tests\test_*.py | ForEach-Object { .venv\Scripts\python.exe $_.FullName | Select-Object -Last 1 }
  ```
- Labels come from `data_tools/dataset_config.py`. Do not invent new spellings.
- Follow the style of the file you are in. Add no library without asking.

## Rules that protect the results

- Never commit raw video or pictures of people. Clips hold user ids only, never names.
- Never change recorded points. Everyone may add new clips in `data/landmarks/`; only Berzan corrects labels of existing clips.
- The person being tested is never in the training data. `u99` is only for training, and `u01` is the same hand as `u99`.
- Never make up a number. Report numbers come from a saved output in `docs/results/` and a row in the run log. The numbers in the course plan are quick checks, not results.
- Only claim what the code really does. Keep `[TBD: ...]` where a value is missing.
- After the code freeze (Dec 30, 2026, 22:00) nobody changes code, unless an official run fails. Then the owner of the file fixes it. Murathan never changes code to make a run pass.

## What Claude cannot do

Recording clips, asking people about old clips, asking the lecturer, and testing the live demo in front of the camera need a person. Prepare the commands, say clearly what the person must do, and do not mark the task as done before they confirm it.
