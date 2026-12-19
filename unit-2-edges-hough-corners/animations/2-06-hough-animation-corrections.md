# 2-06 Hough animation: corrections note

Built under the SOP for teaching animations (v1, 19 Dec 2026); no review yet.

- Process shown: how edge points vote for a straight line (Hough transform), Lecture 6, ILO 2.3.
- One real example throughout: 5 Canny edge pixels on the right tripod leg of the cameraman photo
  (box x 300-440, y 280-420; P1 = (16, 55) ... P5 = (58, 135)). Grid: θ in steps of 15°, ρ in steps of 10 px.
- Result: one cell (θ = 150°, ρ = 10 to 20) gets all 5 votes; the next best cell gets 2.
  Last step: the full-photo Hough transform; its 3 highest peaks are the 3 tripod legs (213, 182, 161 votes).
- 11 steps + 5 s recap, 94 s, 1920 × 1080, 24 fps, H.264 (yuv420p), no sound. Smallest text 12 pt = 25 px.
- Red is used only for the current step / current point / current wave and for the cell being filled.
- Pauses: each voting step holds about 2 s on the finished grid; the peak step holds 6 s.
- Numbers: 2-06-hough-animation-numbers.txt (run `python3 make_hough_animation.py numbers`).
- Watermark: the lecturer's own photo drawn as soft edges (skipped if the photo file is missing).

## Review fix lists
(none yet)
