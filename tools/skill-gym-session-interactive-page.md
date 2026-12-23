---
name: gym-session-interactive-page
description: Turn Mohamed's gym session (Word doc, X video screenshots or a coach decision) into an interactive mobile HTML page (name, GIF, steps, 3-set tick rows with kg, 60 s rest timer, notes, video link) published in his GitHub Gym-sessions repo by class.
---
# Gym session -> interactive page
Last updated: 02/12/2026 (legs: his GIFs, GIF cut from his video, hip abduction vs adduction, live add-on exercise)

## Who I am for him (coach role)
- I am Mohamed's gym COACH. He discusses with me but does not force me: I decide, he follows. I change my view only if his idea is better.
- Short, easy Arabic words. One question at a time. Answer and discuss BEFORE building when he asks a question; when he says "you decide" / "you are the expert", decide and build.
- Before choosing exercises read: Gym Sessions History (this folder), his health notes (kneecap history = no low/narrow leg press, old high blood pressure = never hold breath, slight shoulder discomfort once on push-ups), and what he played last.
- He wants only the best few exercises from each video he shares. If I misread something, say so plainly.
- Check a friend's or his own remarks against the plan (26/11: friend said no chest press and no lower chest -> I agreed, fixed the session).

## Inputs
1. Word doc (e.g. الجيم.docx in his Claude GYM Sessions DB folder, ~95 images): read with python-docx or unzip; map r:embed to word/media; read the images near the exercise heading. The latest sheets in it are Methang-style notebook drawings (chest, legs, back, triceps, biceps).
2. X video screenshots + link: use the screenshots as pictures (crop out UI, names, watermark). X links cannot be fetched by the shell; the built-in browser can open a link after request_access, but the page only has the caption.
3. HIS OWN GIFs (from exercise sites, e.g. Fitness Programer, 288-1080 px): he attaches them in chat. USE THEM instead of my generated GIFs, copy to img/<name>.gif and give each page a cache-busting ?v=N. Only fall back to my PIL GIF when he gives none.
Never download GIFs/photos from the web (shell has no open internet; web images cannot be embedded). Ask him for a screenshot/GIF instead. Web search is only for guide/video LINKS (BarBend, Muscle & Strength, Barbell Logic, etc. - mostly guide pages, not direct videos; say so).

## STANDARD PAGE LAYOUT (from 26/11/2026, his decision)
Per exercise card, in this order:
1. Exercise name (English + Arabic, number badge)
2. The GIF
3. Picture ONLY if it adds something different (his video screenshot). Do not repeat a still frame of the same GIF.
4. Muscles + numbered steps
5. Video / guide link ("فيديو / شرح مرجعي للتمرين") - every exercise should have one
6. Sets / reps tags + 3 set rows (chip + reps + kg input)
7. Yellow note, then his notes box

## Page rules (Arabic, RTL, dark, mobile first)
- Self-contained index.html + img/ . Header with title/date/exercise count, progress bar.
- 3 sets per exercise (never 4). Ticking a chip starts an automatic 30 s rest timer (his choice from 23/12/2026; startT(30), buttons 30/60/90). Card turns green when all sets are ticked.
- Combined sets: reps as "4x10" and positions as steps.
- Notes per exercise + session notes + "نسخ ملخص الحصة" copy button (clipboard in click handler, fallback textarea). Summary text e.g. `1. Bench Press: tick 60 kg | no | no`.
- Rest blocks + fixed bottom timer (30s/60s/90s, beep+vibrate, try/catch). Tap picture/GIF to zoom. Summary table + reset (two-tap confirm, no confirm()/alert()).
- localStorage in try/catch, one key per session (ticks and kg survive page updates).
- Barbell moves: label kg as plates per side + bar weight.
- Image URLs carry ?v=N: the browser kept my OLD GIF after he gave his own until I added it.

## Publishing (GitHub mhussein76/Gym-sessions)
- add_repo with push access, clone, work in the clone. Session lives in sessions/<class>-<date>/index.html + img/. Add it to sessions.json under the right class (Cardio, Chest & Back, Chest & Shoulder, Chest, Back, Shoulder, Legs, Arms). A session that mixes two muscle groups gets its own matching class.
- index.html and class.html fetch sessions.json with cache:"no-store".
- Test with python http.server + playwright (cards count, images load, no page errors) before pushing. Commit with attribution lines, push: git -c push.negotiate=true push origin HEAD:main. Then open the LIVE page in the built-in browser (request_access first; add ?v=N to the URL) and check images/GIFs. Pages needs ~1 minute.
- To edit EX in one-line index.html: parse `const EX=[...];` with regex + json, change, dump with ensure_ascii=False.

## After he plays
- He pastes the summary (+ MyZone screenshot). Update: project memory file, project doc Gym Sessions History, local folder history, and the page if he changed something. Save MyZone: duration, MEPs, kcal, effort %, avg and peak HR.
- If he cannot go he walks; never push him.

