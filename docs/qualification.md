# Migration qualification and limits

This revision moves reusable capture and production procedures alongside the
existing presentation workflow. It is not a new recorder deployment. All five
capture helper implementations are unchanged extractions; private host details,
receipts, settings, assets and repository history are excluded.

On Linux x86_64, Python 3.14, the normal offline suite passes 64 tests, including
package closure/mutation checks and the 43 pure capture/consent/receiver tests.
Two additional optional GI/GStreamer synthetic native-buffer tests pass in the
selected local environment. These do not connect to a portal, screen, remote
host, microphone, camera, media provider or model. They do not prove other ABIs,
new-machine dependency provisioning or a portable capture runtime. Hosted CI
does not assume native typelibs; the optional tests remain separately runnable.
All three dependency manifests and nine rejection cases pass the separately
pinned marketplace checker. There are no downloaded Python test dependencies or
build artifacts to cache in the mandatory standard-library suite.

Managed SkillSpector 2.13.9 intake passes the existing risk, execution and
completeness gates for all three skills with complete declared coverage, no
suppressed findings, no scanner patches and no sandbox/network relaxation.
Video production and presentation report no findings. Capture retains one
MEDIUM LP3 finding at score 7/LOW: upstream recognises permissions/allowed-tools,
not the optional non-authorising capability-intent declaration. Its passive
recommendation therefore remains needs-review rather than a clean finding-free
result. Source review records explicit file/host-tool requirements and no
preapproved tools; bundled modules do not execute capture or shell commands.
Consent custody reads/writes only the caller's private selected state, subject
to its ownership/mode/link checks. An external host adapter still needs actual
authority, target checks, containment and lifecycle controls. The declaration is
not proof those host controls exist. No tool was preapproved to silence LP3.

Local review is honest self-review under the project's selected route, not
independent or Preloop approval. Required genuine current-head/current-base
packages CI and protected non-admin merging remain separate delivery gates.

Historical exact-window Cap failures and retired-recorder findings are not
relabeled as passes. Native/Xwayland/remote synthetic qualification from the
private source work is not general ordinary-application authority, multi-screen
support or new-host qualification. Real capture, provider operations, voices,
brand assets, editing/rendering implementations and publication require the
selected project's private inputs and applicable permissions/acceptance.

This migration does not switch private callers, publish a release or commission
the future headless harness. Later migration points own those steps and the
final concurrent-change review. Review source-bound evidence again when its
relevant source, dependency profile or platform changes.
