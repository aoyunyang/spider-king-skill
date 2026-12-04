# Workflow Overview

Use this file as the shortest end-to-end map for a pure-web reverse job. APK, native app, and mini-program primary reverse are out of scope for Spider King.

Phase numbers here match the Universal Reverse Loop in `SKILL.md`. Cross-cutting rules are not extra phases. The entry keeps the Phase 0-2 decisions. This file has one Phase 3, one Phase 4, and one Phase 5.

## Contents

- [Startup gate](#startup-gate)
- [Browser handoff checkpoints](#browser-handoff-checkpoints)
- [Phase 0: Fingerprint the target](#phase-0-fingerprint-the-target)
- [Phase 1: Prove the real request](#phase-1-prove-the-real-request)
- [Phase 2: Isolate the moving state](#phase-2-isolate-the-moving-state)
- [Phase 3: Locate the canonical mutation point](#phase-3-locate-the-canonical-mutation-point)
- [Phase 4: Rebuild offline](#phase-4-rebuild-offline)
- [Phase 5: Deliver](#phase-5-deliver)
- [Multi-stage settle rule](#multi-stage-settle-rule)
- [Stage fields checklist](#stage-fields-checklist)
- [Phase map for stage fields](#phase-map-for-stage-fields)

## Startup gate

Before deep work:

- declare `live-target`, `artifact-only`, or `continuation`
- check local tool sanity
- for web `live-target`, record the capability snapshot including attach and optional `silent_backend` (`available` or `absent`); confirm available browser tool families without opening the target in both; assign initial `TARGET_ACTIVE` to `chrome-devtools` by default, or to `js-reverse` alone when DP/initiator work is already required (do not launch a second Chrome; never record `launch` as `attach`)
- if `silent_backend=absent`, do not probe capture backends; after attach/js-reverse gaps, continue offline rebuild or lower the delivery shape
- APK/app/mini-program primary tasks are out of scope and must not invent the paired first-pass
- for `artifact-only`, start from the supplied files or captures and mark live acceptance as unproven; do not open dual-role browser ceremony
- for `continuation`, reuse the current gate and reopen only the evidence surfaces invalidated by the new input
- classify the target as `signer-gated`, `verifier-gated`, `decode-gated`, or `session-gated`
- state the smallest acceptable browser-free delivery shape
- distinguish "browser-free now" from "runtime-free goal" when an embedded host is being considered
- if the next move would widen the runtime, patch surface, or transport profile, read `references/escalation-ladder-playbook.md` first
- before implementing an ambiguous or authority-widening `compact-replay` or `collector`, record the conditional implementation brief from `references/provider-work-order.md`; do not impose it on bounded `evidence`, `local-proof`, or explicit no-write analysis

## Browser handoff checkpoints

- capture a clean baseline first: `chrome-devtools` unless DP/initiator work is already required, in which case `js-reverse` owns both roles on one host
- before activating a different debugger-trace family or silent-value engine capture, save the baseline evidence and apply the handoff gate in `references/tool-playbook.md`; if `js-reverse` already owns baseline, attach/select the current page and do not open `chrome-devtools`
- debugger-trace means: default `js-reverse` when attach exists; use `silent-value-capture` immediately on upgrade triggers, or when attach is missing but a backend is available (`references/silent-value-capture-playbook.md`)
- mark the prior family `PARKED`; use `RETAINED_EXCEPTION` instead when cleanup would destroy the only unreplayable session or verifier state
- when returning to a Chrome-owned baseline that is not the current DP host, park `js-reverse` first and reacquire or restore that Chrome evidence state explicitly
- use `CLOSED` only after the installed tool confirms termination

## Phase 0: Fingerprint the target

Before touching code, classify the target:

- decoy endpoint vs real endpoint
- wrapper rewrite vs visible param
- patched helper vs standard helper
- signer-gated vs verifier-gated vs decode-gated vs session-gated
- session-bound vs anonymous
- bootstrap asset vs direct data API
- one-page exception vs whole-flow exception
- clean-baseline-first vs trace-first vs decode-first vs transcript-first
- JSVMP or heavy obfuscation vs normal packed bundle


Also, before broad hooks, distinguish decoy from real endpoint, transport from application gate, visible param from wrapper rewrite, bootstrap from data API, a single request from a stateful transcript, and HTML placeholder zeros from list-XHR data, dummy HTTP siblings from WebSocket or text channels, chrome-devtools HTTP logs from WebSocket frames, and non-JSON WebSocket prefix frames from business JSON.
Identify plain JSON, GraphQL, WebSocket, protobuf, binary envelope, encrypted response, glyph mapping, CSS-in-HTML sprite or offset glyphs, JSVMP, or host-bound runtime early. Prefer protobuf `serializeBinary` / wasm `encode` over opcodes; capture binary as hex, not UTF-8 dumps.
Choose the smallest next proof, not the largest bundle dump.
## Phase 1: Prove the real request

- capture the request that returns useful data
- record its initiator
- record exact query, body, headers, cookies, and response shape
- store fresh captures in a task-local cache separate from stable helper code or user-maintained fixtures

## Phase 2: Isolate the moving state

Before closing this phase, answer the static analysis six questions in `references/minimal-verifiable-facts-playbook.md` (scope, dynamic factors, response side, runtime codegen, precursors, chain rewrite). If interceptors or VMs appear, also classify signer entry and apply exit-first analysis from `references/jsvmp-analysis-playbook.md`.

Treat each moving part separately:

- timestamp
- random fragment
- rotating cookie
- response-side refresh tuple or challenge subcode payload
- transport wrapper field
- page-specific header
- session contract
- bootstrap output
- cookie provenance

When business replay fails against a browser success packet, recover the request contract with `references/session-contract-playbook.md` before deepening signer work. Keep one baseline pure (`references/env-diff-playbook.md`).


Entry field catalog, used only when a moving part is still unnamed:

- Classify every changing part: timestamp, nonce, signed query or body, rotating header or cookie, wrapper field, operation name, cursor, bootstrap artifact, decode key, glyph map, session secret, profile baseline, sparse delta, counter, heartbeat, elapsed-time dependency, media key, page exception, account state, or host semantic.
- Also classify helper lifetime, VM/context identity, module instances, closures, caches, queues, lazy initialization, and call-order markers when the same local runtime serves more than one request or step. Explicit counter or cookie replay does not prove continuity.
- For an export or signed open-platform API, bucket fields into business, static app, server-issued, and per-request dynamic classes before designing regeneration. Independently label source class (`fixed` / `plaintext` / `local-algorithm` / `server-issued` / `risk-interactive`) and ownership class (`python-owned` / `host-owned` / `server-owned`). Never treat source as ownership.
- Prove cookie provenance and distinguish server-issued artifacts from locally minted filler. Page text about session participation is a hypothesis until wire behavior confirms it. When login is only the first gate, validate tenant, role, and data-range with a final identity reread before export. See `references/multi-context-session-playbook.md`. Keep the stored jar separate from the authoritative outbound Cookie header. On a host:port origin, jar set(domain=host) can drop Cookie; send the explicit header.
## Phase 3: Locate the canonical mutation point

Trace in this order:

1. transport wrappers, interceptors, `beforeSend`, fetch, Ajax, XHR, worker, or message boundaries; freeze the wire: an empty `beforeSend` IIFE is not a signer
2. bootstrap scripts and inline payloads
3. exposed helpers and returned child objects
4. WASM exports or inner serializer, packer, signer, or decoder primitives
5. server-returned challenges and response-side refresh fields
6. frame serializers, protobuf parsers, handshake transcripts, and key schedules

The canonical mutation point is where the wire-shaped payload actually changes, not where business code creates a placeholder.

When a named digest or named AES/GCM/WASM export is present, prove it on fixed inputs and freeze frame, packed-key layout, and inner-field PRNG before trusting a standard library. Prefer environment-selected digest constants and the browser branch over UI or function names; route to `references/crypto-patterns.md`. When ALU traces show `0x9E3779B9` or a VM packs 4-character little-endian blocks, route to the same file.

## Phase 4: Rebuild offline

Choose the cheapest valid path:

1. pure Python
2. Python plus tiny JS helper
3. Python plus tiny WASM helper
4. Python plus local bootstrap executor

For verifier-gated or challenge-bootstrap targets, do not widen host patching or runtime-removal work until one fresh single-page live replay succeeds on one session chain.
When the same business route first returns a machine challenge and then succeeds after local refresh, keep that fail -> refresh -> success loop on the same session chain and prove it before searching for alternate endpoints.
When captured target code, HTML, or runtime blobs are volatile, generate temporary local runners from the fresh cache instead of overwriting stable scaffolding by default.

- Multi-surface verifier rejects after mint-shaped tokens: ablate morph/state-chain first, fill day-card + kill-switches K1-K8, and treat gold-similarity as false progress (`references/verifier-morph-and-state-chain-playbook.md`).
- Same-family solved skeleton present: migrate host/path/state-chain first (`references/case-reuse-playbook.md`); do not reopen a behavior-wall mainline.
- Climb one rung at a time: fixed-input parity, narrow boundary observation, pure local reproduction, narrow host bootstrap, then evidence-backed host-surface patching. When stage counts differ from the browser path, follow the multi-stage settle rule in `references/workflow-overview.md` before algorithm rewrites. Inside a rung, patch only the `first_divergence` minimal unit from `references/reproducible-evidence-playbook.md`, and revalidate evidence freshness on continuation.
- For recorded-runtime divergence, validate the replay comparator before trusting its prefix; if monitored inputs match but output differs, trace one consumed field with `references/runtime-differential-proof-playbook.md`. This is conditional local proof, not a mandatory VM audit or live gate.
- For repeated helper calls, run the minimal continuity matrix in `references/runtime-state-continuity-playbook.md` before adding browser APIs: one persistent world, one fresh world, and one explicit-state ablation with other inputs held constant where possible. HTTP calendar/session remint is not that matrix; route it to session-contract / challenge-state-envelope.
- Before escalating, record the last proved artifact, exact blind spot, why the next rung is smallest, and how browser-free delivery remains intact.
- Read `references/escalation-ladder-playbook.md` before widening runtime, patch surface, or transport profile.
- When transport evidence proves that the closest maintained backend cannot express the admitted browser profile, read `references/native-transport-profile-playbook.md` before building a route-local native adapter.
- When an opaque staged artifact still depends on captured runtime inputs, read `references/opaque-runtime-profile-playbook.md`; preserve one atomic run, port stage by stage, and distinguish algorithmic generation from snapshot-driven generation or pool replay. Nondeterministic feeds (`Math.random` / `Date.now` / canvas / audio) are session-bound; never run a new-session script against an old feed.
- Preserve exact serialization, field slot, framing, JSONP callback, delimiter, compression, cipher, and decode order.
- When porting JS digests to Python, validate uint32 truncation, `ROTL` edge cases, and per-byte packing masks on a frozen preimage before live replay.
- For string-table-heavy bundles, begin with the non-executing `references/profiles/static-ast/index.md` detector and conservative rewrite, then recover the decoder offline with a two-pass rewrite before deep beautify work; see `references/obfuscation-guide.md` and `references/offline-inline-deob-playbook.md`.
- Regenerate request-shaped artifacts inside the request loop when page, keyword, body, referer, timestamp, or session state can change them.
- If persistent-world and fresh-world behavior differ, keep the narrow local helper alive for the proved sequence and record initialization, lifetime, reset, timeout, cleanup, and runtime version; if the persistent world self-invalidates after the first encrypt, isolate or port that encrypt instead of paging with the burned instance; do not treat a per-call subprocess as a neutral implementation detail.

## Phase 5: Deliver

This is the only Phase 5 procedure.

### Delivery packaging

- protocol-only collector or compact replay with no browser automation on the final path
- one compact protocol handoff from `references/report-templates.md` as the canonical rerun and audit summary; do not duplicate the same facts across extra project documents
- saved samples, redacted reports, and `analysis/proof_manifest.json` when writes are authorized
- clear notes about headers, cookies, residual risk, and browser-free status
- when the family is likely to recur, preserve 5 to 15 minimal verifiable facts via `references/minimal-verifiable-facts-playbook.md`

### Prove repeatability

- Verify helpers and decoders against fixed-input or fixed-payload vectors.
- Prove one fresh single-page replay on one session chain before scaling or shrinking runtimes.
- Require repeated live replay at least two to three times (verifier gates: 10-20 when claiming stability on hard-gate metric); helper load success or mint-shaped tokens are not acceptance.
- For verifier-gated flows with fingerprint/device companions, read `references/device-trust-sidecar-playbook.md` and name delivery level L0-L3; local SDK runtime patching is `references/local-sdk-env-patch-playbook.md`.
- For verifier-gated flows, prove required sidecars, same-world shared-state, one protocol profile, actual request timing, final verifier semantics, and the first downstream consumer on one complete round. Keep the hard order above; record an ablation matrix and a local error-semantic map before scaling retries.
- For verifier-gated flows, prove positive-sample hygiene: clean success samples outrank contaminated automation failures. Environment risk (exit IP, automation marks, consecutive failures) is a separate failure surface from track quality; classify with `references/failure-surface-taxonomy.md` and isolate layers with `references/positive-sample-ablation-playbook.md` when local replay disagrees with a clean success sample.
- Prove the next page or cursor, route pivots, refresh behavior, field completeness, and relevant permission boundaries.
- For async exports, prove create with a pre-create task-id snapshot plus condition match, isolate the polled task, and block persistence when downloaded columns are thinner than requested fields; see `references/async-export-job-playbook.md`.
- Save raw samples early and fail loudly on unexpected response shapes.

### Implementation contract detail

- Keep one runnable entry plus the proved helper until a second proved concern exists. Only then split client, settings, bootstrap, headers and cookies, sign, envelope, decode, extraction, storage, or tests. Do not add config or concurrency the current gate does not require.
- Bind one task project before writing and keep dynamic evidence under `js_reverse_cache/tasks/<task-id>/`; do not use OS temp, Desktop drop folders, the skill directory, or hidden browser profiles as primary storage.
- Keep stable scaffolding separate from volatile captures and generated runtime blobs.
- Catalog server-issued and locally computed state separately.
- Keep bootstrap-heavy acquisition and replay on one session chain until reuse is proven.
- Keep one baseline pure across UA/Client-Hints, cookies/storage, fingerprint surfaces, and transport/exit; see `references/env-diff-playbook.md`. Distinguish a Chrome page-world replica from a local DOM host. Score host-fidelity L0-L4 (native count / sequence LCS / value feed / protocol param-set / eval sha256). device-trust L0-L3 and smoke L1-L4 are different scales; name the scale with every level. Canvas or navigator JS shims cannot be probe-counted. Do not feed foreign fingerprint caches into the run path (`references/environment-patch-playbook.md`).
- Treat wire egress as authoritative when it differs from intermediate getters, callbacks, or cookie jars.
- Test transport admission separately when traffic dies before application semantics.
- Keep deterministic proof mode separate from live-generation mode.
- Keep every final helper self-contained and free of runtime-backed predecessor imports.
- When a final helper is stateful, make its lifecycle explicit and test both continuity and intentional reset; Python still owns live HTTP and the helper must not become a browser substitute.
- Reuse existing solved helpers only through `references/case-reuse-playbook.md`: match by exact scope or multiple independent signals, run fixed vectors first, and never promote copied secrets or historical notes as current proof.
## Multi-stage settle rule

Cross-cutting rule for Phase 2-5. Not a separate phase number.

When the browser path shows multiple ordered bootstrap or sensor-like posts and the local path emits fewer stages:

1. diff stage count, timing, body size/framing sequence, and cookie/header transitions first
2. prefer lifecycle fixes (timers, promises, input settle, event-loop drain) before rewriting algorithms
3. keep all stages on one fresh session chain before the business request
4. mark a missing stage "non-gating for the current route" only after repeated independent business successes; keep the branch and evidence because policy can rotate

## Stage fields checklist

Carry only fields the current stage proved. Do not invent later-stage certainty.

### Observe / Capture fields

- `target_url`, `target_method`, query/body shape
- `target_fields`
- `suspect_scripts`
- `entry_candidates` or confirmed `entry_function`
- `entry_script_url` and local source path when saved
- `sample_input` / `sample_output` or wire pair ids
- `env_reads` observed so far
- injection timing and observer-effect notes

### Rebuild / Patch fields

- `undefined_paths` or missing host surfaces
- `first_divergence`: path, expected, actual
- `loaded_modules` or init order when relevant
- baseline id and session identity
- trigger order that reaches the mutation point

### Consolidate / Port fields

- fixed fixture input/output hashes
- stable sign/cookie/token shape without raw secrets
- request contract and serialization rules
- refresh policy and per-request regeneration rules
- server validation result and residual risks

Missing stage fields means the stage is not complete enough to escalate ownership.

## Phase map for stage fields

Use one vocabulary when reporting:

| Field bundle | Universal Reverse Loop phases |
|---|---|
| Observe / Capture fields | Phase 0-2, and Phase 3 once the mutation point is found |
| Rebuild / Patch fields | Phase 3-4 |
| Consolidate / Port fields | Phase 5: Deliver (prove + package) and delivery gate |

Do not use Observe/Port labels as a second phase numbering system.
