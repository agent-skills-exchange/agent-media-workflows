# Capability intent is not authority

The agent-skills-exchange-capability-intent metadata string is JSON with exactly
version: 1, grants: false and a requires mapping from capability names to scoped
requirements. It describes needed interfaces, not issued permissions, a permission
ceiling, tool preapproval or proof of host enforcement. No allowed-tools or MCP
permissions declaration is added to preapprove a tool.

File access belongs to the explicitly selected private consent/input/output
scope. Shell execution belongs only to a separately approved external host
adapter; the bundled helpers do not execute capture or decoder processes. A
static detector may classify argv planning as shell capability; that does not
make an argument planner an executor. Actual desktop/IPC/device and optional
tool dependencies still require independent host qualification and admission.

Keep identities, live grants, source bindings, tokens and machine configuration
private. Hosts must verify current authority, project/resource scope, expiry and
revocation before consequential work. Unknown metadata grants nothing. Loading
this skill or restoring a token never creates, expands or renews authority.
Static review compares detected requirements to intent; it cannot establish
that host controls enforce the declaration. Findings remain evidence, not grants.
