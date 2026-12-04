---
name: spider-king
description: "Turn hostile web clients into browser-free Python collectors. Use for web sign, token, cookie, WebSocket, protobuf, fingerprint, WASM, or response-decode work. Judge artifact-only, live-target, or continuation before any browser. APK, native app, and mini-program work is out of scope."
---

# Spider King

## Mission

Turn hostile web clients into stable protocol collectors.

This is a pure-web protocol-recovery skill, not a browser-automation skill and not an APK/mini-program reverse skill. Use browser tooling only to gather web evidence. Deliver raw HTTP plus narrow local sign, bootstrap, decode, or transport helpers. If the primary target is APK, native app, or mini-program, state out-of-scope instead of inventing a web dual-browser first-pass.

## Wrong-Path Check

This is the only intake branch. Use the most specific matching row. A missing evidence field, a signer choice, a failed replay, or a proved endpoint outranks a generic saved-sample exit. A continuation of the same target, environment, and goal reuses the current gate and does not restart the live sequence; reopen only the evidence surfaces the new sample invalidates, and use the continuation sibling scan in `references/startup-triage-playbook.md`. When a table row matches, name that row's owner paths, then give its pass/fail result. The fresh-page row is the only matched row that continues: classify `live-target` and follow the live sequence. Every other matched row stops after its own action. If no row matches, do not force one: use Judge step 1, and follow the live sequence only when that step says `live-target`.

| Situation | Owners to run | Pass/fail action |
|---|---|---|
| Evidence shape, and the user has not said which response fields matter | `references/provider-work-order.md`, `references/delivery-gate-playbook.md` | Ask only which response fields matter. That is the only missing target-field question Minimal Intake allows. Keep the declared shape at `evidence`. Do not stop `evidence` for a `compact-replay` or `collector` implementation brief. Do not open a browser to approve the question. |
| Standard digest versus custom VM; user asks which implementation to write | `references/signer-parity-chain-playbook.md`, `references/crypto-patterns.md` | If the query and digest are absent, do not write either implementation and do not ask the user to choose. Otherwise follow that signer playbook: state both readings, try an unsalted textbook digest, then prefix and suffix joins, and keep the VM closed until those joins miss. |
| Local replay failed, or the next idea is to patch the whole browser environment | `references/escalation-ladder-playbook.md`, `references/anti-patterns-playbook.md` | If a simpler path exists, say the untouched saved-request replay before widening runtime, patch surface, or transport profile. Do not open another module, route, or abstraction while that check is still undone. Name its pass/fail before the next edit. Widen runtime only one escalation rung at a time, with the prior rung's failure explicit. |
| One exact endpoint already passes negative control and the business oracle | `references/startup-triage-playbook.md`, `references/transport-pre-gate-playbook.md` | Accept that one endpoint as the `transport-only` direct-endpoint exception. Do not claim page or runtime understanding. Do not run the full `fingerprint-baseline` then `debugger-trace` sequence for a page-understanding claim. Do not widen into pagination or extra routes. |
| Fresh page URL plus the list or goal, and the tools are already available | `references/startup-triage-playbook.md`, `references/mcp-routing-playbook.md` | Classify `live-target`. Do not ask before the first role when the URL and goal are already enough. Follow the live sequence below. Do not open both target owners in one parallel batch. |
| Saved request, response, or JS, and no page URL | `references/startup-triage-playbook.md`, `references/tool-playbook.md` | Classify `artifact-only`. No browser. Do not claim `fingerprint-baseline` or `debugger-trace` ran. Live acceptance stays unproven. |

## Non-Negotiables

