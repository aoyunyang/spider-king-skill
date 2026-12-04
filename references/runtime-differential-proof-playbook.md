# Runtime Differential Proof Playbook

Use when a captured challenge/helper runs locally but its ordered inputs,
intermediate fields, or final output disagree with the reference runtime.
This is conditional offline diagnosis, not another mandatory startup gate.

## Contents

- [Scope and evidence](#scope-and-evidence)
- [Validate the comparator](#validate-the-comparator)
- [Choose the next observation](#choose-the-next-observation)
- [Close one causal field chain](#close-one-causal-field-chain)
- [Probe the host contract](#probe-the-host-contract)
- [Time and HTTP provenance](#time-and-http-provenance)
- [Proof record and stopping boundary](#proof-record-and-stopping-boundary)
- [Offline regression lab](#offline-regression-lab)

## Scope and evidence

Start from the existing intake and declared delivery shape. Saved artifacts
are sufficient for local proof; do not launch browsers or send live requests
merely to apply this playbook. If fresh browser evidence becomes necessary,
reuse Spider's existing baseline/debugger roles and serial ownership gate.
Keep public exit I/O first; use VM internals only for an unresolved dependency.

Report these as separate claims, not interchangeable progress levels:

| Evidence | What it establishes | What remains unproved |
|---|---|---|
| Source/capsule identity | Same recorded program, configuration and input provenance | Complete host equivalence |
| Ordered replay valid | The declared monitored inputs were consumed in order | Unmonitored properties, object contents and scheduling |
| Exact output parity | This fixed sample produces the same output bytes | Equal internal state or independent fresh generation |
| Fresh wire submission | The actual request used the intended artifact and slot | Business acceptance |
| Business oracle passes | This round returned the required result | Stability or server-side per-field scoring |

Keep browser version, host version, source hash, patch set, monitored surface,
realm coverage and acquisition/loading method with the capsule. A later browser
contract probe is contrast evidence, not a replacement for an older challenge
baseline. Historical execution, current probe and synthetic teaching model
must remain identifiable.

These procedures were distilled from a single documented challenge study.
They are investigation methods, not independently reproduced target invariants.
Do not copy its constants or promote its results into an experience card without
the existing independent-reproduction gate.

## Validate the comparator

Before trusting a new or changed record/replay observer:

1. Run a small known program: same recorded inputs and host state must replay
   to the same output, consuming the entire tape.
2. Deliberately change the first operation or its arguments. Record the first
   mismatch; set persistent invalid state before throwing. Even if the program
   catches that exception, subsequent monitored calls must remain invalid.
3. Test missing calls, extra calls, wrong realm and wrong input origin. No
   fallback to fresh random/time values, later realignment or cursor advance
   after invalidation may restore a valid result.
4. Change an unmonitored host value while keeping the tape identical. Ordered
   replay may still pass while the output changes; the comparator must report
   both facts rather than calling the environment equal.
5. Preserve types in arguments and results: missing, undefined, null, NaN,
   infinities and negative zero must not collapse through ordinary JSON.
   A missing snapshot is unknown, not proof of an undefined property value.
6. Repeat against the actual assembled observer with bounded synthetic calls;
   a teaching model alone does not validate the production observer.

Compare operation, typed arguments, origin and realm according to the declared
coverage. Legacy tapes missing metadata have reduced proof scope; do not invent
it. A filename-regex origin classifier needs its own tests and an explicit
unknown category. Shim-internal clock reads must not silently enter the
challenge stream. Private pre-observer clock references can isolate a shim,
but challenge callbacks still need observation.

Keep matched prefix, first mismatch and calls after invalidation separate.
Call counts or sequence LCS from host-fidelity diagnostics are localization
metrics; they do not establish strict replay validity.

For cross-realm code, test the access routes actually available, such as iframe
contentWindow and contentDocument.defaultView. Register a realm before recursive
installation, share stream ordering where required, and report bounds/install
errors. A parent toString wrapper cannot certify how a child sees the parent.

## Choose the next observation

| Symptom | Smallest next proof |
|---|---|
| Replay breaks at one operation | Compare both caller stacks and earlier branch inputs; do not substitute one API's recorded value for another |
| Same random value selects a different property | Compare the ordered enumeration, selected index and selected property; sorting destroys the evidence |
| All monitored inputs match but output differs | Compare plaintext/serializer boundaries, unmonitored values and mutable object contents |
| Output matches but internal trace differs | Bound the conclusion to output; inspect the difference only if needed for the requested claim |
| Instrumented output differs from its own baseline | Repair or narrow observation before using that trace as a cause witness |
| Trace cap, missing pause or changed function identity | Mark the affected claim unproved; move/rebind the narrow observation window |

Under frozen relevant inputs, each experimental arm must reproduce its own
unobserved baseline before cross-arm comparison. Matching output reduces
observer-effect concerns for that sample; it does not prove total transparency.
For stateful VM readers and writer/consumer joins, use
`references/jsvmp-analysis-playbook.md`.

## Close one causal field chain

Work backward from the first differing output field, then verify forward:

```text
host read -> classification/branch -> string or numeric transform
          -> serialized field -> buffer transform -> container -> final encoding
```

Record actual operand types and caller expressions. A writer-entry argument is
not yet a committed write; require later consumption or a state witness. Scope
registers to time/sequence, and track buffer identity when arrays mutate in place.
Serializer offsets are plaintext offsets, not final token character positions.

Separate candidate causes with controls appropriate to the observation:

- existence: missing property versus present property returning undefined
- type: identical accessor shape/source returning undefined versus a string
- content: identical type with different string contents
- descriptor or prototype: change only that contract when it remains suspected

Keep all other inputs fixed where possible. Function objects recreated in
different processes are not identical objects. Same-type/same-output controls
support a type-dependent path only for the tested sample, not the absence of
all descriptor or content checks.

Recompute with both the recovered original primitive and a readable independent
implementation. Compare complete intermediate state, lengths, and bytes. Test
packing boundaries and unsupported input types, not just the final digest.
For a feedback transform, changing one field can change most later bytes;
large output difference does not count independent host defects.

A strong local causal control keeps other plaintext, seed, key and prefix fixed,
replaces only the suspected field, and reproduces the other arm's full output.
Then derive that field again from its upstream input. Tampering with the
upstream input must fail full-chain verification even when captured downstream
bytes still recreate the expected token.

Distinguish calculated inputs from captured leaves and observed execution
schedule. Rebuilding a container around captured fields does not independently
regenerate those fields. Local exact-output causality is valid local proof;
it is not a server-acceptance ablation or merely a token-similarity score. Use
`references/positive-sample-ablation-playbook.md` only for a live oracle gap.

## Probe the host contract

After a causal surface is identified, compare the relevant reference browser,
raw local host and patched local host with a small isolated probe. Use only
relevant rows; this is not a requirement to audit every browser API.

| Surface | Probe dimensions |
|---|---|
| Property/CSS alias | Initial value and type; IDL/CSS writes; shared storage; removal; invalid value; serialization; descriptor location |
| Promise API | Legal/illegal receiver separately from invalid argument; return, synchronous throw and rejection order; success object preserved |
| Event alias | Accepted aliases; unrelated error propagation; initialization and dispatch states; resulting event fields |
| Date/clock | Function call, no-arg construction, explicit args, subclass/newTarget, wrong receiver, cross-realm view |
| Reflection | Ordered names, descriptors, prototype and constructor relations; unsupported calls fail explicitly |

Delegate existing native storage and receiver checks when that is the smallest
fix. Converting a synchronous exception into a rejected Promise does not add
missing enum validation. A native MouseEvent object does not recreate a legacy
uninitialized event state. An IDL alias does not implement a CSS parser.

Record repaired contracts and known remaining differences separately. Probe
completion is not semantic equality. Test important known differences so the
report cannot accidentally turn every completed probe green. Do not install
sample constants or global apply/call wrappers from a case report; existing
class-gated observation rules still apply.

## Time and HTTP provenance

Separate wall clock, monotonic elapsed time, time origin, quantization, timer
dispatch and document lifecycle. Measure host elapsed time as well as JS reports
when a claim depends on real waiting. Fixing clock reads alone does not prove
native scheduling or loading-state equivalence.

Preserve the observed order of rounding and subtraction. For example,
floor(origin + end) - floor(origin + start) can differ from floor(end - start).
Adjust origin and relative now coherently; do not freeze a production clock to
make parity easier. Finite samples do not recover an entire clock jitter policy.

When Python owns HTTP, each timing field needs provenance: measured callback,
curl measurement, model assumption, or unsupported. Curl transfer boundaries,
proxy/TLS events, download completion and browser load events are not identical.
Check finite values and phase order; inconsistent measurements fail instead of
being silently clamped. Unknown required fields remain unsupported, not zero.
Bind timing, document, URL and current-session state to the same response.

## Proof record and stopping boundary

Record only fields needed for the current claim:

```text
capsule / runtime / patch identities:
monitored inputs and realm/origin coverage:
matched prefix / first mismatch / calls after invalid:
observer self-control:
source event -> consumer event -> buffer identity and offset:
calculated inputs / captured leaves / observed schedule:
positive oracle / negative control:
repaired contracts / remaining differences / unproved scope:
```

Keep raw evidence task-local and follow existing redaction rules. One field's
closed chain is a valid bounded local proof; stop there if it answers the task.
Do not convert checked writer counts into full-VM recovery percentages. Fresh
business and stability claims use `references/delivery-gate-playbook.md`.

## Offline regression lab

`scripts/runtime_differential_lab.py --self-test` runs synthetic positive and
negative controls without network, browser, target code or live secrets.
`tests/test_runtime_differential_lab.py` adds adversarial regression checks and
an optional installed-Node numeric oracle. The lab validates its small models,
not a production observer, browser compatibility or any site's acceptance.
