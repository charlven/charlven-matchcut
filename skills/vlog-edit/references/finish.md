# Listening and delivery

## Plan sound by scene

Identify the lead sound and the point at which it changes. Keep dialogue, ambience, score and effects independently adjustable. Make sure the camera track is not playing twice under the replacement mix.

- **The preview and story feel continuous.** Resolve the opening cue at the title, let the first real line play in location sound, then start the next phrase on visible departure. A different texture or a pause can work within one track. Compare at equal loudness. No fixed number of silent seconds.
- **A joke is buried.** Lower or stop the score just before the response, retain breath and room tone, then wait for the laugh to subside. Never treat every silence as waste.
- **A new vista extends a sequence.** Let a musical phrase unfold toward the moment the view opens. Extend from the music source, not a chopped repeat. Check the next dialogue duck and the following cue. If radio or conversation in the car matters, favor it over competing music.
- **A crowd takes over.** Listen for the call, group entrance, sustained peak and release. The leader counting in is usually a setup. Keep a continuous synced take through the payoff. A J-cut lets the crowd arrive under the preceding wide. An L-cut holds a note across the next image. Do not lay another score across the performance by default.
- **Wind or impact.** Compare a local gain ride or filtered patch against the untreated take. Keep the consonants, laughter and human effort. Inspect stereo and mono. Listen at normal speed on either side.

## Picture lock and output

Reopen only affected decisions for a revision. Check every composite at entry, settled pose and exit. Match exposure and skin tone across cuts. Inspect rotation, HDR/SDR conversion, color tags, variable frame rate and audio offsets. Use timestamp-aware decoding for VFR. Confirm captions against the final spoken words and give the audience reading time.

A HyperFrames project can own timing and editable graphics. Keep one timing authority, derive overlays, stems, chapter anchors and exports from it. For another editor use its native timeline. A paper edit cannot stand in for a render. Inspect local tool availability before promising a format. Use an appropriate master and a compatible share copy when requested. Preserve native detail where practical and flag upscaling. A 4K container cannot recover missing source resolution.

## Review without changing the cut

For review only, identify the exact version and viewing conditions. Prioritize missed requests, missing or misleading material and audio failures over optional polish. Give each issue a program time, observable evidence, consequence and the smallest useful fix. Mark preferences as preferences. If nothing material stands out, say so. A sampled review should name the ranges checked and what remains unverified.

For files, inspect with `ffprobe -v error -show_streams -show_format -of json FILE`. Decode a deliverable with `ffmpeg -v error -xerror -i FILE -f null -`. For a mixed program with audio, inspect `ffmpeg -hide_banner -i FILE -vn -af ebur128=peak=true -f null -`. Compare integrated loudness and true peak to the agreed destination, including the encoded copy. Check actual sync at a visible transient or mouth movement near both ends of a long take. A waveform match verifies audio placement only.

Review the exported changes with handles at normal speed. Check first and last frames, dialogue joins, music tails, misplaced titles and chapter links. Distinguish full playback from sampling or automated decoding. Deliver the reviewable file, editable project and notes relevant to this request. Confirm rights and consent separately before publishing identifiable people, songs or event recordings. Keep private media and local paths out of public examples.