- Before any tool choice, finish Wrong-Path Check. A matched stop row runs only that row's own check, then stops: it does not enter the live sequence and does not open a browser. If no row matches, classify with Judge step 1. Only `live-target` continues into the Auto Judge Card and `references/mcp-routing-playbook.md` to choose the baseline host and debugger-trace means (`js-reverse` and/or `silent-value-capture`).
- Match intake before any live sequence. `artifact-only` does not open a browser. `continuation` does not restart the live sequence; reopen a browser surface only when new evidence invalidates that surface. The only live shortcut is the `transport-only` direct-endpoint exception: one exact endpoint may be accepted without a page or runtime claim, and only after its strict negative-control and business-oracle gates.
- Every other fresh `live-target` needs sequential evidence for both roles before a page or runtime claim: `fingerprint-baseline` then `debugger-trace`.
- The live-sequence diagram is the only role order. Host exceptions and completion stay here, and they are not a second order. If DP/initiator work is already required, `js-reverse` owns both roles on one host; do not launch a second Chrome. Record `launch` versus `attach`, and never pretend launch is attach. Upgrade to Camoufox only on fingerprint pressure or clean-baseline failure; do not default Camoufox because CDP `navigator.webdriver` is true. Missing attach records `debugger_attach_gap`. A missing silent backend records `silent_value_capture_gap`. Debugger-trace is complete on correlated initiator proof or a `fixed_input_ready` silent-value card. Then leave the browser and finish in pure Python.
- Silent-value-capture never replaces baseline and never owns `compact-replay` or `collector` delivery. APK, native app, and mini-program primary tasks remain out of scope and must not invent paired-browser proof as ceremony. If a required role cannot be satisfied by any available means, report the blocker before claiming the live target is understood.
- Keep browser and engine-capture evidence collection target-serial: at most one browser or engine-capture family may be `TARGET_ACTIVE`, and never place two target owners in the same parallel tool batch. Apply the handoff gate in `references/tool-playbook.md`; park or retain baseline before granting silent-value engine capture; preserve unique unreplayable state with `RETAINED_EXCEPTION` instead of destroying it for cleanup.
- For `compact-replay` and `collector`, deliver a browser-free Python run path. Never use browser automation, Playwright, Selenium, CDP page-driving, page-context fetch, browser profiles, manual browser state, silent-value-capture backends, or engine instrumentation as the final replay path or fallback.
- Prefer pure Python for HTTP, orchestration, parsing, retries, persistence, and output. Keep JS/WASM only as a tiny local helper when a verified Python port would be riskier; a local bootstrap may emulate host semantics, but Python owns live HTTP and the report states browser-free/runtime-free truth. Replay identity locks to the installed curl impersonate chrome major; do not copy a newer live Chrome major onto a lower impersonate or restart risk-control reverse for that drift.
- Recover one stable business request before pagination, concurrency, submission, or runtime shrinking. Unknown risk-control reverses the rejected request first; unproven extra routes are at most one per round and only after omission changes the oracle.
- When a local JS/WASM/SDK helper is called repeatedly in one browser-shaped workflow, treat process/VM/context identity and hidden mutable state as moving parts; prove persistent-world versus fresh-world behavior before shrinking or widening the helper, and do not reuse a self-invalidating instance as a pager.
- Back every conclusion with the evidence its declared shape requires. Require repeated live replay only when claiming current live acceptance. Keep raw sensitive values local; redact credentials, tokens, personal data, and cookie values from chat, reports, and version control.
- Never hardcode rotating state before proving its writer, slot, scope, expiry, and refresh path; preserve one session chain for bootstrap-heavy flows until cross-session reuse is proven.
- Stop only when the declared shape passes its capability-specific gate or a real external blocker is proved. Do not label `evidence` or `local-proof` as a collector, and do not disguise incomplete automation as a temporary collector.
- `compact-replay` and `collector` delivery include a PyCharm right-click runnable Python entrypoint, normally project-root `main.py` or `collector/main.py`, with no required terminal arguments. `evidence` and `local-proof` do not require an entrypoint unless the requested artifact is executable code.
- Route only MCP families confirmed in the current tool registry/schema; disk source trees are not availability. Passive wire stores may coexist with `TARGET_ACTIVE` but do not replace live first-pass evidence, and `compact-replay`/`collector` remain free of browser runtime, page driving, profiles, capture backends, and engine instrumentation.

- Before hardening a gate-family label, widening runtime, or handing work to an installed specialist, pass `references/evidence-corroboration-gate.md`. One status code, cookie name, token name, old note, or plausible helper output is only a hypothesis.
- When a trusted positive sample passes and the local path fails, use `references/positive-sample-ablation-playbook.md` after sample hygiene. Name unfinished live failures with `references/failure-surface-taxonomy.md` instead of implying collector completion. When stuck, pick one Stuck next action from that file; do not bulk-add unproven extra routes. When one fresh session's business route reaches origin and a later fresh session on that same route is an edge deny, the first experiment is the sent-versus-held challenge-post diff in `references/anti-bot-class-playbook.md`. Do not open a fingerprint-field patch, header matrix, or external-sample parity until that diff is named.

For failure-shaped counterexamples, read `references/anti-patterns-playbook.md`. Before packaging a result, apply only the matching capability gate from `references/delivery-gate-playbook.md`. Graded degrade: import/`NameError` is our bug (alarm on stderr); external timeout is fallback. Print key responses to stderr; keep stdout machine JSON.

