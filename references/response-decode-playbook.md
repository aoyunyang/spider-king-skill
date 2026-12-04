# Response Decode Playbook

Use this reference when:

- the response returns `200` but the body is unreadable
- useful data appears only after a decode helper, glyph map, protobuf parser, or decompressor
- raw payload, parsed payload, and final business data are clearly different stages
- the JSON is readable, but business values are HTML of stacked images or spans with extra CSS classes and `left` / `background-position` offsets

## Contents

- [Core rule](#core-rule)
- [Recognition signals](#recognition-signals)
- [Working method](#working-method)
- [CSS-in-HTML sprite and offset glyphs](#css-in-html-sprite-and-offset-glyphs)
- [JSON numeric strings with CR or LF](#json-numeric-strings-with-cr-or-lf)
- [Issued mixed-script captcha image decode](#issued-mixed-script-captcha-image-decode)
- [Raw hex bodies and missing status wrappers](#raw-hex-bodies-and-missing-status-wrappers)
- [Common traps](#common-traps)
- [Acceptable handoff](#acceptable-handoff)

## Core rule

Freeze the raw payload before touching the decoder.

## Recognition signals

- long numeric strings, glyphs, escaped Unicode, or binary-looking bytes
- a response handler calls helper chains before touching business fields
- the network body is stable, but the visible data depends on a local decode step
- content type and actual payload shape do not match
- list or detail JSON is schema-valid, yet each row is HTML of stacked `img` / `span` / `i` nodes rather than a plain number
- companion fields such as `key`, `value`, or `IV` sit next to that HTML and a page script derives a hide class from them
- schema-valid JSON numeric strings fail `int()` or the sum drifts because of CR/LF
- declared image Content-Type disagrees with payload magic
- the verify answer is the text painted on an issued image, including mixed CJK and case-sensitive alnum
- HTTP 200 body is raw hex, or an interceptor missing `status` leaves `e.data` as hex


## Working method

1. save the exact raw payload
2. identify the first consumer of that raw payload
3. trace the decode chain in order:
   - decompression
   - Base64 or alphabet conversion
   - byte or char remapping
   - protobuf, msgpack, or JSON parse
   - font or glyph translation
   - CSS hide-class, in-flow offset placement, and image-byte identity
   - saturation-mask, x-gap segmentation, and local visual decode of issued captcha bytes
4. rebuild each layer locally
5. verify the final local decode on the captured payload before scaling

## CSS-in-HTML sprite and offset glyphs

Use this when the hardness is response rendering, not a request signer.

Recognition:

- the list POST or GET body is only a page index or id; no sign field appears on the wire
- each cell stacks digit or glyph images with extra classes and a CSS `left` or `background-position`
- a page helper computes one extra class from companion JSON fields and hides those nodes

Rules:

1. Freeze the raw HTML plus companion fields before mutating.
2. Hide token: an extra class may be derived from companion fields by a short named primitive chain. Prove that chain on a fixed vector. A common family is `digest(btoa(concat) with '=' stripped)`, but do not assume that exact recipe. Negative control: keeping hidden glyphs, or hiding the wrong class, must change the integer.
3. Drop hidden nodes first. Then the visual x of remaining nodes is `inFlowWidth * visibleIndex + leftOffset`, or the CSS equivalent. Source order is not visual order.
4. Glyph identity is a hash of decoded image bytes or normalized pixels, not CSS class names. Class names can be hide tokens or decoys. Remap only when sprite bytes rotate.
5. Tag the family `decode-gated`. Do not invent a signer because the HTML looks obfuscated.
6. After decode, HTTP `200` with schema-valid JSON whose values are one repeated sentinel remains punish, not grant.

Fixed-vector self-check before pagination:

- hide-class on a known companion-field pair
- one cell where DOM order and visual order differ
- unknown image hash fails closed instead of guessing a digit

This is a local Python decode. Do not OCR the sprites in the collector, and do not keep a browser just to read `getComputedStyle`.

## JSON numeric strings with CR or LF

Use this when the JSON is schema-valid but integer parse fails or sums drift.

Recognition:

- numeric string fields look like digits but carry `\r` or `\n`
- `int(value)` raises, or the sum changes after stripping control characters

Rules:

1. Freeze the raw JSON.
2. Strip CR/LF and surrounding whitespace before `int` or sum. Do not treat parse failure as a new cipher.
3. Do not drop or dedupe rows because a CR made two strings look different.
4. HTTP 200 with one repeated sentinel after strip remains punish, not grant.

Fixed-vector self-check: `"12\r"` and `" 34\n"` decode to 12 and 34.

## Issued mixed-script captcha image decode

Use this when the issued image bytes themselves are the verify answer, not a geometry oracle and not CSS-stacked list glyphs.

Recognition:

- a challenge or list page requires submitting the text painted on a just-issued image
- the oracle is mixed-script and case-sensitive: CJK plus latin letters and digits
- colorful ink sits on low-saturation black strikethrough, grid, or scratch lines
- `Content-Type` says `image/jpeg` or `image/jpg` while the body is PNG, WebP, or another container

Rules:

1. Sniff payload magic. Do not trust the declared image Content-Type.
2. Drop low-saturation strokes before x-gap segmentation. High-saturation colored ink is the signal; black strikethrough is noise.
3. Do not whitelist a latin-only charset. Case is part of the oracle; `a` is not `A`.
4. Read per glyph after segmentation: a latin-case captcha classifier for alnum, a rec-only CJK recognizer with detection off for CJK. If segmentation yields too few pieces, run the same engines on the full saturation-masked image and rank candidates.
5. Empty, punctuation-only, or whitespace decode is a decode miss. Do not POST it; that consumes the issued round. See `references/challenge-state-envelope-playbook.md`.
6. Similar-glyph or case errors are retried on a **new** issued image. Do not flip case or substitute lookalikes locally.
7. This helper is local and deterministic: it maps issued image bytes to an answer string while Python owns HTTP. It is a decode helper, like a font map.
8. A remote captcha-platform HTTP client, a page-driving OCR read, and OCR of CSS-stacked list sprites remain forbidden. Geometry oracles (gap box, click order, slide track) stay in `references/local-challenge-executor-playbook.md` and are diagnostic only.

Stops when the image is a slider/click geometry oracle, a CSS sprite list cell, or the answer is not the painted text.

Fixed-vector self-check before live pagination:

- a labeled mixed-script image keeps CJK and letter case
- a latin-only charset miss-reads the same image
- punctuation-only output is rejected before any verify POST

## Raw hex bodies and missing status wrappers

Use this when HTTP 200 is raw hex, or an interceptor is missing `data.status` so the caller receives the full response object and `e.data` is hex.

Recognition:

- the body is hex with no JSON wrapper
- a short hex length is far below a session ticket
- a trailing 64-hex digest sits after a block-cipher payload

Rules:

1. Decrypt with the current session SM4 key/IV before classifying grant versus reject.
2. A short open JSON plus SM3 trailer is a business or account message, not a ticket.
3. Do not wrap `{data:hex}` unless the live caller shape is proved. Missing `status` can make the interceptor return the whole axios response.
4. After open, localize WAF HTML versus slider JSON versus account reject versus tamper. Those are different surfaces.

Stops when the body is already inner JSON with a semantic status field.

## Common traps

- trying to decode after a browser mutation instead of from the raw payload
- skipping intermediate helpers and jumping to the last parser
- assuming the response is encrypted when it is only remapped, offset-placed, or compressed
- validating only on one lucky payload
- OCRing stacked digit images, or hunting a request signer, because the HTML looks hostile
- whitelisting latin-only OCR on a mixed-script issued captcha, or flipping case locally after a near-miss
- POSTing empty or punctuation OCR and consuming the issued round
- importing a remote captcha-platform client because local visual decode of issued text was required
- trusting `Content-Type: image/jpeg` instead of sniffing PNG or WebP magic
- sorting by source order instead of in-flow visual x after hidden nodes are dropped
- treating CSS class names as glyph identity when the class is the hide token
- calling HTTP `200` plus schema-valid HTML a grant while every decoded value is the unsigned filler sentinel
- treating `int()` failure on a numeric JSON string as encryption instead of stripping CR/LF
- treating short hex HTTP 200 as a grant ticket
- wrapping `{data:hex}` without proving the caller reads `e.data` that way
- classifying hex before the session key opens it


## Acceptable handoff

- local Python decoder when practical
- Python plus tiny local helper when the decoder is exact but not yet worth porting

Do not accept a solution that needs browser rendering or page context just to read the payload.
