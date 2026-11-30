# Deployment (Azure)

Everything in Azure is created by [infra/main.bicep](../infra/main.bicep) and updated only by
GitHub Actions. Nothing is changed by hand in the portal after setup.

| Resource | Name | Notes |
|---|---|---|
| Container App | `<prefix>-games` | Consumption, scale 0–1, port 8000, `/health` probes |
| Container App | `<prefix>-insights` | same; calls `<prefix>-games` over HTTPS |
| SQL server | `<prefix>-sql` | TLS 1.2+, only Azure services allowed through the firewall |
| SQL database | `<prefix>-games-db` | serverless GP_S_Gen5_1, auto-pause after 60 min, 2 GB |
| SQL database | `<prefix>-insights-db` | same |
| Static Web App | `<prefix>-ui` | Free tier |
| Container Apps environment | `<prefix>-env` | required by the apps |
| Log Analytics workspace | `<prefix>-logs` | request logs, dashboard queries, SLO query |
| Workbook | `<prefix> monitoring` (display name) | monitoring dashboard on `<prefix>-logs`, see [monitoring.md](monitoring.md) |

`<prefix>` is the group prefix from the professor, e.g. `sdd-3a-g3`. Images live in GitHub
Container Registry: `ghcr.io/christophrrrrr/chess-habits-games` and `...-insights`.

## Where it runs

The group project runs in IE's subscription **Azure Simple IE Instituto de Empresa, S.L.**,
which lives in its own directory (tenant), not in anyone's Azure for Students. Our resource
group is `rg-sdd-3a-g3`; we never create resource groups. GitHub Actions signs in as the
group's managed identity `sdd-3a-g3-github` through OpenID Connect (federated credential),
so there is **no client secret** to store.

### Look at it yourself

1. Accept the email from *Microsoft Invitations on behalf of IE Instituto de Empresa, S.L.*
   (check Junk).
