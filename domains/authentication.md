# Authentication Security Audit Module

> Scope: All projects with user authentication functionality
> Related dimensions: D2 (Authentication & Session Management), D6 (Credential Storage Security)
> Loaded when login/registration/password-related functionality is detected

## Verification Focus

- [ ] Is password storage using bcrypt/argon2/scrypt (not MD5/SHA)
- [ ] Is the password policy reasonable (minimum length, complexity, not in common password lists)
- [ ] Is the session ID regenerated after login (session fixation prevention)
- [ ] Does the login endpoint have rate limiting
- [ ] Are login error messages uniform (not revealing whether user exists)
- [ ] Are Session Cookies set with HttpOnly + Secure + SameSite
- [ ] Do sessions have absolute and idle timeouts
- [ ] Is the "remember me" token securely generated and revocable
- [ ] Does the password reset token have an expiration time and single-use enforcement
- [ ] Is MFA enforced server-side (cannot skip MFA step to directly access protected resources)
- [ ] Does logout properly destroy the server-side session

## Framework-Specific Pitfalls

- **Flask**: `session.regenerate()` must be called manually; session is not regenerated after login by default
- **Spring Security**: `sessionManagement().sessionFixation()` requires explicit configuration
- **Django**: `login()` automatically rotates session, but custom authentication flows may miss this
- **Express/Passport**: `req.session.regenerate()` must be called manually

## Candidate Discovery

Use the APIs, framework signals, and non-obvious pitfalls in this module as candidate anchors. Prefer language-aware analysis when available, expand to project-specific wrappers, read each candidate in context, and do not treat matches or zero results as security conclusions.

## Cross-References

- Related domain modules: domains/authorization.md (authorization checks), domains/cryptography.md (password hashing & JWT), domains/api-security.md (API authentication)
