# Revision and handoff

Start by identifying the last approved sequence and the exact requested change. Keep old versions readable. Ask for a version only if the evidence leaves materially different choices. Make changes in a separate version when the creator expects rollback.

## Check inclusion before inserting

1. Resolve the named source through the timeline and media map. Look for aliases, proxies, matching original IDs and repeated uses.
2. Compare the desired interval with every existing use. A file present in the bin may be absent from the cut. A performance can be present while its climax is outside the out-point.
3. If already present, give the program time. If only the setup is present, extend the take through the payoff. If absent, find the existing shot that the new one prepares or answers. Select the best interval, not the whole file. Respect a hard runtime. If the limit is flexible, protect existing moments before trimming anything else.
4. Ripple picture, dialogue, masks, subtitles, music automation, chapter buttons, preview ranges and end markers. Recheck music at phrase boundaries. Time-shifting a song edit may require a new phrase. Compare against the prior sequence and listen across each seam.
5. Return a bounded before/after record. Include IDs, source intervals, old/new program positions, new duration, what stayed fixed and any checks not run.

## Small shared records

Both skills understand a UTF-8 CSV with headers `shot_id,source,in_seconds,out_seconds`. Use decimal seconds and exclusive out-points. Keep CSV and JSON paths relative to the same root with forward slashes. Resolve aliases to the same path before comparing. Keep these source times independent from program time. Use unique shot IDs for different uses of the same source. Preserve optional notes such as role, reaction and reason for rejecting a take. Keep the final selected order in the project, not inferred from the CSV.

For a verifiable **single picture track**, export a JSON sidecar from the timeline. The checker accepts this subset:

```json
{"fps":"30","shots":[
  {"id":"window","source":"day/road.mov","in_seconds":"2.2","frames":90,"start":0},
  {"id":"mug","source":"day/cup.jpg","kind":"still","in_seconds":0,"frames":30,"start":90}
]}
```

Program frames and starts are integers, zero-based with exclusive ends. FPS and optional positive constant `rate` accept fractions such as `30000/1001`. Default kind is `video`. For moving pictures the implied source out is in_seconds + frames × rate / fps. A still or freeze holds one source instant. Use a shared catalog root with relative paths, or map project media IDs to such paths. For ramps, dissolves with overlapping clips, multi-track composites or sync offsets use the native editor's data and checks instead. Never silently flatten them.

## Look up a requested moment

Run with Python 3.9+ from this skill directory. Use only the flags needed for the task.

```sh
python3 scripts/check_cut.py cut.json --selects favorites.csv
```

The optional `--selects` report matches source paths across all moving shots, even when timeline IDs differ. Each CSV ID gets `full`, `partial` or `absent`. Read `missing_source_seconds` and the individual `uses` with their source and program ranges. Values like `7/2` mean 3.5 seconds. Repeated uses count once toward coverage. Stills and freezes do not cover a moving interval. A successful command can report missing moments.

Coverage is the union of time intervals. A performance can be split, rearranged, sped up or muted even with full coverage. Watch and listen for the requested event before deciding to edit. Without a matching sidecar, inspect the native timeline directly and explain any uncertainty.

## Verify an insert or extension

```sh
python3 scripts/check_cut.py new.json --append-only old.json --media-root /path/to/media
```

Omit the baseline for a first cut or an intentional recut. Omit the media root for a structural check. With it, the checker verifies source existence and containment only. It cannot detect replacement content at the same path, confirm source duration, assess story, or inspect sound, masks or the exported file. Verify those separately. Append-only here means inserts and extensions anywhere, with old shot IDs, relative order and covered source intervals preserved. Check logical continuity and audio even when the command passes.
