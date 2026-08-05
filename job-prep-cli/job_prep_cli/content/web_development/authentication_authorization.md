# Authentication and Authorization

Auth questions are mandatory in backend and full-stack interviews for 15-20 LPA roles. Interviewers test JWT vs sessions, OAuth flows, and security pitfalls - often with a "how would you secure this API" design question.

## Authentication vs authorization

- **Authentication**: proving who you are (login).
- **Authorization**: deciding what you may do (roles, permissions).
- Flow: authenticate once -> issue credentials -> authorize every request against them.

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

## OAuth 2.0

- Lets users grant third-party apps access without sharing passwords.
- Roles: resource owner (user), client (app), authorization server, resource server.
- **Authorization code flow** (the secure one for web apps): user -> auth server -> code -> token exchange with client secret -> access token.
- **Implicit / PKCE** for SPAs and mobile; client credentials for machine-to-machine.
- Scopes limit what the token can do (`scope=read:orders`).
- OpenID Connect (OIDC) adds an identity layer on top (id_token, `sub`, claims).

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

## Common interview questions

- JWT vs session - when to use which?
- Walk me through the OAuth 2.0 authorization code flow.
- How do you securely store passwords?
- How would you implement "remember me"?
- What is the difference between authentication and authorization?
- How do you protect an API from CSRF and XSS?

## Tips and edge cases

- Draw the OAuth flow with arrows - the diagram is half the answer.
- Default recommendation for web apps: httpOnly Secure SameSite cookies with sessions (or short-lived JWTs + refresh tokens), bcrypt for passwords, RBAC for authorization.
- Mention token expiry, refresh rotation and revocation lists to show production thinking.
- Practice the "secure this endpoint" design question: auth, rate limit, ownership check, input validation, logging.

## Further Reading

- [OAuth 2.0 - oauth.net](https://oauth.net/2/) - Spec and flows explained.
- [JWT Introduction - jwt.io](https://jwt.io/introduction) - Structure and verification.
- [HTTP Cookies - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies) - Attributes and security.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) - The security checklist.
