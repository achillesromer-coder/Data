# Römer DataSpace public gateway — additive integration

This review branch adds a public-safe **reference gateway** under `web/dataspace/`. It is not a replacement for the canonical Squarespace pages or their seven original Data implementations.

## Primary ownership and preserved interfaces

The original source pages `Directory`, `W1; IDA`, `W2; GOS`, `W3; RMS`, `W4; SCS`, `W5; MOP` and `W6; PAL` remain unchanged. The gateway links to those sources and the existing canonical website paths. The `catalogue.json` manifest exposes IDs, source names, source blob hashes, purposes, dataflow summaries and public repo references—not operational records.

Use `index.html` as a standalone page or a separate, appropriately hosted iframe within Squarespace. It fetches the adjacent relative catalogue and gives an explicit fallback when unavailable. Its source selector, filter and JSON export run client-side; export does not authenticate, send data, or queue a job.

## Website and DataSpace boundary

- Public/traditional: Squarespace HTML/Code Blocks, public Git source, published snapshots, provenance and educational tools.
- Private transition: sign into the **existing** LightSpeed GO/UniSpace owner surface, register a scoped source/lease, subject to ACL and publisher rights.
- Canonical: FileSpace CAS preserves exact original bytes and aliases; DataSpace provides typed records and source provenance; LOAD points to permitted references; existing intelligence owner/writer may commit and issue DBR.
- Peer/network: rolling handshake requires *authenticated* separate nodes, source identity, revocation, idempotent transfer, root/receipt comparison and conflict preservation. It **cannot** be performed by an untrusted static Squarespace embed.
- Never embed bridge ports, internal hostnames, credentials, writable API keys, private Drive links, operator logs or internal-only catalogues on the public site.
- Gates: [private static asset boundary](https://github.com/achillesromer-coder/LightSpeed/issues/158) and [two-node interoperability acceptance](https://github.com/achillesromer-coder/LightSpeed/issues/161).

## Deployment acceptance (not completed by this branch)

1. Owner review and PR merge.
2. Host the folder on an approved HTTPS site so `index.html` and `catalogue.json` are same-origin and readable; verify browser request, CSP and mobile/keyboard controls.
3. Map Squarespace Data Directory to the gateway, **without replacing** the W1–W6 original application blocks. Verify links to the actual site's live page routes, not just the source-directory slugs.
4. Verify the published GET contains public-safe fields only. Check unauthenticated denial of private assets, revoked session, and protected endpoints.
5. Register a permissioned read-only proxy through **existing** DataSpace infrastructure if connected snapshots are needed. Do not create an unauthenticated write bridge.
6. Execute and independently reopen one bounded authorized owner job plus peer evidence before describing live rolling handshakes or autonomous workers.
7. Record URL, source commit SHA, browser/mobile screenshots, smoke-test receipt, timestamp and rollback route. Do not claim deployment on the strength of this source PR.

The public-site package created in ChatGPT is an input candidate for Squarespace editing, not proof of actual publication.