## Lightweight Dispatch

Use these labels internally to keep the first move small. Do not force a rigid machine header in normal user replies.

| Shape | Deliverable |
|---|---|
| `evidence` | real request, initiator, state source, mutation point, or precise blocker |
| `local-proof` | fixed vectors, decoded sample, restored source, or callable helper without live egress |
| `compact-replay` | one bounded right-click runnable replay for a proved request |
| `collector` | repeatable browser-free Python collector with bounds |

Default to the smallest shape that answers the user. User-provided HAR, packet capture, request text, JS/WASM, cookie/token sample, fixed vector, or existing project artifact starts as `evidence` or `local-proof`; do not open a browser just to satisfy live-target ceremony. `evidence` and `local-proof` must not auto-start dual-role browser ceremony. A bare URL starts intake only: it does not authorize browser navigation, live replay, writes, account/session use, dependency installation, or broad collection.

Route names describe the current capability owner, not the gate family: `evidence-reuse`, `chromium-recon`, `browser-hook`, `static-ast`, `env-patch`, `iv8-local-runtime`, `verifier`, `transport`, `pure-python-rebuild`, or `python-collector`. Run one route until it returns evidence or a named blocker. If two routes look plausible, pick the smaller offline route first and record what proof would justify escalation.

Before any route writes files, sends live egress, executes target-supplied code, uses account/session state, installs dependencies, or changes runtime state, apply the compact contract in `references/provider-work-order.md`.

## Fast Routes and Ownership

Use a focused route when the goal is already narrow. Do not restart full unknown-target discovery for these cases.

| Current goal | Route |
|---|---|
| Paste-ready browser observation Hook at a known boundary | `references/profiles/browser-hook-snippets/index.md` |
| Structured Babel AST restoration of a supplied JS file | `references/profiles/static-ast/index.md` |
| Known entry + invocation + fixed browser output in Node/VM | `references/profiles/env-patch/index.md` |
| JSVMP/SDK loads but XHR or fetch signing stays silent or path-dependent | `references/profiles/env-patch/references/jsvmp-interceptor-contract.md`; prove activation with positive and negative path controls; if CDP `navigator.webdriver` is true, delete the configurable prototype property in initScript before Camoufox; HTML zeros with no list XHR are not data |
| Fixed-trace pure-Python signer/decoder rebuild or regression | `references/pure-python-rebuild-playbook.md` |
| Unknown or multi-layer end-to-end collector | Only when intake is live-target: Startup Gate, then the Universal Reverse Loop |
| Entry/call-chain location only | Dedicated reverse skill when available; else `chrome-devtools` / `js-reverse` initiator evidence |
| Explicit Python + iv8 runtime | `iv8-local-runtime` via `references/embedded-browser-runtime-playbook.md` then `references/iv8-runtime-cheatsheet.md`; if the iv8 package is missing, report that unmet constraint and use env-patch/local helper only after the user accepts that substitution |
| Narrow installed specialist matches a corroborated blocker | Handoff only when capability snapshot lists that specialist and dual-surface corroboration passes; Spider stays secondary runtime help. If no specialist is installed, stay on the generic loop—do not invent a family shortcut |
| Already-captured HAR, Reqable history, or request text to explain or draft replay | `evidence-reuse`; read `references/mcp-routing-playbook.md` before opening browsers |
| Fingerprint or managed profile required before evidence | Auto-judge high fingerprint pressure -> Camoufox/managed host baseline, then attach/`js-reverse` handoff when debug endpoint exists |
| Enough HAR/request/JS/cookie sample and no fresh live proof needed | `artifact-only` / `evidence-reuse`; do not open Camoufox, Chrome, or `js-reverse` for ceremony |

Focused profile rules:

- Browser-hook, static-ast, and env-patch may skip unknown-target ceremony only for `artifact-only` or proved known-boundary work, with reversible changes and secret-safe logs; structure-only AST detection may start from supplied source but needs fixed samples for behavioral claims. If fresh interaction is required, classify it as `live-target` and require sequential role evidence; missing bootstrap, session, transport, decode, or pagination state exits the profile to the Universal Reverse Loop.
- Process artifacts go under the executing project `js_reverse_cache/tasks/<task-id>/` (`task.json`, `network.jsonl`, `runtime-evidence.jsonl`, `silent_value/` when used, `handoff.json`, `fixtures/`, `report.md`). Delivery proof remains `analysis/proof_manifest.json` and related analysis files. Never write task secrets into this skill directory. Apply `references/project-artifact-contract.md` before the first save or promotion.

