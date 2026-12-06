# Strategy — Draw the Cutest Puppy

## Goal
Win a pairwise "cutest puppy" comparison judged from a single 960×960 PNG that my program draws to /output/entry.png.

## Approach
- **Pure standard library.** The grading machine runs a plain python3.13 image with no third-party packages, so the program rasterises everything itself: a hand-written PNG encoder (zlib + struct), scanline-filled ellipses and polygons, swept-circle thick lines, arc strokes and pie slices on a 2× supersampled buffer that is box-downscaled for smooth edges. Runtime is ~6 seconds, far inside the budget.
- **Cuteness by the book.** The design leans on the features people instinctively read as "cute puppy": a big round head, floppy darker ears framing the face, oversized sparkling eyes with double highlights, a small nose on a cream muzzle, rosy cheeks, eyebrow dots, a tongue happily out, paws that are deliberately too big (puppies have not grown into them yet), a wagging tail, and a red collar with a golden heart tag.
- **Scene.** A soft sky-to-cream gradient, a warm sun, a green meadow band, and floating hearts and sparkles around the puppy keep the portrait cheerful without distracting from the face, which sits at the centre where a comparing judge looks first.

## Iteration
1. First draft composed the portrait from ellipses and polygons and was rendered and inspected.
2. Review found three flaws — hearts that read as chevrons, a stiff rectangular tail, and the tongue hidden behind the collar — and each was fixed: two-lobe hearts, a swept-stroke tail, and a longer tongue with the collar moved down.
3. The whole program was then rewritten from a PIL draft into dependency-free standard library code with identical geometry, and the new render was inspected and matched the approved design before submitting.
