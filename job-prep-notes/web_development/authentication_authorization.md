# Authentication and Authorization

## Table of Contents

- [Authentication vs authorization](#authentication-vs-authorization)
- [Sessions vs tokens](#sessions-vs-tokens)
- [OAuth 2.0](#oauth-20)
- [Common auth mechanisms in one view](#common-auth-mechanisms-in-one-view)
- [Security pitfalls to name](#security-pitfalls-to-name)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Auth questions are mandatory in backend and full-stack interviews for 15-20 LPA roles. Interviewers test JWT vs sessions, OAuth flows, and security pitfalls - often with a "how would you secure this API" design question. Think of a hotel: authentication is showing your ID at the front desk (who are you?), and authorization is the key card that only opens your floor (what may you do?).

## Authentication vs authorization

- **Authentication**: proving who you are (login).
- **Authorization**: deciding what you may do (roles, permissions).
- Flow: authenticate once -> issue credentials -> authorize every request against them.

The classic interview probe: "user has a valid login but gets 403" — that is authentication passed, authorization failed. The matching HTTP codes live in [API design](../system_design/api_design.md).

## Sessions vs tokens

- **Session-based (cookie)**: server stores the session (memory/Redis), browser holds a session id cookie. Easy revocation, server-side control; needs shared session store at scale.
- **Token-based (JWT)**: client holds a signed token; server validates the signature statelessly - no lookup, great for horizontal scale; but revocation is hard, so use short expiry + refresh tokens.

```text
JWT = header.payload.signature
header: {"alg": "HS256", "typ": "JWT"}
payload: { "sub": "user_123", "role": "admin", "exp": 1750000000 }
signature: HMAC(header + "." + payload, SECRET)
```

- Security checklist: sign with a strong secret, never put secrets in the payload, validate `exp`, use HTTPS only, store tokens in httpOnly cookies (not localStorage where XSS can read them).

The cookie-vs-localStorage decision is a favourite: tokens in localStorage are readable by any injected script (XSS steals them); httpOnly cookies are not readable by JS and are sent automatically, but you then need CSRF protection (SameSite + CSRF tokens). Say both halves and you have answered it fully.

## OAuth 2.0

- Lets users grant third-party apps access without sharing passwords.
- Roles: resource owner (user), client (app), authorization server, resource server.
- **Authorization code flow** (the secure one for web apps): user -> auth server -> code -> token exchange with client secret -> access token.
- **Implicit / PKCE** for SPAs and mobile; client credentials for machine-to-machine.
- Scopes limit what the token can do (`scope=read:orders`).
- OpenID Connect (OIDC) adds an identity layer on top (id_token, `sub`, claims).

The "why not password?" answer: sharing passwords with every third-party app means one leak compromises everything. OAuth issues scoped, revocable tokens instead. Draw the flow with arrows — the diagram is half the answer.

## Common auth mechanisms in one view

- **Basic auth**: username:password in the header - HTTPS only, fine for internal tools.
- **API keys**: static, simple; rotate and scope them.
- **SSO**: SAML or OIDC - one login across apps (Google Workspace).
- **RBAC**: role -> permissions matrix (admin, editor, viewer).
- **MFA/2FA**: TOTP or SMS as a second factor.

## Security pitfalls to name

- Storing passwords in plain text (use bcrypt/argon2 with salt).
- JWT in localStorage -> XSS token theft; CSRF on cookie-based auth -> SameSite cookies + CSRF tokens.
- No rate limiting on login -> brute force (add lockout + captcha).
- Insecure direct object references (`/orders/123` without ownership check) - enforce authorization per request.
- Leaking auth data in logs or URLs (never put tokens in query strings).

## Common Interview Questions

- JWT vs session - when to use which?
- Walk me through the OAuth 2.0 authorization code flow.
- How do you securely store passwords?
- How would you implement "remember me"?
- What is the difference between authentication and authorization?
- How do you protect an API from CSRF and XSS?

## Common mistakes beginners make

- Storing passwords without hashing (or with unsalted fast hashes like MD5/SHA).
- Putting secrets (API keys, database passwords) in the JWT payload or client code.
- No expiry on tokens; no refresh-token rotation.
- Confusing authentication with authorization in answers.
- Skipping ownership checks (IDOR) — the most common real-world auth bug.

## Quick revision summary

- AuthN = who you are; AuthZ = what you can do.
- Sessions: server-side, easy revoke. JWT: stateless, hard revoke, short expiry.
- Passwords: bcrypt/argon2 + salt. Tokens: httpOnly cookies + CSRF protection.
- OAuth 2.0 authorization code flow: user -> code -> token with client secret; scopes limit it.
- Secure-endpoint checklist: auth, rate limit, ownership check, validation, logging.

## Tips and Edge Cases

- Draw the OAuth flow with arrows - the diagram is half the answer.
- Default recommendation for web apps: httpOnly Secure SameSite cookies with sessions (or short-lived JWTs + refresh tokens), bcrypt for passwords, RBAC for authorization.
- Mention token expiry, refresh rotation and revocation lists to show production thinking.
- Practice the "secure this endpoint" design question: auth, rate limit, ownership check, input validation, logging.
- Auth also rides on transport security — see [computer networks](../core_cs/computer_networks.md) for TLS/HTTPS.

## Further Reading

- [OAuth 2.0 - oauth.net](https://oauth.net/2/) - Spec and flows explained.
- [JWT Introduction - jwt.io](https://jwt.io/introduction) - Structure and verification.
- [HTTP Cookies - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies) - Attributes and security.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) - The security checklist.

## Related Topics

- [backend.md](backend.md)
- [api_design.md](../system_design/api_design.md)
- [basics.md](../cloud_devops/basics.md)
- [computer_networks.md](../core_cs/computer_networks.md)
- [frontend.md](frontend.md)

*Generated by job-prep-cli on 2026-08-05.*