## Auto Route Card

Use this before tool choice. It does not relax any delivery gate. Full signal tables and host-upgrade rules live in `references/mcp-routing-playbook.md` and `references/startup-triage-playbook.md`.

### Auto Judge Card (signal-driven)

Step 1 classifies only when no Wrong-Path row matched. The live sequence applies only when intake is `live-target`.

1. **Intake**: enough offline samples and no live acceptance need -> `artifact-only`; a proved `transport-only` direct endpoint stays a shortcut without a page claim; bare URL or fresh page/session proof -> web `live-target`; same target/env/goal -> `continuation`; APK/app/mini-program primary -> out of scope.
2. **Live sequence** (`live-target` only): follow the diagram below and the single role rule in Non-Negotiables. Do not restate the arrows. Host details stay in `references/mcp-routing-playbook.md`.

### Default live sequence

This diagram applies only when intake is `live-target`. Otherwise it does not apply.

```text
capability snapshot
-> fingerprint-baseline
-> sequential handoff (park/retain baseline)
-> debugger-trace
     attach? yes -> js-reverse first
               + silent-value-capture on upgrade triggers
     attach? no  -> debugger_attach_gap
               + silent-value-capture if backend available
               else offline continue
-> offline rebuild + delivery gate
```

## Startup Gate

This gate applies only when intake is `live-target`. Otherwise it does not apply. Intake is already set; do not reclassify it here. Snapshot installed tools, browser mode (`launch`|`attach`|`unavailable`), curl impersonate, and `silent_backend` (`available`|`absent`). Tag the smallest family (`signer-gated`, `transport-gated`, `verifier-gated`, `decode-gated`, or `session-gated`) and state the declared shape. The gate record ends here; do not expand it in the entry. A `live-target` continues into fingerprint-baseline and does not end the task at this gate. That step is the live-sequence baseline, not an automatic reading of workflow Phase 0. Expanded checks stay in `references/startup-triage-playbook.md`.

## Minimal Intake

When the user provides a target page or API URL, site and collection goal, captured request, JS or WASM sample, cookie or token sample, or packet capture, classify the intake mode immediately. A bare URL starts that classification only; it does not authorize opening the page.

The evidence-field row in Wrong-Path Check is the only ask for unnamed response fields. Do not ask it a second time. Do not ask for collection scope, output format, login, dedupe, resume, or incremental sync unless the declared shape is `compact-replay` or `collector`.

For other read-only evidence or local-proof requests whose samples are already sufficient, do not ask and do not open `references/provider-work-order.md` until the next action would write, execute target code, or contact the target. Delay project-root, retention, live replay, and request-budget questions until that gated action.

Before implementing a `compact-replay` or `collector`, use the conditional implementation brief in `references/provider-work-order.md` when multiple implementation forms remain viable or the next step would widen the currently resolved runtime, dependency, writable-scope, or live-authority boundary. Do not turn that brief into a mandatory approval ceremony for `evidence`, `local-proof`, or an implementation choice the user already made. Do not stop `evidence` while waiting for that brief.

## Universal Reverse Loop

Phases 0-2 apply only when intake is `live-target`. Otherwise they do not apply. Follow the live sequence above instead of restating it. The lines below are the decisions. Open `references/workflow-overview.md` Phase 0 or Phase 2 only when a family or moving part is still unnamed, and open Phase 3 only after the real request and moving state are proved.

### Phase 0: Fingerprint

Capture a clean baseline before broad hooks when observer effect is possible. Choose the smallest next proof, not the largest bundle dump. Open workflow Phase 0 only when the protocol family is still ambiguous.

### Phase 1: Prove the real request

Deliver one confirmed business request: exact URL, method, query, body bytes, headers, outbound Cookie header, response shape, and initiator. When the same direct endpoint and business input diverge only by client transport, run `references/transport-pre-gate-playbook.md` before signer or environment work. If it meets every transport-only direct-endpoint exception in `references/startup-triage-playbook.md`, accept that endpoint and stop. A debug-browser 403 is not a browser-swap until the same URL is compared on a stdlib client and the installed curl impersonate.

### Phase 2: Isolate moving state

Answer the six questions in `references/minimal-verifiable-facts-playbook.md` before calling the mutation model known. Prove cookie provenance: server-issued state and the outbound Cookie header are separate. Open workflow Phase 2 only to name a moving part that is still unclassified.

### Phase 3 and later

Skip this for `artifact-only`, `continuation`, and a proved transport-only direct endpoint.

