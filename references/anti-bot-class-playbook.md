# Anti-Bot Class Playbook

Use this file in Phase 0 / Startup Gate after intake, before loading family folklore or giant bundles.

The goal is to classify the fight by **how the server binds truth**, not by brand names.

## Contents

- [Core rule](#core-rule)
- [Three classes](#three-classes)
- [Recognition moves](#recognition-moves)
- [Class to method map](#class-to-method-map)
- [Observation allow or deny](#observation-allow-or-deny)
- [Secondary family markers](#secondary-family-markers)
- [Common traps](#common-traps)
- [Admission is not a success flag](#admission-is-not-a-success-flag)
- [Related references](#related-references)

## Core rule

Pick one primary class from live wire and runtime evidence:

1. `signature-bound` — environment or host state is part of the signature or challenge answer
2. `behavior-interceptor` — business params are signed or mutated by request interceptors / wrappers
3. `pure-obfuscation` — hard to read, but no meaningful host-environment binding

Family labels (WAF names, SDK filenames, cookie names) are secondary hints only. Confirm class with at least two surfaces via `references/evidence-corroboration-gate.md` before hardening a route.

## Three classes

### `signature-bound`

Signals:

- redirect or status loops such as repeated `412` / `302` then `200`
- large single-file VM or challenge scripts that seed cookies or URL suffixes
- changing host surfaces (navigator, layout, canvas, timers) changes the emitted token
- proxy-style broad host hooks poison the answer; transparent / public-boundary observation is safer

Default method direction:

- harvest public I/O and challenge artifacts first
- prefer local host bootstrap + narrow patch over full deobfuscation
- do not ship browser automation as the refresh path

Primary refs: `references/challenge-state-envelope-playbook.md`, `references/local-challenge-executor-playbook.md`, `references/jsvmp-analysis-playbook.md`, `references/environment-patch-playbook.md`

### `behavior-interceptor`

Signals:

- page loads with ordinary `200` and business JS continues
- XHR/fetch wrappers rewrite URL, headers, body, or append sign params
- signature inputs include query, body, path, UA, cookies, or timestamps without full host fingerprinting
- "feed then cut" works: triggering the real transport inside a controlled host yields the final wire shape

Default method direction:

- prove the transport mutation boundary first (`references/hook-techniques.md`, `references/decoy-and-real-request-playbook.md`)
- use feed-cut capture when interceptors own the final sign (`references/jsvmp-analysis-playbook.md`)
- port pure algorithm when `hot_methods` show standard digests and env reads stay low

Primary refs: `references/transport-wrapper-playbook.md`, `references/patched-helper-playbook.md`, `references/crypto-patterns.md`, `references/jsvmp-analysis-playbook.md`

### `pure-obfuscation`

Signals:

- string tables, CFF, heavy rename, eval/new Function packing
- fixed-input local execution matches browser without host-surface surgery
- server accepts pure Python or tiny JS helper outputs with no env patch growth

Default method direction:

- offline deob / string recovery then fixed-vector port
- do not open broad env patch or silent-value ceremony

Primary refs: `references/obfuscation-guide.md`, `references/offline-inline-deob-playbook.md`, `references/pure-python-rebuild-playbook.md`

## Recognition moves

Do these cheap checks before deep reverse:

1. first navigate or capture **without** invasive hooks when safe, and read status/redirect shape plus whether business JS actually ran
2. capture one clean business request and its preceding bootstrap chain
3. search for interceptors: XHR/fetch wrappers, `open`/`send` overrides, service workers
4. change one host-visible value only if safe, or compare two hosts, to see if the token moves
5. if VM-like dispatch is present, prefer public-boundary heat (`hot_keys` / `hot_methods` style summaries) over opcode tracing
6. dense `String.fromCharCode` rebuild loops are a VM-string signal, not proof of a family name

Record:

```text
antiBotClass: signature-bound | behavior-interceptor | pure-obfuscation
classEvidence: [surface-a, surface-b]
provisional: true|false
```

## Class to method map

| Class | Prefer | Avoid early |
|---|---|---|
| `signature-bound` | public I/O cards, challenge harvest, narrow host bootstrap, sniper env patch | proxy-all host hooks, full VM recovery, browser cookie refresh as delivery |
| `behavior-interceptor` | initiator + wrapper boundary, feed-cut, pure crypto port | full DOM patch, browser as signer |
| `pure-obfuscation` | deob + fixed vectors + pure Python | env diff campaigns, silent-value backends |

Delivery still must pass `references/delivery-gate-playbook.md`. Class choice never authorizes browser-backed collectors.

## Observation allow or deny

Class gates **how** you may observe, not only how you deliver.

| Class | Prefer | Deny or delay |
|---|---|---|
| `signature-bound` | clean baseline first; transparent / egress / source-level observation; public I/O cards; sniper host patch | pre-document hook storms; proxy-all host objects; `Function.prototype.apply` traps that break native-looking surfaces; broad page-world rewrites before a clean sample |
| `behavior-interceptor` | initiator stacks; transport wrappers; first-screen pre-document hooks when challenge installs early; dual-channel XHR/fetch proof | assuming one quiet channel means no interceptor; env-net patching before wrapper proof |
| `pure-obfuscation` | offline deob + fixed vectors | silent-value ceremony and host-surface campaigns without a host-binding proof |

If observation changes tokens or challenge outcomes, treat it as observer effect, restore a clean baseline, and re-enter via a less invasive layer (`references/hook-techniques.md`, `references/jsvmp-analysis-playbook.md` observation degrade ladder).

## Secondary family markers

Family names remain secondary. Use marker clusters only as hypotheses and corroborate with two surfaces via `references/evidence-corroboration-gate.md`.

Typical clusters, not recipes:

- Jiasule-like: cookies matching `__jsl_*`, HTTP `521` plus clearance JS
- EdgeOne / Tencent Cloud WAF-like: `probe.js` or `probev3` assets, cookie prefix families such as `w_tsfp` / `ltv2`, headers such as `x-waf-uuid`, interstitial text naming that WAF

Hard rules:

1. A URL query or path token that merely contains a family-looking substring is not corroboration.
2. The same vendor can expose two doors. A non-final status plus bootstrap or probe JS that mints a cookie is not the same gate as a hard status plus a different probe asset and an interstitial.
3. Require at least cookie-name family plus status, body, or header evidence before naming the family.

Route a mintable bootstrap face to `references/server-js-cookie-bootstrap-playbook.md`. Route a hard interstitial as its own wall, not as a failed mint.

## Admission is not a success flag

Collector stop and edge admission are different gates.

- A challenge or sensor POST that returns `success`, HTTP `200`, or HTTP `201` is not a pass. A clearance state bit flipping to the solved or stop value is not a pass either.
- The pass is the protected business route reaching origin and returning the business body. A still-unsolved clearance bit on that response is still a pass. Do not post a richer challenge body just to flip the bit.
- A flipped bit while the business route is still an edge HTML deny is not a pass.
- An unsolved bit on a route the installed impersonate already completes is not proof that the sensor is that route's gate. Do not reopen sensor work for that route.
- A local helper can answer its own challenge POST with `201` or `{"success": true}` and an empty `Set-Cookie` while its log says `hold`. That ack is not admission and is not a passing session. Compare helper action, real egress, and `Set-Cookie`. If the admitted client already repeats the business oracle with the clearance bit unsolved, stop; do not release another body to mint a sensor cookie. Otherwise, if the ready body never left, release it once, then judge the business oracle. Do not copy a sibling hold policy first.
- A reason string that contains `hold` is not the wire action. Read the action field, then whether that body left and whether `Set-Cookie` was empty.
- While the ready body never left and `Set-Cookie` is empty, do not open duplicate-cookie, fresh-connection, fingerprint, or Chrome-major work. Use the release-or-stop rule above.
- One business `200` while that forged ack is in effect and the clearance bit stays unsolved is not this round's pass. A repeated origin pass that keeps the bit unsolved is still a pass.
- Cookie names on a sibling host do not prove this host has the same gate. If an empty jar still returns the same page, stop.

## One passing session, then edge denies

When one fresh session reaches origin and a later fresh session on the same route is denied:

A single origin body is not this passing session when the helper withheld the ready post and forged an empty-`Set-Cookie` ack. Use the release-or-stop rule above before the withhold rule below. A repeated origin pass that keeps the clearance bit unsolved is still a pass; do not require a sensor `Set-Cookie`, and do not reopen the sensor.

1. Diff challenge posts by wire action before any fingerprint field, header, query-string, or transport-profile change. Record which bodies were released and which stayed local.
2. If that passing session withheld a later or terminal challenge body that the failing session sent, the next run withholds that body. Do not enrich it. Skip this copy when the withheld body never left and the helper forged success with an empty `Set-Cookie`.
3. A field that is already ugly on the body the passing session actually released is not the first divergence. Another browser's captured sample is not the oracle when it disagrees with that released body.
4. Compare the body the transport released. The last in-memory stringify can be a cleared or shortened snapshot after the post.
5. A later run that also withholds the terminal body is not a reproduction of the pass unless the released posts have the same populated fields. An empty or partial released body plus the same hold is a different experiment.
6. Do not gate the business call on the collector stop bit when a prior origin pass happened with that bit still unsolved. That local gate skips the only shape that passed.
7. Two business calls in one process are one session. The next reproduction is a new process and a new jar.
8. A header that was present on the origin pass is not the deny cause. Delete that claim from comments and exceptions.
9. Before changing the sensor, name the response that `Set-Cookie`'d each cookie the business request needs. A sibling host can mint one the page-host sensor never sets. A name in the client jar is not proof it was on the wire. A saved trace whose body length is not the collector's business body is a different request.

One fresh session is the test. Do not retry the denied business route in a loop.

Keep these deny shapes as separate layers. Do not fold them into one sensor task:

1. edge or CDN HTML access-denied document
2. gateway JSON forbidden, such as a missing key or auth rejection, which is not the edge document
3. business error JSON after the request was admitted


## Common traps

- treating one cookie name or one SDK filename as class truth
- treating a URL or timeline substring such as `jsl` as Jiasule proof
- merging a vendor's mintable `202` + probe face with its hard `403` + interstitial face
- calling every large JS file `signature-bound`
- using broad Proxy hooks on `signature-bound` targets and poisoning the sample
- decompiling a VM when feed-cut already yields the final signed request
- spending days on env patches for `pure-obfuscation` targets
- using pre-inject or proxy hooks on `signature-bound` targets and calling the resulting failure "algorithm hard"
- calling challenge or sensor `success`, or a flipped clearance bit, a pass while the business route is still an edge deny
- treating a helper `success` or `201` with empty `Set-Cookie` as proof the held body should stay held
- reading a reason string that contains `hold` as the wire action
- posting a richer terminal challenge body to flip a clearance bit after a withheld-body session already reached origin
- treating cache HIT with no `Age` and `no-store` as a sticky cached object
- aligning sensor fields to an external sample that the passing released body already contradicts
- calling a withhold-terminal run a failed reproduction when its released post is missing fields the pass had
- refusing the business call until the clearance bit flips after an origin pass that kept the bit unsolved
- keeping a header-caused-deny claim after one origin response carried that header
- merging an edge HTML denial, a gateway JSON forbidden, and a business error JSON into one wall

## Related references

- startup placement: `references/startup-triage-playbook.md`
- solution ladder: `references/escalation-ladder-playbook.md`
- failure naming: `references/failure-surface-taxonomy.md`
- symptom routing: `references/symptom-heuristics.md`
