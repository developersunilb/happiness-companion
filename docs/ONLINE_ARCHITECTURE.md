# Phase 1 online architecture (proposal, not approved, nothing built)

## 0. Definitive phases (version 2.2)

| Phase | Speech recognition | Contextual AI |
| --- | --- | --- |
| 1. Online MVP | On the phone | Secure online inference |
| 2. Hybrid transition | On the phone | On the phone |
| 3. Fully offline | On the phone | On the phone, all online dependencies removed |

Speech recognition is on the phone in **every** phase. Raw audio never leaves the phone, including Phase 1.
The online and on-device judges use the same application-facing interface (section 7). Privacy comes first, safety second,
contextual intelligence and timing third, convenience after that. Details: `PRIVACY_AND_SECURITY.md`.

Strategy in words: Phase 1 is the only phase where text is sent out. The local Ollama benchmark stays: it shows whether Phase 2 is possible,
and it decides which model we would put online.

No provider is selected. No paid service is bought or integrated without approval. Status: for approval.

## 1. Data flow

```
Phone: microphone -> speech to text (on the phone) -> last 60-90 s of text
   -- HTTPS/TLS, only when a judgement is needed -->
Relay we control: check app, rate limit -> model -> label only (principle, encourage, silence)
   <-- label --
Phone: timing and safety rules -> approved sentence -> Android voice
```

- Audio never leaves the phone, in any phase. Only the minimum recognised text needed is sent, which can still contain names and private matters,
  and the words of other people in the room.
- The reply is a label, never free text. The phone picks the sentence.
- The relay holds the model key; it never goes in the app.

## 2. What is transmitted, processed and kept

| Data | Sent? | Kept |
| --- | --- | --- |
| Audio | Never | Until turned into text, then discarded |
| Recognised text, last 60-90 s | Yes | Server memory for one request only |
| Label returned | Yes | Not stored |
| App-genuineness token | Yes | Not stored by us |
| IP address, request time | Unavoidable | Host access logs, shortest period the host allows |
| Account, name, contacts, history | Not collected | Not applicable |

## 3. Provider selection requirements
A provider or host is acceptable only if **all** of these are checked and written down before approval:
1. Written zero-retention or no-retention option for prompts and replies, switched on and verifiable (not only a default).
2. Written statement that content is not used for training, analytics, profiling or sharing.
3. Region of processing known, and acceptable for Indian users' data.
4. TLS 1.2 or higher; no third-party analytics or advertising components.
5. Abuse-monitoring storage is off, or opt-out is granted in writing.
6. Open model we can run unchanged offline later (for example the Qwen models in the benchmark).
7. Published price, a spending cap, and an exit path.
8. Legal review of the contract terms and data-processing terms.

Options noted on 15 December 2026 from provider documents, none verified in use:
- **Our own server running the open model** (recommended to evaluate first). We set the logging.
  Needs a paid host and upkeep; hosting company still controls the machine.
- **Amazon Bedrock.** Has a `none` retention mode that must be set; the default can retain for abuse checks; invocation
  logging is off by default. Availability of a suitable open model in the Mumbai region is unconfirmed.
- **Groq.** Not retained by default, but temporary logs up to 30 days unless Zero Data Retention is enabled; data stored in the US.

## 4. Security safeguards
- HTTPS only, certificate checks, no fallback to plain HTTP.
- App check (Play Integrity) so only the genuine app can call the relay; short-lived tokens; rate limits and a spending cap.
- Relay never writes request or reply bodies to disk or logs. Logs hold only time, size and status.
- No analytics, advertising or crash-reporting libraries in the app or relay.
- Secrets in the host's secret store; none in the app or repository.
- Periodic audit: a test that sends marker text and confirms it appears nowhere in logs or storage.

## 5. Fail-closed behaviour
On any failure the app stops sending, clears the recent text, stops reminders and tells the user in plain words.
It never switches to another service by itself. Triggers: TLS or certificate failure; relay unreachable or repeated timeouts;
app check failure; relay reports its no-retention settings are off; terms or provider changed without new consent;
user turned online processing off. Safety signals always lead to silence, online or not.

## 6. Transparency and consent
The screen shows Listening or Paused, "On this phone" or "Online", what is sent, to whom, and for how long it is kept,
with Start, Stop, Pause, an off switch for online processing and the privacy policy. Consent is asked before the first
online use. The app asks the user to tell everyone present and get their agreement.

## 7. One interface, two judges
The app talks to one `ContextJudge` interface: input is the recent recognised text and a few timing facts; output is one
label (SILENCE, ENCOURAGE or P1-P5) and nothing else. There is an online implementation and an on-device implementation.
Both must pass the same benchmark. Timing rules, safety rules and approved sentences stay on the phone in every phase.
Phase 2 swaps the judge to the on-device model; online becomes optional or is switched off. Phase 3 deletes the online
implementation and the internet permission, and the build fails if either returns.

## 7b. No speaker identification
The app cannot tell who is speaking and must not assume that a positive remark comes from the person who was
frustrated earlier. When it is unclear who spoke: no principle is spoken, encouragement uses neutral wording (not praise of
a particular person), and silence is preferred when speaking could confuse. No voiceprints without separate approval.
The timing rules enforce this (`attribution_clear`) and the benchmark has `attribution-unclear` cases.
Whether Phase 1 is needed at all depends on the benchmark: if a small model passes, we can skip online.

## 8. Draft texts (for legal review; [brackets] to fill)
**Microphone:** "The app listens only after you tap Start, and only while it is on screen. Audio stays on this phone and is not recorded."

**Online consent:** "To decide whether to speak, the app sends the last [90] seconds of recognised text, not audio, to [our server, hosted by NAME in COUNTRY]. It is encrypted in transit, used only to answer that request, and not stored or used for training. This can include what others near you say, so tell them and get their agreement. You can turn this off at any time. Agree / Not now"

**Limitations and AI disclaimer:** "This app offers reflections inspired by Art of Living knowledge points. It is not medical, psychological, therapeutic, legal or emergency advice, and it cannot reliably detect distress or danger. It uses AI and can mishear, misjudge or speak at the wrong moment. If someone may be in danger, contact local emergency services (112 in India)."

**Encouragement tone rule:** plain, short and warm; never "good job", never praising the person for being calm, never repeating a principle. Example: "That's a lovely shift in perspective. You're on the right path."
