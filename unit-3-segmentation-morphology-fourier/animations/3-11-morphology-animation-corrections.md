# 3-11 morphology animation · corrections

Built under the SOP (teaching animations v1, 19 Dec 2026); no review yet. Shibdas's fix lists will go here, newest first.

## Built to the SOP (19 Dec 2026, self-check)
| Rule | How it is met |
|---|---|
| Process that changes over time; one per unit | erosion, then dilation = opening (Lecture 11), the only Unit 3 animation |
| One real example, same grid throughout | coins photo, Otsu T = 107, corner rows 58–69, cols 56–71 (12 × 16 cells, shown with a faded ring of real neighbours) |
| 8–12 steps of 6–10 s, 60–120 s | 11 steps (6–9 s each) + 5 s recap = 92 s |
| Step bar, pauses, recap | step bar on every frame; 2–3 s hold on finished grids; recap frame of the whole chain |
| Red only for current or wrong | current step chip, current cell, removed dust cells |
| Text at least 24 px | smallest text 12 pt = 25 px (script check: PASS) |
| 1080p H.264, no sound | 1920 × 1080, 24 fps, H.264 yuv420p, no audio, 2208 frames (ffprobe + full decode checked) |
| Number script, contact sheet, sources | make_morphology_animation.py numbers → 3-11-morphology-animation-numbers.txt; contact sheet and storyboard PNGs; sources in 07_sources.md |
