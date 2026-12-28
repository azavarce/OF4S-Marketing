---
name: of4s-podcast-video
description: Edit an OF4S client podcast into a YouTube full episode and vertical short clips (Instagram Reels, TikTok, YouTube Shorts) using the rules Joanne approved on the EPGD Law and Martínez-Cid Law podcasts, with the saved tools in reference/. Use for any OF4S podcast / interview / testimonial video edit: audio check and repair, clip topics, cut script, hooks, framing, captions, photos, music, SFX, end card, YouTube intro/chapters/captions, the Video Desk editor, the final quality gate and client review.
---

# OF4S Podcast Video Playbook

Everything below was decided with Joanne (OF4S marketing) while editing the EPGD Law podcast (Eric Gros-Dubois x George Dargham, Nov 2026). Follow it from the first edit so she does not have to repeat feedback. `TECH.md` in this folder has the build recipe. **`assets/` holds the exact sounds, music, end cards, fonts and approved animation templates from the EPGD videos — use these by default (catalogue in `assets/README.md`); only look for new music/SFX when Joanne asks or the mood needs something different.**

Updated after the Martínez-Cid Law podcast (Nov 2026): **§17** lessons, **§18** the 3-day workflow, **§19** the final gate every file must pass before it is sent (zero mistakes, professional), **§20** the shoot checklist for George. The working tools are in `reference/martinezcid/`; the SFDN podcast (Nov 30) added `reference/sfdn/` (subtle tracked cup/brand blur, gaze check, gate script, render queue).

---

## 1. How to work with Joanne (process rules)

1. **Send the script before you edit.** For every reel: list the exact lines in order (speaker, quote), mark what is kept / cut, and get her OK. Do not render first and ask later.
2. **Do not apply big changes without her OK.** Proposals first; build after she says go.
3. **Apply ALL changes for a reel in one pass** — cuts, transitions, captions, animations and their sounds, music. She should never have to repeat a note.
4. **Send finished videos one by one**, as each finishes, with a short list of what changed. Re-check the frames yourself before sending.
5. **Never invent facts, quotes or numbers.** Only words the speakers actually say. A text hook or title card is fine if it is clearly a question/title, never presented as a quote.
6. **Verify who is speaking** before attributing a line (check the video: whose mouth moves). Do not guess.
7. **Keep old versions** (save as v2, v3…) when making a new one; never overwrite the only copy of something she approved.
8. **Long renders:** tell her roughly how long, and say so if something failed. Watch the disk (clean old drafts/intermediates, never final deliverables).
9. **Never paste API keys or secrets in chat.**

## 2. Intake for a new podcast

Collect before editing:
- Raw camera files for each person (each angle), the clean audio, and the names + exact titles of everyone on camera (e.g. "Founding Partner, EPGD Business Law"; "CEO, OfficeFurniture4Sale").
- How the client's firm/company name must be written on screen.
- Any photos/logos she wants to use (client logo, office photos). Ask; do not pull random images.
- Make a word-level transcript (forced alignment) of every source so every cut lands between words.

Then propose a **topic list** for reels (one idea per reel), each with a 1-line why. Skip topics that are generic, inside-history, or not useful to business owners (she rejected "leadership: make more mistakes" and "how they met"). Remove topics she doesn't like without arguing.

## 3. Cutting rules

- **Never clip a word.** Check the waveform at each cut: end after the last syllable fades, start before the first one. If two words run together with no gap, keep both rather than clip one.
- Cut pauses, stutters, "you know"/filler restarts and false starts, but keep natural rhythm. Cut crew talk/outtakes.
- Cut the interviewer's filler reactions ("OK", "Right", "Wow") unless they add something; keep a short reaction ("That's insane") when it lands.
- Don't repeat a line that is already in the hook immediately after it; a repeat later in the story is OK.
- Drop lines that **answer a different question** than the one shown (e.g. a question about the company answered with an unrelated point — move that to its own reel).
- Boring details out (financing terms, percentages down, banker names) unless she asks; keep strong concrete numbers that matter to the viewer (e.g. "$250,000 vs $1,500", "16 offices").
- Story must make sense on its own: give **context for why** before the advice (e.g. his own experience → the lesson). If a reel "doesn't make sense", fix the order (story first, then advice) rather than adding effects.
- Target lengths: reels ~35–60 s (up to ~1:50 for a strong story), trailer 20–25 s.

## 4. Hooks

