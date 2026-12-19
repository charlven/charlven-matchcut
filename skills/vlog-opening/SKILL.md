---
name: vlog-opening
description: Design or edit just the cold open, pre-title montage or opening title of a travel or everyday vlog. 用于单独剪片头、开场预热、片名设计和人物抠像试版。For a full film or changes across the opening and body, prefer vlog-edit when available.
---

# Vlog Opening

For advice or review, give a recommendation with evidence and leave the project alone. For edits, work in a new version unless directed otherwise. Keep media local unless sharing is authorized. For a requested comparison, vary only the disputed detail. Apply a confirmed choice without reopening the decision. Keep the rest of the sequence protected.

Check the existing project, approved source folders, retired footage, aspect ratio, and the person or story beat the creator wants viewers to remember. Reuse confirmed context. Use the time the setup and reveal need. A single gesture can be enough.

1. **Find a moment.** For a fresh opening, survey the approved pool. For a title revision, start with the approved shot and its neighbors. For each candidate, note what the character does, what a first-time viewer expects, and which shot can change that expectation. Record source files, in/out points, and stable shot IDs. Distinguish camera originals, proxies, and previous exports in the source records. Honor rejected shots and directories.
2. **Build the sequence.** Give the opening action or line enough time to make sense on its own. Reveal the contrast through a reaction, a change of scale, or a wider view. Drive the montage with action, eyeline, sound, or music. Watch the shots in sequence for repeated views and beats. Give the ending a perceptible change of pace, then land the title at the handoff to the main edit.
3. **Direct attention with motion and type.** Decide whether the viewer should look at the face, the words, or the setting at each key beat. Use motion in the source to motivate cuts or a restrained push-in. For a line worth emphasizing, specify type, entry order, hold, and exit. To put words behind a person, composite background footage, animated type, and a tracked subject matte. Check facial expressions, matte edges, and readability at phone size. Keep the copy, timing, type treatment, and matte or its source editable.
4. **Reference and audition.** Pick references that answer a specific question about the hook, sound, or title treatment. Record the source and the decision it informed. Check where a popular sound came from and its usage terms. Keep dialogue, ambience, music, and effects on separate tracks. Audition a faster montage followed by a sound drop before a reaction when the footage supports it.
5. **Deliver and revise.** For an edit, use the current timeline or an editable HyperFrames project and export a playable preview when possible. Map the creator's natural-language notes to shot IDs internally. Update source records and check neighboring cuts when swapping a shot. Check readability, dialogue clarity, sync, and the handoff after the title. Handle superseded exports according to the creator's instructions.

Use [Editorial Style](references/editorial-style.md) for adaptable examples. To validate source paths and interval values in a selects CSV, run `python3 scripts/check_selects.py MEDIA_ROOT SELECTS_CSV` from this skill folder. Use Python 3.9+. Required headers are `shot_id,source,in_seconds,out_seconds`. Use unique IDs, decimal seconds, exclusive ends and root-relative paths with forward slashes. The checker verifies file presence and interval syntax. Confirm actual media duration and content separately. This same CSV works with the optional vlog-edit coverage check.

## Handoff to the film

Reuse existing selects and stable IDs. Keep source times separate from zero-based program frames. Record the replaced range with an exclusive end, frame rate, duration delta, title layers, last music cue and first live sound. Watch through the first body scene. If a protected scene would shift, keep the original duration or flag the conflict. For a full-film job, return the change to the owner of the master timeline. Keep one version authoritative.
