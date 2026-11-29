# AHE Research Portal

Public frontend for **Adaptive Hashing Encryption (AHE)**, an experimental cryptographic research project.

- Live site: https://hak3du.github.io/frontenddeployment/
- Frontend source: https://github.com/hak3du/frontenddeployment
- API source: https://github.com/hak3du/AHE_SDK
- Current frontend branch: main
- Deployment model: static GitHub Pages site

## Research status — read before use

AHE is an experimental research prototype. It is **not** an established cryptographic standard, independently audited product, FIPS-validated module, or production encryption service. The portal describes the research direction and the current implementation boundary; a conceptual architecture diagram is not evidence that every stage is implemented correctly.

The current API source has unresolved cryptographic correctness and service-hardening issues:

- The KEM shared secret returned during encapsulation is not incorporated into the AES key derivation.
- The decryption path does not perform the matching KEM decapsulation.
- The current API response model and core storage result do not fully agree.
- The API uses server-local "latest ciphertext" storage rather than an explicit, client-addressable ciphertext envelope.
- CORS is currently permissive, and authentication, rate limiting, controlled storage, request limits and production observability require work.

**Do not submit confidential data, real credentials, personal information or production workloads.** Use synthetic test messages and disposable passphrases only. A successful /health response confirms service reachability, not cryptographic correctness.

## Frontend features

- Responsive research portal with accessible navigation and reduced-motion support.
- Architecture walkthrough separating derivation, post-quantum key establishment, authenticated encryption and verification.
- API lab for /health, /encrypt and /decrypt.
- Configurable API base URL. The prefilled Cloudflare Tunnel URL is a temporary development endpoint, not a production host. Replace it with a stable HTTPS deployment before public production use.
- Primary-source reading list covering NIST PQC standards, KEM guidance, AES-GCM, migration guidance, HKDF and established cryptography textbooks.

## API contract currently expected by the demo

The lab uses the API routes currently defined in the AHE SDK:

| Method | Route | Request |
|---|---|---|
| GET | /health | none |
| POST | /encrypt | JSON object with message and password |
| POST | /decrypt | JSON object with password |

The current API stores encrypted artifacts on the server and decrypts the latest stored item. This is suitable only for a constrained prototype demonstration. It is not a multi-user or production-safe artifact model. The frontend does not persist the passphrase in browser storage; the user must re-enter it for decryption.

## Local preview

This is a static site; no frontend build step is required.

Run a local static server from the repository directory using Python's built-in HTTP server on port 8080, then open http://localhost:8080/.

## GitHub Pages deployment

The published URL is a project site under /frontenddeployment/. Keep all asset paths relative or root-safe for that base path. Publish the repository root from the configured GitHub Pages branch, currently expected to be main.

After merging changes:

1. Check the repository's Settings → Pages source and confirm it publishes the root of main.
2. Wait for the Pages deployment to finish in Actions.
3. Open the live URL and hard-refresh; verify the deployed page contains the latest commit's content.
4. Test the layout at mobile and desktop widths, keyboard navigation, reduced motion, external references and API health status.
5. Verify browser console and Network panel for failed assets, JavaScript errors and CORS failures.

A successful Git commit does not itself prove that GitHub Pages has deployed the new version.

## Production-readiness gates

Do not describe AHE or the API as production-ready until all relevant gates are met:

- [ ] Correct ML-KEM encapsulation/decapsulation and use of the resulting shared secret in a reviewed KDF.
- [ ] Versioned, self-contained ciphertext envelope with explicit algorithm identifiers and authenticated metadata.
- [ ] Correct key lifecycle and recoverable, access-controlled private-key handling.
- [ ] Known-answer tests, round-trip tests, tamper tests, negative tests and interoperability tests.
- [ ] Reproducible benchmarks with methodology, environment and raw results.
- [ ] Stable HTTPS API hosting, restrictive CORS allowlist, authentication, rate limiting, request-size limits and secret-safe logging.
- [ ] Dependency pinning, vulnerability review, deployment health checks, monitoring and backup/retention policy.
- [ ] Independent cryptographic review and a documented threat model.

## Primary references

- NIST FIPS 203 — ML-KEM: https://csrc.nist.gov/pubs/fips/203/final
- NIST FIPS 204 — ML-DSA: https://csrc.nist.gov/pubs/fips/204/final
- NIST FIPS 205 — SLH-DSA: https://csrc.nist.gov/pubs/fips/205/final
- NIST SP 800-227 — Recommendations for Key-Encapsulation Mechanisms: https://csrc.nist.gov/pubs/sp/800/227/final
- NIST IR 8547 — Transition to Post-Quantum Cryptography Standards: https://csrc.nist.gov/pubs/ir/8547/final
- NIST SP 800-38D — GCM and GMAC: https://csrc.nist.gov/pubs/sp/800/38/d/final
- RFC 5869 — HKDF: https://www.rfc-editor.org/rfc/rfc5869
- Paar, Pelzl & Güneysu, *Understanding Cryptography*, 2nd ed., Springer, 2024: https://link.springer.com/book/10.1007/978-3-662-69007-9
- Katz & Lindell, *Introduction to Modern Cryptography*, 3rd ed.: https://www.cs.umd.edu/~jkatz/imc.html

**Standards note:** NIST's FIPS 203 publication record includes a planning note about potential updates/errata. Consult the current NIST publication record and errata before asserting conformance.

---

AHE research claims should grow only when implementation evidence, reproducible tests and independent review support them.