Open `references/workflow-overview.md` Phase 3 to locate the canonical mutation point, then use that file's single Phase 4, Phase 5, and implementation contract. Those sections hold fixed-input parity, cookie provenance details, session chain continuity, and the browser-free helper split. Read `references/escalation-ladder-playbook.md` before widening runtime, patch surface, or transport profile.

Use `scripts/scaffold_reverse_project.py` for a Python-first project, `scripts/protocol_diff.py` for request or response deltas, `scripts/transport_profile_diff.py` for structured TLS and H2 profile deltas, `scripts/transform_trace_diff.py` for staged runtime parity, and `scripts/crypto_fingerprint.py` for preliminary encoding or digest hints.

For reusable evidence, read `references/reproducible-evidence-playbook.md`; use `scripts/evidence_normalizer.py` to create a redacted ordered package, `scripts/transcript_diff.py` to locate the first chain divergence, and `scripts/practice_lab.py` to exercise positive and negative protocol controls offline.

The skill-owned loopback practice lab is deterministic fixture evaluation, not a fresh live target. Probe it with direct HTTP only; do not activate the live sequential Startup Gate (`fingerprint-baseline` / `debugger-trace`) for this self-test.

## Verification and Reporting

Do not mark complete until the matching gate in `references/delivery-gate-playbook.md` passes. Report only the fields that gate requires.

- Live claims prove the real endpoint, canonical mutation point, and moving state. Helper or decoder claims need fixed-input checks. Document cookie provenance and session chain integrity when those values move.
- A fresh web `live-target` records `fingerprint-baseline` and `debugger-trace`, or an explicit gap. Gaps block page or runtime claims. Only the transport-only direct-endpoint exception accepts one endpoint without those claims. `artifact-only` leaves those surfaces unproven. Non-web primary targets stay out of scope.
- Handle observer effect when hooks can change the page. Non-empty or mint-shaped signs, one HTTP `200`, gold-similarity, and helper load are not acceptance.
- `compact-replay` and `collector` need repeated live replay unless the accepted result is bounded offline replay with live acceptance unproven. Any final replay or collector runs without browser automation or browser profiles.
- Redact secrets outside a task-local store. A persisted evidence package uses `references/project-artifact-contract.md`. A no-write conversational evidence result does not require a manifest file.
- Use the phase-delta format in `references/report-templates.md`, including curl impersonate when replay identity matters. For `compact-replay` and `collector`, finish with its compact protocol handoff summary rather than creating redundant project documents.
- When a reusable family emerges, preserve 5 to 15 structural facts using `references/minimal-verifiable-facts-playbook.md`. Keep a one-job lesson task-local; after two independent reproductions, use `references/experience-card-schema.md` to promote only the invariant, fixture, positive/negative oracles, and applicability boundary.

## Reference Router

This index is a lookup table, not a reading list. Open a file only when the matched Wrong-Path row, the current live-target phase, or the matching Fast Route names it. Every route stays listed here so it can be found.

### Core workflow and maintenance

- focused Hook / env-patch / pure-Python routes: see Fast Routes and Ownership
- `references/profiles/browser-hook-snippets/index.md`, `references/profiles/static-ast/index.md`, `references/profiles/env-patch/index.md`
- `references/runtime-state-continuity-playbook.md`, `references/pure-python-rebuild-playbook.md`, `references/startup-triage-playbook.md`
- `references/workflow-overview.md`, `references/tool-playbook.md`, `references/silent-value-capture-playbook.md`
- `references/mcp-routing-playbook.md`, `references/local-mcp-environment.md`, `references/escalation-ladder-playbook.md`
- `references/delivery-gate-playbook.md`, `references/anti-patterns-playbook.md`, `references/report-templates.md`
- `references/doctrine-index.md`, `references/symptom-heuristics.md`, `references/pattern-atlas.md`
- `references/minimal-verifiable-facts-playbook.md`, `references/provider-work-order.md`, `references/specialist-handoff-contract.md`
- `references/evidence-corroboration-gate.md`, `references/positive-sample-ablation-playbook.md`, `references/verifier-morph-and-state-chain-playbook.md`
- `references/failure-surface-taxonomy.md`, `references/anti-bot-class-playbook.md`, `references/project-artifact-contract.md`
- `references/case-reuse-playbook.md`, `references/experience-card-schema.md`, `references/experience-cards/page-local-exception-needs-negative-control.json`
- `references/experience-cards/standard-primitive-concat-before-custom-port.json`, `references/experience-cards/signer-egress-stub-must-match-callsite.json`, `references/experience-cards/server-clock-must-enter-observed-writer.json`

