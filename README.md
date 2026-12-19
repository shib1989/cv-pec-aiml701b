# Computer Vision (PEC-AIML701B)

Course materials for **Computer Vision (PEC-AIML701B)**, B.Tech CSE (AIML), 7th semester,
Supreme Knowledge Foundation (SKF) Group of Institutions.

By **Shibdas Bhattacharya, Assistant Professor**, CSE Department, SKF.

The materials follow the MAKAUT syllabus and the SKF session plan: 36 one-hour lectures in 6 units.

## What is here

Each unit folder has:

| Folder or file | What it is |
|---|---|
| `slides/` | one deck per lecture, as PPTX (speaker notes on every slide) and PDF |
| `animations/` | teaching videos (1920 × 1080, no sound), each with a 6-frame contact sheet, a numbers file and a corrections note |
| `lesson-plan-corrections.md` | where the decks differ from the session plan, and what to check |
| `sources.md` | books (with editions) and the source and licence of every real image |

Every deck asks 3 MCQs with no answers first; the next slide, "Answers for self-check", gives each answer with a one-line reason.

## Units and lectures

| Unit | Lectures | Topics |
|---|---|---|
| [1 Image formation](unit-1-image-formation) | 1–3 | camera systems and lenses, image formation and sensing, cleaning, thresholding and counting |
| [2 Edges, Hough, corners](unit-2-edges-hough-corners) | 4–9 | Sobel, Prewitt, Canny, judging edge detectors, Hough transform, Harris and Shi-Tomasi corners, practice problems |
| [3 Segmentation, morphology, Fourier](unit-3-segmentation-morphology-fourier) | 10–12 | thresholding and regions, erosion, dilation, opening, closing, Fourier transform |
| [4 Feature extraction](unit-4-feature-extraction) | 13–20 | shape, histogram, colour, texture and spectral features, CVIPtools lab, feature vectors, distance, scaling |
| [5 Pattern analysis](unit-5-pattern-analysis) | 21–29 | K-Means, K-Medoids, Mixture of Gaussians, discriminant functions, Bayes, KNN, neural networks, PCA, LDA, ICA, non-parametric methods |
| [6 Recent trends](unit-6-recent-trends) | 30–36 | activity recognition, computational photography, biometrics, case study, recap and revision |

## Animations and interactive

| Lecture | File | What it shows |
|---|---|---|
| 2 | [`1-02-capture-animation.mp4`](unit-1-image-formation/animations/1-02-capture-animation.mp4) | how a camera turns light into a colour photo, one pixel (238, 175, 131) all the way |
| 3 | [`1-03-threshold-slider.html`](unit-1-image-formation/interactive/1-03-threshold-slider.html) | move the threshold and count the letters on a number plate (download and open in a browser; works offline) |
| 6 | [`2-06-hough-animation.mp4`](unit-2-edges-hough-corners/animations/2-06-hough-animation.mp4) | 5 edge points vote for one line |
| 11 | [`3-11-morphology-animation.mp4`](unit-3-segmentation-morphology-fourier/animations/3-11-morphology-animation.mp4) | erosion, then dilation (opening) on the coins photo |
| 21 | [`5-21-kmeans-animation.mp4`](unit-5-pattern-analysis/animations/5-21-kmeans-animation.mp4) | K-Means on 12 pixels of the coffee photo, K = 3 |
| 30 | [`6-30-activity-animation.mp4`](unit-6-recent-trends/animations/6-30-activity-animation.mp4) | motion between video frames turned into an activity label |

The Lecture 2 animation script is in `unit-1-image-formation/animations/code/`. Its watermark is the lecturer's own photo drawn as edges;
the photo is not included here, so the script skips it unless `WATERMARK_PHOTO` points to a photo.

## Sources

Every real photo comes from scikit-image sample data with a free licence (CC0 or public domain).
Each unit's `sources.md` lists the image sources and the books.

## Licence

See [LICENSE](LICENSE).
