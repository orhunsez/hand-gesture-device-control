# Recording calendar

Task 3.3. Recordings on Dec 30, 2026. All clips must be in `data/landmarks/` by 18:00. Decided by Berzan on Dec 29, 2026.

- **Who:** six new people, u11 to u16. Fewer is possible if someone cannot come; the goal is six.
- **Not recorded again:** u03 to u08. Their old clips stay as they are, including the swipes of u03 to u06 that were made with the wrist.
- **Store no names.** This file and the clips hold user ids only. Ask for consent before recording.

## Time slots

One person every 30 minutes: about 25 to 30 minutes of recording, then a short break. Six people take 3 hours, so start at 14:30 at the latest.

| User | Slot | Block order | Clips |
|---|---|---|---|
| u11 | start + 0:00 | A, B, C, D | 90 |
| u12 | start + 0:30 | A, B, C, D | 90 |
| u13 | start + 1:00 | A, B, C, D | 90 |
| u14 | start + 1:30 | A, B, C, D | 90 |
| u15 | start + 2:00 | A, B, C, D | 90 |
| u16 | start + 2:30 | A, B, C, D | 90 |

Start: `[TBD: Berzan]`

## Blocks

Only one thing changes compared with block A.

| Block | Background | Lighting | Distance |
|---|---|---|---|
| A | plain | bright | near |
| B | cluttered | bright | near |
| C | plain | dim | near |
| D | plain | bright | far |

## Clips per gesture

Block A gets more clips, because E1 and E5 test a new person on block A only. Blocks B to D only need enough clips to compare them with A.

| Block | Each pose (fist, open_palm, thumb_up, thumb_down, point) | swipe_left, swipe_right | no_gesture | Per block |
|---|---|---|---|---|
| A | 4 | 4 | 8 | 36 |
| B, C, D | 2 | 2 | 4 | 18 each |
| **Per person** | | | | **90** |

## How each gesture is made

- **Poses:** make the pose, hold it still for the whole clip (2 s).
- **Swipes:** open palm. Wait half a second, move the whole forearm sideways by at least one hand size, come back once, then stay still. No wrist flick. Left and right are the person's own left and right (3 s).
- **no_gesture:** normal life: scratch your head, reach for the keyboard, wave, rest your hand, leave the picture (3 s).
- Use the same hand for all clips of one person.

## Commands

Set the user once, then run the block's eight commands. In the window: SPACE records one clip, v replays it, q goes to the next command. Do not use `--save-video`.

```
$u = "u11"
```

Block A (plain, bright, near): 4 clips per pose and swipe, 8 no_gesture

```
foreach ($g in "fist","open_palm","thumb_up","thumb_down","point","swipe_left","swipe_right","no_gesture") { .venv\Scripts\python.exe data_tools/record_landmarks.py --user $u --gesture $g --background plain --lighting bright --distance near }
```

Block B (cluttered, bright, near): 2 clips per pose and swipe, 4 no_gesture

```
foreach ($g in "fist","open_palm","thumb_up","thumb_down","point","swipe_left","swipe_right","no_gesture") { .venv\Scripts\python.exe data_tools/record_landmarks.py --user $u --gesture $g --background cluttered --lighting bright --distance near }
```

Block C (plain, dim, near): 2 clips per pose and swipe, 4 no_gesture

```
foreach ($g in "fist","open_palm","thumb_up","thumb_down","point","swipe_left","swipe_right","no_gesture") { .venv\Scripts\python.exe data_tools/record_landmarks.py --user $u --gesture $g --background plain --lighting dim --distance near }
```

Block D (plain, bright, far): 2 clips per pose and swipe, 4 no_gesture

```
foreach ($g in "fist","open_palm","thumb_up","thumb_down","point","swipe_left","swipe_right","no_gesture") { .venv\Scripts\python.exe data_tools/record_landmarks.py --user $u --gesture $g --background plain --lighting bright --distance far }
```

## After each person

```
.venv\Scripts\python.exe data_tools/validate_dataset.py $u
```

It must list all eight labels and no ERROR line. Record a clip with an ERROR again. After the first two people and at the end, commit the new clips in a commit that holds nothing else, push, and post the last lines of the validator in the group chat.