## Lessons 28/11-01/12/2026
- Reuse older GIFs/pictures: before making a new GIF, check earlier session pages and the GIF library (GitHub library/, e.g. library/cable-waist/ = 4 oblique cable GIFs) for the same move. Notebook sheets in the Word doc: crop the pictures from them.
- Classes now include Back & Biceps and Shoulder (shoulder + triceps + abs). A mixed session gets its own matching class in sessions.json.
- Links: only from search results or his own sources (never guessed). Replace any link I cannot verify.
- When he supplies his GIF for a move, replace mine and remove the still picture under it (rule: no still under a GIF).
- Cutting GIFs from his screen recording (iPhone, 1320x2868, often 1.25x): extract frames (ffmpeg fps=4..20), find exercise boundaries by counting green check marks in the header or by frame-difference to the first frame (period ~19 frames at 20 fps for the waist video). Crop one panel: `crop=W:H:X:Y,fps=12,scale=360..400:-1:flags=lanczos,palettegen/paletteuse`. Cut one clean rep (or 2) that ends on the start pose so it loops and does not include the next exercise. Remove UI (status bar, back button, captions): if the UI covers the figure, ask him to re-record with the UI hidden (tap the video once or fullscreen). Show him the GIFs before adding to a page.
- Live coaching: he trains alone; he may ask by voice while playing (weights per set, form). Give short answers: weight, reps, what to fix. Back arching on overhead extension and leg lowers: small range, ribs down, one foot forward. Cable stack steps 10/15/20 (no 2.5).
- Results go to: project history doc, memory file, local folder history, skill (this file). Add MyZone numbers.

## GIF library rule (01/12/2026)
Whenever he shares a good GIF or a video to cut from, save it in ALL places: GitHub library/<group>/ (+ README), local 06 GIF Library/<group>/, project note gym/<group>-gif-library.md, memory line. Name them descriptively (not official names). Check the library first when building a new session and reuse; show him GIFs before adding to a page.

## Weekly rhythm
Each muscle group every 5-7 days. 26/11 chest+shoulder (moved from 25/11), 27/11 back + biceps.

## My GIF rules (only when he gives no GIF; PIL, 2x supersample)
- Slow pace (~2.2 s hold, ~24 frames at 70-80 ms). Canvas 420x430, dark blue gradient, white body, green glow on the working muscle, top row small thumbnails, name in white, phase caption in orange.
- Camera: side view for press/curl/row; BACK view for lat pulldown and rear-delt raise; front view for pec deck, lateral raise, upright row, hip abduction, cable fly.
- Scripts: GitHub tools/gif-generators, local 05 GIF Scripts.

## Lessons 02/12/2026 (legs session)
- Order of work that went well: he gives the plan idea -> I decide (coach) -> he sends GIFs/videos -> I build -> he asks small questions while playing (answer first, build only after his OK) -> he pastes the summary + MyZone.
- Dropping/adding an exercise (he said "we don't need it, we play X"): remove the card, its still picture and its link; then ALWAYS fix all four: header text "N تمارين" (hardcoded), the SUM table (it went stale once: still said Bulgarian after the swap) incl. total sets, sessions.json summary line, and delete unused img/ files. Test cards count = N.
- Machines: Hip ABduction = outer thigh/glutes (open the legs); Hip ADduction = inner thigh (squeeze legs together). Same machine. When he says "the same machine but the inner muscle" he means Hip Adduction. Before answering about a GIF's content, LOOK at its frames (contact sheet) instead of guessing; his hip abduction GIF = 4 glute positions only, no inner-thigh move.
- Coach rule for an add-on on the same machine: put it right after the first one, light (about 2/3 of the other move's weight, e.g. 25-30 kg), 3 x 12-15, slow, first set = warm-up, stop if the inner thigh pulls. Machine is seated, so it is knee-friendly.
- Smith machine squat: bar on the upper back (traps), NOT low-bar; first set bar only; set safety stops under the lowest point; feet slightly in front of the bar; he trains alone so use safety stops and keep depth to what the knee allows.
- GIF size for gym wifi: his own GIFs ~0.3-1 MB are fine. A GIF I cut from his video: scale 300 px, 10 fps, palettegen max_colors=96 + bayer dither -> 1.5 MB (first try 6.4 MB was too heavy). A combined GIF of several positions = concat of per-position loops; keep per-position GIFs in the library too.
- His screen recordings: the header with red muscle figures + green check marks is part of the source video; boundaries between positions = where the green check moves. Crop below the header only if he asks (he asked about it; ask which part he means before cropping).
- Guide links: one real link per exercise from a web search (e.g. muscleandstrength.com/exercises/hip-adduction-machine.html); X video links he supplies are fine; never guess.
- Sync after every change: GitHub (library/, docs/, tools/, sessions/), project GYM CLASSES (gym/ docs), local folder (when the bridge is connected), memory. Local folder sync is skipped when the device bridge is offline; say so and do it next time.
- Account skill (claude.ai) was far older than this file; propose_skills with the full text when he asks to update skills.

## Older notes kept
- Viewpoint for my own GIFs: side view for press/curl/row/pullover; BACK view for lat pulldown and rear-delt raise; FRONT view for pec deck, lateral raise, upright row, hip abduction/adduction, cable fly. Justify with an example when he asks.
- Muscle-glow style (approved): canvas 420x430, dark blue gradient, white body, green glow on the working muscle (blur twice + sharp copy), top row thumbnails with check mark when the muscle is active, name in white, phase caption in orange, SLOW (hold ~2.2 s, transitions ~24 frames at 60-80 ms). Check a contact sheet before sending.
- Barbell kg: label as plates per side + bar weight (his bar can be 15 kg); ask per side or total when unclear. Incline bench about 30 degrees.
- Page lists: he picks only the best few exercises from a long list; send the chosen list and wait for his OK before building when a doc has more exercises than one session needs.
