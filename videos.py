"""Cuts and encodes the background videos from the trailer's takes without interface. Needs ffmpeg.

    python videos.py <Unity-CityRaces/Builds/Video/trailer-v3/raw> [name...]
"""
import subprocess
import sys
from pathlib import Path

RAW = Path(sys.argv[1])
OUT = Path(__file__).parent / "assets"

# Scene: takes (file, start, length). The car is on the right or in the middle, because the text goes on the left.
SCENES = {
    "taxi": [("X1_b_01", 1.2, 2.5), ("C3_b_01", 0.2, 2.2), ("C8_d_01", 0.2, 2.2), ("C5_a_01", 0.2, 2.2), ("C4_b_01", 0.2, 2.2), ("C13_c_01", 0.2, 2.2)],
    "cruise": [("C2_e_01", 0.3, 2.3), ("P1_b_01", 0.5, 2.2), ("C11_a_01", 0.2, 2.3), ("P7_c_01", 0.2, 2.3), ("C2_i_01", 0.2, 2.3)],
    "cities": [("C1_r_01", 0.2, 2.2), ("C2_a_01", 0.2, 2.2), ("C6_b_01", 0.2, 2.2), ("C7_a_01", 0.2, 2.2), ("C8_i_01", 0.2, 2.2), ("C11_b_01", 0.2, 2.2), ("C12_a_01", 0, 1.95)],
    "vehicles": [("P4_a_01", 0.95, 1.65), ("X2_n_01", 1.6, 2.8), ("P1_a_01", 0.3, 2.3), ("P7_b_01", 0.2, 2.3), ("P4_b_01", 0.2, 2.3)],
}


def encode(name):
    takes = SCENES[name]
    inputs = [part for file, start, length in takes for part in ("-ss", str(start), "-t", str(length), "-i", str(RAW / f"{file}.mp4"))]
    cuts = "".join(f"[{i}:v]fps=30,scale=1920:-2,setsar=1[c{i}];" for i in range(len(takes)))
    joined = "".join(f"[c{i}]" for i in range(len(takes)))
    outputs = []
    for label, suffix, crf in (("a", "", 28), ("b", "-small", 29)):
        outputs += ["-map", f"[{label}]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-movflags", "+faststart",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(OUT / f"video-{name}{suffix}.mp4")]
    graph = f"{cuts}{joined}concat=n={len(takes)}:v=1,format=yuv420p,split[a][s];[s]scale=1280:-2:flags=lanczos[b]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, *outputs], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / f"video-{name}.mp4"), "-frames:v", "1", "-c:v", "libwebp", "-quality", "80",
                    str(OUT / f"video-{name}.webp")], check=True)
    print(name, *((OUT / f"video-{name}{end}").stat().st_size // 1024 for end in (".mp4", "-small.mp4", ".webp")), "KB")


for scene in sys.argv[2:] or SCENES:
    encode(scene)
