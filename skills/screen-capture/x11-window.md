# Exact X11/Xwayland window method

The project supplies a qualified executor and fresh host/session/window checks.
Use the selected window's non-root XID, not a title-only guess or root window.
Resolve actual physical Width/Height from xwininfo; toolkit logical geometry
can differ under scaling. Revalidate source identity and geometry immediately
before capture, with visible status/STOP outside the target.

`scripts/x11_capture_contract.py` only validates inputs and returns argv. Its
planner rejects root/zero/boolean/out-of-range XIDs, remote or shell-like display
strings, invalid dimensions, existing/symlink/relative outputs, wrong containers
and nonpositive/nonfinite durations. It plans silent PNG stills or bounded
lossless Matroska video without overwriting outputs. It never launches ffmpeg,
proves window ownership, manages STOP or grants execution permission.

The exact display, executable, source checks, deadlines, child lifecycle and
private output root remain caller responsibilities. A validated path is not a
race-free output reservation; the executor must preserve custody. The caller
must treat argv as arguments, not a shell command string. Do not use a portal
chooser placeholder as a confirmed target or broaden to desktop capture.

Decode saved output and check all edges, expected target and moving frames.
Use actual still and video evidence under selected scale/monitor conditions;
a correct argv or ffmpeg exit status is not pixel acceptance. Qualification on
Xwayland does not establish native Wayland or simultaneous-screen support.
