# OF4S Blog Post — Photos: picking, color, layout, upload

This is the photo standard from the Scan Global Logistics post (Dec 2026).
Treat it as a **standard, not a rulebook**: every project's photos are different,
so use judgment and show her options. The goal is always the same. The photos
should look as good as she took them, and the page should look curated, not
dumped.

---

## 1 · Let her pick: the photo picker

Don't choose the photos for her. After reading the Drive folder, build a
**photo picker artifact**: a contact sheet of every photo, grouped by space. Each
photo has two toggles:

- **Use**: the photo goes in the post.
- **Standout**: a hero shot. It gets shown bigger.

She clicks through, then sends back her picks (an "export picks" button that
copies the list is easiest). Group the sheet the way the post reads: logo,
salesperson at work, plans/renders, then each space (open office, private
offices, boardroom, lounge, break room…), then installation.

Point out likely duplicates, near-identical angles, and blurry shots, but let
her decide.

## 2 · Color check

Before layout, look at the picked photos side by side and flag any with a
**color cast**: a green or pink tint, a cold blue look next to warm photos, or
one much darker than its neighbors. Show **before/after sheets** and let her
approve each fix.

- Fix the full-size original. **Never lower quality, resize or recompress
  heavily.** Save as JPEG quality 95 or better at full resolution.
- Correct gently. Small tint and warmth shifts usually beat big ones. If she
  says it's too much, go halfway rather than all the way back.
- Fix only the photos that need it. Leave the rest byte-for-byte untouched.
- Rows should feel consistent. A photo can look fine alone and still look cold
  next to its row.

## 3 · Name everything simply

Rename the photos and the placeholder labels so matching is effortless:
`Logo`, `Tommy at work`, `2D plan`, `3D render`, `Finished space`,
`Open office 1…12`, `Private office 1…6`, `Meeting area 1…6`, `Boardroom 1…10`,
`Lounge 1…5`, `Break room 1…4`, `Installation 1…3`.

A name belongs to the **photo**, not to a position. If the layout changes later,
"Open office 1" is still the same picture.

Send her a zip with two folders, **Original photos (unchanged)** and **Edited
photos**, plus a short photo list. The placeholder in each slot shows the same
name as the file.

## 4 · Layout: rows and mosaics, no cropping

Plain one-size grids waste space and look unplanned. Lay photos out in
**justified rows and mosaics** that mix vertical and horizontal shots
**without cropping**. Every row fills the full width, and each photo keeps its
own shape.

Guidelines (bend them when the photos call for it):

- **Standouts go big**: alone, as a pair, or as the large part of a mosaic.
- **Mosaic**: one large photo beside a stack of 2–3 smaller ones. It's great
  for opening a section, and it absorbs a portrait shot.
- **Small row**: 3–6 small photos side by side for the supporting shots.
- **Pairs** for two photos that belong together (same colors, same subject).
- **Angles matter.** Read each photo's camera angle. Put photos that look left
  on the right side of a row and photos that look right on the left, so they
  face inward. Group frontal shots together and diagonal shots together.
- A tall portrait can wreck a row. Put it in a mosaic stack or leave it out,
  and ask her.
- A busy or loud photo (a big graphic wall, for example) usually reads better
  smaller.
- Captions go on the bigger photos only. Small-row photos usually go uncaptioned.
- A sub-group inside a section (for example, the meeting area within private
  offices) can get a small **sub-label divider** (`of4s-subdiv`) instead of a
  whole new section.
- Every photo enlarges on click (`figure tabindex="0"`).

Always show her a **preview artifact** of the layout and iterate before writing
to Odoo. Expect several rounds; that's normal.

### Width math (no cropping)

`ar` = width ÷ height of each photo, `g` = gap in px (16 for normal rows, 8 for
small rows).

- **Row of n photos:** photo i gets
  `width: calc((100% - (n-1)*g px) * ar_i / Σar)`. All photos end up the same height.
- **Mosaic (main + stacks):** for each stack S, let `S = Σ(1/ar)` over its photos.
  `D = Σ ar(mains) + Σ (1/S)`,
  `K = g*(items-1) - Σ ((photos_in_stack-1) * g / S)`.
  Main photo width = `calc((100% - K px) * ar/D)`.
  Stack width = `calc((100% - K px) * (1/S)/D - ((photos_in_stack-1)*g/S) px)`.

Round to 4 decimals. Check the preview: row edges should line up on both sides.

### Layout CSS: add once, inside the post's `<style>` block

