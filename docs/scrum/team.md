# Team and roles

Group 3. Product Owner and Scrum Master rotate every sprint; everyone else is a Developer.

## Roles per sprint

| Sprint | Product Owner | Scrum Master | Developers |
|---|---|---|---|
| 0 (4–10 Nov) | Christoph | _not assigned, the team was still forming_ | everyone |
| 1 (11–18 Nov) | Christoph | Javi | Nika, Laura, Zaid, Xander, Christoph |
| 2 (19–24 Nov) | Laura | Nika | Christoph, Javi, Zaid, Xander |
| 3 (25 Nov–1 Dec) | Zaid | Xander | Christoph, Javi, Laura, Nika |
| 4 (planned, after the course) | Javi | Zaid | Christoph, Laura, Nika, Xander |

## Members

| Name | GitHub | Sprint 1 | Owns from now on |
|---|---|---|---|
| Christoph Rintz | [@christophrrrrr](https://github.com/christophrrrrr) | Product Owner. Wrote the vision and the first version of the code: both services, UI, pipeline, infrastructure, analyses (PRs #1–#14) | Grandmaster comparison, analyses and statistics |
| Javi | [@javocruz](https://github.com/javocruz) | Scrum Master. Reviewed and merged PRs #1–#14 and unblocked the integration of the stack | Product Backlog board, sprint notes, retrospectives, Sprint Review demo script |
| Nika | [@nika140906](https://github.com/nika140906) | Developer | Monitoring: KQL queries and the Azure Workbook dashboard |
| Laura | [@Palee222](https://github.com/Palee222) | Developer | End-to-end browser tests (Playwright); her commits show the git name "Martin" |
| Zaid | [@zaid-ju](https://github.com/zaid-ju) | Developer | Security scans in CI (CodeQL, Bandit) |
| Xander | [@xanman04](https://github.com/xanman04) | Developer | Release tags, changelog, README screenshots |

## Why the Sprint 1 code comes from one person

The first version of the product (PRs #1–#14) was written by Christoph in the first days of
Sprint 1, before the team had met to split the work; Javi reviewed and merged it. The individual
contribution statements show this split. From now on, every member owns at least one
backlog item (table above), and every change still goes through a pull request approved by
another member.

## Workload in Sprints 2 and 3

Christoph built most product features (charts, plan, deep analysis, eye tracking) because he
knew the code and the research best; teammates owned the pipeline extras (monitoring, security
scans, browser tests, releases, Scrum documentation) and reviewed the feature PRs. In Sprint 3
each member owns at least one small, well-specified issue (#42–#46), and every large PR has a
review guide so a teammate can check it properly.