2. Portal: switch directory in Settings → Directories + subscriptions (or use the link from the
   professor's message).
3. Terminal (add `--use-device-code` if the browser sign-in fails):

   ```sh
   az login --tenant <IE tenant ID>
   az account set --subscription "Azure Simple IE Instituto de Empresa, S.L."
   az group show --name rg-sdd-3a-g3 -o table
   ```

## One-time setup (when the managed identity is ready)

1. **Repository variables** (Settings → Secrets and variables → Actions → Variables). These
   are identifiers, not secrets:

   | Variable | Value |
   |---|---|
   | `AZURE_CLIENT_ID` | client ID of the managed identity `sdd-3a-g3-github` |
   | `AZURE_TENANT_ID` | the IE directory (tenant) ID |
   | `AZURE_SUBSCRIPTION_ID` | ID of *Azure Simple IE Instituto de Empresa, S.L.* |
   | `AZURE_RESOURCE_GROUP` | `rg-sdd-3a-g3` |
   | `AZURE_PREFIX` | `sdd-3a-g3` |
   | `SQL_ADMIN_LOGIN` | `chesshabitsadmin` |
   | `AZURE_ENABLED` | `true` (set last, after step 4) |

   The client ID: `az identity show -g rg-sdd-3a-g3 -n sdd-3a-g3-github --query clientId -o tsv`
   (or ask the professor).

2. **Repository secrets** (same page → Secrets). Paste values only there, never in chat, code or issues:

   | Secret | Value |
   |---|---|
   | `SQL_ADMIN_PASSWORD` | a new strong password (16+ characters) |
   | `GHCR_PULL_TOKEN` | only if the GHCR images stay private: a classic PAT with `read:packages` |

   Alternative to `GHCR_PULL_TOKEN`: make both packages public (GitHub → Packages → package
   settings → Change visibility). They contain no secrets.

3. **Create an environment** called `production` (Settings → Environments). Every Azure job
   runs in it. GitHub puts the owner and repository IDs into the OIDC token's subject, so the
   managed identity's federated credential `github-chess-habits-production` must match exactly:
   `repo:christophrrrrr@200782468/chess-habits@1454614990:environment:production`
   (issuer `https://token.actions.githubusercontent.com`, audience `api://AzureADTokenExchange`).
   The plain `repo:christophrrrrr/chess-habits:...` form fails with `AADSTS700213`; the exact
   subject GitHub sends is in that error message. Added by us on 22 Nov with Contributor rights
   on the resource group.

4. **First run**: merge to `main` (or run *Deploy* manually) so the images are pushed, then run
   the *Infrastructure* workflow (Actions → Infrastructure → Run workflow). Its summary shows
   the live URLs.

5. Set `AZURE_ENABLED=true`. From now on every merge to `main` deploys automatically.

## What a deploy does ([deploy.yml](../.github/workflows/deploy.yml))

1. CI (lint, format, tests with the 70% coverage gate, audits, image builds, compose smoke test).
2. Push both images tagged with the commit SHA (and `latest`).
3. `az containerapp update` both apps to the SHA tag. Migrations run on container startup.
4. Wait until each app's latest revision is ready **and** `/health` answers 200; fail after 5 minutes.
5. Build the UI with the live service URLs and upload it to Static Web Apps.
6. Smoke test: UI page, `GET /players`, `GET /analyses` on the live URLs.

## Rollback

Re-run the *Deploy* workflow for an earlier commit (Actions → Deploy → choose the run → Re-run),
or run *Infrastructure* with `image_tag` set to an earlier commit SHA.

## Releases

Every merge to `main` is deployed, so a release does not trigger a deploy. It names a point in
the history that the team, the graders and users can refer to.

| Tag | Marks | Example |
|---|---|---|
| `vMAJOR.MINOR.PATCH` | the last merge of a sprint; one minor version per sprint while below 1.0 | `v0.1.0` = end of Sprint 1, `v0.2.0` = end of Sprint 2 |
| `vMAJOR.MINOR.PATCH` with a higher patch | a fix shipped between two sprint releases | `v0.1.1` |
| `submission` | the final graded commit on `main` (deadline 1 Dec 2026, 23:59) | `submission` |

Tags are annotated, never moved and never deleted, and they point at a merge commit on `main`.
The one exception is `submission`: it was first set on 24 Nov, the original deadline. When the
deadline moved to 1 Dec it was moved to the last merge before the new deadline.
The [CHANGELOG](../CHANGELOG.md) lists what each version contains.

### Cutting a release

Needs write access to the repository. With version `0.2.0` as the example:

1. In a pull request, move the entries under **Unreleased** in `CHANGELOG.md` into a new
   `## [0.2.0] - YYYY-MM-DD` section, update the comparison links at the bottom, and merge it.
2. Tag the merge commit and push the tag:

   ```sh
   git checkout main && git pull
   git tag -a v0.2.0 -m "Sprint 2" <merge commit SHA>
   git push origin v0.2.0
   ```

3. Create the GitHub Release from the tag, with that version's CHANGELOG section as the notes
   (or on GitHub: Releases → Draft a new release → choose the tag):

   ```sh
   gh release create v0.2.0 --title "v0.2.0: Sprint 2" --notes-file notes.md
   ```

4. At the deadline, tag the last commit on `main` that should be graded, the same way:
   `git tag -a submission -m "Graded version" <SHA>` and `git push origin submission`.

`v0.1.0` was cut after Sprint 1 on the merge of #16 (`fee3dbd`). `v0.2.0` (Sprints 2 and 3) on the merge of #53 (`feb5f14`), `v0.2.1` on the merge of #55.

## Known limitations (to revisit)

- Both services use the SQL admin login. Next step: one contained database user per service
  with rights only on its own database.
- The firewall rule `AllowAzureServices` allows any Azure service; with the allowed services
  only, VNet integration is not available.
