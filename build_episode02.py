#!/usr/bin/env python3
"""Build Episode 2: scene audio, scene video, and the assembled episode.

Stages (all optional, run in order):
    python3 build_episode01.py --audio     # scene mixes + scene_seconds.json
    python3 build_episode01.py --video     # 10 scene segments from frames
    python3 build_episode01.py --assemble  # concat, music bed, final mp4

Format: 1280x720, 24 fps, H.264 + AAC 48 kHz stereo, 660 s.
"""

import argparse
import json
import os
import subprocess
import sys
import wave

import imageio_ffmpeg

EP = "episodes/episode02"
TARGET_SCENE = 66.0
PAD_AFTER_AUDIO = 1.2
GAP_NARRATION = 0.60
GAP_EXTRA = 0.55            # between the original narration and the voice-pass addition
GAP_LINE = 0.35
TAIL = 0.50
RATE = 48000
CH = 2
WIDTH = 2
FPS = 24
XFADE = 0.6
MUSIC_GAIN_DB = -11.0   # bed sits well under speech so gaps do not read as "music only"
FRAMES = 8
OUT_W, OUT_H = 1280, 720

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

def dialogue_order():
    """Scene -> clip filenames, in script order, resolved from the plan file.

    Clips are named dlg_sNN_<role>_<letter>.mp3 with the letter counting each
    role's own lines inside that scene, so the plan is the only source of truth
    for interleaving order.
    """
    plan = json.load(open(f"{EP}/dialogue_plan_ep02.json"))
    order = {}
    for scene in plan["scenes"]:
        counts, clips = {}, []
        for line in scene["dialogue"]:
            role = line["role"].lower()
            counts[role] = counts.get(role, 0) + 1
            name = f"dlg_s{scene['scene']:02d}_{role}_{chr(96 + counts[role])}.mp3"
            if not os.path.exists(f"{EP}/audio/{name}"):
                raise SystemExit(f"missing clip {name} for scene {scene['scene']}")
            clips.append(name)
        order[scene["scene"]] = clips
    return order


SCENE_TITLES = {
    1: "Three Days", 2: "Fifteen Feet", 3: "The Clipboard", 4: "The Specimen",
    5: "Outside the Radius", 6: "The Control", 7: "The Paper", 8: "The Rules",
    9: "The Tea", 10: "The Sphere",
}


def run(cmd, quiet=True):
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        tail = (out.stderr or out.stdout or "")[-1500:]
        raise SystemExit(f"ffmpeg failed:\n{' '.join(cmd[:12])} ...\n{tail}")
    return out


# ---------------------------------------------------------------- audio stage

def pcm(path):
    out = subprocess.run(
        [FFMPEG, "-v", "error", "-i", path, "-f", "s16le",
         "-acodec", "pcm_s16le", "-ac", str(CH), "-ar", str(RATE), "-"],
        capture_output=True)
    if out.returncode != 0:
        raise SystemExit(f"decode failed: {path}")
    return out.stdout


def silence(seconds):
    return b"\x00" * (int(round(seconds * RATE)) * CH * WIDTH)


def write_wav(path, data):
    with wave.open(path, "wb") as w:
        w.setnchannels(CH)
        w.setsampwidth(WIDTH)
        w.setframerate(RATE)
        w.writeframes(data)


def spread_pauses(data, target_seconds, max_gap=1.35):
    """Even out the air: instead of one long silence at the end of the scene,
    push it into the natural pauses between sentences (capped per gap) so no
    single stillness lasts longer than ~1.35 s."""
    import numpy as np
    audio = np.frombuffer(data, dtype="<i2").reshape(-1, CH)
    dur = len(audio) / RATE
    leftover = target_seconds - dur
    if leftover <= 0.15:
        return data

    hop = int(RATE * 0.01)                       # 10 ms envelope
    frames = len(audio) // hop
    env = np.abs(audio[: frames * hop]).reshape(frames, hop, CH).max(axis=(1, 2))
    quiet = env < 300                            # ~ -41 dBFS
    runs, start = [], None
    for i, q in enumerate(quiet):
        if q and start is None:
            start = i
        elif not q and start is not None:
            runs.append((start * hop, i * hop))
            start = None
    if start is not None:
        runs.append((start * hop, frames * hop))

    pad = int(0.40 * RATE)
    gaps = [(s, e) for s, e in runs
            if (e - s) / RATE >= 0.18 and s > pad and e < len(audio) - pad]
    gaps.sort(key=lambda r: (r[1] - r[0]), reverse=True)   # longest first

    inserts = {}
    for s, e in gaps:
        if leftover <= 0.02:
            break
        room = max_gap - (e - s) / RATE
        if room <= 0.05:
            continue
        add = min(room, leftover)
        inserts[e] = add
        leftover -= add

    if not inserts:
        return data
    out, prev = [], 0
    for pos in sorted(inserts):
        out.append(audio[prev:pos])
        out.append(np.zeros((int(inserts[pos] * RATE), CH), dtype="<i2"))
        prev = pos
    out.append(audio[prev:])
    return np.concatenate(out).tobytes()


