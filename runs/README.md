# runs/

Local research workspace. **Everything in this folder except this README and `.gitkeep` is git-ignored.**

Each `/research` run creates its own subfolder:

```
runs/<YYYY-MM-DD>-<slug>/
├── brief.md                 # normalized inputs and confirmed scope
├── run-log.md               # tool availability, inaccessible sources, gap decisions
├── briefs/                  # scoped briefs sent to each specialist
├── reports/                 # specialist research reports
├── evidence-ledger.md       # every claim, in the shared evidence schema
├── validation-report.md     # independent validation verdicts
└── research-brief.md        # final synthesized research brief
```

You can also put your own input brief here (for example `runs/my-brief.md`) and run `/research runs/my-brief.md`. It stays local.

To share a run publicly, sanitize it by hand and copy it into `examples/`. Nothing here is committed automatically.
