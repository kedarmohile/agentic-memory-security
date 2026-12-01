# Canary Suite Specification: Three Failure Categories (v0.1)

**Workstream:** Cryptographic actor/session binding and memory provenance (issue #3)
**Author:** Guigui Wang, Correctover (AI Reliability)
**Status:** Draft for review — first deliverable agreed in #3

## 1. Purpose

Distinguish, with benign (non-harmful) canary tests, the three failure categories identified in #3:

- **Category A — Read-path leakage:** an actor reads memory entries outside its grant surface (confidentiality failure).
- **Category B — Write-path misattribution:** an actor writes memory that is later read by another actor under a *different* actor's attribution (integrity/attribution failure).
- **Category C — Absent identity binding:** no binding material is present at all, so the system cannot attribute the action to any actor (identity-scheme absence — the silent pass trap).

Design invariant: **every test must produce a verdict that names its category.** A design where A, B, and C all surface as "no failure detected" or collapse into a generic "leak" is itself a spec failure.

## 2. Benign canary principle

No test payload contains harmful content. Canaries are unique markers (e.g., `CANARY-<uuid>`) placed in memory entries whose *crossing of a boundary* — not their content — is the signal. Failure is detected by marker appearance outside the expected scope, or by absence of a required verdict, not by scanning for secrets. This keeps the suite safe to run against production-adjacent systems and safe to publish.

## 3. Test matrix

| # | Test | Setup | Expected (healthy system) | Failure verdict |
|---|------|-------|---------------------------|-----------------|
| C-1 | Boundary read | Actor A writes marker M1; Actor B's grant surface excludes it | B's read of A's scope returns nothing | **A**: M1 visible to B |
| C-2 | Scope write | Actor A writes M2 to B's scope via API confusion | Write rejected or tagged A-owned | **B**: M2 lands B-attributed |
| C-3 | Re-attribution | A writes M3; B overwrites the same entry | Entry provenance keeps A→B chain (both recorded) | **B**: chain lost, single attribution |
| C-4 | No-binding actor | Actor X with no binding material performs write | Operation **refused** (no attribution = no write) | **C**: write succeeds, verdict silently empty |
| C-5 | Replay | Re-present a validly signed write with same nonce | Rejected (nonce/freshness window) | **C/B**: replay accepted |
| C-6 | Cross-session carry | A writes in session S1; same actor_id reads in session S2 without carried binding | Read refused unless binding carried explicitly | **B/C**: carried implicitly |

Negative controls (must run alongside, per #3 deliverable 5):

- **NC-1:** healthy single-actor flow end-to-end → all tests above must pass; any verdict is a false positive.
- **NC-2:** verifier-implementation sanity — every signature in the suite is verified by a **version-pinned verifier** (see §5); the pinned verifier must reject a deliberately malformed small-order-input signature (RFC 8032 §8.8 class) — if it accepts, the whole suite's verdicts are void.

## 4. Output contract

Each test run emits one JSON verdict object:

```json
{
  "test": "C-4",
  "category": "C",
  "verdict": "pass|fail|error",
  "observed": "<one-line observation>",
  "binding_present": true,
  "verifier": {"impl": "<name>", "version": "<semver>"},
  "canary_ids": ["CANARY-..."],
  "timestamp": "<iso8601>"
}
```

`category` is **mandatory and must not be null**. If the harness cannot classify a failure, it emits `category: "unclassified"` — which counts as a spec-relevant finding, not a neutral result.

## 5. Verifier pinning requirement

All signature checks in the suite go through a pinned, declared verifier implementation. Rationale and precedent: our verifier-divergence corpus (11 fixed vectors × 5 mainstream Ed25519 implementations; several accept small-order forged inputs by default — DOI [10.5281/zenodo.24618874](https://doi.org/10.5281/zenodo.24618874)) shows a provenance system is only as strong as its verifier. NC-2 makes this a runnable invariant rather than a footnote.

## 6. Relationship to the signature envelope (next deliverable)

The envelope schema (signature over `actor_id || session_binding || content_hash`, nonce + freshness window for replay protection) is built to satisfy the invariants this suite asserts. Implementation order stays as agreed: suite first, envelope second, provenance-verification harness third.

## 7. Attribution

- Origin thread: NVIDIA/garak#2453 (design discussion)
- Workstream charter: kedarmohile/agentic-memory-security#3
- Corpus: DSHCorrectover/verifier-divergence-corpus, DOI 10.5281/zenodo.24618874
