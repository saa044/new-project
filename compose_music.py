#!/usr/bin/env python3
"""Original underscore for Magnetic. No licensed music, everything synthesised.

A slow, warm, slightly deadpan bed: electric-piano-ish chords, a soft bass,
and a sparse plucked melody that never quite resolves. Built to sit under
narration at roughly -26 dB, so it must be mixed low.

    python3 compose_music.py                 # 3-minute bed -> assets/underscore_ep01.wav
    python3 compose_music.py --seconds 660   # episode-length bed
"""

import argparse
import os
import wave

import numpy as np

RATE = 48000
BPM = 72.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT

# Am7 - Fmaj7 - Cmaj7 - G6, one bar each, looped
PROGRESSION = [
    (57, [60, 64, 67, 71]),   # A  : A C E G
    (53, [57, 60, 64, 69]),   # F  : A C E F
    (48, [55, 59, 64, 67]),   # C  : G B E G
    (55, [59, 62, 67, 71]),   # G  : B D G B
]

# sparse melody: (bar, beat, midi note, length in beats)
MELODY = [
    (0, 1.5, 76, 0.9), (0, 3.0, 72, 0.6),
    (1, 2.0, 69, 1.1),
    (2, 1.0, 71, 0.7), (2, 2.5, 67, 0.9),
    (3, 3.0, 74, 1.4),
]


def midi_hz(n):
    return 440.0 * 2 ** ((n - 69) / 12.0)


def epiano(freq, dur, amp=0.22):
    """Soft electric piano: a few partials with a bell-ish decay."""
    t = np.arange(int(dur * RATE)) / RATE
    env = np.exp(-t * 2.6) * (1 - np.exp(-t * 240))
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t)
        + 0.32 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t * 4.0)
        + 0.14 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t * 6.5)
        + 0.05 * np.sin(2 * np.pi * 4.02 * freq * t) * np.exp(-t * 9.0)
    )
    return amp * sig * env


def pluck(freq, dur, amp=0.16):
    """Marimba-ish pluck for the melody."""
    t = np.arange(int(dur * RATE)) / RATE
    env = np.exp(-t * 5.2) * (1 - np.exp(-t * 500))
    sig = (
        np.sin(2 * np.pi * freq * t)
        + 0.45 * np.sin(2 * np.pi * 3.01 * freq * t) * np.exp(-t * 9)
        + 0.18 * np.sin(2 * np.pi * 5.4 * freq * t) * np.exp(-t * 14)
    )
    return amp * sig * env


def bass(freq, dur, amp=0.20):
    t = np.arange(int(dur * RATE)) / RATE
    env = np.exp(-t * 1.5) * (1 - np.exp(-t * 60))
    return amp * (np.sin(2 * np.pi * freq * t) + 0.2 * np.sin(2 * np.pi * 2 * freq * t)) * env


def add(buf, sig, at):
    start = int(at * RATE)
    end = min(len(buf), start + len(sig))
    if start >= len(buf):
        return
    buf[start:end] += sig[: end - start]


def build(seconds):
    total = int(seconds * RATE)
    left = np.zeros(total, dtype=np.float64)
    right = np.zeros(total, dtype=np.float64)

    loop_len = len(PROGRESSION) * BAR
    loops = int(np.ceil(seconds / loop_len)) + 1

    for loop in range(loops):
        base = loop * loop_len
        if base > seconds:
            break
        for bar, (root, chord) in enumerate(PROGRESSION):
            bar_at = base + bar * BAR
            if bar_at > seconds:
                continue
            # chord swell, lightly rolled
            for k, note in enumerate(chord):
                sig = epiano(midi_hz(note), BAR * 1.15, amp=0.15 if k else 0.18)
                pan = 0.35 + 0.3 * (k / max(1, len(chord) - 1))
                add(left, sig * (1 - pan), bar_at + k * 0.045)
                add(right, sig * pan, bar_at + k * 0.045)
            # bass on one and three
            for beat in (0, 2):
                sig = bass(midi_hz(root - 12), BEAT * 1.6, amp=0.17)
                add(left, sig * 0.5, bar_at + beat * BEAT)
                add(right, sig * 0.5, bar_at + beat * BEAT)

        # melody, thinned out every other loop so it never feels like a hook
        if loop % 2 == 0:
            for mbar, beat, note, length in MELODY:
                at = base + mbar * BAR + beat * BEAT
                if at > seconds:
                    continue
                sig = pluck(midi_hz(note), length * BEAT * 1.4, amp=0.13)
                add(left, sig * 0.62, at)
                add(right, sig * 0.40, at)

    # gentle stereo width + soft top-end roll-off via a tiny moving average
    kernel = np.ones(5) / 5.0
    left = np.convolve(left, kernel, mode="same")
    right = np.convolve(right, kernel, mode="same")

    # fade in and out so the bed can be looped cleanly
    fade = int(2.0 * RATE)
    ramp = np.linspace(0, 1, fade)
    left[:fade] *= ramp
    right[:fade] *= ramp
    left[-fade:] *= ramp[::-1]
    right[-fade:] *= ramp[::-1]

    peak = max(np.max(np.abs(left)), np.max(np.abs(right))) or 1.0
    left *= 0.35 / peak          # sits well under speech without extra gain
    right *= 0.35 / peak

    stereo = np.stack([left, right], axis=1)
    return (stereo * 32767).astype("<i2")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=180.0)
    ap.add_argument("--out", default="assets/underscore_ep01.wav")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    audio = build(args.seconds)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(audio.tobytes())
    print(f"wrote {args.out}  {args.seconds:.0f}s  {RATE} Hz stereo")


if __name__ == "__main__":
    main()
