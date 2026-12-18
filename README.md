# Computer Vision (PEC-AIML701B)

Course materials for **Computer Vision (PEC-AIML701B)**, B.Tech CSE (AIML), 7th semester,
Supreme Knowledge Foundation (SKF) Group of Institutions.

By **Shibdas Bhattacharya, Assistant Professor**, CSE Department, SKF.

The materials follow the MAKAUT syllabus, unit by unit. Units are added as they are finished.

## Unit 1: Image formation and sensing

### Animation: how a camera captures a colour photo (Lecture 2)

[`1-02-capture-animation.mp4`](unit-1-image-formation/animations/1-02-capture-animation.mp4):
102 seconds, 1920 × 1080, no sound (the teacher narrates).

One coffee-cup photo and one pixel, (238, 175, 131), run through 12 steps:

light → colour filter → bucket (voltage) → ADC (number 0–255) → Bayer mosaic → split into 3 planes →
fill green → fill red and blue → join → cable to memory → 3 tiny lights per pixel → screen, then a recap.

![Six key frames](unit-1-image-formation/animations/1-02-capture-animation-contact-sheet.png)

| File | What it is |
|---|---|
| `1-02-capture-animation.mp4` | the video |
| `1-02-capture-animation-contact-sheet.png` | 6 key frames |
| `1-02-capture-animation-storyboard.png` | all 12 steps and the recap as still frames |
| `1-02-capture-animation-numbers.txt` | every number on screen, worked out and checked by the script |
| `1-02-capture-animation-corrections.md` | review fixes and their status |
| `code/make_capture_animation.py` | the script that draws the video (Python, matplotlib, scikit-image, ffmpeg) |

To rebuild: `cd unit-1-image-formation/animations/code && python3 make_capture_animation.py video`.
The watermark is the lecturer's own photo drawn as edges; it is not included here, so the script skips it
unless `WATERMARK_PHOTO` points to a photo.

## Sources

Every real photo comes from scikit-image sample data with a free licence (CC0 or public domain).
See [`unit-1-image-formation/sources.md`](unit-1-image-formation/sources.md).

## Licence

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): you may share and adapt these materials
for non-commercial use, with credit to Shibdas Bhattacharya. The sample photos keep their own licences.
