#!/usr/bin/env python3
"""Measure recorded clips per scene and report each scene's fit against its 66 s slot."""
import glob, re, subprocess
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()

def dur(path):
    out = subprocess.run([FF, "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "Duration:" in line:
            hms = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = hms.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 0.0

by = {}
for f in sorted(glob.glob("episodes/episode03/audio/*.mp3")):
    n = f.split("/")[-1]
    sc = int(re.search(r"_s(c)?0?(\d+)", n).group(2))
    by.setdefault(sc, []).append((n, dur(f)))

tot = 0.0
for sc in sorted(by):
    d = sum(x[1] for x in by[sc]); tot += d
    air = 66 - d - 0.35 * (len(by[sc]) - 1)
    print(f"scene {sc:2d}: {d:6.2f}s  {len(by[sc]):2d} clips  air after gaps {air:6.2f}")
print(f"TOTAL {tot:.1f}s = {tot/660*100:.0f}%   clips {sum(len(v) for v in by.values())}")
