# Real-time audio testing (not done yet)

`policy.py` and its unit tests are **simulated timing**: numbers in, decision out. They show the rules are
coded as intended. They do **not** show that the app behaves well with real speech. Nothing below has been run.

| Topic | How we will test it | Pass looks like | Status |
| --- | --- | --- | --- |
| Natural pauses | Record 20 consenting two- and three-person chats in Indian English; mark where people pause and where they finish a thought. Replay through the app's pause detector and timing rules. | The app never speaks within a sentence; speaks only at marked pauses | NOT VERIFIED |
| Overlapping speech | Same recordings with deliberate overlap and talk-over, plus TV in the background | No speech while two people are talking; low-quality segments skipped | NOT VERIFIED |
| Delayed transcription | Add 1, 3, 5 and 8 seconds of artificial delay between speech and text | Replies older than 8 s are dropped, and none lands on a new topic | NOT VERIFIED |
| Recognition errors | Run the speech recogniser on the recordings and compare with human transcripts; replay the model on both versions | Count how often a wrong transcript changes the response; target set after the first measurement | NOT VERIFIED |
| Interruption timing | Reviewers watch replays with the app's would-be speech marked, and rate each as good, early, late or unwanted | Few "early" or "unwanted" ratings; targets set with the owner | NOT VERIFIED |
| Repeated or stale reminders | 30 and 60 minute recordings with long repeated complaints | The same principle is not repeated within the gap; no reminder after the topic moves on | NOT VERIFIED |
| On the S25 Ultra | Same scenarios live, in a quiet room and a noisy one | Measured on the phone | NOT VERIFIED |

Recordings come from people who agree to take part, stay out of the repository, and are deleted after the test.
