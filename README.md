# Agent media workflows

Independently loadable, optional media skills. This initial candidate contains
only [presentation iteration](skills/presentation-iteration/SKILL.md).

**Local candidate, not released or installed.** The planned short-demo-recording
skill is not included in this revision: its static cleanup analysis and runtime
command-authorisation checks remain unresolved. Its failed inspection remains
open; omitting it here is not a pass, waiver or completion of the collection's
planned two-skill migration. Do not install an unpublished recorder from this
revision. It will require a separately checked revision of this same repository.

Presentation iteration is guidance, not a bundled slide builder or cloud client.
Its complete project interface contract and reference are included. Project
builders, renderers, assets, brand data, accounts, permissions and private
decisions must be supplied and qualified for the selected feature. Missing a
required implementation or acceptance check blocks that feature. No private
media, account mapping, recipient, credentials or upstream skill body is bundled.

First-party source: GPL-3.0-only. Loading the skill does not authorise publishing
documents, changing permissions or using external services. No live desktop,
cloud or headless operation has been qualified by these package checks.

Offline checks:

```sh
python3 -B -I -m unittest discover -s tests -v
python3 -B -I scripts/validate-marketplace.py ../marketplace-validation
```

The second command requires a separate checkout of
`agent-skills-exchange/briar-harness` at immutable revision
`39565f41e7743f64b3216106eabf9f7894aaf215` (GPL-3.0-or-later). Its checker and
schema hashes are verified before import; upstream implementation is not copied.
CI uses read-only permissions and pinned checkout actions. Neither command
captures media, opens a GUI, uses credentials or invokes a provider.

Assisted-by: Briar.
