# Window-only Wayland method

Use a separately qualified ScreenCast portal/PipeWire adapter under current
authority. Request window-only types=2, multiple=false and hidden cursor when
required. Require exactly one successful returned window-type stream. Deliberate
selection or valid source-bound restoration is necessary; a chooser placeholder,
stream dimensions or a running process identifies no window.

GNOME/Mutter may send a monitor-sized buffer with GstVideoCropMeta naming the
window rectangle. Validate nonnegative origin, positive dimensions, bounds,
row stride, offset and source length. Copy only that rectangle before retaining
pixels or passing them to an encoder. Never guess coordinates or fall back to
the whole buffer on invalid metadata. Without metadata, the entire frame still
needs every exact-source check before retention.

`scripts/portal_capture_contract.py` provides pure negotiation, crop and
synthetic fixture checks; `scripts/gstreamer_crop.py` is an optional native
metadata reader, subject to the ABI and buffer-lifetime requirements in
[setup](setup.md). Neither opens a portal or captures a screen. Synthetic
fixture markers/witnesses identify only that fixture, not arbitrary windows
and not authority. Diagnostic booleans alone cannot qualify retention.

## Remembered consent

Default to persist_mode=0. Mode 2 requires separately reviewed, explicitly
authorised persistent consent. It can outlive a development grant. Never
automate chooser clicks or silently widen selection. Re-prompt when restoration
is unavailable, revoked, ambiguous or bound to another source.

`scripts/portal_consent_store.py` supplies private single-use custody, not
execution authority. Use a canonical private root with 0700 directories,
0600 regular single-link files and current ownership. Bind host, UID, project
and source. Hold its nonblocking lock across portal use. Claim retires the old
token before use; only a technically qualified capture may commit its returned
replacement. An interrupted attempt stays unresolved until explicit source
reselection/reset. Never log tokens or put them in source, reports or chat.
Local forgetting is not proof of portal revocation. Same-UID/kernel compromise
is outside this store's protection. No stored consent renews a live grant.

Before relying on a host route, independently verify exact still content,
crop/edges/source identity, moving frames, restart and user STOP; retain failures.
Do not promise a chooser-free workflow merely because one restoration passed.
