# Unit 4 sources: Feature extraction (Lectures 13–20, CO4)

Course: Computer Vision (PEC-AIML701B), B.Tech CSE (AIML), 7th semester, SKF.
Topics follow the session plan (Lectures 13–20) and the official syllabus, Unit 4.

## Books (by lecture)

| Lecture | Main | Also | Deeper |
|---|---|---|---|
| 13 Shape features | Umbaugh, *Digital Image Processing and Analysis*, 2nd ed. (2010): feature analysis, binary object features | Gonzalez & Woods, *Digital Image Processing*, 4th ed. (2018), Ch. 12: boundary and region descriptors | |
| 14 Histogram and colour | Umbaugh 2nd ed.: histogram and colour features | G&W 4th ed., Ch. 12 (histogram moments), Ch. 6 (colour) | |
| 15 Texture and spectral | Umbaugh 2nd ed.: texture and spectral features | G&W 4th ed., Ch. 12: texture descriptors | Szeliski, *Computer Vision: Algorithms and Applications*, 2nd ed. (2022), Ch. 7: features |
| 16 CVIPtools walkthrough | Umbaugh 2nd ed.: CVIPtools and feature analysis | CVIPtools user guide for the installed version; G&W Ch. 12 | |
| 17 Feature vectors | Umbaugh 2nd ed.: feature vectors and feature spaces | G&W Ch. 12, Ch. 13 (patterns) | Szeliski Ch. 7 |
| 18 Distance and similarity | Umbaugh 2nd ed.: distance and similarity measures | G&W Ch. 13: minimum-distance matching | Szeliski Ch. 7: feature matching |
| 19 Scaling feature data | Umbaugh 2nd ed.: data pre-processing (normalisation) | G&W Ch. 13: preparing pattern vectors | |
| 20 Pipeline wrap-up | Umbaugh 2nd ed.: image analysis and feature analysis | G&W Ch. 12, Ch. 13 | Szeliski Ch. 7, Ch. 6 (recognition) |

Umbaugh is cited by topic, not chapter number: check the chapter numbers against the library copy.

## Images (all from scikit-image sample data, `skimage.data`)

| Image | Used in | Source and licence |
|---|---|---|
| `coins` (Greek coins) | L13, L16, L19 practice, L20 | Brooklyn Museum collection, no known copyright restrictions |
| `horse` (silhouette) | L13 | Andreas Preuss, CC0 |
| `coffee` (coffee cup) | L14 | Rachel Michetti, CC0 |
| `chelsea` (cat) | L14 | Stefan van der Walt, CC0 |
| `brick`, `grass`, `gravel` | L15, L17, L18, L19 | CC0Textures, CC0 |

No named real person appears in any image. No Lena. Every slide that shows a photo has a one-line source on its Read more slide.

## Numbers

Every number on the slides comes from `04_visuals/code/make_u4_figs.py` (stored in `u4_numbers.json`) or from the Python snippets in `04_visuals/code/snippets/` (each `.out` file is the real output of its `.py` file). Helpers are in `u4_features.py`. Rebuild: `python3 make_u4_figs.py`, then `node make_slides.js`.

## CVIPtools (Lecture 16)

CVIPtools is a Windows program and could not be run here. Lecture 16 gives the steps in words with generic menu paths, and shows no screenshots. Check every menu name against the version installed in the lab before class. Each tool step is checked with the same features computed in Python (scikit-image).