def stage_audio():
    os.makedirs(f"{EP}/build", exist_ok=True)
    orders = dialogue_order()
    scenes, total = [], 0.0
    for n in range(1, 11):
        parts = [pcm(f"{EP}/audio/narration_sc{n:02d}.mp3")]
        extra = f"{EP}/audio/nar_extra_sc{n:02d}.mp3"
        if os.path.exists(extra):
            parts += [silence(GAP_EXTRA), pcm(extra)]
        lines = orders[n]
        if lines:
            parts.append(silence(GAP_NARRATION))
            for i, clip in enumerate(lines):
                if i:
                    parts.append(silence(GAP_LINE))
                parts.append(pcm(f"{EP}/audio/{clip}"))
        parts.append(silence(TAIL))
        data = b"".join(parts)
        audio = len(data) / (RATE * CH * WIDTH)
        if audio + PAD_AFTER_AUDIO > TARGET_SCENE:
            factor = audio / (TARGET_SCENE - PAD_AFTER_AUDIO - 0.02)
            tmp_in, tmp_out = f"{EP}/build/_fit_in.wav", f"{EP}/build/_fit_out.wav"
            write_wav(tmp_in, data)
            subprocess.run([FFMPEG, "-y", "-v", "error", "-i", tmp_in,
                            "-filter:a", f"atempo={factor:.5f}",
                            "-ar", str(RATE), "-ac", str(CH), tmp_out], check=True)
            with wave.open(tmp_out) as w:
                data = w.readframes(w.getnframes())
            os.remove(tmp_in); os.remove(tmp_out)
            audio = len(data) / (RATE * CH * WIDTH)
            print(f"  scene {n}: overrun, fitted at {factor:.3f}x tempo")
        if audio + PAD_AFTER_AUDIO <= TARGET_SCENE:
            data = spread_pauses(data, TARGET_SCENE - PAD_AFTER_AUDIO)
            audio = len(data) / (RATE * CH * WIDTH)
        length = round(max(TARGET_SCENE, audio + PAD_AFTER_AUDIO), 2)
        write_wav(f"{EP}/build/scene{n:02d}.wav", data)
        scenes.append({"scene": n, "title": SCENE_TITLES[n],
                       "audio_seconds": round(audio, 2), "seconds": length,
                       "lines": len(lines)})
        total += length
        print(f"scene {n:2d}  audio {audio:6.2f}s  slot {length:6.2f}s")
    payload = {"episode": 2, "title": "The Rules of Attraction", "target_total_seconds": 660,
               "frames_per_scene": FRAMES, "cross_fade_seconds": XFADE,
               "rate": RATE, "channels": CH, "scenes": scenes,
               "total_seconds": round(total, 2),
               "notes": "Measured from the real clips. Scene length = max(66, audio + 1.2)."}
    with open(f"{EP}/scene_seconds.json", "w") as fh:
        json.dump(payload, fh, indent=2)
        fh.write("\n")
    print(f"total {total:.2f}s -> {EP}/scene_seconds.json")


# ---------------------------------------------------------------- video stage

def scene_segment(n, seconds, preset="veryfast"):
    """8 stills, slow alternating zooms, 0.6 s cross-fades, exact scene length."""
    frames = sorted(f for f in os.listdir(f"{EP}/images")
                    if f.startswith(f"ep01_sc{n:02d}_"))
    if len(frames) != FRAMES:
        raise SystemExit(f"scene {n}: expected {FRAMES} frames, found {len(frames)}")
    hold = (seconds + (FRAMES - 1) * XFADE) / FRAMES
    d_frames = max(2, int(round(hold * FPS)))

    inputs, filters = [], []
    for i, f in enumerate(frames):
        inputs += ["-loop", "1", "-t", f"{hold:.3f}", "-i", f"{EP}/images/{f}"]
        framesN = d_frames
        if i % 2 == 0:
            zexpr = f"1+0.06*on/{framesN}"
        else:
            zexpr = f"1.06-0.06*on/{framesN}"
        filters.append(
            f"[{i}:v]scale={OUT_W*2}:{OUT_H*2}:force_original_aspect_ratio=increase,"
            f"crop={OUT_W*2}:{OUT_H*2},"
            f"zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={framesN}:s={OUT_W}x{OUT_H}:fps={FPS},"
            f"setsar=1,format=yuv420p[v{i}]"
        )

    chain = ""
    last = "v0"
    for i in range(1, FRAMES):
        offset = hold * i - XFADE * i
        out = f"x{i}"
        chain += (f"[{last}][v{i}]xfade=transition=fade:duration={XFADE}:"
                  f"offset={offset:.3f}[{out}];")
        last = out

    filt = ";".join(filters) + ";" + chain.rstrip(";")
    out_path = f"{EP}/build/seg{n:02d}.mp4"
    run([FFMPEG, "-y", "-v", "error", *inputs, "-filter_complex", filt,
         "-map", f"[{last}]", "-c:v", "libx264", "-preset", preset, "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{seconds:.3f}", out_path])
    got = probe_duration(out_path)
    print(f"segment {n:2d}  target {seconds:6.2f}s  got {got:6.2f}s  {out_path}")
    return out_path


