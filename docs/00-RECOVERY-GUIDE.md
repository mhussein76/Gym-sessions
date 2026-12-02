# GYM CLASSES: recovery guide (if the laptop or any account is lost)
Last updated: 02/12/2026. Owner: Mohamed Hussein (Doha). Claude is his gym coach.

## Where every piece of the experience lives (4 copies, always kept in sync)
1. **GitHub repo mhussein76/Gym-sessions** (site https://mhussein76.github.io/Gym-sessions/)
   - `sessions/<class>-<date>/index.html` + `img/` = every session page, pictures and GIFs
   - `sessions.json` = classes and session list; `index.html`, `class.html` = landing pages
   - `tools/gif-generators/*.py` = scripts that draw all Claude-made exercise GIFs; `tools/skill-gym-session-interactive-page.md` = the skill copy
   - `library/<group>/` = GIF LIBRARY: ready GIFs he shares or cuts from videos, kept for future sessions (now: `library/cable-waist/` 4 oblique cable moves; `library/lat-pulldown-grips/` 5 lat pulldown grips; `library/legs/` his leg GIFs; `library/hip-abduction/` 4 glute positions + combined; `library/hip-adduction/` inner thigh machine)
   - `docs/` = copies of history, recovery guide and library notes
2. **This Claude project (GYM CLASSES), folder `gym/`**
   - `skill-gym-session-interactive-page.md`, `gym-sessions-history.md`, `memory-coach-history-and-health-notes.md`, `CLAUDE-rules.md`, `cable-waist-gif-library.md`, `lat-pulldown-grips-gif-library.md`, `legs-gif-library.md`, `hip-abduction-gif-library.md`, `hip-adduction-gif-library.md`, this guide
3. **Local laptop folder** `C:\Users\mhuss\Documents\Claude GYM Sessions DB` (CLAUDE.md, 01 Daily Logs, 03 Skills, 04 Gym Tracking, 05 GIF Scripts, 06 GIF Library, his Word docs)
4. **Claude memory**: /areas/gym-sessions.md (project copy), /areas/gym-coach-history.md, /topics/gym-health-notes.md

## Standing rule (01/12/2026): GIF library
Whenever Mohamed finds a good GIF (or a video to cut GIFs from) he shares it for future sessions. Claude saves each one in ALL 4 places (GitHub library/, local 06 GIF Library, project note, memory line) with a short name/description, and reuses it when building a session. No still picture under a GIF; links only from real sources.

## How to restart on a new machine / new account
1. Clone the repo: `git clone https://github.com/mhussein76/Gym-sessions` (GitHub Pages: Settings > Pages > main / root).
2. Open a new chat in this project and say: "read the gym docs and continue as my coach".
3. Create the local folder again and copy the `docs/`, `tools/` and `library/` files back (CLAUDE.md, 03 Skills, 04 Gym Tracking, 06 GIF Library).
4. To redraw GIFs: `pip install pillow`, make an `img/` folder, run `python3 tools/gif-generators/make_shoulder.py` (helpers in make_six.py and gif_lib.py).

## Coach rules in one place
- Claude is the coach: decides, Mohamed follows; he discusses but does not force. Change the view only if his idea is better.
- Easy, short words (Arabic). One question at a time. Answer and discuss first when he asks a question.
- 3 sets per exercise, 60 s auto rest, GIF + muscles/steps + video link, notes, "نسخ ملخص الحصة" button.
- Health: kneecap history (no low/narrow leg press), never hold breath on heavy lifts, light on the shoulder at first, lower back arches on overhead moves and leg lowers (small range).
- Cannot go to the gym: he walks.
- After each session he pastes the summary + MyZone screenshot: update history, memory, local folder, GitHub docs, project docs, and the page if needed.

## Classes on the site
Cardio, Chest & Back, Chest & Shoulder, Chest, Back, Back & Biceps, Shoulder, Legs, Arms.

## Next plan (as of 02/12/2026)
02/12 legs session (7 exercises incl. Hip Adduction). After it: record his summary + MyZone, then back or chest per his choice.
