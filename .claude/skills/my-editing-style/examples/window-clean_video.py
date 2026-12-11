"""Run the window cleanup on every frame of a video, keep the original audio."""
import subprocess, sys
import numpy as np
sys.path.insert(0, sys.argv[4])
import clean as C

src, out, model = sys.argv[1], sys.argv[2], sys.argv[3]
C.MODEL = model
W, H, FPS = 1080, 1920, 60
seg = C.make_seg()
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", src,
                        "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "slow",
                        "-crf", "14", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                        "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
prev, n = None, 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    m = C.person_mask(seg, f)
    # temporal smoothing: protected area grows instantly, shrinks gently
    m = m if prev is None else np.maximum(m, 0.6 * prev + 0.4 * m)
    prev = m
    enc.stdin.write(C.clean(f, m).tobytes())
    n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("frames", n)
