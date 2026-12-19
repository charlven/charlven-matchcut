# Charlven Matchcut

**Agent skills for editing real life.** Find the instant a bystander joins the song, keep the reply after a joke, or let a quiet morning stay quiet.

[中文使用指南](docs/quickstart.zh-CN.md) · [Workflow](docs/editorial-workflow.md) · [Evaluation](docs/evaluation.md)

## Pick an entry point

| Skill | Request | Ownership |
| --- | --- | --- |
| [vlog-edit](skills/vlog-edit/SKILL.md) | Shape everyday or travel footage, condense a film, review a cut or revise a moment. | Own the sequence, including the handoff from the hook into the story. |
| [vlog-opening](skills/vlog-opening/SKILL.md) | Work only on the cold open, pre-title montage or opening title. | Build a standalone opening or return a bounded change to the main sequence. |

Both work independently. For a whole film use `vlog-edit` once. It can consult the opening skill if available. Story, compositing, sound and revisions are short references inside the skill. The editor owns one timeline.

## Install and try it

Open this folder with a coding agent and point it to the relevant SKILL.md, or copy the desired skill directory into your agent's skills directory. For [Codex](https://developers.openai.com/codex/skills/), copy the folders from the repository root with the commands below. Existing names are skipped. Reopen Codex if discovery has not refreshed. Put private project material in a separate directory. Give the agent approved media paths and the current timeline when available.

On macOS or Linux, run

```sh
mkdir -p "$HOME/.agents/skills"
for name in vlog-edit vlog-opening; do
  dest="$HOME/.agents/skills/$name"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "Skipping existing $dest"
  else
    cp -R "skills/$name" "$dest"
  fi
done
```

For manual installation on any platform, copy either directory intact, including its references and scripts. The installed layout should end in `skills/vlog-edit/SKILL.md` or `skills/vlog-opening/SKILL.md`.

> Use $vlog-edit on my Saturday footage. Start with the quiet kitchen, keep the off-camera reply intact and end on the two cups. Make a short playable draft with natural sound. Keep the previous edit.

> Use $vlog-opening to compare two ways the title could appear behind the subject. Keep the same audio and timing. Leave the rest of the film alone.

These skills guide an agent. Actual editing needs accessible footage, video and audio inspection, and a working editor or renderer. [HyperFrames](https://github.com/heygen-com/hyperframes) is one option for editable layers. FFmpeg and ffprobe support local media checks. A review request does not authorize an edit.

## Run a media-free example

With Python 3.9+ and the standard library, from this directory run

```sh
python3 skills/vlog-edit/scripts/check_cut.py examples/breakfast-before.json --selects examples/breakfast-selects.csv
python3 skills/vlog-edit/scripts/check_cut.py examples/breakfast-after.json --selects examples/breakfast-selects.csv --append-only examples/breakfast-before.json
python3 -m unittest discover -s tests -v
```

| Requested moment | First assembly | Revision |
| --- | --- | --- |
| Quiet kitchen | Full | Full |
| Grinder | Absent | Full |
| Offscreen reply | Partial | Full |

The [fictional 30 fps example](examples/edit-notes.md) inserts a grinder shot and extends the reply by a second each. Expect four shots, 225 frames and a two-second increase. The JSON files are timing records only. Full coverage can span many shots. Listen to the edit to check continuity and whether the voice is audible. Add `--media-root` with your own timeline and sources to check paths. See [the record format and limits](skills/vlog-edit/references/revision.md). The opening skill's CSV checker validates selects before assembly.

## Contributing

Use fictional fixtures. Keep personal settings, faces, transcripts, footage, commercial songs and project exports outside the repository. Include a prompt, expected editorial decision and failure case with new guidance. Add a test for a new deterministic check. Run the tests above and [the relevant editorial evaluation](docs/evaluation.md). Report issues with synthetic or redacted examples. Check staged files for real names, private paths and recording metadata before submitting.

## License

[MIT](LICENSE). This repository includes no recorded footage, music, fonts or third-party editing engines.
