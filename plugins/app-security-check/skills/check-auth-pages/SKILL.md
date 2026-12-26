---
name: check-auth-pages
description: Security checklist for login, registration and reset password features, covering brute force, bots, account enumeration, reset tokens, passwords, sessions, OTP, MFA and social login. Used by the security-check skill. Use directly when the user asks to review only login, signup, forgot password or reset password security.
---

# Login, Register and Reset Password

Summary: Brute force and bots, account enumeration, reset tokens, password storage, sessions, OTP/MFA and social login.

Finding prefix: `AUTH`

If the user invoked this skill directly, follow the `app-security-check:security-check` skill with this check already selected. Don't review in the main conversation.

## Where to look

- Routes and screens: `login`, `signin`, `register`, `signup`, `forgot`, `reset`, `verify`, `otp`, `logout`, `refresh`, `oauth`
- Security setup: Spring `SecurityFilterChain`, Express or Nest middleware, Django settings, Laravel guards, ASP.NET Identity
- Password hashing, token creation and validation, user entity and database migrations
- Mail and SMS senders and their templates
- CORS, CSRF, cookie and header config; nginx, Docker and gateway files; environment files

Include admin, mobile and older API versions (`/v1`, `/internal`). They often miss controls that the main route has.

## A. All auth endpoints

| # | Check | Start at |
|---|---|---|
| A1 | Login, register, forgot, reset, OTP verify and resend are rate limited on the server, by account AND by IP | High |
| A2 | Client IP is taken from `X-Forwarded-For` only behind a trusted proxy, or limits can be bypassed | Medium |
| A3 | Rate limit counters are shared across instances and survive a restart when more than one instance runs | Low |
| A4 | A CAPTCHA or bot check token is verified on the SERVER, fails closed, and is required by the API, not only shown in the UI | High on register and forgot, Medium on login |
| A5 | No SQL, NoSQL, LDAP or template injection through any field, including JSON operators such as `{"$ne":null}` | Critical |
| A6 | Server-side validation of type, length and format, including a maximum password length | Medium |
| A7 | CSRF protection when auth uses cookies; CORS doesn't reflect any origin with credentials | High |
| A8 | Passwords, OTPs, tokens and reset links are never logged, sent to analytics, put in query strings or returned by an API | High |
| A9 | No default, hard-coded or test accounts, master passwords, fixed OTPs, or bypass flags active in production | Critical |
| A10 | HTTPS enforced with HSTS; CSP, `frame-ancestors`, `nosniff`, and `no-store` on auth responses | Low |
| A11 | Auth events are logged (success, failure, reset, lockout) without secrets | Low |

## B. Login

| # | Check | Start at |
|---|---|---|
| B1 | Same message, status and similar timing for unknown user, wrong password and locked account; a dummy hash runs when no user exists | Medium |
| B2 | Repeated failures cause growing delays, not a permanent lock that lets an attacker shut users out | Medium |
| B3 | Session ID changes at login; cookies are `HttpOnly`, `Secure` and `SameSite` | High |
| B4 | JWT: algorithm pinned, signature, expiry and issuer verified, strong secret that is NOT committed to the repository, short access token life | Critical if forgeable or the live secret is committed |
| B5 | Refresh tokens are stored hashed, rotated and revocable | Medium |
| B6 | Long-lived tokens are not in `localStorage`, where any XSS can read them | Medium |
| B7 | Logout ends the session on the server | Medium |
| B8 | Redirect after login (`returnUrl`, `next`) accepts only local or allowlisted targets | Medium |
| B9 | Inactive, unverified or blocked users are refused by the server, on refresh too | High |
| B10 | MFA can't be skipped by calling the next endpoint, codes are limited and single-use, and admins must use it | High |
| B11 | Every member and admin API enforces authentication and role on the server; UI route guards don't count | Critical |
| B12 | Social login verifies the token's signature, audience, issuer and nonce/state, and links accounts only on a verified email | Critical |

## C. Registration

| # | Check | Start at |
|---|---|---|
| C1 | The response doesn't reveal that an email or phone is already registered | Medium |
| C2 | The account stays inactive until the email or phone is verified with an expiring, single-use code | High |
| C3 | Client-sent `role`, `isAdmin`, `status`, `verified`, `balance`, `referrer` and similar are ignored (use a request DTO, not the entity) | Critical if it grants privilege |
| C4 | Passwords hashed with Argon2id, bcrypt, scrypt or PBKDF2 at a current cost; not plain, reversible, MD5 or SHA alone | Critical |
| C5 | bcrypt's 72-byte limit is handled | Low |
| C6 | Policy: 15+ characters when the password is the only factor, 8+ with MFA (NIST SP 800-63B), at least 64 allowed, common or breached passwords blocked | Medium |
| C7 | Email and username are normalised (case, spaces, Unicode) and unique in the DATABASE, so parallel requests can't create duplicates | Medium |
| C8 | Name and profile fields are encoded wherever shown, including in admin screens and emails | High |
| C9 | SMS or email OTP sending is capped per recipient, per IP and per day, to stop message bombing and SMS cost fraud | High |

## D. Forgot and reset password

| # | Check | Start at |
|---|---|---|
| D1 | The API that sets a password demands a valid token or a current session; no route accepts just an email or user ID | Critical |
| D2 | The user comes from the stored token, never from an email or ID in the same request | Critical |
| D3 | Token has 128+ bits from a secure generator; not `Math.random`, `java.util.Random`, a timestamp, sequential ID or hash of the email | Critical |
| D4 | Token is stored hashed, expires (about 15-30 minutes), works once, and is cancelled by a newer request | High |
| D5 | Single use holds under parallel requests (atomic update or lock) | Medium |
| D6 | OTP reset: attempts capped per code and per account, code tied to the user and purpose, and the final step re-checks proof of OTP | Critical if uncapped or unbound |
| D7 | Same reply and similar timing whether or not the account exists; mail is queued | Medium |
| D8 | Link is built from a configured base URL, not `Host` or `X-Forwarded-Host` | High |
| D9 | Token doesn't leak through `Referer`, third-party scripts or logs | Medium |
| D10 | Opening the link doesn't use up the token; only the submit does, so mail scanners can't break it | Low |
| D11 | A successful reset ends other sessions and refresh tokens, and notifies the user | Medium |
| D12 | Reset doesn't bypass MFA or reactivate a blocked account | High |
| D13 | The new password follows the registration policy and hashing | Medium |
| D14 | Changing password, email or phone while signed in requires the current password or fresh authentication | High |

## Note on non-members

Login and reset pages have to be public, so an anonymous visitor reaching them is NOT a finding. Judge whether the endpoints resist abuse and reveal nothing. Do report an admin login or admin API exposed with no extra protection (network restriction or MFA), starting at Medium.
