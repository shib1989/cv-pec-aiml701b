# Computer Vision Unit 2 · Sources

## Syllabus and plan
- MAKAUT syllabus, Computer Vision (PEC-AIML701B), Chapter 2 (Drive: Syllabus_Computer_Vision.jpeg).
- SKF session plan PEC-AIML701B, Lectures 4–9, ILO 2.1–2.6, CO2.

## Books
- Scott E. Umbaugh, Digital Image Processing and Analysis: Human and Computer Vision Applications with CVIPtools, 2nd ed., CRC Press, 2010. Segmentation and edge/line detection chapter (edge operators, edge detector performance, Hough transform). Chapter numbers not checked against the printed book.
- Richard Szeliski, Computer Vision: Algorithms and Applications, 2nd ed., Springer, 2022. Ch. 7, Feature detection and matching (7.1 points and patches, 7.2 edges and contours, 7.4 lines and vanishing points). Section numbers from memory; check before printing.
- Rafael C. Gonzalez and Richard E. Woods, Digital Image Processing, 4th ed., Pearson, 2018. Ch. 10, Image segmentation (edge detection, Canny, Hough); Ch. 11, Feature extraction (Harris-Stephens corners).

## Papers
- J. Canny, "A computational approach to edge detection", IEEE TPAMI 8(6), 1986.
- I. E. Abdou and W. K. Pratt, "Quantitative design and evaluation of enhancement/thresholding edge detectors", Proc. IEEE 67(5), 1979 (Pratt's figure of merit, α = 1/9).
- P. V. C. Hough, "Method and means for recognizing complex patterns", US patent 3,069,654, 1962.
- R. O. Duda and P. E. Hart, "Use of the Hough transformation to detect lines and curves in pictures", Comm. ACM 15(1), 1972 (the ρ, θ form).
- H. P. Moravec, "Obstacle avoidance and navigation in the real world by a seeing robot rover", PhD thesis, Stanford, 1980.
- C. Harris and M. Stephens, "A combined corner and edge detector", Alvey Vision Conference, 1988.
- J. Shi and C. Tomasi, "Good features to track", CVPR, 1994.

## Photos (all from scikit-image 0.26 sample data, skimage.data)
| Image | Used in | Source and licence |
|---|---|---|
| camera (cameraman) | L4–L9 worked examples, Python slides, definition pictures; L6 Hough animation | Lav Varshney; CC0 (public domain dedication) |
| checkerboard | L7 and L8 corner pictures, L7 Python slide | generated image in scikit-image; no restrictions |
| coins | L6 circle Hough picture | Brooklyn Museum (Greek coins from Pompeii); "no known copyright restrictions" |
| brick | L6 line Hough picture | CC0Textures; CC0 |
| grass | L6 and L7 failure cases | DeviantArt user linolafett; CC0 |

Not used: "Lena"; no named real person as an example. Every real image has a one-line source on its deck's Read-more slide.

## Made-up data
- Small grids in worked examples (3×3 patches, 5×5 truth maps, two-point Hough votes) are made up for hand work, except the 3×3 Sobel patches, which are cut from the camera image (L4 rows 429–431, cols 295–297; L9 at (450, 256)).
- Harris k = 0.04 in hand examples; pictures and camera code use k = 0.05 (said in the notes).

## Scripts (04_visuals/code/)
- make_u2_figs.py: every 2-0x picture; writes u2_numbers.json (all slide numbers come from it).
- make_hough_animation.py: the L6 Hough voting animation (mp4, storyboard, contact sheet, numbers.txt).
- snippets/l4.py–l9.py with .out: the Python slide code and its real output.
- make_slides.js: builds the six decks (pptxgenjs). check_slides.py: word and layout checks. post_reveal.py: click-reveal on L9 slide 11.
