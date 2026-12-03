# SFDN tools (South Florida Donor Network podcast, Nov 30 2026): start the next podcast from these

Same idea as `../martinezcid/`: copy into the session scratchpad, put the sources in `<scratchpad>/src/`, fonts/sfx/music from `assets/` into `<scratchpad>/fonts|sfx|music`, the end card as `<scratchpad>/of4s_endcard_vertical.mp4`, then change the config. Every script takes the scratchpad path as its first argument (no hard-coded session paths). Run Python with `-I`.

| File | What it does | Notes |
|---|---|---|
| `sync.py` | Camera offset + clock drift by audio cross-correlation (uses `audio_repair.fit_drift`) | SFDN: George cam = master + 1.7026e-5·t − 1.2519 s (25.5 ms over 25 min) |
| `transcribe2.py` | Full-episode transcript with **large-v3-turbo** (`disfl` arg = filler-aware prompt) | large-v3 ran at 0.3x realtime on 4 CPUs (80 min for 25 min); turbo 2.7x. Keep large-v3 for each reel and the final check |
| `make_fix.py` | Master voice = declipped master + other-camera patch on the worst clipped seconds used in reels | Uses `../martinezcid/audio_repair.py` |
| `words.py`, `prof.py`, `cliptest.py` | Word timings in a range; 20 ms level profile at cut points; transcribe test joins (`a:b+c:d`) | Decide every cut on the level profile, then confirm the join with `cliptest.py` |
| `gridstill.py` | Gridded stills (100 px grid in source pixels) to read head top / centre by eye | The dark-pixel head detector fails on a bald head against a bright wall and on dark hair against a dark TV; OpenCV 5 has no Haar cascades |
| `gaze_sheet.py` | George's head every 0.5 s over a range | For "never show George looking down": mark the down ranges, cover them with `L` shots |
| `camshift.py` | Camera moves over the whole file from keyframes (`-skip_frame nokey`, fast) | SFDN: George's camera was moved at 448–452 s and 540–544 s |
| `cupblur.py` | Tracked, **subtle** blur of a brand on a cup (or any product) | Only the printed band, cup-shaped mask, sigma 5, 3 px feather inside the edge (see SKILL §21) |
| `cupcheck.py` | Before/after close-up of the cup blur on a reel's reference frames | Look at it before every render |
| `sfdn_reel_builder.py` + `sfdn_reels_config.json` | Vertical reel: per-camera grade, ONE locked crop per camera (`tx`/`gx` centres, head top 20%), cup blur in the frame pipe, whip if a `K` segment, `L` = guest listening under the host's voice, captions with gold keywords, phrase fixes, click SFX, OF4S end card, 40 ms crossfades, −14 LUFS / limiter | Steps: `sheet` (pre-render contact sheet) `video compose audio mux` or `all` |
| `gate.py` | §19 helper on the finished file: size, LUFS/true peak/clipped samples (stereo), large-v3 transcript + words at every cut, contact sheet, cup strip every 1 s | `SKIP_ASR=1` for a picture-only re-check |
| `queue.sh` | Fail-fast render queue, one 4K job at a time, gate after each | Run it as a tracked background job, not inside a Monitor (a Monitor is killed after 30 min) |
| `before_after.py` | Lighting before/after still (tonemap only vs final grade), cups blurred like the reels | Send with the first delivery |
