# Remote source capture and verified transfer

Remote access requires its own live authority and authenticated transport.
Record exact source host/account/session through that trusted boundary; no
connection, listener, credentials or other-host permission is supplied here.
Wayland is not a remote access transport. A screenshot of a remote viewer is
the viewer's rendering, not necessarily native remote pixels: label scaling,
compression, latency and disconnected/stale-frame risks.

Prefer source-native capture when authorised and needed. Bind exact non-root
window, logical and physical geometry, scale, outside-target controls, selected
audio/camera and source timestamps. Prove still content and motion at source.
For transfer use a fixed caller-selected artifact set, not paths taken from an
untrusted receipt. Preserve original bytes and source hashes; compare received
hashes, decode locally, check stream dimensions/audio and inspect actual content.
A remote success message or checksum alone does not establish capture fidelity.

`scripts/remote_capture_contract.py` verifies supplied synthetic receipt facts
and fixed still.png/motion.mkv observations. It rejects incomplete status, wrong
identity, unexpected audio/camera, root IDs, inconsistent scaling, overlapping
controls, missing/extra artifacts, invalid digests, mismatched transferred bytes
and insufficient decoded motion. It does not authenticate a machine, hash files,
transfer media or decode frames: the trusted caller must perform those actions
and supply measured results. Caller-provided identity is not authentication.

Retain source/receiver hashes, timing and clock uncertainty, decode observations,
privacy/retention scope and technical limitations in the private project record.
Source and receiver technical acceptance, human acceptance and permission to
publish are separate. No synthetic remote qualification grants access to other
applications, sessions, machines or native Wayland routes.
