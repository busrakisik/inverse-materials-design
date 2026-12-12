# BHS V12.21 — Independent Replay Numerical Precision Audit

**12 December 2026. Post-first-result numerical reproducibility investigation. Historical GitHub Actions attempts and first evidence files were NOT deleted.** No external physical response dataset used.

## Original correction run and immutable identity

The first documented post-result stable-tie-corrected V12.21 source code `scripts/bhs_v1221_two_step_conditional_design.py` Git blob `b2eea8e2d39cc75c1d9244c2676aa03b9cb75863` produced an original corrected source-only JSON artifact in run `48945692047`: **54,505 bytes**, SHA-256 `20914694b69e53e099fa3109fad84a84c10837e3befe2b21baefa83b782e7930`, artifact ID `16604646351`. It passed **248 software tests**. This is the frozen original correction result; do not silently replace it or pretend it contained real physical labels.

## Strict byte-identical replay **FAILED**, preserve it

Independent new workflow runs `48945914999`, `48946072115`, and `48946181062` failed a strict `len(bytes)` and SHA256 assertion, **not** the underlying posterior branch software unit tests. The replay's source SHA was pinned to the same fixed code blob. Its full source-only JSON in GitHub artifact `16604449948` was independently downloaded and verified: **54,518 bytes**, SHA-256 `e32af07e282a0cb6a1e1a0c1e141a6420d0192007c096b1b6156baa55aef4bce`.

The original corrected JSON and independently replayed JSON were parsed and recursively compared using exact dictionary key matching, list length comparisons and every scalar value. **209 leaf values differ**, all in floating-point arithmetic fields, with maximum absolute difference **approximately 1.0658141036401503×10⁻¹⁴**. These are machine-precision scale differences in outcomes derived from Gauss–Hermite integration and conditional Gaussian posterior updates. The exact dependency/runtime cause was not isolated; do not assert a particular library/hardware is to blame without a controlled isolation test. There was **no difference in candidate selection strings**, second-action branch strings, Boolean result flags, declared study scope or final scientific conclusion.

- Original and replay initial first selected candidate: **`fabricated-b`**.
- Original and replay synthetic later first choice after a fabricated 12 J reveal: **`fabricated-c`**.
- Every tested first-action branch in both reports had `different_conditional_second_actions=false`.
- Conditional information improvement versus the best pre-fixed second candidate remained **exactly 0** for all first designs in both outputs.
- All source availability, independent holdout, physical mechanism and superiority status flags remained **FALSE**.
- Both JSONs contain NO original Gongora/ADTS experimental response records. Negative hypothesis discrimination information result remains tiny (approx `10^-5` nats two-stage).

Thus **bitwise exactness did NOT reproduce**; however all tested mathematical decisions, scientific no-go conclusions and all reported utility values matched to much tighter than **1e-12 absolute tolerance**. Future verification should assert structural/decision equivalence and numerical agreement within a declared fixed `1e-12` nats/unit appropriate to a field, rather than assert a portable identical JSON hash. Exact artifact hashes remain valid for identifying the **original specific bytes**, NOT as universal output digests.

## No favorable score selection or empirical claim

This is a post-first-replay audit correction, not a newly preregistered empirical study or a change in experimental outcomes. **Do not tune the synthetic fixture to improve EIG** or change historical negatives. This report is separate from the pre-code frozen V12.21 protocol and first result. It documents a real reproducibility limitation and checks that the honest negative result survives independent execution. The user's initial author inquiry was already sent and has not received a reply; this source-free study is not contingent on it.
