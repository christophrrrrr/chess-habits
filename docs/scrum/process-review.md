# Scrum process review (Sprints 0–3)

_Written on 30 Nov 2026, at the end of the course, from the Git history, the PRs and the group chat._

The product, pipeline and monitoring work. Our Scrum process worked less well. This page explains
the gaps a reader will see in the history, why they happened, and what we would do differently.
The sprint files ([sprint-0](sprint-0.md) to [sprint-3](sprint-3.md)) hold the details.

## What worked

- **Roles rotated and are recorded** ([team.md](team.md)). Sprints 1–3 each had a different Scrum
  Master, the Product Owner changed from Sprint 2 on, and the Sprint 4 roles go to members who
  have not held them yet.
- **Every change went through a reviewed PR.** Branch protection on `main` has been on since
  14 Nov: 1 approval, 4 required checks, admins included, and stale approvals dismissed on push.
  Every PR was approved by another member before it was merged.
- **Most of the Definition of Done is enforced by the pipeline**, not by memory: approved PR, CI
  green with the coverage gate, deployed by the pipeline, health check and live smoke test passed
  ([definition-of-done.md](definition-of-done.md)).
- **Retrospective agreements changed the next sprint.** After Sprint 1 ("one person wrote the
  code"), six members opened a PR for their own item in Sprint 2. After Sprint 2 ("PRs from forks
  never ran CI"), every Sprint 3 PR came from a branch in this repository.

## What did not work, and why

| Gap | What the history shows | Why it happened |
|---|---|---|
| Uneven code split | In `services/`, `ui/src/`, `infra/` and `.github/`, Christoph's commits add about 16,600 lines, everyone else's about 670 together | Christoph wrote the first version (PRs #1–#14) before the team had met to split the work. Later he kept building the features because he knew the code and the research best; the others owned the pipeline extras (monitoring, security scans, browser tests, releases, Scrum docs) |
| Sprint 1 reviews look like rubber stamps | PRs #1–#16 were approved and merged on the afternoon of 14 Nov, with one-line approvals | Christoph walked Javi (Scrum Master) through the code before he approved, but outside GitHub, so none of that review is visible on the PRs |
| The backlog followed the work | No board in Sprints 0–1 (it came on 20 Nov); the issues for #38–#41 were written on 24 Nov, after their PRs were opened | The deadline moved from 24 Nov to 1 Dec while the features were being built, and we wrote the issues to plan Sprint 3 around them instead of before |
| Planning and retrospectives in the group chat | No meeting notes; the Sprint 2 and 3 retrospectives were drafted from the PRs and pipeline runs and adopted in the chat on 30 Nov | Six people with different timetables; we planned, split work and sent reminders in WhatsApp instead of holding a fixed meeting |
| Board on a personal account | The board is [javocruz/projects/1](https://github.com/users/javocruz/projects/1) (public), linked from every sprint file, not a project owned by the repository | Javi set it up as Scrum Master under his own account; we did not move it |
| Due dates slipped | The Sprint 3 small items (#42–#46) were due 26 Nov and all merged on 28 Nov | Owners waited for reminders instead of flagging a delay |

## What we would do differently

1. **A fixed 15-minute call per sprint** for planning and one for the retrospective, with the notes
   written during the call, not afterwards. The chat stays for reminders.
2. **Reviews on GitHub.** A walkthrough is fine, but the reviewer leaves at least one comment or
   question on the PR, so the review is visible and checkable.
3. **Split the first version.** Agree the architecture together, then give each member one slice of
   the MVP (a service, the UI, the pipeline) instead of one person building it and the others
   adding extras.
4. **Issue before PR**, with acceptance criteria, on a board owned by the repository. This is
   already a Sprint 3 agreement; the Sprint 4 stories (#57–#60) were written before any work.
5. **Flag a delay a day early** in the issue, so someone can pair on it instead of taking it over.
