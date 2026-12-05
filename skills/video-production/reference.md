# Finished-cut checks

## Finished-cut A/V acceptance

Run all applicable checks on the final delivered timeline after every crop,
splice, card, logo, caption or audio-placement change. An earlier contact sheet
does not validate the finished cut. Save commands/tool versions and actual
results in the project QA record. If a necessary tool or perceptual review is
unavailable, report the cut as a draft with that exact gate unverified.

1. Make an event sheet: every promised visual event, intended narration interval
   and observed frame time. Check every interaction, not representative clicks.
2. Measure silence (`silencedetect` or a qualified equivalent). Report longest
   gaps and total silence. Ordinary transitions are often 0.5–1.5 seconds; gaps
   over 3 seconds require an intentional visual/rhetorical explanation, not
   padding that hides missing content. Omit audio checks for intentionally silent media.
3. Measure static spans with `freezedetect` or frame differences. Reconcile long
   freezes with deliberate holds/cards. Sample faster than half the shortest
   visual step and at exact frames around every event. Sparse contact sheets
   can miss short interactions or conceal a frozen capture.
4. Confirm the subject is visible before its narration: rows appear before row
   explanations; details actually open and close; export claims have real
   activation/download evidence where the UI exposes it. Never fabricate a
   success response the application did not show.
5. Decode-check full audio and video; verify codec, duration, dimensions, channel
   layout and output identity. Then watch/inspect the complete timeline and
   listen at normal speed when audio is present. Codec/duration/checksum success
   is insufficient. Verify delivery resolution, aspect ratio and safe zones.
6. For generated narration, transcribe the finished audio locally and compare
   with the approved script. Inspect missing/repeated/replaced words, every
   generated join and the last word. Leave a safe tail after complete speech;
   silence is not a remedy for truncation. Script-timed captions are not an
   independent transcription check.
7. Check selected source audio, playback/capture timestamps, captions and edits
   for actual sync, level, clipping, wrapping, contrast and privacy leakage.
   Verify applicable brand, claims, voice/music/asset rights and accessibility.

Reject frozen/wrong-target footage even when a UI driver reports success.
Recapture only under appropriate authority after correcting the cause; do not
stretch a static overview or splice in an unrelated successful transcript.
Keep the previous output until its replacement is accepted. Cloud upload,
sharing and external publication remain separately scoped actions.