```css
.of4s-blog .of4s-gallery img,.of4s-blog .of4s-pair img{object-fit:contain}
.of4s-blog .of4s-row{display:flex;gap:16px;margin:2em 0;align-items:flex-start}
.of4s-blog .of4s-row figure{margin:0;min-width:0}
.of4s-blog .of4s-row img{width:100%;height:auto;display:block}
.of4s-blog .of4s-row-sm{gap:8px;margin:8px 0}
.of4s-blog .of4s-subdiv{display:flex;align-items:center;gap:14px;margin:2.6em 0 1em;font-family:'Geist Mono',ui-monospace,monospace;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:#5b6472}
.of4s-blog .of4s-subdiv::after{content:'';flex:1;border-top:1px solid #d9dde3}
.of4s-blog .of4s-row figure{flex:0 0 auto}
.of4s-blog .of4s-mosaic{display:flex;gap:16px;margin:2em 0;align-items:flex-start}
.of4s-blog .of4s-mosaic figure{margin:0;min-width:0}
.of4s-blog .of4s-mosaic-main{flex:1 1 0}
.of4s-blog .of4s-mosaic-stack{display:flex;flex-direction:column;gap:16px;flex:0 0 auto}
.of4s-blog .of4s-mosaic img{width:100%;height:auto;display:block}
.of4s-blog figure[tabindex]{cursor:zoom-in;outline:none}
.of4s-blog figure[tabindex]:focus img{position:fixed;top:0;right:0;bottom:0;left:0;margin:auto;width:auto !important;height:auto !important;max-width:94vw;max-height:90vh;z-index:9999;box-shadow:0 0 0 100vmax rgba(10,22,40,.9);cursor:zoom-out;border-radius:4px}
@media (max-width:600px){.of4s-blog .of4s-row{flex-wrap:wrap;gap:8px}.of4s-blog .of4s-row figure{width:calc(50% - 4px) !important}.of4s-blog .of4s-row figure:only-child{width:100% !important}.of4s-blog .of4s-mosaic{flex-direction:column;gap:8px}.of4s-blog .of4s-mosaic-main{width:100%}.of4s-blog .of4s-mosaic-stack{flex-direction:row;width:100% !important;gap:8px}.of4s-blog .of4s-mosaic-stack figure{flex:1 1 0}.of4s-blog .of4s-mosaic-multi{flex-direction:row;flex-wrap:wrap}.of4s-blog .of4s-mosaic-part{width:calc(50% - 4px) !important}}
```

### Markup

```html
<!-- Row (big) -->
<div class="of4s-row">
  <figure tabindex="0" style="width:calc((100% - 16px) * 0.5)"><img …><figcaption>Manager station</figcaption></figure>
  <figure tabindex="0" style="width:calc((100% - 16px) * 0.5)"><img …><figcaption>Manager station</figcaption></figure>
</div>
<!-- Small row: add of4s-row-sm, use the 8px gap in the math, no captions -->
<div class="of4s-row of4s-row-sm"> … </div>
<!-- Mosaic: one main + one stack -->
<div class="of4s-mosaic">
  <figure tabindex="0" class="of4s-mosaic-main"><img …><figcaption>…</figcaption></figure>
  <div class="of4s-mosaic-stack" style="width:calc(…)"><figure tabindex="0"><img …></figure><figure tabindex="0"><img …></figure></div>
</div>
<!-- Mosaic with several parts in any order: of4s-mosaic-multi + of4s-mosaic-part -->
<div class="of4s-mosaic of4s-mosaic-multi">
  <figure tabindex="0" class="of4s-mosaic-part" style="width:calc(…)"><img …></figure>
  <div class="of4s-mosaic-stack" style="width:calc(…)">…</div>
</div>
<!-- Sub-label inside a section -->
<div class="of4s-subdiv"><span>Meeting area</span></div>
```

These blocks follow the same rule as every component: direct children of
`.of4s-blog`, after the section's `.of4s-sec`.

## 5 · After she uploads: keep full quality

Odoo's editor saves the uploaded photo (resized to max 1920px, which is fine
for web), but the `<img>` it inserts points to a **small, blurry 690px webp
copy**. After she uploads, swap each `src` to the original attachment:

1. Read the post content. Each uploaded `<img>` carries `data-original-id="<id>"`,
   the full-size original. Look all of them up in one light query:
   `SELECT id, name, access_token, left(checksum,8) FROM ir_attachment WHERE id IN (<ids>)`
2. Use `src="/web/image/<id>-<checksum8>/<url-encoded name>?access_token=<token>"`
   with `class="img img-fluid o_we_custom_image" loading="lazy"` and good alt text.
3. Fetch one or two of the URLs to confirm they load at full size, then write the
   content once and verify with an md5 of `content->>'en_US'`.

If she uploaded a photo into the wrong slot, tell her rather than guessing.

**Before every rewrite, re-read the live content first.** If it changed since
your last write (she edited or uploaded in Odoo), carry her changes over;
never overwrite them.
