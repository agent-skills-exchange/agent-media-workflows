# Agent media workflows

Nine independently loadable optional workflows, not a single recorder:

- [Screen capture](skills/screen-capture/SKILL.md): still/video acquisition and
  fidelity; analysis does not require editing, narration or a deck.
- [Video production](skills/video-production/SKILL.md): short explanations,
  internal demonstrations and customer/social media; editing, selected voice,
  optional generation and final-cut review.
- [Presentation iteration](skills/presentation-iteration/SKILL.md): editable
  decks and slide-by-slide rendered review, preserving native edits.
- [Canva layout](skills/canva-mcp/SKILL.md): controlled copy, committed editing and export checks.
- [Calm product UX](skills/kanso-ma-ux/SKILL.md): task-led accessible surfaces.
- [Collateral](skills/marketing-collateral/SKILL.md): approved asset reuse, rights and provenance.
- [Social images](skills/social-platform-image-sizes/SKILL.md): current requirements and served-preview proof.
- [Team portraits](skills/team-bio-portraits/SKILL.md): honest framing and optional contact-sheet helper.
- [Website branding](skills/website-branding-process/SKILL.md): guided design and explicit approval.

Shared [quality profiles](skills/video-production/quality-profiles.md) distinguish
analysis, internal explanation and customer/social output. Private does not mean
low quality. Stills, motion and intentionally silent material have different
checks. No universal brand, account, voice, recipient or sharing permission.

## Runtime and privacy boundary

The unreleased experimental short-demo-recording candidate is **retired and not
included**. Its historical unresolved findings remain unresolved; retirement is
not a scanner pass. No launcher or replacement recorder is supplied here. Working
host capture routes and their private evidence remain separately owned. Cap's
reviewed Wayland exact-window failures remain failures, not a fallback or blanket
statement about other versions/hosts.

Capture includes five small helper modules: pure negotiation/crop/argv/receiver
checks, Linux private consent custody and an optional native GStreamer metadata
reader. They do not execute capture, authenticate remote hosts, grant authority
or open a screen/portal. See [interfaces](skills/screen-capture/reference.md)
and [setup](skills/screen-capture/setup.md). The native ABI bridge needs separate
selected-environment qualification. There is no simultaneous-screen executor.

Project adapters, desktop tooling, editors/renderers, source media, rights,
private host/provider settings and acceptance evidence must be supplied for the
selected feature. Missing required implementation or QA blocks it. Optional cloud
generation/TTS/transcription is not a core dependency or permission to upload,
spend or publish. Public source contains no private media, tokens, host receipts,
accounts, assets, branding, voice samples or private Git history.

## Offline validation

From this repository root:

```sh
python3 -B -I -m unittest discover -s tests -v
python3 -B -I scripts/validate-marketplace.py ../marketplace-validation
```

The pinned validator is a separate agent-skills-exchange/briar-harness checkout
at 39565f41e7743f64b3216106eabf9f7894aaf215 (GPL-3.0-or-later). Its checker and
schema hashes are verified before import; upstream implementation is not copied.
CI uses read-only permissions and pinned checkout actions. Tests require no
downloaded Python packages or build outputs; no dependency cache is needed for
this standard-library suite. Neither command captures media, opens a chooser,
uses real tokens, contacts a provider or installs a runtime.

Optional native metadata tests, with preinstalled compatible GI/GStreamer:

```sh
python3 -B -I -m unittest discover -s tests/native -v
```

These use synthetic appsrc/buffers only, not a desktop/portal/device. They are
separate from mandatory hosted CI because native typelibs are not guaranteed
there. A pure-suite pass does not qualify this optional bridge. No package check
proves portable capture, new-host setup, cloud operation, headless admission,
active-chat reload or user acceptance. Private caller switching and the final
concurrent-change review belong to later migration points.

Optional portrait pixel tests with separately approved/preinstalled Pillow12.1.1:
`python3 -B -I -m unittest discover -s tests/portraits -v`.
See [portrait setup](skills/team-bio-portraits/setup.md) for the external source
lock, native dependency/build qualification and synthetic-only test boundary.
No private portrait, media library, brand or account is bundled. The original
three public workflow directories remain unchanged; see [migration boundary](MIGRATION.md).

First-party source: GPL-3.0-only. Assisted-by: Briar.

See [qualification and retained finding](docs/qualification.md) for the actual
test scope, static intake, local review and unqualified runtime boundaries.
