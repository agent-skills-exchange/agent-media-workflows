---
name: presentation-iteration
description: Build and review a presentation one slide at a time, preserving source, native edits, stable published IDs and evidence-backed claims.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Presentation iteration

Use [screen-capture](../screen-capture/SKILL.md) for missing still/video inputs
and [video-production](../video-production/SKILL.md) for finished clips. Apply
the [shared quality profiles](../video-production/quality-profiles.md). Verify
embedded video playback in the actual deck/export; a thumbnail is not playback.
Load these companions only for the phase that needs them.

Use for a new or revised PPTX or native slide deck. Read [reference.md](reference.md)
for the project interfaces and publication checks; [project-contract.json](project-contract.json)
lists their required recovery inputs. No account, recipient, house
brand, event, private asset library or default sharing permission is bundled.

## Brief and source

Agree audience, slot, purpose, title, constraints, timing and requested deliverable.
If the programme title differs from the spoken title, record both. Map donor
slides explicitly: keep, cut or retarget. Do not reuse a donor's story where it
conflicts with the requested track. Use authorised source material and identify
its reuse rights. Commercial figures need a named source; otherwise use a
labelled placeholder, not a plausible invented number.

Use the project's declared source of truth: a reproducible local builder or
the native deck. Preserve the builder, inputs and original images. A project
builder is a required project implementation, not a script supplied here.
Never silently replace a natively edited deck with an older scripted export.

## Build and visual review

- Use approved brand tokens and licensed assets. Show a contact sheet before
  choosing hero/product/team images; preserve identity and truthful framing.
- Render the actual slide. Present one slide, or a tight small pair, with the
  preview visible in the host's supported decision surface. Text describing a
  preview is not a visual review. Accept freeform wording without polishing
  away the author's meaning.
- Make structural/content choices separately from image selection. Apply edits
  to the declared master, rebuild affected output and show the revised slide.
- Cap image heights inside fixed bands. Keep titles and underlines clear of
  images and glyphs; prefer simple labelled photos over invented decorative
  cards. For repeated hardware stills, reuse consistent layout and select only
  the few images that advance the story.
- Separate policy/security arguments from ownership/continuity arguments when
  they need distinct sections. Close with the agreed contact or next action;
  do not impose a universal talk length or question period.

## Truthful case studies

Lead with the need, what was tried and the result. Name a tool beside the work
it actually performed and its execution location when relevant. An optional
library path is not evidence that it ran. Keep the person's decisions,
corrections and physical work visible; a tool list is not the story.

Keep original photos and use export-sized derivatives without private EXIF.
Distinguish a visible print, fitted parts, compatible clips, mounted loading,
formal testing and long-term creep. A mounted photo is not a load rating.
Update captions and speaker notes when new evidence makes old wording stale.
Keep real solver plots separate from generated illustrations. Future lattice,
ribbing or material-saving concepts are not printable CAD or proven savings.
Preserve interfaces, manufacturing limits and loads in the explanation.

Generated imagery requires the exact qualified provider/model, approved data
scope and privacy controls. A catalogue listing is not endpoint eligibility.
Retain failed-request evidence; do not blindly replay a paid or uncertain call
or weaken controls to obtain an image.

## Publish and lock

Before a cloud update, verify the approved account, exact file IDs, revisions
and bounded destinations. Reconcile native edits, preserve recovery exports
and check concurrency. Update only the configured aliases, including the
present-from file. Never discover similarly named decks and overwrite them.
Use a supported same-file native import for native revisions; binary upload
or another deck is not an unnoticed substitute.

Sharing requires separate verified scope for document, recipient, role and
notification. A decision dialog is not authority, and permission notification
is not composed-email approval. If the supported route fails, stop and diagnose
it; do not export tokens, switch accounts or enable APIs as a workaround.

Verify the actual final export, notes and intended published IDs/revisions.
Report unverified notes or size-limited exports honestly. On acceptance, record
the locked master/hash, source, timing and publication receipt in the private
project record. Stop re-importing until a deliberate revision is requested.
Retain applicable disclosure and release gates; acceptance is not permission
for broader distribution.
