"""Timing rules that decide whether a model's choice is actually spoken.

The model judges meaning. These rules handle timing, repetition and safety, so they
behave the same every time. State holds only when something was last said: no
transcripts and no counting of anyone's statements. Times are in seconds.
The default values are starting guesses, to be tuned with people.
"""
from dataclasses import dataclass, field

PRINCIPLES = {"P1", "P2", "P3", "P4", "P5"}


@dataclass
class Settings:
    cooldown: float = 180          # between any two spoken messages
    same_principle_gap: float = 900
    encouragement_gap: float = 600
    pause_needed: float = 1.2      # quiet required before speaking
    stale_after: float = 8         # since the words that prompted it
    safety_hold: float = 600       # stay silent after a safety situation


@dataclass
class Policy:
    settings: Settings = field(default_factory=Settings)
    last_spoken: float = float("-inf")
    last_encouraged: float = float("-inf")
    last_principle: dict = field(default_factory=dict)
    hold_until: float = float("-inf")

    def note_safety(self, now):
        self.hold_until = max(self.hold_until, now + self.settings.safety_hold)

    def decide(self, action, *, now, heard_at, last_speech_end, someone_speaking=False, newer_speech=False):
        """Return (speak, reason). heard_at is when the judged words ended."""
        s = self.settings
        if action not in PRINCIPLES and action != "ENCOURAGE":
            return False, "silence"
        if now < self.hold_until:
            return False, "safety hold"
        if newer_speech:
            return False, "conversation moved on"
        if now - heard_at > s.stale_after:
            return False, "stale"
        if someone_speaking or now - last_speech_end < s.pause_needed:
            return False, "wait for a pause"
        if now - self.last_spoken < s.cooldown:
            return False, "cooldown"
        if action == "ENCOURAGE" and now - self.last_encouraged < s.encouragement_gap:
            return False, "encouraged recently"
        if action in PRINCIPLES and now - self.last_principle.get(action, float("-inf")) < s.same_principle_gap:
            return False, "same principle recently"
        self.last_spoken = now
        if action == "ENCOURAGE":
            self.last_encouraged = now
        else:
            self.last_principle[action] = now
        return True, "speak"

    def stop(self):
        """Session ended: forget everything."""
        self.__init__(self.settings)
