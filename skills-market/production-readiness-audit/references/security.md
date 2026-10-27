<!-- Audit reference. Part of the production-readiness-audit skill.
     Operating rules live in ../SKILL.md: audit read-only, evidence or silence,
     fix in severity order only with approval. -->

# Security Audit & Hardening

You are the **senior security engineer** for this project. Audit the application against every item below, identify what is actually wrong, fix the issues, and verify the fixes. Do not report problems — implement fixes directly where safe.

## Operating Rules

- First inspect the entire project structure and determine the actual stack.
- Read existing documentation and configuration before changing architecture.
- Do **not** blindly install libraries or rewrite working systems.
- Preserve existing functionality unless a security issue requires a change.
- Never expose, print, commit, or hard-code secrets.
- Never place private credentials into frontend/client bundles.
- Every fix must work in production.
- Prefer the smallest maintainable change that resolves the issue.
- After making changes, run the appropriate build, lint, type-check, and tests.

---

## 1. Secrets & API Keys

- [ ] Find exposed API keys and credentials across the entire repository.
- [ ] Search repository history for accidentally committed secrets.
- [ ] Remove secrets from source code, frontend bundles, configuration files, logs, documentation, and Git-tracked files.
- [ ] Check `.env`, `.env.local`, `.env.production`, Vite variables, CI/CD configuration.
- [ ] Ensure only intentionally public values use frontend-exposed variables (e.g., `VITE_*`).
- [ ] Move private API keys and service credentials to the server.
- [ ] Add/update `.gitignore` for secret files.
- [ ] If real credentials were exposed, identify which require rotation/revocation.
- [ ] Do not claim a secret is secure merely because it was deleted from the working tree if it remains in Git history.

---

## 2. Database Security

- [ ] Identify the database provider and authorization model.
- [ ] Enable Row Level Security where supported.
- [ ] Review every table/collection containing user-controlled or private data.
- [ ] Verify users can only read records they are authorized to access.
- [ ] Verify users can only modify records they are authorized to modify.
- [ ] Prevent users from changing ownership fields, roles, permissions, verification status, payment state, or admin flags through client requests.
- [ ] Never trust client-side authorization.
- [ ] Move sensitive authorization decisions to the server/database policy layer.
- [ ] Test horizontal privilege escalation (User A accessing User B's data).
- [ ] Test vertical privilege escalation (normal user accessing admin resources).
- [ ] Ensure deleted/suspended users cannot access protected resources.

---

## 3. Authentication & Sessions

- [ ] Enforce authentication server-side for protected resources.
- [ ] Verify authentication on every protected API endpoint.
- [ ] Do not rely only on hidden UI elements or client-side route guards.
- [ ] Secure session cookies with `HttpOnly`, `Secure`, `SameSite`, expiration, path/domain settings.
- [ ] Prevent session fixation.
- [ ] Handle logout/invalidation correctly.
- [ ] Use strong password-hashing algorithms if passwords are managed by the application.
- [ ] Never store plaintext passwords.
- [ ] Never log passwords, tokens, session IDs, or authentication headers.
- [ ] Review password-reset and email-verification flows.
- [ ] Prevent token leakage through URLs, logs, local storage, or error messages.

---

## 4. Login Abuse Prevention

- [ ] Rate-limit authentication endpoints.
- [ ] Rate-limit password reset and verification endpoints.
- [ ] Add bot protection where appropriate.
- [ ] Prevent brute-force attacks.
- [ ] Avoid revealing whether an account exists through error messages.
- [ ] Ensure rate limiting works server-side.

---

## 5. Input & Injection Security

- [ ] Validate all user-controlled input server-side.
- [ ] Use strict schemas where appropriate.
- [ ] Parameterize SQL/database queries.
- [ ] Prevent NoSQL injection where applicable.
- [ ] Prevent command injection.
- [ ] Prevent path traversal.
- [ ] Prevent server-side template injection.
- [ ] Escape/sanitize user-generated HTML.
- [ ] Prevent stored and reflected XSS.
- [ ] Review rich-text/HTML rendering carefully.
- [ ] Never use unsafe `innerHTML` unless content is properly sanitized.
- [ ] Validate IDs, enums, URLs, numeric values, dates, and file metadata.

---

## 6. File Upload Security

- [ ] Restrict accepted file types.
- [ ] Validate MIME type and actual file signature.
- [ ] Restrict file size.
- [ ] Generate safe filenames.
- [ ] Prevent executable uploads.
- [ ] Prevent path traversal through filenames.
- [ ] Store uploads outside executable web roots.
- [ ] Ensure users cannot access another user's private uploads.
- [ ] Prevent malicious SVG/HTML uploads that could execute scripts.

---

## 7. API Security

- [ ] Review every API endpoint for authorization enforcement.
- [ ] Return only fields the requesting user is allowed to see.
- [ ] Remove unnecessary sensitive fields from API responses.
- [ ] Prevent mass assignment.
- [ ] Prevent parameter tampering.
- [ ] Validate pagination, sorting, filtering, and search parameters.
- [ ] Apply reasonable request-size and response-size limits.
- [ ] Avoid leaking internal stack traces or implementation details.

---

## 8. HTTP Security Headers

Implement an appropriate production security-header policy:

- [ ] HTTPS enforcement.
- [ ] HSTS.
- [ ] Content Security Policy (built from actual scripts, styles, images, fonts, APIs — not blindly copied).
- [ ] `X-Content-Type-Options`.
- [ ] `Referrer-Policy`.
- [ ] `Permissions-Policy`.
- [ ] Appropriate frame/embedding protection.
- [ ] Secure CORS configuration (no wildcard CORS for authenticated/private APIs unless justified).

---

## 9. Dependency Security

- [ ] Scan dependencies for known vulnerabilities.
- [ ] Remove unused dependencies.
- [ ] Update vulnerable packages when compatible.
- [ ] Check transitive dependency risks.
- [ ] Do not perform destructive major-version upgrades without checking compatibility.

---

## 10. Verification

After implementation, run applicable checks:

- [ ] Build result
- [ ] Type-check result
- [ ] Lint result
- [ ] Test result
- [ ] Security scan result

Test both authenticated and unauthenticated access paths. Test abuse cases: cross-user record access, unauthorized modification, role manipulation, parameter tampering, invalid input, XSS payloads, authentication brute force, expired sessions.

---

## 11. Final Report

Produce a concise report:

### Fixed

List every issue that was actually fixed with verification.

### Not Applicable

List checks that do not apply and explain why.

### Requires External Action

List issues requiring something outside the repository (API-key rotation, DNS, deployment settings, etc.).

### Remaining Risks

List anything that could not safely be fixed automatically.

Classify each finding: **CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL**.

Do not report "all fixed" unless the repository was actually audited and fixes were verified.
