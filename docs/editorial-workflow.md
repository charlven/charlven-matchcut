# Editorial workflow

| Stage | Editorial decision | Handoff |
| --- | --- | --- |
| Brief | Who is watching, whose story is it, and what are the runtime, aspect ratio, and delivery requirements? | Creative intent and confirmed constraints |
| Media intake | Which sources are approved? Which cameras, separate recordings, variable-frame-rate clips, or proxies need attention? | Source index, sync notes, and offline-media list |
| Review and selects | Which lines, actions, and reactions are worth keeping? How much of the surrounding moment does each need? | Selects with source timecodes and rejection notes |
| Structure and rough cut | What should the audience understand first? Where should the reveal land? How does the opening lead into the main story? | Playable timeline with stable shot IDs |
| Fine cut and picture lock | Do dialogue joins, eyelines, movements, pauses, and transitions read naturally? | Approved cut points and version |
| Graphics, sound, and color | Does each graphic direct attention to the right place? Is dialogue clear and the image consistent? | Editable graphics, audio stems, and graded picture |
| Review and delivery | Can the edit relink to its sources? Do captions fit? Is the export playable and in sync? | Final export, editable project, and source and version records |

## Ownership

Use Vlog Edit for a film or a change spanning sections. For an opening-only request use Vlog Opening. For a review, provide evidence and leave the source project untouched. Consult only the relevant references. No separate coordinator process is required.

Use one shared source catalog. The selects CSV stores shot IDs and candidate source intervals. The editable timeline owns program time. Derive the optional [picture check record](../skills/vlog-edit/references/revision.md) from it. Keep approved versions and a short private decision log. Keep originals, proxies, rights notes and temporary files outside this distribution. Test whether the finished project reopens without the scratch cache.

## When to split

Extract a new skill when people request its output separately, both workflows reuse it, and the input and acceptance criteria are stable. Footage search with timecoded selects is a likely candidate. A read-only reviewer could follow if independent evaluation improves results. Keep engine-specific commands in adapters when a project needs them. Avoid extra timelines or parallel edits to the same sequence.

## References

- Topic-based agent instructions. [Remotion Skills](https://github.com/remotion-dev/skills)
- Editable timelines and HTML-based rendering. [HyperFrames](https://github.com/heygen-com/hyperframes)
- Style guides paired with worked examples. [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
- Professional editing, effects, grading, sound, and delivery stages. [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve)
