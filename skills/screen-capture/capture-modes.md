# Modes and evidence

Choose media type, exact source host/session and target before the mechanism.
No route below is automatically installed or admitted by this package.

| Input | Required route and evidence |
| --- | --- |
| Local X11/Xwayland still/video | Exact non-root XID and actual physical-pixel dimensions; qualified ffmpeg executor, visible status/STOP and decoded target checks. See [X11](x11-window.md). |
| Native Wayland window | Window-only portal selection; source-bound restoration only when authorised; validated compositor crop before retaining pixels; still/identity/motion/restart/STOP checks. See [Wayland](native-wayland.md). |
| Selected monitor or region | Explicit target identity/geometry, including negative origins/scaling and outside-target controls. Never infer all-screen scope. |
| Direct screenshot | Actual target-contained still mechanism. Inspect saved edges/content/privacy. Never silently substitute a full-desktop capture. |
| Frame from an existing video | Authorised source media plus qualified decoder; retain source hash, frame index/PTS and any crop/scale. Label the image as derived. |
| Remote still/video | Separately authorised authenticated transport and source session; source capture plus hash-checked transfer and local decoding. See [remote inputs](remote-capture.md). |
| Simultaneous screens | Explicitly selected independent streams and synchronisation evidence. Not implemented by these single-target helpers. |

For stills agree cursor inclusion, crop, resolution and whether composited
overlays belong in the evidence. Keep unmodified source pixels when available;
label redactions, annotations and resizing as derivatives. Retain dimensions,
source identity and timestamp/clock uncertainty. If no approved route exists,
report that gap instead of recording video or changing the host without scope.

The private source work qualified synthetic native Wayland and Xwayland
still/video cases, including motion, restart and STOP, and a remote Xwayland
transfer. These are provenance for the methods, not qualification of a new
host, portable recorder or ordinary applications. Actual host receipts remain
private. Cap 0.6.3 failed the reviewed exact-window Wayland still/video cases;
that failure remains a failure, not a supported fallback. A remembered selection
was observed without another chooser, not guaranteed for every future session.
Do not revive the retired unreleased experimental recorder.
