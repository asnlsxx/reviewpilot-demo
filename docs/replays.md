# Replaying a carrier export

The same event number may appear in feeds from different carriers. Use the feed's
`id` (for example `north/23`) as the stable key when updating a dashboard row.
The raw webhooks still use separate `carrier` and `event_id` fields.

From a fresh working directory, ingest `examples/shipments.jsonl` twice into the
same database. The first pass should insert seven records and classify the final
line as a replay. The second should report eight replays. Both `north/23` and
`west/23` should appear in the exported feed.

If a carrier sends a different payload for an existing key, the earlier event
stays intact. The importer writes the conflicting key and line number to stderr,
continues the batch, and returns exit status 1. The conflict count is a subset of
the rejected count. JSON object key order does not affect replay detection.

Back up legacy inboxes before upgrading. Opening a version 1 database migrates
its surviving rows in sequence order inside one SQLite transaction. An invalid
legacy row aborts the migration. Re-import original carrier exports to recover
events that earlier versions silently skipped.
