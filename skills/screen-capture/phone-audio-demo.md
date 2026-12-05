# Real-phone audio and live captions

Agree the exact phone app, source audio, microphone/STT scope, retention and
output. Keep them local unless separate authority permits upload. Transcript-only
permission does not allow extra raw-audio retention or recorder audio capture.
Prefer the user's supplied latest named take. Preserve original bytes, hash and
path; use a decoded working copy and inspect the real container with ffprobe.
Do not replace a supplied human recording with a convenient synthetic fixture.

Start speaker playback conservatively with per-player gain, not an unsolicited
system-wide change. Source peaks do not prove clean speaker/phone capture:
room noise, position and distortion matter. Stop/reduce gain on reported clipping.

Capture only the named app or app-only mirror. If the selected mechanism cannot
contain that target, retain the failure evidence and seek an authorised native
phone recording route; never widen to unrelated desktop content. Prove the app
and current control before interaction. Fresh visual/OCR coordinates can replace
stale accessibility semantics only after verifying the named app/control.
Rapidly updating views can prevent UIAutomator reaching idle: check dump success
and freshness, not just exit code, and never reuse stale XML as current state.

Start capture through the visible app control, establish the expected running
state, announce start/stop and use a bounded take. Bring live captions into view
before playing speech. Preserve provisional/final text, corrections, recognition
delay, actual alerts and errors. Do not manufacture overlays resembling app
output. A comparison recorder may intentionally show no captions until later
same-clip processing; explain this instead of promising live recognition there.
Verify entered journey phrases, since keyboard startup can drop characters.

For vibration, keep evidence of the app alert and named-app vibration history
when exposed. This is not evidence that a person felt it. Describe implemented
behaviour separately from proposed receiver inputs or future hardware support.
Lead with the accessibility aim, not unsupported claims about field accuracy.

Retain source versions, playback/capture timestamps, capture checks and hashes.
Editing, voiceover and caption layout belong to
[phone-caption editing](../video-production/phone-caption-editing.md).
Acquisition checks, field qualification, final-cut acceptance and publication
are separate results. A local snapshot is not an off-machine backup.
