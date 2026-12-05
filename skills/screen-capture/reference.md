# Helper interfaces and limits

All helpers are optional building blocks for an explicitly selected host
adapter. No script is an installed recorder, authority verifier or capture
executor. Only private synthetic tests use fake consent and pixel data.

| Module | Interface | Boundary |
| --- | --- | --- |
| portal_capture_contract.py | selection_options, selected_window, crop_rgb_window, fixture_pixels, fixture_diagnostics | Pure negotiation/crop/fixture checks; fixtures are not general window identity. |
| portal_consent_store.py | ConsentStore.transaction; claim, commit_qualified, forget | Linux/POSIX private token custody; no portal client, authority grant, same-UID isolation or portal revocation. |
| x11_capture_contract.py | pixel_size, require_exact_cap_window, plan | Pure parsing/argv planning; no window ownership, process launch or lifecycle management. |
| remote_capture_contract.py | bind_receipt, verify_transfer | Supplied evidence checks; caller must authenticate source, hash and decode actual files. |
| gstreamer_crop.py | window_crop | Optional version-sensitive native metadata reader; caller owns referenced buffer and bounds validation. |

See [setup](setup.md), [Wayland](native-wayland.md), [X11](x11-window.md) and
[remote inputs](remote-capture.md). The contract in
[project-contract.json](project-contract.json) declares required recovery inputs.
Persistent consent is a separate approved choice; it never replaces current
capture authority. The package supplies no stored tokens or default private paths.

The normal offline suite needs standard-library Python on Linux/POSIX. Optional
native tests use synthetic GStreamer buffers/pipelines, never screen sources:
`python3 -B -I -m unittest discover -s tests/native -v` from the package root.
Missing GI/GStreamer dependencies leave that optional feature unqualified; do
not reinterpret a pure-suite pass as native metadata qualification.
