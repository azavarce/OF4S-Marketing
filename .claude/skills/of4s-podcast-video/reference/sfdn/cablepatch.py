"""Paint out a static distraction (SFDN: the black TV cable loop + plug under the TV, top-left of Tyree's frame).
Build once per reel from a reference frame (same crop and grade): the strip under the TV edge is rebuilt from the
clean wood grain right beside it (mirrored copy, vertical grain), then laid over every frame with a feathered edge.
Camera and wall are static; Tyree never enters this corner (check the cable strip in the gate sheet)."""
import numpy as np, cv2

class CablePatch:
    def __init__(self, ref_rgb, rect=(0, 408, 140, 512), src_x=(145, 230), feather=6):
        x0, y0, x1, y1 = rect; s0, s1 = src_x
        src = ref_rgb[y0:y1, s0:s1].astype(np.float32); w = x1 - x0
        tile = np.concatenate([src[:, ::-1], src, src[:, ::-1]], 1)
        patch = tile[:, tile.shape[1] - w:]                     # the part that continues the grain from the right
        m = np.ones((y1 - y0, w), np.float32)
        m[:, -feather:] = np.linspace(1, 0, feather)[None, :]   # blend into the real wood on the right
        m[-feather:, :] *= np.linspace(1, 0, feather)[:, None]  # and into the box / wall below
        m[:3, :] *= np.linspace(0.3, 1, 3)[:, None]             # soft join under the TV edge
        m = cv2.GaussianBlur(m, (0, 0), 1.5)
        self.rect, self.patch, self.mask = rect, patch, m[..., None]

    def apply(self, fr):
        x0, y0, x1, y1 = self.rect
        roi = fr[y0:y1, x0:x1].astype(np.float32)
        fr[y0:y1, x0:x1] = (roi * (1 - self.mask) + self.patch * self.mask).astype(np.uint8)
        return fr
