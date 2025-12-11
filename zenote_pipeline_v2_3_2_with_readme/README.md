# Zenote Pipeline v2.3.2

A clean, modular AI book‑summary pipeline generating:

- summary.md (Zenote 8‑standard long summary)
- summary_medium.md (1200‑word edition)
- mindmap.md (Markmap)
- mindmap.json (JSON tree)
- mindmap.mermaid.md (Mermaid diagram)
- podcast.md (10–12 min script)
- podcast_timed.md (timestamped)
- quality_report.json (QC)

## Usage
Provide:
```
requested_output: "pipeline_summary"
raw_text: <book text>
```

Claude Code automatically executes the workflow.

## Structure
See `pipeline/workflow.json` and `prompts/`.

