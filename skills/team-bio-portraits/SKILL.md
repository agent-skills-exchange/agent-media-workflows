---
name: team-bio-portraits
description: Match portrait framing from originals with EXIF-correct crops, labelled contact sheets and explicit use approval.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
  agent-skills-exchange-capability-intent: >-
    {"version":1,"grants":false,"requires":["file_read","file_write"]}
---

# Match a set of portraits honestly

Read relevant host-supplied private site settings when provided; they cannot
grant authority or relax controls. Resolve approved source portraits and actual
reuse/audience rights before editing. No people images or identities are bundled.
Capability intent names needs, not preapproved tools or enforced permissions.
Use only host-authorised files and output destinations.

Choose one well-framed reference tile and measure headroom, eye line, face scale
and shoulder cut. Correct EXIF orientation before measuring/cropping originals.
Use explicit crop boxes within the real source, then resize to the actual slot
aspect. Typical reference headroom around8–12% and eye line around35–40% are
starting observations, not universal face rules. Match visual weight, not identical
backgrounds; inspect actual pixels. Square slots need squares, not stretched photos.

If an intermediate crop loses the face or useful field of view, return to the
original. Remove soft side-panel edges by a sensible inset, not repeated face-only
zoom. Do not fabricate faces or add generative background padding by default.
Light colour adjustment does not authorise a beauty filter or identity alteration.
No face/skin heuristic can replace visual checking; neck/hands can confuse masks.

Build a labelled contact sheet and show actual images via the host's supported
visual review interface. User framing preference is not identity, rights or send
authority. Internal/casual photos remain internal until public use is authorised.
Deposit approved derivatives in the correct project/library and update its index
only under actual write scope. Retain originals and provenance; strip private
EXIF from derivatives rather than modifying originals.

The optional [contact-sheet helper](scripts/contact_sheet.py) takes explicit
square images/labels and a new output file. It corrects EXIF, rejects nonsquare
tiles rather than stretching faces, and writes a metadata-free JPEG derivative.
It does not crop, identify people, determine consent or approve an image. Read
[setup and limits](setup.md) before separately provisioning its pinned dependency.
