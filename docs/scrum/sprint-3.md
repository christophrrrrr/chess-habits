# Sprint 3 (25 Nov – 1 Dec 2026)

**Product Owner:** Zaid · **Scrum Master:** Xander · **Developers:** Christoph, Javi, Laura, Nika ·
see [team.md](team.md)

The deadline moved from 24 Nov to 1 Dec, so the team planned one more sprint.

**Sprint Goal:** Chess Habits tells a player what to work on: charts on every card, a ranked plan,
engine-based habits computed in the browser (critical moments, how games end, opening autopilot)
and a first eye-tracking prototype, with tests, monitoring and documentation for each.

Selected items are the issues with the `sprint-3` label. Board:
[Chess Habits backlog](https://github.com/users/javocruz/projects/1) (Sprint field = 3).

Status on 30 Nov. Live: https://polite-mud-0c720f303.6.azurestaticapps.net

| Item | Issue | Owner | PR | Status |
|---|---|---|---|---|
| Charts on every card and five more clock habits | #38 | Christoph | #36 | Done (merged 24 Nov) |
| Your plan: habits ranked by what they cost | #39 | Christoph | #36 | Done (merged 24 Nov) |
| Where you look: eye tracking prototype | #40 | Christoph | #37, #47 | Done (merged 24 Nov) |
| Deep analysis with Stockfish in the browser | #41 | Christoph | #47 | Done (merged 24 Nov) |
| Browser test for the Your plan page | #42 | Laura | #52 | Done (merged 28 Nov; written by Christoph, reviewed by Laura) |
| Security review of the deep-analysis upload endpoint | #43 | Zaid | #50 | Done (merged 28 Nov): fixed a 500 when the same game is uploaded twice |
| Dashboard panel for deep-analysis uploads | #44 | Nika | #51 | Done (merged 28 Nov) |
| Release v0.2.0 with changelog and new screenshots | #45 | Xander | #53 | Done (merged 28 Nov); tag `v0.2.0` and GitHub Release created by Christoph on 30 Nov |
| Sprint 3 notes and demo script update | #46 | Javi | #54 | Done (merged 28 Nov) |
| Browser tests with Playwright (carried over from Sprint 2) | #18 | Laura | #32 | Done (merged 24 Nov) |
| Fixes from a pre-submission check against the assignment: CodeQL alerts, version 0.2.0, security findings log | | Christoph | #55 | Released as `v0.2.1` |
| Tag `submission` on `main` before 1 Dec 23:59 | | Xander | | Moved by Christoph to the `v0.2.1` merge |

Small items (#42–#46) are sized at one to two hours and due Thursday 26 Nov, so the large
feature PRs do not hold the sprint up.

The four feature items (#38–#41) were built at the end of Sprint 2, after the deadline moved, and
merged on 24 Nov, the day before this sprint started. Their issues were written on 24 Nov, after
the PRs were opened. They are listed here because the Sprint 3 goal and the small items build on
them; the retrospective below comes back to it.

## Retrospective

_Written on 28 Nov from the PRs and pipeline runs, shared with the whole team in the group chat on
30 Nov, and adopted without changes._

**What went well**

- The three feature PRs (#36, #37, #47) and the carried-over Playwright tests (#32) were merged on
  24 Nov, before the sprint started, each with a review guide, so the reviewer could check them
  in one sitting and the sprint was free for the small items.
- Every small item got a PR from a branch in this repository, so CI ran from the first push, as
  agreed in the Sprint 2 retrospective. Every deploy on `main` this sprint was green.
- The security review (#43) found a real bug: uploading the same game twice in one request
  returned a 500. It is fixed and covered by a regression test.
- Every PR was approved by another member before it was merged.

**What did not go well**

- The small items were due Thursday 26 Nov, but all five were merged on 28 Nov, so the sprint
  end got crowded.
- The issues for the feature work (#38–#41) were written after the PRs were opened, so the
  backlog followed the work instead of leading it.
- The browser test for the Your plan page (#42) was owned by Laura but written by Christoph, so
  the split of work is still uneven.
- The board was not updated while items moved: the Sprint field had no "Sprint 3" option until
  28 Nov, and some finished Sprint 2 items still showed "In review".

**Agreements for the next sprint**

- Whoever closes an item moves it on the board in the same step, and the Scrum Master checks the
  board at the start of each meeting.
- An owner who cannot meet a due date says so in the issue a day before, so someone can pair on it
  instead of taking it over.
- Tag a release candidate two days before a deadline, so the last day is only for the final tag.
- No PR without an issue on the board first, including the large ones.

What went well and badly across all four sprints, and why: [process-review.md](process-review.md).

## Next sprint plan

Sprint 4 (after the course, two weeks). **Product Owner:** Javi · **Scrum Master:** Zaid
(neither has had the role yet).

**Sprint Goal:** players train on their own mistakes, can come from Lichess too, and the system
is safer to run: drills from missed positions, Lichess import, one database user per service and
deploys without downtime.

| Item | Issue | Owner |
|---|---|---|
| Drills from your own missed positions | #57 | Christoph |
| Import games from Lichess | #58 | Laura, Xander |
| One database user per service instead of the SQL admin login | #59 | Zaid |
| Zero-downtime deploys | #60 | Nika |

Each issue has its acceptance criteria and the `next-sprint` label. The main agreement from this
retrospective applies from day one: no PR without an issue on the board first.

