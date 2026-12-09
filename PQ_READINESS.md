# Post-Quantum Readiness — Zero Romance

## Exposure
- Algorithm: RSA (conceptual, concealment demo).
- RSA is broken by Shor's algorithm on a sufficiently large quantum computer. No such machine exists today.

## Status (2026-12)
- No public evidence that AI or quantum computers have compromised the signature algorithms in use.
- Google estimate: fewer than 500,000 physical qubits could break elliptic-curve cryptography. Largest chip reported has 1,121 qubits (about 446 times short).
- Google has set 2029 as its own deadline to move to post-quantum cryptography.

## Action
- This repo is a concept demo. No production keys. No migration needed now.
- If productized: do not use RSA for new keys. Use ML-DSA (Dilithium) or SLH-DSA (SPHINCS+) when stdlib support lands.
- Keep all key material out of the repo (see .gitignore).
