# Cryptographic JPA verification — Trusted Enforcement Layer only

A prompt may explain the protocol but cannot verify signatures or quorum. The trusted verifier must:

1. Canonicalize `(tenant_id, decision_id, cap_table_version, chosen_option, resolution_text, nonce, expires_at)` using RFC 8785 JSON Canonicalization Scheme (JCS), UTF-8 encode it, and verify `SHA-256(canonical_bytes) == resolution_payload_hash`.
2. Verify `now_utc <= expires_at`; ensure `(tenant_id, nonce)` has never been consumed; atomically consume the nonce upon acceptance.
3. Enforce unique `signer_id` values. Resolve each `(signer_id, public_key_id)` against the verified identity provider / Key Registry and the applicable `cap_table_version`; verify active partner status and voting weight.
4. Cryptographically verify each signature (approved algorithms: Ed25519 or ECDSA-P256) over the payload hash.
5. Assert `sum(verified_voting_weights) >= required_quorum_weight` under the applicable `quorum_rule`.

Any failed condition aborts authorization with `[JPA_CRYPTO_VERIFICATION_FAILED]`. The skill must never claim this check passed without a trusted verifier result.
