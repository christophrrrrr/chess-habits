# Sprint Review demo (Sprint 3)

10 minutes of demo plus 5 minutes of questions. Every member presents the part they built and
must be able to explain it. **This is a proposal: the team confirms the split and the timings in
the rehearsal.**

The review has to show four things ([assignment.md](../assignment.md)): the product live from its
public URL with the Sprint Goal and completed items; a change merged just before or during the
review going through the pipeline to production; the monitoring dashboard and SLO; the next
sprint plan and the main retrospective agreement.

## Running order

| Time | Part | Presenter | What to show |
|---|---|---|---|
| 0:00 | Sprint Goal and the live PR | Zaid (PO) | Sprint Goal from [sprint-3.md](sprint-3.md), what got done. Merge the live PR (below) now, so the deploy finishes during the demo. |
| 1:00 | The product, live | Christoph | The demo story (below) on the public URL: Your plan, deep analysis, Where you look. |
| 4:30 | Tests | Laura | The Playwright tests in CI: the main story and the Your plan page (#42). |
| 5:15 | Security and the pipeline | Zaid | The live PR's run (lint, tests with coverage, CodeQL and Bandit, image build, compose smoke test, deploy, health check) and the deep-analysis security review (#43): the duplicate-game bug and its fix. |
| 6:45 | Monitoring and reliability | Nika | The Workbook (request count, error rate, latency), the new deep-analysis panel (#44), the SLO query, and partial failure: stop the games app, findings stay readable. |
| 8:15 | Releases | Xander | `v0.2.0`: the tag, the changelog and the GitHub Release (#45). |
| 8:45 | Scrum | Javi | The board with the Sprint field, the roles per sprint, the main retrospective agreement and the plan after the course. |
| 9:45 | The live PR is in production | Zaid | Reload the site and show the change. |

## The demo story

1. **Home page**: the tracked accounts as tiles.
2. **Habit tiles with charts**: open an account imported before the review; every card now has a
   chart, including the five new clock habits.
3. **Your plan**: open *Your plan* (`#/players/<id>/plan`): habits ranked by what they cost, the
   top one with its suggested rule. Press *Adopt this rule*; it shows *Tracking*.
4. **Deep analysis**: open *Deep analysis* on the player page. Stockfish runs in the browser (no
   new container), and the critical moments, how games end and opening autopilot cards fill in.
   Run it on the demo account before the review, so only a few new games are analysed live.
5. **Where you look**: open *Where you look*, allow the webcam and show the eye-tracking
   prototype on one of the player's missed positions. Everything stays in the browser.
6. **Grandmaster comparison**: *Compare with a grandmaster* (e.g. Hikaru) for the differences
   marked "clearly different".

## The live PR

A small, visible, low-risk change that is reviewed and approved the day before and only merged
during the review, for example a line of text on the home page. It must not touch migrations or
infrastructure. A deploy takes a few minutes, so it is merged at the start and shown at the end.

## Before the review

- [ ] Rehearsal with the whole team; every presenter can explain their part without notes.
- [ ] The day before: import the demo account and the grandmaster on the live site, so the demo
      does not depend on chess.com, and run the deep analysis on the demo account once.
- [ ] Check the webcam works in the browser used for the demo (Where you look).
- [ ] The live PR is open, approved and CI green.
- [ ] 5 minutes before: open the site and run an analysis to wake up both services (scale to zero
      means the first request takes 30–90 s).
- [ ] Tabs open: live site, the GitHub Actions run list, the Workbook, the board.
- [ ] Fallback screenshots open: [`docs/screenshots/`](../screenshots/) (home, habit tiles and page, Your plan, critical moments, grandmaster comparison, monitoring).

## If something breaks

| Problem | Fallback |
|---|---|
| A service is still starting | Say so (the UI shows the "waking up" banner), carry on with the next part and come back. |
| chess.com is down | Skip the import step; all data shown is already stored. |
| The deploy of the live PR is slow or fails | Show the run as it is and the last successful deploy; explain the health-check gate. |
| The webcam does not work | Skip Where you look and show its page with the explanation; it is a prototype. |
| Azure is down | Fallback screenshots, then the same story on `docker compose up` locally. |
