A sharp limit law for Jediná and Jelínek’s admissible overlaps
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex note.tex
twice. The bibliography is inline. The linked Lean declarations cover the
recurrence, limit, restriction identity and completion counts. Both
corollaries, the tail estimate and Theorem 4 have written proofs.

Run python3 check.py with Python 3.9 or later and its standard library.
It enumerates every permutation of sizes 1 through 8, compares every
overlap set with the recurrence and reconstructs the distribution below
the full size for sizes 2 through 8. For X = {0,1} it bounds the limit
using exact fractions through size 14. The final two integers round
outwards at scale 10^11.
