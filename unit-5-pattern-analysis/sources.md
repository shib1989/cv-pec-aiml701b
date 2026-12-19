# Computer Vision Unit 5 · Sources

## Syllabus and plan
- MAKAUT syllabus, Computer Vision (PEC-AIML701B), Chapter 5: pattern analysis (Drive: Syllabus_Computer_Vision.jpeg).
- SKF session plan PEC-AIML701B, Lectures 21–29, ILO 5.1–5.9, CO5.

## Books (named on each Read-more slide)
- Scott E. Umbaugh, Digital Image Processing and Analysis, 2nd ed., CRC Press, 2010. Ch. 6 (pattern classification). Main text for every lecture. Chapter number not checked against a copy.
- Richard Szeliski, Computer Vision: Algorithms and Applications, 2nd ed., Springer, 2022. Ch. 5 (deep learning): 5.1 supervised, 5.2 unsupervised (K-Means, MoG, PCA), 5.3 deep neural networks.
- Rafael C. Gonzalez and Richard E. Woods, Digital Image Processing, 4th ed., Pearson, 2018. Ch. 13 (image pattern classification); Ch. 11 (principal components as descriptors, L26; section not checked).
- Richard O. Duda, Peter E. Hart and David G. Stork, Pattern Classification, 2nd ed., Wiley, 2001. Ch. 1 (L29), Ch. 2 (Bayes), Ch. 3.8 (PCA, Fisher), Ch. 4 (Parzen, KNN), Ch. 5 (linear discriminants), Ch. 6 (multilayer networks), Ch. 10 (mixtures, EM, ICA; ICA chapter not checked).

## Real images and data
| Data | Used in | Source and licence |
|---|---|---|
| coffee (coffee cup) | L21 (K-Means, animation), L26 (PCA by hand), L27 (ICA mix) | Rachel Michetti, via scikit-image 0.26; CC0 |
| coins | L22 (medoid, MoG), L28 (Parzen, KDE) | Brooklyn Museum, via scikit-image 0.26; "no known copyright restrictions" |
| chelsea (the cat) | L27 (ICA mix) | Stefan van der Walt, via scikit-image 0.26; CC0 |
| handwritten digits (1,797, 8 × 8) | L23–L27, L29 | UCI optdigits via scikit-learn 1.10 load_digits; CC BY 4.0 |
| the lecturer's portrait (watermark, drawn as soft edges) | L21 K-Means video | Shibdas Bhattacharya's own photo (website), as for the Unit 1 video |

Not used: astronaut, Lena, any face or named real person.

## Made-up numbers (small exam-style problems)
- L22 hook marks 72, 75, 78, 80, 0. L29 problems ([2, 4, 10, 12]; P(x|A) = 0.3, P(x|B) = 0.6, P(A) = 0.8; [3, 5, 6, 9, 14]). All MCQ numbers.

## Scripts (every number on a slide comes from these)
- 04_visuals/code/u5_numbers.py → u5_numbers.json (all numbers, Python snippets and their real output).
- 04_visuals/code/make_u5_figs.py → the 23 figures 5-21-… to 5-29-….
- 04_visuals/code/make_kmeans_animation.py → 5-21-kmeans-animation.mp4, storyboard, contact sheet, numbers txt.
- 04_visuals/code/make_slides.js → the 9 decks in 02_slides (worked-example numbers are asserted against the JSON).
- 04_visuals/code/check_slides.py → word and notes check (0 failing on all 9 decks); contact_pdf.py → contact images.
- Run with scikit-image 0.26, scikit-learn 1.10 (installed in the build container with pip), numpy, matplotlib; pptxgenjs for the decks.
