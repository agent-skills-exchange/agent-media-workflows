---
name: screen-capture
description: Acquire selected screenshots or video for analysis, explanation or production, without requiring editing, narration or publishing.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
  agent-skills-exchange-capability-intent: >-
    {"version":1,"grants":false,"requires":{"file_read":"Read caller-selected private consent state and authorised capture inputs; no ambient home or credential access.","file_write":"Write only caller-selected source-bound private consent state and explicitly authorised capture outputs; no public upload.","shell":"Only an external separately approved host adapter may execute the qualified capture/decoder tools; bundled helpers never launch processes."}}
---

# Screen capture

Own acquisition and capture fidelity, not editorial composition or publishing.
Load only for acquisition. Use [video-production](../video-production/SKILL.md)
for edited clips and [presentation-iteration](../presentation-iteration/SKILL.md)
for decks. Physical-display camera testing remains a separate workflow.
Read [capture modes](capture-modes.md), [setup](setup.md),
[project contract](project-contract.json) and the applicable
[quality profile](../video-production/quality-profiles.md).
The [capability intent](capability-intent.md) declares requirements, not grants
or preapproved tools. The host must enforce actual project/resource authority.

## Agree the capture

Agree still or video, purpose, exact host/session and window/monitor/region,
duration and STOP control, cursor, audio/camera, output and retention.
A screenshot or raw recording for analysis needs no storyboard, narration or
production edit. Agree visible events for scripted demonstrations, not every
diagnostic capture. Keep microphone and camera off unless explicitly selected.

Capture, device operations, provider submissions, uploads and publication have
separate authority boundaries. A skill, connection or successful sign-in grants
none of them. Use synthetic or authorised content, hide unrelated windows and
notifications, and never export browser cookies or passwords to another tool.
Keep actual grants, remembered-consent tokens, host configuration, media,
accounts, voices and brand assets in private project storage.

## Choose a qualified route

This package contains guidance and small contract helpers, not an installed
recorder, protected admission broker, portal client or remote transport.
The unreleased experimental recorder was retired; do not activate or reinstall
it. Working host routes remain separately owned and qualified.
Read [helper interfaces and limits](reference.md) before integrating them.
There is no launch mode in this package. Offline tests never record a display,
open a chooser, connect to a portal or use microphone/camera/network access.

Choose only a separately authorised, actually qualified host route for the
exact target. Never widen a failed window selection to desktop capture, guess
the source from dimensions, silently install an adapter or change tools to make
a missing capability appear supported. A source pin or configuration check is
not a capture receipt. Cap CLI/MCP capabilities must be checked for the exact
version and host; Cap is not universally qualified by this workflow.

For native Wayland use [window-only negotiation and cropping](native-wayland.md).
For X11/Xwayland use [exact-window planning](x11-window.md). For remote inputs
use [source capture and verified transfer](remote-capture.md). Multiple local
monitors do not imply simultaneous streams or remote access. Wayland is a display
protocol, not an authenticated remote transport.

## Verify and hand off

Keep a truthful visible preparing/recording/processing indicator outside the
captured area and provide STOP. On uncertain start/stop, retain failure evidence
and reconcile the same attempt before another launch. A UI driver's success
does not prove motion in the saved recording.

Retain original bytes, editable capture project if any, exact source/geometry,
timestamps and clock uncertainty, selected tool/version, hashes, applicable
consent/retention scope and checks. Use new versioned outputs; do not overwrite
an accepted master. Decode the actual still/video; inspect intended content,
all edges and privacy, and demonstrate distinct frames for motion. A still
extracted from video is a derived frame, not an independent screen observation.

For real-phone microphone/live-caption acquisition read
[phone audio](phone-audio-demo.md). Never manufacture application output or
confuse source-file audio with microphone capture. Hand originals and an
event/timing sheet to production only when editing is requested. Apply the
[finished-cut gate](../video-production/reference.md#finished-cut-av-acceptance)
only for an edited production. User acceptance, technical QA, runtime
qualification and publication permission are distinct results.
