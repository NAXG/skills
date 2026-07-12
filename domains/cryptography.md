# Cryptography Security Audit Module

> Loaded when the project has encryption/signing/JWT/key management operations

## Verification Focus

### Key Management
- [ ] Are there plaintext keys in source code/configuration files
- [ ] Do environment variable names have default value fallbacks in code
- [ ] Do keys have rotation mechanisms and expiration times
- [ ] Is key storage using a dedicated key management service (KMS/Vault)

### JWT
- [ ] Is the signature verified (cannot just decode without verify)
- [ ] Is the `alg` field checked (preventing `none` algorithm attacks)
- [ ] Are `exp`/`iss`/`aud` fields checked
- [ ] Is the signing algorithm strength sufficient (HS256 requires minimum 256-bit key)
- [ ] Is the token validity period reasonable (no more than 24 hours)
- [ ] Is the Refresh Token mechanism secure

### Encryption Algorithms
- [ ] Symmetric encryption: using AES-GCM/ChaCha20-Poly1305 (not DES/RC4/ECB mode)
- [ ] Is IV/Nonce randomly generated (cannot be fixed/predictable)
- [ ] RSA key length >= 2048 bits, Padding uses OAEP
- [ ] Password hashing: using bcrypt/argon2 (not MD5/SHA direct hashing)
- [ ] Data integrity: using SHA-256+ (not MD5/SHA-1)

### Random Numbers & TLS
- [ ] Do security scenarios use CSPRNG (not Math.random/random.randint)
- [ ] TLS minimum version >= 1.2, certificate verification not disabled
- [ ] Is the HSTS header set

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis when available, expand to project-specific wrappers, read each candidate in context, and do not treat matches or zero results as security conclusions.

## Cross-References

- Related domain modules: domains/authentication.md (password storage)
