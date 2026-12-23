# Agentic memory telemetry: exploratory OSSEM mapping

Run `python telemetry.py` and `python telemetry.py --stale-cache` from the source checkout. Both emit synthetic JSON lines from actual RevocationStore operations. The last read differs: denied versus successful after revocation. Expected authorization is a test oracle, not production telemetry.

## Mapping and gaps

Reviewed OSSEM-CDM [User entity](https://github.com/OTRF/OSSEM-CDM/blob/459a1d6cc9d8c7b312830c43aca58bc178c03ce8/schemas/entities/user.yml). User.Name describes a user name; do not map arbitrary workload actor IDs to it without identity semantics. User.SessionId is integer, so opaque agent session strings must not be coerced. No existing agent-memory entity was identified in the initial search.

Candidate extension fields (not approved OSSEM fields): actor_id, memory_id, recipient_id, operation, outcome. Sequence is local to a synthetic trace, not a global event ID. Source identifies synthetic origin. No timestamps, tenant identifiers, authenticated session claims or cryptographic evidence are asserted in this prototype.

Proposed detection relationship: a successful read by the revoked recipient of the same resource following a successful revocation, absent an intervening grant. Production detection needs reliable event ordering, policy scope, identity correlation and complete grant history. Missing evidence is inconclusive.

No memory content or credentials are exported. Production identifiers require privacy review. This is a proposal, not OSSEM compliance or a vendor integration.
