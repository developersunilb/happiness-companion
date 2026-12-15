# Privacy and security requirements (proposal for approval; nothing built)

Order of priority: privacy, then safety, then contextual intelligence and natural timing, then convenience.
This document does not claim zero data leakage or absolute security. No provider is chosen, no account is created and
nothing is bought without approval, so some answers below are marked **to be fixed when a provider is approved**.

## 1. Conversation data

| Data | Leaves the phone? | Where it goes | Who can access it | How long it is available |
| --- | --- | --- | --- | --- |
| Raw audio | **Never, in any phase** | Phone memory only | The app, while running | Until turned into text, then discarded; never written to storage |
| Recognised text | Phase 1 only: the minimum needed, about the last 60-90 s | Phone, then the online service over TLS | App; the online service's running process; [other staff access: to be fixed when provider approved, must be none by default] | Phone: ages out in 60-90 s and is cleared on Stop. Server: memory for the length of one request |
| Temporary context (recent text, times the app last spoke) | No (only the text above is sent) | Phone memory | The app | Cleared on Stop; times of last messages only |
| AI classification and response (label, then approved sentence) | The label comes back in the reply | Phone | The app | Not stored; the sentence is spoken, not logged |

No permanent transcript or audio is stored, and nothing in conversation data is used for model training.

## 2. Technical metadata

| Data | Where | Who can access | How long |
| --- | --- | --- | --- |
| IP address | Network, host, relay | [host and our administrators: to be fixed when provider approved] | Shortest the host allows; stated in the policy |
| Request timestamps and sizes | Relay and host logs | Our administrators only | [period to be fixed; proposed 7 days] |
| Authentication metadata (app check result, token id) | Relay | Our administrators only | Same as logs; tokens expire in minutes |
| Infrastructure logs | Host | [host staff: to be fixed when provider approved] | Per host policy; must contain no request or reply content |

Metadata is not conversation content, but it can still reveal that someone used the app and when. The policy says so.

## 3. Requirements (all must hold before any online test with real people)
1. TLS 1.2 or higher for all network communication; no plain HTTP; certificate checks; no fallback.
2. No request-body or reply-body logging, at any layer, ever.
3. No transcript in application logs, server logs, crash reports or error messages. A test sends marker text and checks it appears in no log or storage.
4. No analytics, advertising or crash-reporting SDKs in the app or service.
5. Restricted server access: named administrators only, multi-factor sign-in, access logged, no shared accounts.
6. Short-lived credentials: tokens valid for minutes; no long-lived secret in the app; the model key stays on the server.
7. Verified provider retention and training policies: written terms checked before approval, zero-retention setting actually enabled and re-checked, not assumed from a default.
8. No unapproved third-party processing and no fallback provider. If the approved service fails, the app stops.
9. Emergency shutdown: one switch, held by the owner, that makes the service refuse all requests. The app treats a refusal, "disabled" notice or unreachable service as an instruction to stop sending, clear recent text and stop reminders.
10. Fail closed whenever a safeguard cannot be verified (certificate, app check, retention setting, terms version, clock, service status). Nothing is sent and the user is told in plain words.
11. Only the minimum recognised text needed is sent, no names or contact data are collected, and there is no account.
12. The same checks are repeated at each release, by someone other than the author.

## 4. Residual risks (stated honestly; also stated in the user-facing policy)
- Recognised text can contain names, health, money and other people's private words. Once sent, it exists briefly on someone else's computer. We can reduce and check this; we cannot make it impossible to misuse.
- We cannot prove that a provider or host never retains anything. We rely on written terms, settings and audits, which can be wrong or change.
- Anyone near the phone is recorded by the microphone, whether or not they agreed. The app asks the user to tell everyone present.
- A compromised phone, server or administrator account could expose content in transit or in memory. No system is absolutely secure.
- Speech recognition and the AI can be wrong. A wrong reminder at a sensitive moment can hurt.
- Android and the phone's own voice engine are outside our control.
- Legal duties under Indian data protection law have not been checked by a lawyer.

## 5. Draft sentences for the user-facing policy (for legal review)
"In the online version, the app turns your speech into text on your phone and sends only the most recent short piece of
that text, over an encrypted connection, to our service so that it can decide whether to speak. We do not send audio. We
do not keep the text, record it or use it to train AI. Our service and hosting company can still see technical details such as
your IP address and when a request was made, for up to [period]. These are the risks that remain: [section 4 in plain words].
We cannot promise that nothing can ever go wrong. You can turn online processing off at any time."

## 6. Status
Not built, not audited, no provider approved. All items are NOT VERIFIED until a provider is approved and tested.
