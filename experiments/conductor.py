"""Prototype: deterministic sample clock and conservative melodic response planning.
Input features must come from a separate vocal analyzer; no audio inference here.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite

@dataclass(frozen=True)
class Phrase:
    end_sample: int
    confidence: float
    notes: tuple[int, ...]
    next_vocal_sample: int | None = None

class Conductor:
    def __init__(self, bpm=66, sample_rate=48000):
        if not isfinite(bpm) or bpm <= 0 or sample_rate <= 0:
            raise ValueError("invalid clock")
        self.period = Fraction(60 * sample_rate, 1) / Fraction(str(bpm))
        self.sample_rate = sample_rate
        self.last_end = -1
        self.last_instrument = None

    def tick(self, subdivision):
        return round(self.period * subdivision / 2)

    def rhythm(self, bars):
        for i in range(bars * 8):
            yield self.tick(i), "stick"
            if i % 2 == 0:
                yield self.tick(i), "zir_dum" if i % 4 == 0 else "zir_tak"

    def response(self, phrase):
        if (not 0.85 <= phrase.confidence <= 1 or not phrase.notes
                or phrase.end_sample < 0 or phrase.end_sample <= self.last_end
                or phrase.next_vocal_sample is None):
            return None
        # Offline scheduling: reserve a known vocal-free window.
        step = self.period / 2
        start_index = max(0, -(-Fraction(phrase.end_sample + round(.08*self.sample_rate)) // step))
        start = self.tick(start_index)
        end = self.tick(start_index + 2)
        if end + round(.08*self.sample_rate) > phrase.next_vocal_sample:
            return None
        instrument = "qanun" if self.last_instrument != "qanun" else "ney"
        self.last_end = phrase.end_sample
        self.last_instrument = instrument
        return {"instrument": instrument, "start_sample": start, "end_sample": end,
                "notes": tuple(reversed(phrase.notes[-3:]))}
