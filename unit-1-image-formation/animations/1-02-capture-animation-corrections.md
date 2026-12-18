# 1-02 capture animation · corrections from Shibdas

Kept as the lecturer's SOP asks. Newest first. Status as of 19 Dec 2026 (IST).

## 19 Dec, SOP for teaching animations (v1)
| Rule | Change | Status |
|---|---|---|
| 8–12 steps, 6–10 s each, 60–120 s | 12 steps; "Fill in" (18 s) split into "Fill G" (9 s) and "Fill R,B" (9 s); Light 5 → 6 s; Join 12 → 10 s; Lights 12 → 10 s; total 102 s | done |
| Text at least 24 px at 1080p | every text now 12 pt or more = 25 px (checked by script on every half second); footer 10 → 12 pt; 6×6 number grids 10–10.5 → 12 pt and made larger | done |
| Red only for "current", "wrong" or "weak" | correct results ("= 175", "= 237", "3 arrays = 1 colour photo", recap line, last recap box) now navy; red stays for the current step and the current cell. The red filter colour is the physical colour of the light, not SKF red | done |
| Hook line, not a title, on top | recap title now "Light in, numbers in the middle, light out" | done |
| Footer: subject code · unit · lecture · SKF | present on every frame | done |
| Deliver number script, 6-frame contact sheet, sources line | `make_capture_animation.py numbers` → 1-02-capture-animation-numbers.txt; `contact` → 1-02-capture-animation-contact-sheet.png; sources in 07_sources.md | done |
| Contact sheet first, full render after the lecturer's OK | the lecturer approved the contact sheet on 19 Dec ("Yes, render it"); 1080p render made | done |

## 19 Dec, 00:57 IST (fix list on video v2)
| Fix | Status |
|---|---|
| Step 5 used 8×8, step 6 used 6×6: use 6×6 in both | done (9 red, 18 green, 9 blue) |
| CRT unknown to students: show an LCD/OLED phone screen zoomed to R, G, B sub-pixels; CRT as one line in speaker notes unless the syllabus names it | done; syllabus and session plan do not name CRT; line added to speaker-notes.md |
| Render at 1080p | done (1920×1080) |
| 5-second last frame with the whole chain in one line | done |
| Pause 2 s on the finished grid at steps 7 and 8 | done (2.4 s and 2.8 s) |
| Cable numbers must be the built pixel (238, 175, 131) | done, sent in that order |

## 19 Dec, 00:40 IST
| Fix | Status |
|---|---|
| Stress the 3 CRT electron guns and phosphor dots | replaced by the phone-screen fix above |
| Show demosaicing: 1 mosaic → 3 RGB arrays by interpolation | done (Split, Fill G, Fill R,B, Join) |
