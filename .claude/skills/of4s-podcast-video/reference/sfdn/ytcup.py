# Starbucks-logo blur for the SFDN YouTube NO-ZOOM crops (1:1 source px). Same CupBlur as the reels (printed band only,
# cup-shaped mask, sigma 4: "unreadable but not showing we blurred"). The clear SFDN cup is never blurred (client's brand).
import numpy as np
from cupblur import CupBlur
def cup_src(cam, t):   # cup boxes in SOURCE px (from the reels' whole-shoot tracking)
    if cam == 'T': return (1000, 1856, 232, 440) if t < 1330 else (1048, 1856, 232, 440)
    return (1744, 2264, 232, 440) if t < 447 else (1640, 2256, 232, 440)
BAND = {'T': (0.28, 0.80), 'G': (0.28, 0.83)}   # YouTube 1:1: George's 'That first sip' text starts at 0.33
SHAPE = {'T': (0.07, 0.19, 0.05, 0.16), 'G': (0.08, 0.14, 0.0, 0.0)}
def tracker(cam, t, crop, ref_fr):
    """crop = (x0, y0, w, h) at 1:1; ref_fr = a graded frame of THIS crop (RGB). None if the cup is not in frame."""
    x0, y0, CW, CH = crop; X, Y, w, h = cup_src(cam, t); x, y = X - x0, Y - y0
    bx0, by0, bx1, by1 = max(0, x), max(0, y), min(CW, x + w), min(CH, y + h)
    if bx1 - bx0 < 20 or by1 - by0 < 20: return None
    cw, ch = bx1 - bx0, by1 - by0; b0, b1 = BAND[cam]; L0, L1, R0, R1 = SHAPE[cam]
    band = ((y + b0 * h - by0) / ch, (y + b1 * h - by0) / ch)
    shape = ((x + L0 * w - bx0) / cw, (x + L1 * w - bx0) / cw, 0.0 if x + w > CW else R0 * w / cw, 0.0 if x + w > CW else R1 * w / cw)
    return CupBlur(ref_fr[by0:by1, bx0:bx1].copy(), (bx0, by0, cw, ch), band=band, shape=shape, sigma=5)   # text is larger at 1:1 than in the reels