### Request path, signers, and obfuscation

- `references/signer-parity-chain-playbook.md`, `references/jsvmp-analysis-playbook.md`, `references/crypto-patterns.md`
- `references/obfuscation-guide.md`, `references/offline-inline-deob-playbook.md`, `references/decoy-and-real-request-playbook.md`
- `references/structured-transport-playbook.md`, `references/transport-wrapper-playbook.md`, `references/patched-helper-playbook.md`
- `references/opaque-runtime-profile-playbook.md`

### Cookies, bootstrap state, and sessions

- delete-token negative control; a no-token sibling is not the risk-control oracle; bootstrap/token 200 is not the target POST; skip-complete reuse is not live collection: `references/session-contract-playbook.md`
- Local challenge executor. OCR/captcha-platform is diagnostic only, never collector runtime: `references/local-challenge-executor-playbook.md`
- `references/multi-context-session-playbook.md`, `references/cookie-provenance-playbook.md`, `references/public-bootstrap-envelope-playbook.md`
- `references/challenge-state-envelope-playbook.md`, `references/dual-writer-param-playbook.md`, `references/server-js-cookie-bootstrap-playbook.md`
- `references/side-asset-bootstrap-playbook.md`

### Host-bound runtime and observation

- Observer-toxic hooks; do not wrap global `Function.prototype.apply` or `call`: `references/hook-techniques.md`
- `references/runtime-differential-proof-playbook.md`, `references/environment-patch-playbook.md`, `references/local-sdk-env-patch-playbook.md`
- Keep one baseline pure across UA, cookies, fingerprint, and transport: `references/env-diff-playbook.md`
- `references/embedded-browser-runtime-playbook.md`, `references/iv8-runtime-cheatsheet.md`, `references/challenge-artifact-harvest-playbook.md`
- `references/anti-debug-playbook.md`

### Transport, decode, and structured protocols

- `references/async-export-job-playbook.md`, `references/transport-pre-gate-playbook.md`, `references/native-transport-profile-playbook.md`
- `references/response-decode-playbook.md`, `references/structured-transport-playbook.md`, `references/stateful-stream-e2ee-playbook.md`

### Verifiers, pagination, exceptions, and recovery

- device-trust L0-L3 only; do not mix it with host-fidelity L0-L4 or smoke L1-L4: `references/device-trust-sidecar-playbook.md`
- Reject codes name the layer after decrypt; do not login-spam an account-layer reject: `references/verifier-error-localization-playbook.md`
- positive-sample hygiene and post-hygiene behavior calibration; exit IP and algorithm are separate surfaces; frozen host seed is not a new visitor: `references/positive-sample-hygiene-playbook.md`
- stuck next action then symptom recipes; a stored HIT deny is poison cache, a no-Age no-store HIT is live-edge-deny; browser-open is not protocol admit: `references/troubleshooting-playbook.md`
- `references/local-sdk-env-patch-playbook.md`, `references/verifier-replay-playbook.md`, `references/parameter-ownership-playbook.md`
- `references/verifier-morph-and-state-chain-playbook.md`, `references/pagination-route-pivot-playbook.md`, `references/page-specific-exception-playbook.md`

### Skill validation

- `references/skill-maintenance.md`, `references/official-self-test-task-suite.md`, `references/forward-testing-playbook.md`

## Maintaining This Skill

Before editing, read `references/skill-maintenance.md`. Validate against `references/official-self-test-task-suite.md` and run `scripts/validate_skill.py` when present. The default validation is static; run `scripts/validate_skill.py --run-trusted-self-tests` only against the trusted current skill root. Use `scripts/validate_skill.py --export-tests <path-outside-skill>` when a machine-readable JSON suite is needed; keep the Markdown suite as the single source of truth. Static PASS is not behavioral proof. For a behavioral non-regression claim, follow `references/forward-testing-playbook.md` and validate an external fresh-runner, independent-reviewer report with `scripts/forward_test_report.py`; keep the report and response artifacts outside this skill tree.

Put reusable detail in its most specific reference. Keep this entry as the protocol-first execution path and direct router. Preserve generic facts and fixed vectors, never live secrets, copied cookies, account tokens, or site-specific folklore.

## Bottom Line

When a site looks browser-only, ask what the real request is, which state really changes, and whether that state can be rebuilt locally.

Most targets collapse once those questions are answered with wire evidence and repeatable replay.
