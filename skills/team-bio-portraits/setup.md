# Optional contact-sheet dependency

Guidance needs no Python package. Contact-sheet execution needs Python3.11+
and the separately provisioned Pillow12.1.1 distribution, MIT-CMU. The exact
upstream source artifact is in [the lock](pillow.lock.json); verify its SHA256
and any chosen build/wheel provenance, dependencies and licences through the
consuming host's approved installation route. This is not a floating install
command, permission to install or proof a local build matches that artifact.

The helper was tested with an already installed12.1.1 distribution using synthetic
images only. That does not attest its build provenance or qualify every decoder,
platform, font, real portrait or headless environment. Consumers must separately
qualify their selected build/runtime, including native codec dependencies.

Pass explicit pre-cropped square inputs and labels, positive tile size and a new
JPEG output in an existing authorised directory. The script corrects orientation,
resizes without changing aspect, wraps labels, and writes a new review image
without source EXIF/ICC/location metadata. It does not choose crops, identify
faces, generate padding, access a library or authorise file reads/writes. Its
file paths are host-selected, not sandboxed. Keep outputs private until approved.

Existing output files are rejected, including when output equals an input.
Malformed/nonsquare input fails before output creation. Encoding completes before
exclusive creation; a later storage error may leave an incomplete new file, never
a successful result. No automatic cleanup or permission to delete follows failure.
Pillow's decompression-bomb warnings/errors fail rather than raising its limits.

Optional local pixel checks, after approved dependency provisioning:

```text
python3 -B -I -m unittest discover -s tests/portraits -v
```

This separate suite uses synthetic images only; mandatory hosted CI remains
standard-library and does not install Pillow or contact an image service.
Whole-image visual review and rights/consent decisions remain necessary.
The sheet is a framing aid, not colour-managed print proof. RGB conversion and
profile stripping do not guarantee faithful rendering of wide-gamut/tagged
sources; qualify profile-aware conversion separately before colour-critical
delivery. Do not treat these synthetic tests as colour calibration.