- **Advice reels:** open on the strongest line (or the host's question when it is short and specific to business owners). A broad or off-target question (e.g. "is it a challenge to law firms like yours?") is a weak opener — start with the guest instead.
- **Story reels:** 2–3 short lines as a build-up → **0.6 s black screen** ("rewind") with a cinematic hit → story starts from the beginning.
- Hook lines must be the guest's real words. If the best hook is an idea he never says, use an **on-screen text question** (e.g. "Wrote your contract with ChatGPT?"), clearly a title, not a quote.
- Testimonials can skip the hook and open on the host's question.
- No transition effects inside the hook.

## 5. Framing & camera (vertical 1080x1920)

- Use the **highest-resolution original** of each camera (4K), not proxies.
- **Straighten** tilted cameras (measure the tilt; we used −3°).
- Frame **tighter, with less desk clutter**; keep the full head in frame, with the head in the upper part of the frame but **not cut** and not pushed into the bottom half. Measure head position per time range — people shift during a long recording — and re-frame each range so the head sits at the same height in every shot.
- Hook shots may be slightly more zoomed than the body.
- When the speaker leans out of frame (e.g. reaching for a document), use a wider crop for those shots rather than cutting him off.
- **No camera movement visible.** Check every shot for camera drift/pan (measure on a static background area, not on the person). Cover drifting moments with a cutaway of the other person listening.
- **Never show the host looking down** (except the very opening). No auto face-crop.
- Split screen (host top / guest bottom, navy seam) is good for reactions and for exchanges; no zoom inside split screens.
- One framing per line; zoom steps (not smooth zooms) only on key lines.
- **Lighting / exposure (check on day 1, before any edit).** Pull stills of both cameras (faces, skin, background) and check the exposure. If the footage is dark, correct it so faces look **bright, natural and well lit**: lift exposure, shadows and midtones gently; keep skin tones natural and warm; keep real blacks (no washed-out grey look); don't add visible noise or blow out highlights and windows. **Match both cameras** to each other and to the look of the earlier OF4S podcasts. Use **one correction per camera for the whole podcast** (same on every reel and the YouTube episode). Check a contact sheet of every shot before rendering, and again on each finished file. With the first delivery, send one **before/after still** of the correction.
  - **Settings already approved (start from these, then adjust to the new footage):** iPhone footage is HDR: always convert HDR to SDR first (`zscale … tonemap=hable:desat=0 … bt709`), or it looks flat/grey.
    - **EPGD Law** (`reference/build_reel_example.py`): guest camera `colorchannelmixer=rr=1.049:gg=1.057:bb=1.110,eq=saturation=1.153`; George's camera matched to it with `lutrgb` per-channel levels (`GGo`).
    - **Martínez-Cid** (`reference/martinezcid/reel_builder.py`, `youtube_builder.py`): `eq=brightness=0.015` after the tonemap; on Joanne's own cuts `eq=brightness=0.035:contrast=1.04:saturation=1.08` and a `lutrgb` match for the other camera (`finish_her_cut.py`).
    - **SFDN** (`reference/sfdn/sfdn_reel_builder.py` GRADE): guest (dark, vivid green shirt) `hqdn3d=2:1.5:6:4.5,eq=brightness=0.02:contrast=1.05:saturation=1.04,curves=m='0/0 0.08/0.09 0.22/0.29 0.42/0.54 0.72/0.83 1/1',colorbalance=rm=0.03:bm=-0.02` (no sharpening); host `eq=contrast=1.05:saturation=1.10:brightness=0.02,curves=m='0/0 0.2/0.23 0.5/0.56 0.8/0.84 1/1',colorbalance=rm=0.02:bm=-0.02` (Joanne's pick, option C).
    - These are per-shoot values, not one fixed preset: measure face brightness/skin colour on stills of both cameras, compare with an approved EPGD/Martínez-Cid still, and set the values so they match.

## 6. Captions

- Font: **Schibsted Grotesk Bold/SemiBold** (never ExtraBold/Black). White. **No outline/stroke ever**; soft dark shadow only.
- Base 64 px; **keywords in gold #F6B560 at ~1.6x**, max width 70% of the frame. Use **two-tier** (small line over BIG gold line) only on key phrases/numbers. No dark boxes behind words.
- 2–3 words per caption chunk; sentence case; correct spelling of names/brands.
- Position: lower third, block centred ~62% height, bottom ≤ 70%. Stay inside IG/TikTok safe zones (top 220, bottom 480, left 60, right 140 px). **Never cover faces.** In split screens, sit on the seam.
- Captions **pause while an animation card is up**; a caption already showing ends when the card starts.
- **Brand spelling:** always "OfficeFurniture4Sale" (one word, with 4) in captions and SRTs. The generic phrase "office furniture" stays lowercase.
- A soft click plays only when a gold keyword pops, snapped to the actual voice onset (−1 frame).

## 7. Animations / cards

- **Only where they add something.** No literal "illustrate the word" animations (rejected: a "FULL OF NONSENSE" stamp, a "2018 / fully furnished" card, an "It's been great" check, a "Still in demand" list, a stop sign, a cartoon calendar). Fewer is better; zero is fine.
- Style: **floating cards over the speakers in the lower part of the frame, below the faces** (not full screen). Paper card (#faf8f4), navy text (#15273f), Schibsted Grotesk; red #d64545 for losses/✕, green #2fb36a for wins/✓.
- **Checklists: NO background at all** — white text with soft shadow, green check icons, lines appear **one at a time** as he says each item.
- Everything is timed to the exact word (number pops on the number, ✕ on "no", etc.). Each card gets its own subtle sounds (swoosh in, pop/click on beats).
- Photos as **4:3 floating cards**, not full screen.
- Maps/diagrams: clean, on-brand; no extra labels that state the obvious (rejected "SEARCHING…").
- Keep enough padding inside pills/badges so text never touches the edge.

## 8. Music & sound effects

- Music stays **low under the voices** but must be **audible** (a bed nobody can hear is a bug). Under the hook it can be a few dB louder.
- **Two tracks per reel** when it helps: a cinematic build under the hook whose **hit lands on the black screen**, then a bed under the conversation.
- Match the mood and pace: advice reels → steady/serious (no motivational "building" music); testimonials → warm/light; serious legal stories → dramatic; "badass" energy when she asks for it. When she doesn't like a track, send **3 short (20 s) previews (A/B/C)** and let her pick.
- SFX: soft click on gold keywords; swoosh on card entries; pops on card beats; riser + cinematic impact into the black beat. **The "thud" is only for funny moments.** No chime/ding on the OF4S logo card.
- **LICENSING (standing rule):** every time you use a NEW music track, check its Pixabay page for **"Content ID Registered"**. If registered, **remind Joanne to log in to Pixabay and download that track's License Certificate** (.txt, from the "Download" dropdown on the track page) and keep it with the videos. Only Content ID tracks have certificates. Prefer non-registered tracks for the YouTube full episode. Claims are disputed in YouTube Studio → Checks → Dispute → License → paste certificate.
  - **Non-registered tracks can still be claimed by third parties.** Example: BombinSound #490524 was claimed by HAAWK on the EPGD YouTube episode. In that case there is no certificate, so dispute with **License** and paste the Pixabay track URL + https://pixabay.com/service/license-summary/ as the rationale. Never appeal a rejected dispute (that risks a strike); mute or replace the segment instead.

## 9. Branding & end card

- Design system v3 (`design-system/`): navy-800 #15273f, navy-900 #0f1d33, navy-700 #1e3554, navy-300 #8fa9c7, navy-100 #dde5ee, paper-50 #faf8f4; Schibsted Grotesk display, Geist body.
- Every reel ends on the **OF4S logo end card** (navy gradient, navy-300 rule, Geist URL officefurniture4sale.com), ~2.6 s, with a whoosh in and no chime.
- Name tags: navy box, navy-300 accent bar, name in Schibsted, title in Geist.
- **Guest NAME CARD (approved, use exactly this whenever Joanne asks for a "name card"):** run `reference/namecard.py in.mp4 out.mp4 "<Name>" "<Title, Company>"`. Spec, 1080x1920:
  - Centred navy box (#15273f at ~92% opacity), corner radius 28, soft drop shadow. Height 196; width = longest line + 55 px padding each side. Top edge at **y = 1490**, which leaves a gap between the captions and the card for the Instagram link sticker.
  - Two lines only: **name** in Schibsted Grotesk 700, 74 px, white; **title + company** in Geist 500, 38 px, navy-100 (e.g. "Founding Partner, EPGD Business Law").
  - **No "Episode N" label.**
  - Visible from the **first frame** (no fade-in), held to 3.4 s, then a 0.35 s fade-out.
  - Don't change the size or position unless she asks.

## 10. YouTube full episode

- 16:9, side-by-side two-shot + singles, all pauses/crew talk removed; same colour fixes as the reels.
- **Trailer-style cold open (~20–30 s):** 7–9 of the strongest lines that warn business owners about mistakes, mixing topics; white captions in the reel style with gold keywords; trailer music with a big hit mid-way and the final hit on the title card. Joanne picks/reorders the lines — offer a numbered list of candidate sentences.
- Title card (~3 s) hard-cuts in on the music hit.
- **Split-screen showcase** of host + guest (~5 s): navy divider, name tags slide in, then an "IN THIS EPISODE" band with 3–4 topics popping in one by one; podcast title music starts here and ducks under the conversation.
- Don't repeat name tags right after the showcase.
- Deliver **chapters (.txt)** and a **captions file (.srt)** for upload (do not burn captions into the whole episode). End screen ~20 s.
- **Upload kit** (one .txt, example `reference/martinezcid/youtube_upload_kit_example.txt`), copying the live EPGD upload: 3 title options in the form "[Hook] | Guest Full Name"; description = quote hook line → "Name, Title of Firm, sits down with George Dargham, CEO of OfficeFurniture4Sale, to talk about…" → "In this episode:" 5 bullets → "Chapters:" (first one "0:00 Highlights", no leading zero) → "New episodes every week. Subscribe so you don't miss one." → firm link + officefurniture4sale.com → 3 hashtags; tags; settings (not for kids, Education, playlist, end screen elements); music-claim dispute note; reminder to switch the Instagram CTA to "Watch the full episode at the link in bio" once live.
- **SRT check before sending:** fix the client's name everywhere ("Martínez -Sidd Law", "martin and sid law" → Martínez-Cid Law) and remove overlapping cues (each start ≥ previous end); YouTube stacks overlapping cues.

## 11. QA before sending anything

**Run the full §19 gate on every file.** The list below is the minimum.

- [ ] Every cut: no clipped word at start/end (waveform + listen points).
- [ ] Heads uncut, consistent height, no desk clutter, nobody looking down, no camera drift.
- [ ] Captions: correct words/spelling/brand, inside safe zones, no face covered, paused under cards.
- [ ] Cards land on the right words; card text has padding; no unnecessary card.
- [ ] Music audible but under the voice; hit lands on the black; no clash; logo card silent except whoosh.
- [ ] New music tracks → Content ID checked → certificate reminder given.
- [ ] Contact sheet of frames reviewed before sending.

## 12. Client review email (short)

> Subject: Podcast videos for your review
>
> Hi [Name],
>
> Thank you again for joining George on the podcast!
>
> In the folder below you'll find the full video, plus short clips we've put together for Instagram, TikTok and YouTube Shorts. We'll be choosing which ones to post from these, so not all of them will necessarily go live.
>
> [Google Drive link]
>
> Please take a look and let us know if there's anything you'd like changed, or anything you'd prefer we not post.
>
> Thank you!
>
> Best,
> Joanne

Share the Drive folder with the client's email as Viewer/Commenter; keep only the videos to review inside it (sharing a subfolder does not expose the parent).

**Follow-up if the client hasn't replied** (keep it polite and calm — never an ultimatum, never "otherwise we'll go ahead"; give a soft date a couple of days out, not "tomorrow"):

> Hi [Name],
>
> I hope you're doing well! I just wanted to follow up on the podcast videos I sent over last week.
>
> We're aiming to start sharing the clips by [Thursday], so please let us know before then if there's anything you'd like changed or would prefer we not post.
>
> Here's the folder again for easy access:
> [Google Drive link]
>
> Thank you!
>
> Best,
> Joanne

Reply on the original email thread. Joanne prefers short, plain sign-offs ("Thank you!", "Thanks again.") over gushy ones.

## 13. Quality bar — mistakes Joanne has already caught (check EVERY one before sending)

**Cuts & hooks**
- **Never clip a word, including at the end of a line** ("…I don't fully *trust*", "What's your *niche*?"). After building, **transcribe the rendered output around every cut** and confirm the first and last word of each segment are complete. Waveform alone is not enough.
- Never cut **inside a sentence** to save time (e.g. removing "super pro-employer state and a" from "Florida is a super pro-employer state and a pro non-compete state"). Use the whole sentence or a different line.
- **Pause cuts are smooth:** same framing on both sides (soft cut / short crossfade), **no zoom in or out** at a pause cut. Zoom steps are only for new lines.
- **Hooks with judgment, not by formula.** The black-screen "rewind" is only for a real story with a build-up. If the host's question is the natural opener ("What's your niche?", "Corporations by law are required to…"), **start with the host's question** and keep it whole. Ask yourself: does a stranger understand the first 3 seconds?
- **Every trailer/hook line must make sense on its own.** No lines with an unexplained "he" or "it" ("Now he can do it on his own using ChatGPT", "You can't afford not to have it"). Add a context line before a story line when needed (e.g. "Florida is a pro non-compete state" before the non-compete story).
- **Nothing extreme or misleading** out of context (rejected: "ChatGPT is making up cases that don't exist"). Host lines in a guest trailer must connect to what the guest says, or drop them.

**Framing**
- **Never show the guest while the host asks his question** (Joanne, SFDN: "George is asking a question, and you're showing Tyree, which is a very bad thing"). Where the host looks down at the table during his question, use the **split screen** (host top, guest bottom) so he stays on screen; otherwise the host's single shot. An arm cut off at the frame edge is fine (Joanne); only move the frame if a lot of the person is cut.
- **Don't over-zoom the host** (George). Head and shoulders, with some chest visible, like the guest framing. Check a still of every shot.
- Keep the head at the same height across neighbouring shots. No empty wall above the head, no head cut at the top.

**Music**
- **Match the music to the content of each reel**, not to the series. Success stories and "getting clients results" → confident/uplifting, **never sad**. Sad/dramatic only for a genuinely bad-outcome story. When unsure, send A/B/C previews before rendering.
- In trailers/montages, **never carry over music from a reel's audio** (clips cut from finished reels bring their bed with them; use the raw camera audio).

**Captions**
- Centred (x = 540) and inside the safe zone, verified by measuring the rendered overlay, not by eye.
- Captions/text must **never overlap photo cards**; raise the caption above the cards while they're up.
- No lone one-word caption chunks (merge them); no double spaces.

**Covers (Instagram)**
- Approved style: **split screen** (George top, guest bottom, navy seam), title on the **guest's half**, left-aligned, white line + gold line, **subtle navy shade**, **no logo**, both faces inside the 3:4 grid crop (y 240–1680). Text may touch the top of the guest's head slightly.
- **Exact layout (reference: `assets/covers/EPGD_cover_reference.webp`; script: `reference/cover_builder.py`)**, 1080x1920:
  - George top half (0–955), guest bottom half (963–1920), navy seam #15273F 8 px at y 955.
  - Subtle navy shade from the seam fading out over ~450 px.
  - **Guest's full name first**: small capitals, wide letter-spacing, Schibsted Grotesk Bold ~44 px, light grey, x 84, y ~1002.
  - **Title, big**: ~122–126 px Schibsted Grotesk Bold, line 1 white, line 2 gold #F6B560, x ~80, starting y ~1068, line gap ≈ font size, soft dark shadow. Keep lines short so the size fits (≤ ~910 px wide).
  - The gold line overlaps only the **top of the guest's head**; eyes stay clear (move the guest frame up/down to get this).
  - No job title line, no logo. (Martínez-Cid Reel 01 cover: `assets/covers/MartinezCid_01_cover.jpg`.)
- **Guest-only cover (Joanne, Martínez-Cid Reel 2: "put only Jordi, not George"; match the EPGD solo cover "What made him / start his own firm?")**: full-frame guest from the finished reel at a moment with **no caption on screen** (scan the caption band y≈1110–1330 for white pixels), calm, mouth closed, eyes open; zoom ~1.3x so the head sits in the upper half (head top ≈ y 350). **Text at the bottom**: navy shade fading in from y≈1050 to ~85% at y≈1550; name in spaced capitals 44 px at y≈1272; title Schibsted 700 ~104 px, white line then gold line right under it, x 84. Example: `assets/covers/MartinezCid_02_cover.jpg` ("Money vs. / vibes.").
- **Getting big files from Drive:** the Drive connector only downloads ≤10 MB. For videos, use `curl -L "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"`.
- **George's expression (Joanne, Martínez-Cid Reel 01 after 4 rounds):** calm and attentive, "more serious but not too serious": a slight warm smile while looking toward the guest. Not laughing, not mid-word, not hand-on-chin, not eyes half closed, not a tight serious profile. Approved frame: YouTube v7 at 967 s. Show a sheet of 3 when picking.
- Use frames where both people look **engaged, not frowning**, with mouths closed or mid-natural-expression. Use a **different frame for each reel**.
- Title = a short title, **not a fake quote**. Avoid leading with numbers unless she asks. Don't change the text size unless asked.
- When she dislikes a frame, offer 3 alternatives side by side.

**YouTube title (formula from Joanne's research: top "business podcast" videos — Diary of a CEO, Jay Shetty, Hormozi)**
- `[Role label]: [Bold claim or command] | Guest Full Name`. Guest isn't famous → lead with the role ("Business Lawyer:", "Law Firm Founder:"), never "expert/specialist".
- Built on the **guest's own words** (EPGD: "too many business owners are not thinking about the consequences" → "The Costly Mistake Too Many Business Owners Make"). Make it about what a **B2B viewer gets** (a mistake to avoid, how to hire/keep people, AI), not only the guest's biography. Title + thumbnail are what people see when the link is shared: together they must make a business owner want to click.
- Thumbnail text **complements** the title (adds the hook, doesn't repeat it), ~4 words, one word in the gold box. Clear about who did what (rejected "Free Contract" → "Internet Contract").
- Offer 3 title + thumbnail-text **sets** side by side.
- Description: first 1–2 lines = hook (all that shows in search), then who/what you'll learn, chapters written as **mini-hooks** (not labels), links, subscribe line, max 3 hashtags. Don't overstate outcomes; no client names; guest OKs title + thumbnail before publishing.

**Thumbnail people (Joanne, Martínez-Cid):** pick both faces from one moment she likes, pulled from the 4K camera files (not the 1080p export) with the same HDR tone-map as the edit (`TMF` in youtube_builder.py), otherwise skin looks washed out. Check eyes are open frame by frame (0.2 s steps). **No hands** in the shot: fade the cutout's alpha out below the chest. Match both head sizes (Jordi 0.58 / George 0.66 from the 4K cutouts). Thumbnail text should cover the whole episode, not one moment ("How He Built His [Law Firm]"). Final: assets/thumbnails/MartinezCid_youtube_thumbnail_final.jpg.

**YouTube thumbnail**
- 1280x720. Host and guest **cut out, large, at the edges, facing each other**, placed symmetrically (same distance from each edge so lighting/shadow is even). **Dark moody background** (blurred OF4S install photo, darkened) with edge vignette. Brightened faces.
- **3–5 words stacked in the centre**, one word in a **gold box with navy text**. Thumbnail text complements the title, doesn't repeat it. Nothing in the bottom-right corner (timestamp).
- No reaching arms or limbs touching the other person — pick frames with arms crossed or close to the body.
- **George never with a double chin** (thumbnails, covers, any still): pick frames where his **head is level or slightly raised** and the jawline is clean; never head tilted down, looking down or chin tucked. Joanne rejected YouTube v7 at 967 s for the Martínez-Cid thumbnail ("George will hate this frame"); chin-up frames that work: 400 s, 416 s. Show 3 options side by side.
- **Recipe (matches the live EPGD thumbnail `assets/thumbnails/EPGD_youtube_thumbnail_reference.jpg`; script `reference/youtube_thumbnail.py`):** cut people out with `rembg` (`u2net_human_seg`, `pip install rembg`); guest on the side he faces from, host on the other, both scaled 0.8 of a 1080p frame, face edge anchored at x≈330 (left) / x≈950 (right), top of head y≈70; background = client office photo blurred 18 px, 28% photo + 72% dark navy, edge vignette; text Schibsted Grotesk 800 at 100 px, 3 short lines (≤ ~430 px wide so no face is covered), white with soft shadow, last line in a gold #F6B560 box with navy #15273F text. Frames: guest calm with mouth closed and eyes open, host with slight smile. Run: `python3 youtube_thumbnail.py "Offered|Equity,|[He Left]" - - out.jpg 0.8 330 0.8 950`. Give Joanne 2 text options.

**Language & legal**
- Never call a lawyer (or any guest) an "expert", "specialist" or "the best" in captions, titles, covers or posts (Florida Bar rules). Use their actual title.
- No outcome claims a guest didn't make ("cost him $250,000" when he said "put $250,000 a year at risk").
- Get the guest's OK on the YouTube title/thumbnail before publishing.

## 14. Captions across a series (Instagram, LinkedIn: George's page and the OF4S page)

Several clips from the same episode go out over a few weeks, so **captions must not sound repetitive**:
- Before writing a caption, **look at the captions already posted for that episode** (ask Joanne or check this thread) and don't reuse the same hook structure, the same credit phrase or the same CTA.
- Rotate hooks: a question / the guest's own line / a turning point / a surprising fact / a short lesson.
- Rotate how the guest is credited. Say "my friend and client" at most once per episode. Otherwise use "Eric Gros-Dubois of EPGD Business Law", "Eric", "our first guest", etc.
- Rotate CTAs: "Watch the full episode: [link]" / "Full conversation here: [link]" / "Hear the rest of the story: [link]" / "The whole episode is up: [link]" / Instagram: "Watch the full story at the link in bio."
- Rotate hashtags slightly per post (keep 2–3 core tags, swap the topic tags).
- Each caption says what **this** clip is about, not a summary of the whole episode (the full-episode post already did that).
- George's page = his voice (short, upbeat, personal). OF4S page = brand voice, more official. Never post the same clip on both pages on the same day.
- **Instagram Reel caption formula (approved on EPGD, used on Martínez-Cid):** keep it short, 5 blocks:
  1. One hook line. **First reel of a new guest = an introductory line** (e.g. "New guest on the podcast: meet the team behind @clienthandle."), not a clever line that only makes sense after watching (Joanne, Martínez-Cid Reel 01).
  2. "Full Name, Title at @clienthandle, [shares / explains] [what this clip is about]." Look up the client's real handle (Martínez-Cid Law = @martinezcidlaw). Use the guest's **current** title and confirm it with Joanne: Jordi Martínez-Cid = **Managing Partner** (not "Partner"). Never guess.
  3. "🎙️ Watch the full episode at the link in bio." **Only once the full episode is live on YouTube** (ask Joanne). Before that: "🎙️ Stay tuned for more from [first name]'s story." (Joanne rejected "More from this conversation coming soon", generic "insights/advice/takeaways" and anything too topic-specific; keep it on the guest.)
  4. A question to viewers + 👇
  5. 5 hashtags (e.g. #EntrepreneurStory #BusinessLeaders #Miamibusiness #lawfirm + 1 topic tag).
- Law-firm guests: no "expert", "specialist" or "best" (Florida Bar).
- EPGD posts also used "Founding Partner of @epgdbusinesslaw 📍Miami FL" style credits; Facebook posts reuse the same text.
- Write the hook smooth and warm, not clever or cryptic (Joanne rejected "Being a partner isn't the same as being an owner." as confusing).
- **Approved example (Martínez-Cid Reel 01, Dec 2026):**
  > We're excited to introduce our latest podcast guest.
  >
  > Jordi Martínez-Cid, Managing Partner at @martinezcidlaw, shares the moment he decided to start his own firm.
  >
  > 🎙️ Stay tuned for more from Jordi's story.
  >
  > Would you have stayed or built your own? 👇
  >
  > #EntrepreneurStory #BusinessLeaders #Miamibusiness #lawfirm #StartYourOwnBusiness
- Posting time (no Miami-only data; U.S. studies, Eastern time): weekdays Tue–Thu **11 AM–1 PM**, backup 6–7 PM. Prefer the account's Insights → Most active times.

## 14b. Guest trailer (vertical, Instagram) — recipe from EPGD trailer v3

Reference file: `assets/trailers/EPGD_trailer_v3_reference.mp4` (Joanne approved). Match it exactly for every new guest.

| Part | Spec |
|---|---|
| Length | **~23 s**: ~21 s of lines + **~2.3 s OF4S end card** |
| Format | 1080x1920, 30 fps, H.264 ~8.5 Mb/s, AAC 48 kHz; loudness **−14 LUFS**, true peak ≤ −1 dBTP |
| Picture | **Guest only** (no host, no split screen), single framing as in the reels (§5), hard cuts between lines; lighting/grade as in §5 |
| Lines | **7 short lines** of 1.5–5 s each, every one makes sense on its own (§13). EPGD order: warning → consequence → context fact → story → money stake → punchline ("plumbing school instead of law school") last |
| Captions | Reel style (§6): white, word-by-word, centred at ~62% height (y ≈ 1200), **gold (#F6B560) on the key words** ("the consequences", "get burned", "pro non-compete state", "wrong industry", "$250,000", "plumbing school"), gold words larger |
| Music | Cinematic trailer track (`assets/audio/music/audioatlant-revolution-epic-action-cinematic-trailer-short-1-494839.mp3`) under the whole trailer, voice on top; final hit lands on the end card. Raw camera audio only (no reel music carried over, §13) |
| End | Navy OF4S end card: logo + line, then `officefurniture4sale.com` fades in under it (§9) |
| No | Name card, title text, host lines, B-roll, black frames |

Build: add a `trailer` key to the reel config and run `reference/martinezcid/reel_builder.py` (guest camera only; `music` = trailer track, `beddb` ≈ 12, `music_ss` = 29.5 − end-card time so the track's final hit at 29.5 s lands on the end card). Martínez-Cid trailer config (v5): lines at master times 121.92–127.12, 1002.8–1004.62 + 1009.55–1015.97, 180.40–181.7 + 182.3–182.65 + 184.78–186.12 + 187.6–189.52, 276.82–279.4, 703.77–707.36, 865.1–866.3.
Checks before sending: transcribe the output and read every caption frame (0.5 s contact sheet). Cut a leading "And" off every line; start after a restart ("I've done some… I have done some" → start at the second); end each line's last word with punctuation (`fix`) so captions don't run into the next line; capital "I"; numbers said as words ("hundred-page", not "100 -page") so gold keywords match.
Process: pull 10–12 candidate lines from the transcript with timestamps, propose an order (open on the guest's story / why they started, end on the funniest or strongest line), Joanne picks, then build. If a line names clients, check with Joanne first.

## 15. Outside producer's feedback (on EPGD Reel 1 "networking" + George's series trailer)

Reel 1 was the earliest edit and used the most B-roll; later reels already used much less. These rules apply to every edit from now on:

**Audio**
- **No distorted / saturated voice.** The producer heard the voice "breaking" in Reel 1 and in George's trailer. Every build: check the source WAV for clipped samples (flat tops near 0 dBFS) and the output for distortion; use a **true-peak limiter at about −1 dBTP**, not a hard limiter pushing into distortion; if the source itself clipped, use a declipper or pick a cleaner take. Listen to the loudest lines on headphones before sending.
- **No people talking over each other.** Cut overlaps so only one voice is heard at a time; drop a line rather than keep crosstalk. Lines where the audio isn't clear are cut.

**Transitions**
- **No plain black screen.** A black frame after the hook reads as empty to a viewer. For a story-reel "rewind" beat, use a quick hard cut or a ~0.5 s **OF4S logo flash** (navy, like the end card) instead of black.

**B-roll & animations**
- **No AI-looking or generic stock B-roll** (rejected: unclear "billboards" shot, a "free networking group" of random people, one dressed like a farmer). If B-roll is used at all, it must be **from OF4S's world**: real OF4S installs, the showroom, the team, the client's office. When in doubt, stay on the speaker.
- **No literal "illustrate the sentence" animations** (rejected: an empty chair with a question mark for "imaginary boss").
- When showing a room/space (e.g. "invited to be on the board"), **use a real OF4S install photo**. That's a chance to show the work.
- Diagrams that explain an idea (the word-of-mouth diagram) are good; give them enough screen time to read (slightly longer).

**Set & filming (pass these to George before each shoot)**
- **Clean, spotless set.** "You sell furniture, it has to be impeccable." Clear the desk of cards, pens, remotes, old calculators, cups. Frame to show good furniture and hide clutter; in edits, crop tighter or blur/cover clutter that's left in.
- Shoot at the client's office when it's OF4S furniture, and **make the furniture look great**. It's free proof of OF4S's work.
- **George shouldn't read questions on camera.** Keep them on the table out of frame, glance down briefly, and look at the guest while asking.
- Avoid talking over the guest during recording (leave a beat before reacting).

## 16. Transitions (approved Nov 2026, replaces the black "rewind" beat)

- **Never a black screen** between hook and story.
- **Default transition = the WHIP** (Joanne's choice): 0.3 s horizontal slide with motion blur (`xfade=slideleft` + horizontal blur) and a soft whoosh (`whoosh_ds.mp3`), the music hit in the middle of the whip.
  - **Breathing room:** the speaker finishes his last word, holds on screen **0.2 s**, then the whip starts. The next speaker starts talking **0.1 s after** he's fully on screen. Keep ~0.4 s of extra footage before his first word so his lips stay in sync. The whoosh never overlaps a word.
  - Voices are never blended across the whip.
- The white flash was shown as an alternative; use it **only if Joanne asks**.
- **Words are never cut at a transition.** Find the real silence before the first word and after the last word on the waveform (10 ms steps). If two words run together with no gap (e.g. "And you…"), keep both. After rendering, **transcribe the finished file** and confirm every word is complete before sending. Always build from the original camera audio, never by cutting a finished reel (its mixed music hides the gaps between words).
- **Animations and effects must never be literal or gimmicky** (the producer's feedback): no illustrating the sentence (empty chair for "imaginary boss", stamps, random icons), no AI-looking stock. Only add a card/diagram when it **explains** something (numbers, a comparison, a process, a checklist), or a **real OF4S photo** when a space is mentioned. When in doubt, stay on the speaker.
- Reference build: Reel 8 hook → George's question, rebuilt from the raw 4K cameras (Eric 539.00–544.02 in "Shot 2 Client.MOV", George 499.95–501.52 + 502.36–505.98, George video offset −3.25 s).

## 17. Lessons from the Martínez-Cid Law podcast (Nov 2026)

Tools for everything below are in `reference/martinezcid/` (see its README). Start from them; don't rebuild.

**Sound: check it before anything else**
- Run `audio_repair.check_clipping` on the master on day 1. Martínez-Cid's master (George's camera) was **clipped**; Joanne heard it as the voice "breaking", worst on the guest's loud lines.
- Default fix: **declip the whole master** (−6 dB headroom + `adeclip`). Where it is still bad (hundreds of clipped samples per second, crosstalk), **patch those seconds with the other camera's copy** of the mics: drift-corrected, tone-matched (+4.5 dB above 3 kHz), gently compressed (never a hard limiter), level-matched, 30 ms crossfades. Joanne rejected the camera copy for a whole video (a bit duller) but loved it as a patch.
- **Pause cuts never dip to silence**: 40 ms equal-power crossfade between the two takes.
- Final mix: −14 LUFS, limiter set low enough that the **true peak is ≤ −1 dBTP** after AAC (check with `ebur128=peak=true`).
- **Joanne's own exported cuts can carry the clipped audio** (her 04 "Client GPT" export was loud and broken). Rebuild their voice from the clean master with `her_cut_clean_voice.py` and confirm the words are identical.

**Cuts**
- A word's ending runs past where the waveform looks done (the "-st" of "trust", "-che" of "niche", "-tion" of "retention"). End a line 0.15–0.25 s after the visible end, at the next real silence, then **transcribe the finished file** and read every first and last word.
- The transcriber **invents words at clip starts** ("And", "So", "Thank you", "Microsoft"). Check against the waveform before believing it, and fix captions by hand.
- Remove stutters ("I, I represent", "there was, there was a", "what what what"), "you know", "um", throat noise and coughs. Keep emphatic repeats ("really, really", "It's odd. It's odd.").
- Never leave a lone word of the next speaker in a caption ("…or the oddest? I").

**Framing**
- **One locked frame per camera for the whole reel.** Re-centering per piece made the frame jump in/right/left inside one sentence, and Joanne hated it. No zoom steps at pause cuts.
- YouTube: George framed like the guest (head and shoulders, not over-zoomed), **both heads at the same height** (about 15% from the top), no empty wall above the guest.
- YouTube camera follows the speaker via `speaker_detect.py` (voice classifier, 96% vs the checked script). Turns under 2 s → two-shot. George's framing only changes at a camera switch.

**Structure & content choices Joanne made**
- Hooks only when they serve the story. Often **George's question is the opener** ("What would you say was the craziest case…", "Corporations by law are required…", "Tell me the type of clients…"). Her employees reel: no hook at all ("it makes the video longer").
- Cold open: no line starts with "And"; a punch line gets a short pause before and after; no line that needs context; she removed "My niche is the weird" in the end.
- Name tags on YouTube: **big text** (52 px name / 30 px title at 1920 wide), long boxes. **Tags + topics must fade out before the split screen cuts to a solo shot** (never name tags over one person: Joanne rejected YouTube v8 at 0:48). Measure the split end in picture.mp4 (divider column at x≈960) and set SHOWF to end ~0.1 s before it (Martínez-Cid: SHOWF=198, 6.6 s). When patching with `youtube_intro_splice.py`, the splice point must also cover the OLD overlay length (`PREV_SHOWF`, default 270), or the old tags ghost through after the new fade (bug found in v9). Don't try to patch the finished HEVC file by re-encoding only its head and stream-copying the rest: x265's open GOP breaks the join (missing-reference glitch at the splice). For a small fix, do ONE single-pass encode of picture.mp4 (~1 min per video minute) instead of the 2-pass. Topic wording: **send 3–4 options before rendering** (she rejected "Money vs. vibes" and "Keeping great people"; chose "Starting his own firm × Hiring the right people × AI and the courts").
- Client names a guest drops on camera (e.g. a former head of state) stay out unless Joanne/the guest OKs it.

**Music & SFX**
- Match the mood of each video: mysterious/investigative for "craziest case" (not sad piano), upbeat for success stories. Offer A/B(/C) versions of the same edit when unsure.
- **Duck the music (−5 dB) once the host's question ends** and the guest starts answering.
- Click sound for cards and photos (no bubble pop, no snap). Whip: soft `swoosh05` only (she disliked whoosh + impact on the whip).
- Testimonial with captions + photos only: no music unless she asks.

**Photos & captions**
- Real OF4S install photos from the client's blog post (Odoo `blog.post`), matched to what's said (chairs → conference table, "war room" → conference room, standing desks → office desk). Click sound on each. **Captions move above a photo card** while it's up; never hidden.
- Quotes in captions get quote marks ("“Brevity is the soul of wit”"). "err on the side of" is spelled *err*.

## 18. Fast workflow: one podcast in 3 days

| Day | Claude | Joanne |
|---|---|---|
| Before the shoot | Send George the shoot checklist (§20) | Forward it |
| 1 | Download sources; **audio check + repair**; transcript (+ filler-aware transcript); speaker detection; head tracks; **lighting/exposure check + correction (§5)**; propose 8–10 clip topics as **one script document** (exact lines in order, hooks/openers, A/B/C music per clip, YouTube cold-open candidates, topic wording options) | Approve or adjust everything in one pass |
| 2 | Build all reels + the YouTube episode with the saved tools, in one pass each; run the §19 gate on every file; upload previews to the **Video Desk** (`reference/martinezcid/video_desk.html`, one project doc per video) | — |
| 3 | Render final versions from her Video Desk edits/notes; upload full quality to Drive | Review in the Video Desk: fix small things herself, leave notes for bigger ones, mark ready |

Efficiency rules: one 4K render at a time (parallel 4K jobs ran out of memory); keep ≥10 GB disk free; keep the YouTube episode in sections and change the intro with `youtube_intro_splice.py` (keyframe cut, no full re-encode); don't re-transcribe an unchanged body (shift the old SRT/chapters instead). Review copies < 380 MB (2.4 Mbps); full masters go to Drive.

**Every fix goes into this skill, the same day.** Anything Claude fixes, whether Joanne asked for it or not (a setting, a workaround, a tool limit, a bug in a script), is written here with the values and the script it lives in, at the time of the fix, and pushed. Before closing a podcast, go through every builder script once more and make sure no setting lives only in code. See §21.

**How to talk to Joanne**: short bullets plus **one table** (# / video / version / what changed / what I need from you). Files named `<Client>_<##>_<Topic>_v<N>.mp4`; the number never changes, only vN. When she asks a question mid-render, answer first. If her message is ambiguous ("try"), state the reading and act on it.

**Her CapCut cuts**: useful when she has already chosen the lines (it replaces the script step). Ask for exports with the **original audio untouched** (no auto-enhance/volume boost/noise reduction), highest quality, and no captions or music; or her cut points. Her audio still gets mapped to the clean master.

## 19. Final gate: zero mistakes, professional (run on EVERY file before sending)

Nothing goes to Joanne until every line passes. If one fails, fix it first; never send "known issues".
- [ ] **Words**: transcript of the finished file read start to end; every first/last word at every cut complete; no stray word from a cut neighbour; no filler/stutter/cough she asked to remove.
- [ ] **Captions**: spelling, names and brand exact (Martínez-Cid, OfficeFurniture4Sale, OF4S); punctuation/capitals right; no caption over a face or photo; gold words are the right ones; nothing on black/transition frames.
- [ ] **Sound**: no clipping/breaking on the loudest lines (listen points + clipped-sample count), pause cuts smooth, true peak ≤ −1 dBTP, music under the voice and ducked after the question, SFX are the approved ones.
- [ ] **Picture**: contact sheet of 8–10 frames: locked framing, same head height, no empty wall, no green/black flashes (check transitions frame by frame), lighting: faces bright and natural, no dark or washed-out shots, both cameras matching, end card present.
- [ ] **Content**: every rule in §13–§17 and every note she gave for this video in this round — tick them off one by one against her message.
- [ ] **Delivery**: correct name/version, file plays to the end, size < 380 MB, previous version kept.

## 20. Shoot checklist for George (send before every recording)
- **Audio**: set mic/receiver gain so the loudest laugh peaks around −12 dB (Martínez-Cid clipped and broke the voice). Record a **backup** (second camera or a 32-bit float recorder) with both lavs.
- Spotless table and room; show OF4S furniture, hide clutter, cards, cups.
- Don't read questions on camera; glance at notes off frame and look at the guest. Leave a beat before reacting (no talking over the guest).
- Both cameras at eye level, steady; guest framed with headroom; same white balance; **enough light on both faces** (add a soft light if the room is dim; footage that is too dark has to be brightened in the edit); record 10 s of room silence at the start.
- Get the guest's exact name spelling and title on camera or in writing.

## 21. Fixes Claude made on its own (keep adding; never only in code)

| Problem | Fix (use it from the start next time) | Where |
|---|---|---|
| Footage too dark / flat (iPhone HDR) | HDR→SDR tonemap, then the approved grade; match both cameras (§5) | §5, builders |
| Clipped master voice ("breaking") | Declip day 1; patch worst seconds with the other camera's audio (§17) | `audio_repair.py` |
| Green edge on the whip | Render the `xfade` + blur in RGB (`format=gbrp`), not yuv | `reel_builder_hook_whip.py` |
| Frames lost when cutting the YouTube body with `-ss … -c copy` | Cut at a keyframe with the segment muxer (`-f segment -segment_frames K`), join with stream copy, check the frame count | `youtube_intro_splice.py` |
| Out of memory with two 4K renders | One 4K render at a time; long renders as tracked background jobs (a plain `&` job died) | — |
| Duplicate / broken renders after a worker restart | Fail-fast render queue: one job, stop on the first error, check each output's frame count | — |
| Disk full | Delete finished reels' intermediates and old masters; keep ≥10 GB free | TECH.md §1 |
| Captions hidden under photo cards | Photo cards keep captions, placed above the photo; captions off only on non-photo cards | `finish_her_cut.py` |
| Drive upload from a session capped at 10 MB | Big files: send in chat with SendUserFile (≤400 MB) and Joanne saves them to Drive | — |
| Full-quality YouTube over 400 MB | HQ copy: HEVC two-pass ~2480 kbps (≈378 MB for ~20 min); review copy 2.4 Mbps H.264 | — |
| Scheduled sessions have no Drive/Gmail connector | Put the Drive file IDs in the task prompt; download with curl `drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`; deliver in that session's chat | — |
| Brand on a cup / product in shot (SFDN: Starbucks cups) | Track the cup every frame (template match at half res, ±60 px search, smoothed over 0.5 s). Blur **only the printed band** (text, logo, sleeve), inside a **cup-shaped mask** that follows the tapered outline (insets per side, top/bottom), **sigma 4**, 3 px feather inside the edge, so it is not obvious (Joanne: "not able to read what is on the cup but not showing that we attempted to blur"; sigma 2.5–3 still left "That first sip feeling" readable, 5 looked blurred). Band and outline are fractions of the **full** cup, converted when the frame cuts the cup. Joanne rejected a whole-cup sigma-20 blur ("too blurry") and a band that spilled past the cup's sides. Only the branded cup: the client's own cup stays sharp. Check `cupcheck.py` close-up before rendering and the 1-s cup strip in `gate.py` after | `reference/sfdn/cupblur.py`, `cupcheck.py` |
| Scheduled task ran with **no repo attached** (SFDN, Nov 26: stopped after 1.5 min, no videos) | A scheduled task starts a fresh session: it does NOT inherit this session's repo. Before relying on one: make sure it is created with the repo attached (or use `create_session` with `source_url` of the repo), then **test it the same day** (start a short test run and check it can read SKILL.md and the Drive files), and check `last_run` right after the scheduled time. Never assume. | — |
| Instagram cover layout guessed from the written rule (title at bottom, small, name below) and Joanne rejected it | Match the saved EPGD reference cover exactly: name in spaced capitals on top, big 2-line title overlapping the top of the guest's head | `reference/cover_builder.py`, `assets/covers/` |
| Guest's face a bit dark (HLG iPhone, darker skin tone) | After the tonemap: `eq=brightness=0.02:contrast=1.05:saturation=1.04,curves=m='0/0 0.08/0.10 0.22/0.32 0.42/0.58 0.72/0.85 1/1',colorbalance=rm=0.03:bm=-0.02`. Face mean 122→134 with real blacks (TV 52) and no blown whites (cabinets 231). A gentler first try (`curves 0.18/0.21 0.45/0.53`) still left the cheeks shadowed. Host camera (bright wall): Joanne found the first grade (`eq=contrast=1.06:saturation=1.10,curves=m='0/0 0.5/0.52 1/1'`) a bit dark/flat and picked a lighter one: `eq=contrast=1.05:saturation=1.10:brightness=0.02,curves=m='0/0 0.2/0.23 0.5/0.56 0.8/0.84 1/1',colorbalance=rm=0.02:bm=-0.02` (face 157→170, wall 213, no clipping). Offer 2–3 options side by side next to the approved guest still; she chooses. Measure face mean RGB on stills; keep saturation low when the guest wears a vivid colour | `reference/sfdn/sfdn_reel_builder.py` (GRADE) |
| Too much table / cups in the guest's frame; TV cords at the edge (Joanne) | Crop **1400 px tall** (not 1700) on the guest, **1300** on the host (Joanne: host "zoom in a bit" and frame a bit to the right), head top at 20% on both. Place the crop so the guest's face is slightly off-centre toward the direction he looks and the branded cup sits at the frame edge, not in the middle (moving the frame toward the cups "put the focus on the cups"). SFDN: Tyree centre x 830, George 1250–1390 (source px). Send Joanne a still of both framings before rendering | config `tx`/`gx`, `CHS` in the builder |
| Host looking down at his hands / table while talking | Gaze sheet every 0.5 s of every host line; cover each down range with the **split screen** (`S`: host top, guest bottom), NOT the guest alone (Joanne rejected guest-listening shots under the host's question). Split halves are cropped so no branded cup and no distracting background item is in them | `reference/sfdn/gaze_sheet.py`, `L` in the config |
| Full transcript too slow (large-v3 on CPU ≈ 0.3x realtime) | Full episode with `large-v3-turbo` (2.7x); large-v3 only on each reel's voice and on the finished file | `reference/sfdn/transcribe2.py` |
| Head detector failed (bald head on a bright wall, dark hair on a dark TV); OpenCV 5 has no Haar cascades | Read head top/centre on gridded stills (100 px source grid) and lock one crop per camera per reel | `reference/sfdn/gridstill.py` |
| Clipped master again (SFDN: 394 s with clipping, mono receiver on the guest's camera) | Declip the whole master; a loud host laugh (3,238 clipped samples/s) was cut out instead of patched; one clipped answer (1367 s, 259/s) patched from the other camera, channel 1 | `reference/sfdn/make_fix.py` |
| Whip found a false "first word" (tail of the previous phrase at −37 dB) | Search the story's first word from the segment start only, and never start before it | builder, whip block |
| Transcriber invents/drops words at cuts ("who", "Sensible", "One I said", "some", a missing first "When") | Check each by ear with `cliptest.py`, then fix with phrase-level replacements in the config (`phrases`, `lead`) | builder, config |
| Gold keyword not highlighted when a pause cut splits its lead-in ("a \| kidney transplant") | Match highlights across the whole reel, not per segment | builder |
| Run-on captions where the transcriber dropped a full stop ("inspiring You", "correct And"); lone one-word chunks | Start a new chunk at a capitalised sentence start (except I/names); a lone word joins the chunk before it (same speaker, ≤4 words, not across a sentence end) | builder |
| Gate counted "clipped samples" on a mono downmix (sums L+R → false 2,829) | Measure clipping on the stereo file (true peak was −2.4 dBTP, 0 clipped) | `reference/sfdn/gate.py` |
| A 30-min Monitor killed the render queue it was running | Run the queue as a tracked background Bash job; watch its log with a Monitor | `reference/sfdn/queue.sh` |
| Caption transcript of the reel's own audio came back with no punctuation / lowercase ("i had kidney \| disease i found") | Caption text from the punctuated, checked full-episode transcript, each word given to the kept piece it overlaps most (rough word timings straddle cuts), zero-length words padded to 80 ms, and re-used takes (a hook repeated later) get the words too. Then ear-checked phrase fixes for words that slip in at cut edges ("No", "okay", "right") | builder (`capsrc: master`), config `phrases` |
| A cut piece started on the tail of the previous word ("unfortunately" → heard as "Definitely"/"We") or ended before a soft last word ("positive [way]") | Where speech runs together, test the join in context with `cliptest.py` and move 40–60 ms; end on silence after a soft word (+0.25 s) | config |
| Joanne removed the hook on reel 1 ("start directly with … kidney transplant patient, correct?") | Default for this client: open on George's question; offer a hook only when the line stands alone (reel 2 sent as hook version A, B on request) | — |
| Brightened guest showed noise / grit on skin and background (Joanne) | Light temporal denoise BEFORE the lift (`hqdn3d=2:1.5:6:4.5`), softer shadow lift (`curves 0/0 0.08/0.09 0.22/0.29 0.42/0.54 0.72/0.83 1/1`) and **no sharpening** on either camera (unsharp made the noise crisper). Static-background noise 1.22 → 0.31. Measure noise frame-to-frame on a static area, and look at 1:1 face crops: a dark flat area alone hides it | builder GRADE |
| Distracting cable in the background (SFDN: black loop + plug under the TV, top-left of Tyree's frame), "bothering me across all of the videos" | Paint it out: rebuild the strip from the clean wall texture right beside it (mirrored copy of the vertical wood grain), feathered, laid over every frame of that camera (static camera, nobody passes through that corner). Inpainting smeared; the copy looks real | `reference/sfdn/cablepatch.py` |
| Host's arm reaching across the table, hand cut by the frame edge (reel 2) | Joanne: cutting off an arm is fine; don't cut to the guest for it. Only move the frame if a lot of the person is cut | — |
| Host asks while looking down at notes (SFDN reels 2–5): showing the guest instead was "a very bad thing" (Joanne) | Split screen 'S': host half on top, guest half below (each its own locked crop scaled to 1080×960, navy seam), captions on the seam; no swoosh into or out of S; music ducks as for host lines | `reference/sfdn/sfdn_reel_builder.py` (`SPLIT`, `vf_half`, `render_split`) |
| Cup tracker lost the cup for a whole reel (reel 4: 100% low-score frames after the guest moved his cup at ~1330 s) | One cup template per period (cup moved, camera nudged): take it from the longest shot in that period, at its midpoint; the gate prints low-score frames per piece and must read ~0 | `reference/sfdn/sfdn_reel_builder.py` (`CUPS`, `period`, `cups_for`) |
| Cup cut by the frame edge broke the printed-band mask (IndexError) | Band and cup-shape fractions are relative to the FULL cup and clamped to the visible box | `reference/sfdn/cupblur.py` |
| Reel opened on a stray syllable heard as a word ("who", "Oregon") | Check the first 0.6 s of every piece with `cliptest.py`; move the start to the clean word (reel 3 start 1087.46) | `reference/sfdn/sfdn_reels_config.json` |
| Guest line patched from the host's camera mic (main mic clipped) and Joanne heard it: "you use the sound from the second camera" | Keep every line on the speaker's own mic: use the declipped main track; patch from the other camera only if the declip still sounds broken, and tell her | `reference/sfdn/sfdn_reels_config.json` (`voice`) |
| Fillers left at joins ("partner. Um, we had, you know, kind of", "But, um, look") | Before sending, scan the filler-aware transcript (`a1_disfl.json`) and level profile around every kept piece for um / you know / but-um, and cut them with `cliptest.py` checks (reel 4: 1332.88, 1342.95–1343.70, 1344.38) | config |
| A breath at the end of a piece was heard as a doubled word ("comfortable and and so") | End the piece on the word's own end (1424.25), not on the breath after it; re-test the join in context | config |
| Joanne wanted photos where the guest names spaces (pods, couches, lounge, break room) | Real install photos of the client's office from the OF4S project blog post (Odoo `blog.post`), never the AI-enhanced ones, as 4:3 paper cards landing on the word with a click; captions above the card; on a split screen the card covers the listener's half. If she says she'll provide a photo (pods), leave that spot empty until she does | `reference/sfdn/sfdn_reel_builder.py` (`CF['photos']`, `card_frame`) |
| Joanne asked: photos or vertical videos? | Recommend her own vertical clips when she has them (full frame, motion); blog photos as cards otherwise | — |
| Host's "uh"s missed: Whisper's filler-aware pass folds "uh/um" into the next word (a 1.2–1.6 s "this" / "lounge"), and Joanne heard them | Run `uhscan.py` on every host stretch: re-transcribes each over-long word and each gap > 0.3 s with a filler-heavy prompt, then cut each "uh / so um / it, it, it's" with `cliptest.py` checks | `reference/sfdn/uhscan.py` |
| Photo cards ran past the IG/TikTok safe zone (bottom ≤ 1440) | Medium cards whose border ends on the safe line (speaker shot 580 px wide under the chin; split screen 420 px in the free wall space the listener faces, right edge on x = 940, never over his face). While a card is up on a speaker shot the caption moves to the top (y 232, above the head). Check a still with the safe box drawn | `reference/sfdn/sfdn_reel_builder.py` (`card_geom`) |
| Space lists ("break room", "lounge areas, collaboration areas"): Joanne wanted more photos, faster | A quick run of 3–5 real photos, 0.42–0.5 s each, snapping one after another while he says it | config `photos[].each` |
| Joanne found the music options cringy | Offer minimal/ambient/piano beds (no corporate "inspiring" builds); `music: null` builds the reel with no bed until she picks one. Pixabay blocks downloads from the cloud container: send her links and she drops the track in Drive | `sfdn_reels_config.json` |
| Joanne sent her own vertical walkthrough video of the client's finished office (4K HLG, 60 fps) | Full-frame vertical B-roll under the speaker's voice, on the exact words (glass walls, cubicles, lounge…), in the order she names; tone-mapped like the cameras, 30 fps, clip sound off, captions stay on top. Her own footage beats blog photos | `reference/sfdn/sfdn_reel_builder.py` (`CF['broll']`) |
| "Add a bit of a pause" after a line where the speaker doesn't pause (the host talks over the end) | End the piece on the last word and add a held beat (~0.35 s) of the same shot with the voice muted and no captions | config base entry with `{'mute': true}` |
| A piece ended inside a word ("office spa[ce]", 1369.60 vs word end 1369.69) and the next started on a repeated word ("is, is important") | End on the word's own end plus its last consonant; start the next piece on the second of a repeated word; re-test the join | config |
| B-roll must match the words: couch clips under "work hard, concentrate" made no sense (Joanne) | Put each clip on the line that names it (couches → "between the couches"); for a general line ("a comfortable space where they can work hard…") run the work spaces (conference, shared space, workstations, private offices, break room) ~0.8 s each. Start each clip a few frames past the video's own cut so it doesn't open on the previous room | config `broll` |
| Pod photos shown one after another: Joanne wanted them together "to show the cohesion" | Collage: cards build left, right, centre with a slight tilt and stay up together, all inside the safe zone | config `photos[].collage` |
| A join tested clean on the source but the final lost an edge sound ("transpla[nt]", "[s]fdn.org"): the 40 ms join crossfade eats the first/last ~20 ms | Leave ≥ 40 ms of air past a word's last consonant and before a sibilant start (check the 40 ms level profile), and re-test the FINAL file at every join, not only the source | config |
| Short back-and-forth lines ("Where can they find that?" / "sfdn.org"): mic levels and the transcript can't tell who spoke | Check mouth movement on both cameras at those times (frames from each camera side by side), keep only lines with a clear speaker | — |
| Joanne: "the video glitches or you do a wrong cut" (reel 4): B-roll clips crossed the walkthrough video's own internal cuts (a 1–2 frame flash of the next room, a jump mid-clip) and two back-to-back clips left a 1-frame gap showing the speaker | Run `framediff.py` on the B-roll source first to list its internal cuts and keep every clip ≥ 2 frames inside one shot; chain back-to-back clips with no gap; then run `framediff.py` on the FINAL reel: two big changes on consecutive frames = a flash, fix before sending | `reference/sfdn/framediff.py` |
| Reel 6: cutting fillers out of the middle of a phrase ("the more [kind of, you know, again] matching criteria") sounded "cut and put together"; the pause trimmer shortened a slow line ("to be… able to procure… for transplant") | Don't cut fillers out of the middle of a short phrase when the pitch doesn't match: keep it whole (cut only fillers at phrase edges). For slow, emphatic lines keep his natural pauses (`{'nocut': true}`) | config |
| Last word cut by the end card: "let him say 'fuller life' and let us hear it fully before you add the logo" | Hold the last shot ~1 s after the final word (muted held beat) so the end-card whoosh starts after the word has fully ended | config: muted `E` piece at the end |
| Gold on a phrase she didn't want highlighted ("days into their life") | Gold only on the key facts and payoffs; ask when unsure | config `hl` |
| Guest says a web address that doesn't match the real one ("sfdn.org"; the careers page is sfldonor.org/careers, per Joanne) | On screen, show the working link the client uses (gold caption on that moment), not the spoken one; ask Joanne for the real URL when one is said | config `phrases` |
| Jordi's title written as "Partner" in the caption and YouTube name card (Joanne: he is **Managing Partner**) | Confirm the guest's current title with Joanne before any caption, card or cover; fixed in `youtube_builder.py` | §14, youtube_builder.py |
| Trailer captions ran across lines ("shares And I said", "away i"), lowercase "i", "100 -page", a dropped "I" at a line start | `fix` adds end punctuation to each line's last word + capital I + number words; builder no longer merges a one-word caption that ends a sentence into the next one (`not g.get('endp')`); if a line-start word lands in the previous shot, join it to the next word in `voice_words.json` | reel_builder.py, §14b |
| YouTube SRT had the firm name misheard and 196 overlapping cues | Search the SRT for the client's name variants; clamp each cue start to the previous cue's end | §10 |
| SFDN YouTube framing (vertical 4K sources → 16:9): Joanne wanted Tyre more centred, George lower/zoomed out, and the two halves of the two-shot with space between them; centring Tyre brought the TV cables in | Singles: same crop size for both (1440×810 source px), heads ~13% from the top (Joanne: "less space between their head and the ceiling"; "lower the framing" means LESS headroom), Tyre at ~37% across, George at ~60% (look-room toward each other); two-shot halves 780×878, heads ~13%, George at 60% of his half; all crops end above the cups. Send framing stills BEFORE rendering | `reference/sfdn/yt_frames.py` (`L`) |
| Cable patch on a wider shot: a flat copy left strands under the sloping TV edge, copied hair when he leaned, and per-row colour matching made streaks | Patch from ONE clean reference frame (locked camera); follow the TV edge per column (`bezel_line`); match shading with a smooth 2nd-order fit of the real wood, never per-row means; rebuild the soundbar's top edge from its clean stretch; hard bottom edge where the rebuilt edge starts. Check at 2× zoom on two moments | `reference/sfdn/yt_frames.py` (`cable_patch_T1`) |
| Guest name spelled as heard ("Tyree") | Check the client's own website for name and title before any name tag: SFDN leadership page = **Tyre Gray, Chief Administrative & Legal Officer** | — |
| Full-episode build kept a crew restart ("Do you need to start over… I'll cut the part…", then George asks again) because KEEP was one block from hello to goodbye | Before planning the body, read the WHOLE timestamped transcript once for restarts, crew talk and retakes; keep the retake, cut the first try + crew talk (SFDN: 68.30→181.26). Check the chapters list too: the same story told twice = a retake | `reference/sfdn/yt_sfdn.py` (`KEEP`) |
| Cached render pieces named by index (`b0001.mp4`): any cut shifts the indices and a piece with the same frame count is silently reused with the wrong picture | Name pieces by content (`b_<start>_<end>_<layout>.mp4`); rename existing files once from the saved plan | `yt_sfdn.py` (`piece`) |
| Episode audio failed true peak (+0.4 dBTP) although the WAV was −2.4: the 192k AAC encode overshoots on loud laughs | Limiter 0.68 + AAC 256k → −1.3 to −1.9 dBTP; measure true peak on the FINAL mp4, not the mix WAV | `yt_sfdn.py` (audio/mux) |
| Cold-open music masked a soft key phrase ("up to eight lives" heard as "a million lives") | Music under cold-open voice at voice −20 LU (was −15); keep the title-card hit as loud by raising the hit point (+8). Gate: transcribe each cold-open line FROM THE FINAL FILE | `yt_sfdn.py`, `gate_co.py` |
| Cold-open line end landed inside another speaker's overlapping reaction ("transplant list" + George's "Oh, wow") → clipped "Oh" | Look at the energy envelope at each line end; if someone talks over the last word, end the line after their reaction too, never mid-word | `coldopen_lines.txt` |
| Line start included the tail of an "um" (transcriber heard "and organ donation…") | Start each cold-open line ≥0.1 s after the previous word's end in the verbatim (with-fillers) transcript | `coldopen_lines.txt` |
| Burned-in cold-open caption showed a transcriber stutter ("on the the transplant") and missed the overlapped "list" | Compare every cold-open caption with the verbatim transcript and fix `co_words.json` by hand; YouTube SRT gets the cold open too (`srt_coldopen.py`) | `srt_coldopen.py` |
| SRT artefacts: "Oregon" for organ, "life -saving", "sfdn .org", a number split across lines ("2\n,000") | Run `srt_fix_sfdn.py` after the SRT step; grep for ` -x`, ` .org`, split digits | `srt_fix_sfdn.py` |
| Missing font weight (Geist 600) crashed compose after a 1 h video step | Use only weights in `fonts/` (Geist 400/500, Schibsted 400–900); run `compose` on 10 frames before the long video step | `yt_sfdn.py` (`F`) |
| Background render killed at the 30 min default limit | Run long steps with the 2 h background timeout, one step per call, and check the step's output file before re-running anything | workflow |
| Speaker for camera switching without face detection (OpenCV here has no Haar cascades) | Stereo L−R balance on George's camera (George −4.0 dB, Tyre −2.1 dB; 1.5 s median, threshold −3.3) = 96.4% vs hand-cut reels; George's head by wall-difference tracker; look-down turns marked by eye on gaze sheets → two-shot | `spk_sfdn.py`, `ghead_wall.py` |
| Filler cuts for a whole episode: uh-scan too slow | Verbatim large-v3-turbo pass for fillers, then re-time only the unsure ones locally with large-v3 (±1 s); spot-check 12 random cuts in context | `verbatim.py` |
| Reels looked too bright and waxy next to the YouTube episode (denoise + lift + curves) | `ytlook`: original camera lighting + `unsharp=5:5:0.4:5:5:0` only, on both cameras; Joanne: 'I love it' (SFDN Reel 8) | `sfdn_reel_builder.py` (`ytlook`) |
| Old reel cable patch bent the TV frame edge ('crooked') | Reuse the approved 1:1 YouTube plate (`cableC` v3) warped into the reel crop (`CablePlate`), not a per-reel patch | `sfdn_reel_builder.py` (`CablePlate`), `cableC.py` |
| Count-up ended on 109,000: the roll outlasted the gold highlight | Roll lasts at most 60% of the highlight so the real figure holds; very soft ticks (18, ease-out) that stop as it lands | `sfdn_reel_builder.py` (`cu_dur`, `countup`) |
| Transitions between lines from different moments: zoom punch-in rejected ('don't like the zoom') | Smooth push slide (9 frames, ease-in-out, motion blur) right after the hook; a soft 8-frame dissolve where a slide is too much; picture only, audio and captions untouched | `sfdn_reel_builder.py` (`slides`, `dissolves`) |
| Hook cut right on the last word felt like no switch | Keep the speaker's real pause after the hook's last word (up to the next voice onset, measured on the RMS) | config `base` |
| A muted 'pause' piece + room tone left a 'very weird pause' | Drop the muted piece; start the next take ~0.15 s before the first word | config `base` |
| Numbers shown as plain caption text ('that's not an animation') and then a numbers-only card ('horrible, don't just put numbers') | 24-hour dial card (paper card, gold arc fills to each number on the word, pop sound each, number in the middle), captions pause while it's up; time the pops to word onsets measured on the finished reel | `sfdn_reel_builder.py` (`numcard`, style `clock`) |
| B-roll clip started/ended across a cut inside the client's tour video (2 stray frames; a couch flashed) | Scene-detect every b-roll source (`select=gt(scene,0.15)`) and keep each clip inside one shot; check all reels after any b-roll change | workflow |
| Repeated b-roll (same conference room / walls shots) and close-ups where she wanted the space | Each space shown once; wide shots for 'the space'; ask for client clips; send a numbered clip-plan sheet before rendering | workflow |
| Hand-held client clips looked shaky | vidstab 2-pass at output size (smoothing 30, optzoom) on each b-roll piece | `sfdn_reel_builder.py` (`stab`) |
| 100 MB reels didn't play in the chat | Also send a ~40 MB x264 CRF 23 viewing copy (`_preview.mp4`); the full file stays the deliverable | workflow |
| Drive connector refused the 41 MB upload (limit ~7 MB) | Tell Joanne to upload it herself to SFDN › Edited Shots | workflow |

- **Cover frame picking (Dec 7):** to grab an exact frame, seek accurately: `ffmpeg -ss <t-1> -i in.mp4 -ss 1 -frames:v 1` (a fast `-ss` before `-i` alone can land on a different frame, e.g. eyes looking down). Check the eyes with a tight eye-crop strip (`fps=10,crop=...,tile=8x1`) before you render. Reel 2 cover frame: YouTube 206.0 s (3rd frame of a fps=4 strip from 205.5). When she says "the Nth frame of the strip", re-extract with the SAME command that made the strip (`-ss 205.5 -i ... -vf fps=4`), never re-seek by guessed time. Zoomed out: crop x=420 w=920, scaled to 1080 wide, placed at y=250, top/bottom filled with blurred stretched edge rows; she wants room around the head, not a tight face crop. Title: "Salary or culture: / what keeps talent?" (rejected: "Money vs. vibes.", "What makes people / want to stay?"). Cover titles should read as B2B value for owners browsing the page, not vague lifestyle phrasing.

- **George LinkedIn, Martínez-Cid intro post (approved Dec 9):** Joanne liked "I sat down with..." in George's voice and rejected "to talk about exactly that". Approved:
  > What does it really take to leave a firm and build your own?
  >
  > I sat down with Jordi Martínez-Cid, Managing Partner at Martínez-Cid Law, to hear his story, from opening his firm to hiring, keeping talent and where AI fits in.
  >
  > The full conversation is up now: [YouTube link]
  >
  > OfficeFurniture4Sale.com / "Furnishing The Entrepreneurial Spirit Since 2005!" / #podcast #entrepreneurship #miami #lawfirm #smallbusiness
  Later reel posts on George's page: new hook, credit him as "Jordi", different CTA wording ("Watch the full episode:"), no sign-off unless asked.

- **Solo cover look = Eric's single covers on Drive** (EPGD_reel2_cover_final, folder 1uwmIIsJoAySa9_ykyaEEdQFBu_BojTum): the real photo runs all the way to the bottom, and only a **light** navy tint sits behind the text (alpha ≤ ~130, from y≈1100). **Never a blurred or stretched fill in the bottom/text area** (Joanne, Dec 9: "I don't remember blurring the blue area"). To zoom out from a 1080p frame: crop ~760 wide, scale to 1080 wide, anchor the image to the **bottom**, and extend only the plain wall at the top (blurred top rows). Martínez-Cid Reel 3 cover (her pick): YouTube 1047 s, crop x0=400 w=780, image anchored to the BOTTOM (photo runs to the bottom like Eric's; a solid navy band below the photo was rejected too), light tint; the full-height 608 crop was "too zoomed in!!!", "Never compromise / on talent." Reel 2: sf_3 frame, x0=440.

- **Covers: use the guest's raw vertical 4K clip, not the 1080p YouTube export** (Joanne, Dec 9, after rejecting a too-tight crop and then any blurred fill: "wtf is that blur"). The 16:9 YouTube frame can't zoom out to 9:16 without a fill; the raw clips can. Martínez-Cid raw clips (2160x3840) are in Drive folder `1jVJPBAmTCQs1ZAr4ACxoTAtDxr0YMTER` (e.g. "nb of employees.mp4" = Reel 3, "labor pool.mp4", "clientgpt.mp4", "OF4S review.mp4"). Recipe: crop 64% of the frame starting ~420 px down (2160*0.64 wide), scale to 1080x1920: head top at ~y 330, hands on the table fall off the bottom (top-74% crop left "a lot of space" above his head), light navy tint, text as usual. **Never any blurred/stretched fill anywhere.** Pick eyes-open frames from a face strip (`fps=2,crop=800:500:800:900,tile=10x7` with timestamps). Reel 3 final: "nb of employees.mp4" at 0.0 s.

- **EPGD cover specs, confirmed by the EPGD session (Dec 9).** Navy N900 = (15,29,51). Shadow under all text: (0,0,0,150), +5 px y offset, GaussianBlur 14. Name label: Schibsted 44 px, tracked +7 px, (221,229,238), x=80.
  - **Solo covers** (EPGD reels 2/7/8): bottom fade that gets darker toward the bottom, no blur, no vignette. `for y in 1000..1920: a=min(1,(y-1000)/520)**1.3; alpha=200*a` (full strength from y=1520). Name y=1265; title Schibsted 700, 100 px, white line y=1320, gold (246,181,96) line y=1422.
  - **Split covers** (EPGD reels 3/6; "What made him / start his own firm?" is a SPLIT cover): navy seam rectangle y 957–963; under it `for y in 960..1300: a=max(0,1-(y-960)/340)**1.6; alpha=150*a` (fades DOWN from the seam), plus a left-side shade `alpha=70*max(0,1-x/1000)**1.3` over y 960–1280, GaussianBlur 30. Label y=995, title 128 px at y=1045 (white) / 1172 (gold), x=80.
  - Martínez-Cid Reel 3 cover rebuilt with the solo spec.

- **Martínez-Cid Reel 3 IG caption (approved Dec 9).** Rejected hooks: "What's one hire you should never rush?" and anything with "turn down work". Approved:
  > The right people matter more than the right numbers.
  >
  > Jordi Martínez-Cid, Managing Partner at @martinezcidlaw, explains why he never compromises on the people he brings in.
  >
  > 🎙️ Watch the full episode at the link in bio.
  >
  > What do you look for in a new hire? 👇
  >
  > #hiring #companyculture #BusinessLeaders #Miamibusiness #lawfirm
  Cover uploaded to the Martínez-Cid Drive Covers folder `1xBVWTcX6Q2DAc515meTC6_fBNjauzr9M` (approved covers go there).

- **George LinkedIn reel posts: use the format that performed well on EPGD** (Joanne, Dec 9). 3 parts only:
  1. One-line hook = question + short answer ("The fastest way to stop growing your business? Try to do it all yourself.")
  2. "Catch the full conversation with [@guest tag]: [YouTube link]"
  3. 5 hashtags on the next line (e.g. #entrepreneurship #leadership #businessgrowth #businessadvice #miamibusiness).
  No extra body text, no sign-off. Martínez-Cid Reel 3: "Hiring fast to hit a number? It'll cost you a lot more later." (keep the angle of the hook she already liked; she rejected "The quickest way to weaken your team?") / #hiring #leadership #talent #businessadvice #miamibusiness.

- **OF4S company LinkedIn, full-episode post: copy the EPGD format** (Joanne, Dec 9). Episode intro line + 🎙️; "Our CEO @George Dargham sits down with business leaders we've worked with…" (first episode only, shorten after); "Our [nth] guest is our client @Guest, Title of @Firm, on:" + 3–4 "→" topic lines; "Thank you [first name] for…"; "Watch the full episode: [link]" in the body; 6–7 hashtags (#BusinessPodcast #Entrepreneurship #BusinessOwners #FloridaBusiness #Leadership #MiamiBusiness #BusinessAdvice).

## Spotify video episode (In the Chair), learned on Martínez-Cid Ep 2 (Dec 14 2026)
- The full Spotify rules (show setup, specs, title/description pattern, thumbnail look) live in the synced plugin copy of this skill, §17 "Spotify: In the Chair with George Dargham". Read it before any Spotify work. Joanne wants the **video**, not an MP3.
- Source = the final YouTube file (`MartinezCid_09_YouTube_v10_HQ.mp4`). Cut it **before the "Thanks for watching / Subscribe" end screen**, but keep the OF4S logo sting (Ep 2: end at 18:29.4 with a 0.8 s video+audio fade). Find the cut with a timestamped tile sheet of the last ~20 s.
- Loudness: the YouTube mix measured −14.1 LUFS / −1.4 dBTP. Use a plain `volume=-1.9dB` to reach ~−16 LUFS (no loudnorm compression). Encode H.264 high, 2.2 Mbps (max 3 Mbps), 30 fps as source, AAC 192k, +faststart → ~330 MB for 18.5 min.
- Thumbnail: same build as Ep 1 (`sp_build/thumb.py` approach): cut out people with rembg `u2net_human_seg` from 1080p frames, **guest on the left facing right, George on the right facing left**, head width ~375 px, people run off the bottom edge (no hard cut-off where the camera frame ends), face brightness matched (Ep 2 George ×0.73).
- Pick frames with no hands in shot (many George frames have a hand on his chin or gesturing). Ep 2 picks: George 5:48.5, Jordi 18:13.
- Transcribe first (`reference/transcribe.py`, small.en) for hook facts and the Explicit check. Ep 2 has "pissing fights" at 1:33. Flag it for Joanne to decide on the Explicit box.
- Ep 2 thumbnail script: `reference/spotify_thumbnail_ep2.py <georgeFrame> <guestFrame> "BIG" "line1" "line2" out.jpg 375`. It builds from rembg cutouts, auto-matches face brightness, and auto-shrinks big text over ~880 px so it never touches faces. George frame with **arms crossed** (15:58) suits the EPGD rule "arms close to body, never reaching toward the guest".
- Ep 2 title/hook facts from the transcript: he was a non-equity partner; when the equity partners offered him shares he left (2:21); he started the firm 3 years ago; 5 lawyers now; "I cannot get their attention with a hundred page filing" (11:42). Never name his clients (he mentions sovereign clients); Florida Bar rule.
- Joanne's reference = the EPGD session's notes (top Spotify business-show covers, title "Guest: specific promise + number", description pattern). Write OfficeFurniture4Sale with no spaces.
- **Proportion rule (Joanne: "not proportioned"):** host and guest must have the **same head size and the same head-top / eye-line height**. Never let one sit higher or look bigger. Script args: `... 330 0.94 250` = guest head width 330, George ×0.94 (bald head reads bigger), both head tops at y=250. The bottom fade goes fully navy at the bottom so no body ends in a hard edge.
- **George frames:** she rejected looking-up / profile frames. Use a relaxed smile toward the guest, eyes open, **no hands anywhere in frame** (scan full frames, not face crops; most talking frames have hands up). Ep 2 offers: 16:59, 17:01, 17:43.
- Keep the Spotify title consistent with the YouTube title card (Ep 2 YouTube: "Talent, AI & Building a Law Firm: Advice for Miami Business Owners"). Joanne didn't want "5 lawyers" in the title.
- **Spotify thumbnail = start from the published YouTube thumbnail (Joanne: "check what u used for youtube").** Don't pick new frames. Download `i.ytimg.com/vi/<id>/maxresdefault.jpg` (Ep 2 = `fYlYy-_qB2w`, "How He Built His Law Firm"; Ep 1 = `_ASg32ZN5gM`), mask it with rembg (`only_mask=True`) as `thumbg/pubmask.png`, then run `reference/spotify_thumbnail_example.py` with the episode's text. That keeps the approved people, framing and proportions. Ep 2 text: "EQUITY / THEY OFFERED IT. / HE LEFT." My own frame-picking attempts were rejected as badly framed and out of proportion.
- **Martínez-Cid Reel 4 (ClientGPT) IG cover, Dec 16 (framing rule):** Title "Should you trust / AI legal advice?" (Joanne approved). **Match the framing of the covers already posted (02/03). Do not reframe per reel.** On the 4K vertical guest camera (2160x3840) that is `reference/covers/solo_cover_epgd_spec.py frame.png "Jordi Martínez-Cid" "Should you trust" "AI legal advice?" out.jpg -162 200 0.85`. That gives near full frame: head about 45% of the cover width, head top about 18% down, jacket to the bottom. The guest's hands always rest on the table in this setup. In covers 02/03 they sit under the navy fade and title, and that is accepted. Do NOT crop tighter to remove them: Joanne rejected 0.66, 0.74 and 0.52 ("you're zooming in… check the covers we already have"). Before building any cover, put the new one beside the existing covers on one sheet and compare head size and position. Pick calm frames: eyes open, mouth nearly closed, looking toward the host. Candidate frames in clientgpt.mp4: 0:33, 0:55, 1:06.5.
- **Reel 4 caption (Dec 16):** Joanne: "let's not mention GPTs". Say "AI" in captions, never "GPTs" or "ChatGPT", and no #ChatGPT tag, even when the guest says "client GPTs" on camera.
- **Martínez-Cid Reel 5 (Labor Pool) cover, Dec 17:** "Does your office / impress clients?". Raw "labor pool.mp4" at 0:35.5, args `-200 330 0.81`: in this clip Jordi sits lower and further right than in clientgpt, so set the crop per clip until head size and position match the last approved cover on a side-by-side sheet. Keep each title line short (about 16 characters) so it stays at 100 px; "What does your office / say to clients?" shrank. The raw clip includes George cutaways, so scan a face strip first. Caption: left out the "chief compliance officer for a multinational" visitor anecdote (Florida Bar caution) and did not claim OF4S furnished the office.
- **Martínez-Cid Reel 6 (Craziest Case), Dec 18:** title "The craziest case / he's ever handled" (stays at 100 px). The Martínez-Cid "Client.MOV" (3.8 GB) is a WIDE room shot (Jordi small, head about 1/9 of the frame width). It can't give cover framing without a soft 4x zoom, so don't download it for covers. The close 4K vertical clips (clientgpt, labor pool, nb of employees, OF4S review) are the frame bank. When a reel has no close raw clip of its own (Reel 6 doesn't), use unused frames from those (same day and outfit). Find a reel's moment in a long recording with audio cross-correlation at 4 kHz (`fftconvolve`); it matched within 2 s. Caption: left out "took to final hearing" and "getting clients the results" (outcome talk under the Florida Bar rules).
- **Frame bank (Joanne, Dec 16):** a cover frame does not have to come from the reel itself. Use any moment of the guest's raw camera, kept at the same framing. When a podcast's clips are first downloaded, save a bank of good cover frames (calm, eyes open, no hand gestures) with their timestamps, so covers can be built immediately on request.
- **Source check:** look only inside the podcast's own Drive folder (Martínez-Cid raw folder = "Martinez Cid Law", `1jVJPBAmTCQs1ZAr4ACxoTAtDxr0YMTER`, which holds the guest camera "Client.MOV" and the host camera "George.MOV"). Untitled IMG_xxxx.MOV search hits were SFDN footage, and Joanne was annoyed I opened them. Check `parentId` before opening any file. The 3.8 GB .MOV files: their index is at the end of the file, so ffmpeg can't read them over HTTP, and repeated attempts trip Drive's "Quota exceeded" download block. Use the trimmed 4K .mp4 clips in the same folder instead.
- "Reel N" with no podcast named = the podcast in progress in this session (Joanne: she never sat for SFDN reels here).

## Testimonial edits (learned on Martínez-Cid OF4S testimonial, Dec 22 2026)
- **Cutting a slip out of a captioned video:** cut the picture on a caption-change frame and cut the audio on the real word ends, with the same audio/video offset at both cuts so lip sync holds.
- **Whisper word end-times can be early by 0.1–0.15 s.** v4 clipped "furniture". Always confirm the last word's tail with an RMS envelope and re-transcribe the cut before sending.
- **Joanne wants as many office photos as possible in a testimonial, but only where they fit what he says.** Examples: design choices = workspaces; "mine" = Executive Office; "war room" = Conference Room; "whiteboard with our logo" = `Conference Room- Glass Board.jpg`. Keep Jordi on camera for laughs and reactions. Never miss a photo for a thing he names on camera.
- **Burned-in captions sit at y ≈ 1120–1235.** New photo cards go below them: white 6 px border, rounded, top ≈ y 1280. A named object (like the logo) gets one held photo with a slow push-in onto it.
- **Martínez-Cid photos are in the shared-drive folder `1W39Tvv6iXjOFoqpKIdxnMi-hQcWl1W0m`.** Skip "do not use" files. curl gets a sign-in page there, so download each photo with the Drive connector.
- **Keep a name slip when Joanne wants it.** On the testimonial she kept "custom office furniture for less chairs" → George's "Office furniture for sale" correction. It reads as real.
- **Every spoken "for sale" (the company) is captioned "4Sale" / "OfficeFurniture4Sale", no spaces.** Fix burned-in captions by painting over the old band and redrawing in Schibsted Grotesk 700 at the matched width (`r10/build/fixwhite.py`, `fixcap.py`).
- **Joanne picks the photos herself, using a photo-picker artifact.** List one row per moment he names (time, quote, still frame). Thumbnails come from the published blog post's photos, downloaded from officefurniture4sale.com one at a time. Add an Upload button for her own files (artifact `assets`) and save picks to the artifact db; read them with db_list and download uploads with read_asset. Don't place photos on your own judgment once she asks to choose.
- **Card placement for added photos = the same spot and style as the pop-ups already baked in:** x 206–874, y 945–1458, white 6 px rounded border. Wherever the card would cover a caption, redraw the caption above the card (top at y 869, same font size, orange words stay orange). Cover baked pop-ups frame-exactly with no pop animation, so nothing stacks. Don't start photos under a big two-line orange caption (it's cramped). Send stills before the full render. Where a whole photo matters (glass whiteboard), give the card the photo's own shape so nothing is cropped, then cut to a close-up (the logo) on the word, only if the close-up stays sharp. Cover old pop-ups from 1–3 frames before they appear: their captions jump up and the card fades in a frame early.
- **Baked-in photos can't be removed without the clean footage.** Tell her when a moment she cleared still shows its old photo.
- **Martínez-Cid Reel 6 caption (Dec 28, approved):** "Every lawyer has that one case. / Jordi Martínez-Cid, Managing Partner at @martinezcidlaw, tells us about his." + stay-tuned line, question, hashtags. Rejected: hooks that repeat what he says ("too literal"), retelling the clip. Write short, intriguing hooks that make people want the story, without being cryptic. Cover: option G (emp.mp4 at 0:05).
- **OF4S testimonial (Dec 23–28):** cover "Why he picked / OF4S." (review.mp4 0:22, args -157 467 0.81). IG caption: no hook, one line: "[Name, title] shares his experience working with OfficeFurniture4Sale, from the design choices to the functional details of his office." LinkedIn: tell prospects what they'll see, using her words only (the service, the design choices, the balance between aesthetics and functionality); no detail lists. Baked pop-ups in an edit can be removed by patching the card region from the clean raw 4K clip (audio-aligned; offset 0 for review.mp4, scale 2160→1080 full frame).
