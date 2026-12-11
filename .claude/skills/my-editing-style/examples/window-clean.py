"""Neutralise the orange/brown haze on the frosted windows, protecting people."""
import sys, numpy as np, cv2
from ai_edge_litert.interpreter import Interpreter

MODEL = sys.argv[1]

def make_seg():
    it = Interpreter(model_path=MODEL)
    it.allocate_tensors()
    return it

def person_mask(it, bgr):
    """DeepLab v3 person class (15). Pad to square so proportions are kept."""
    h, w = bgr.shape[:2]
    side = max(h, w)
    pad = np.zeros((side, side, 3), np.uint8)
    x0 = (side - w) // 2
    pad[:h, x0:x0 + w] = bgr
    rgb = cv2.cvtColor(cv2.resize(pad, (257, 257), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    it.set_tensor(it.get_input_details()[0]["index"], (rgb.astype(np.float32) / 127.5 - 1)[None])
    it.invoke()
    out = it.get_tensor(it.get_output_details()[0]["index"])[0]
    m = (out.argmax(-1) == 15).astype(np.uint8) * 255
    m = cv2.resize(m, (side, side), interpolation=cv2.INTER_LINEAR)[:h, x0:x0 + w]
    m = cv2.dilate(m, np.ones((35, 35), np.uint8))
    return cv2.GaussianBlur(m, (41, 41), 0).astype(np.float32) / 255

def clean(bgr, pmask, strength=1.0):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    # haze = warm (yellow/red) and fairly light; ramp in above b*=6
    warm = np.clip((b - 6) / 14, 0, 1) * np.clip((L - 110) / 40, 0, 1)
    # never touch skin: stains are neutral-red (a* <= 3), skin is pinker (a* 11+)
    not_skin = np.clip((10 - a) / 3, 0, 1)   # rust stains reach a*~6; skin is 11+
    w = strength * warm * not_skin * (1 - pmask)
    w = cv2.GaussianBlur(w, (0, 0), 3)
    # pull colour toward the clean frosted glass (slightly cool grey)
    a2 = a * (1 - w) + (-1.5) * w
    b2 = b * (1 - w) + (-1.5) * w
    # stains also darken the glass: lift lightness a touch where we cleaned
    # stains are also darker than clean glass: lift brightness in proportion
    # to how stained the pixel was (b* 20 -> +28), capped
    L2 = L + w * np.clip((b - 6) * 2.0, 0, 35)
    out = np.dstack([np.clip(L2, 0, 255), a2 + 128, b2 + 128]).astype(np.uint8)
    return cv2.cvtColor(out, cv2.COLOR_LAB2BGR)

if __name__ == "__main__":
    seg = make_seg()
    for src in sys.argv[2:]:
        img = cv2.imread(src)
        pm = person_mask(seg, img)
        cv2.imwrite(src.replace(".png", "_clean.png"), clean(img, pm))
        cv2.imwrite(src.replace(".png", "_mask.png"), (pm * 255).astype(np.uint8))