def probe_duration(path):
    out = subprocess.run([FFMPEG, "-hide_banner", "-i", path],
                         capture_output=True, text=True)
    for line in out.stderr.splitlines():
        if "Duration:" in line:
            hms = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = hms.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 0.0


def stage_video(preset="veryfast"):
    lengths = json.load(open(f"{EP}/scene_seconds.json"))["scenes"]
    for sc in lengths:
        scene_segment(sc["scene"], sc["seconds"], preset=preset)


# ------------------------------------------------------------- assemble stage

def stage_assemble(preset="veryfast", out=None, normalise=True):
    out = out or f"{EP}/magnetic_ep02_draft.mp4"
    segs = [f"{EP}/build/seg{n:02d}.mp4" for n in range(1, 11)]
    for s in segs:
        if not os.path.exists(s):
            raise SystemExit(f"missing segment {s} — run --video first")

    with open(f"{EP}/build/concat.txt", "w") as fh:
        for s in segs:
            fh.write(f"file '{os.path.abspath(s)}'\n")

    video = f"{EP}/build/video_only.mp4"
    run([FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", f"{EP}/build/concat.txt", "-c", "copy", video])

    # speech bed: each scene mix padded to its exact slot
    scene_json = json.load(open(f"{EP}/scene_seconds.json"))["scenes"]
    parts = []
    for sc in scene_json:
        path = f"{EP}/build/scene{sc['scene']:02d}.wav"
        with wave.open(path) as w:
            have = w.getnframes() / w.getframerate()
        parts.append((path, max(0.0, sc["seconds"] - have)))
    speech = f"{EP}/build/speech_bed.wav"
    data = b""
    for path, pad in parts:
        with wave.open(path) as w:
            data += w.readframes(w.getnframes())
        data += silence(pad) if pad else b""
    write_wav(speech, data)

    music = "assets/underscore_ep01.wav"
    total = probe_duration(video)
    mix = f"{EP}/build/final_mix.wav"
    duck = (f"[1:a]volume={MUSIC_GAIN_DB}dB[mus];"
            "[0:a]asplit=2[speech][key];"
            "[mus][key]sidechaincompress=threshold=0.04:ratio=9:attack=15:release=500[ducked];"
            "[speech][ducked]amix=inputs=2:weights=1 1:normalize=0,"
            "volume=1.0[mix]")
    run([FFMPEG, "-y", "-v", "error", "-i", speech, "-i", music,
         "-filter_complex", duck, "-map", "[mix]", "-t", f"{total:.3f}",
         "-ar", str(RATE), "-ac", "2", mix])

    # measure and trim to the guide's band (mean roughly -26 dB)
    mean_db = measure_mean(mix)
    gain = 0.0
    if normalise:
        gain = max(-6.0, min(6.0, -26.0 - mean_db))
    audio_args = ["-af", f"volume={gain:.1f}dB"] if normalise else []

    run([FFMPEG, "-y", "-v", "error", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a",
         *audio_args, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", str(RATE),
         "-ac", "2", "-shortest", out])

    print(f"\nvideo  {probe_duration(video):7.2f}s")
    print(f"mix    {probe_duration(mix):7.2f}s  mean {mean_db:.1f} dB  gain {gain:+.1f} dB")
    print(f"final  {probe_duration(out):7.2f}s  -> {out}")


def measure_mean(path):
    out = subprocess.run([FFMPEG, "-hide_banner", "-i", path, "-af", "volumedetect",
                          "-f", "null", "-"], capture_output=True, text=True)
    for line in out.stderr.splitlines():
        if "mean_volume:" in line:
            return float(line.split("mean_volume:")[1].split("dB")[0])
    return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", action="store_true")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--assemble", action="store_true")
    ap.add_argument("--final", action="store_true", help="slower, better quality encode")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if not (args.audio or args.video or args.assemble):
        args.audio = args.video = args.assemble = True
    preset = "medium" if args.final else "veryfast"
    if args.audio:
        stage_audio()
    if args.video:
        stage_video(preset=preset)
    if args.assemble:
        stage_assemble(preset=preset, out=args.out)


if __name__ == "__main__":
    main()
