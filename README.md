# Parcel Relay

Two carriers can both use event ID 23. Should the second parcel disappear from your inbox?

Parcel Relay ingests shipment events into SQLite and renders a searchable delivery feed. This is a staged code review exercise for [ReviewPilot](https://github.com/asnlsxx/ReviewPilot). All shipments are fictional. The commits, diffs, checks, GitHub Actions runs, review comments and model usage are real when the corresponding run succeeds.

## Follow the reviews

| Pull request | Inspect |
| --- | --- |
| [#1 · Preserve legitimate deliveries](https://github.com/asnlsxx/reviewpilot-demo/pull/1) | Open **Commits** to compare the initial fix with its follow-up. The first revision has a repeated label change, a refund signature change, a second lockfile and no new regression tests. The second keeps the shared refactor, restores compatibility, removes the lock and tests duplicate deliveries. |
| [#2 · Calculate delay across time zones](https://github.com/asnlsxx/reviewpilot-demo/pull/2) | A focused change with tests for offsets, midnight, the autumn clock change and timestamps without offsets. |

The [reviewer checklist](review/requests.json) is a scripted human input for the first revision of PR #1. The checks bind to actual lines and the next commit's file inventory. No model verdict, token counts or test results are prefilled. The full control reruns the same head without file reuse. This example is excluded from the independent evaluation.

[Open Actions](https://github.com/asnlsxx/reviewpilot-demo/actions/workflows/reviewpilot.yml) to see the first revision's card and artifacts after the original comment updates in place. Download the review archive and follow the command in the card to import it into the [local workbench](https://github.com/asnlsxx/ReviewPilot#run-locally).

## Run Parcel Relay

Use Python 3.12 and a fresh working directory. No Python packages are required. The default branch deliberately retains the bugs. Check out the relevant PR branch to run the fix.

```sh
python -m unittest discover -s tests -v
python -m dispatch ingest --db parcel.sqlite3 < examples/shipments.jsonl
python -m dispatch feed --db parcel.sqlite3 > feed.jsonl
cd web
npm start
```

Open [the local viewer](http://127.0.0.1:8080) and select `feed.jsonl`. On the replay fix, the first import records seven distinct events from eight deliveries. Importing the same file again should insert none. In PowerShell, use `Get-Content examples/shipments.jsonl | python -m dispatch ingest --db parcel.sqlite3` for the import.

## Workflow boundary

The [workflow](.github/workflows/reviewpilot.yml) pins the ReviewPilot checkout. Its review job reads public GitHub data without checking out the PR branch. Application tests run separately with read-only permissions and no model access. The demo opts into portable captures because all sample data here is public. Never add customer data, tokens or credentials to this repository.
