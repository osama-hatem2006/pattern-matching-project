PROJECT: Simple and Efficient Pattern Matching Algorithms for Biological Sequences
         (implementing the FLPM algorithm in Python)

COURSE : Introduction to Theoretical Computer Science
AUTHOR : Osama Hatem

PAPER  : Peyman Neamatollahi, Montassir Hadi, Mahmoud Naghibzadeh,
         "Simple and Efficient Pattern Matching Algorithms for Biological Sequences",
         IEEE Access, vol. 8, pp. 23838-23846, 2020.
         DOI: 10.1109/ACCESS.2020.2969038
         Publisher page: https://ieeexplore.ieee.org/document/8967097


WHAT THIS PROJECT IS
--------------------
The paper proposes three exact string matching algorithms (FLPM, PAPM, LFPM) that
work in two phases: first find candidate start positions ("windows") cheaply, then
verify the pattern only inside those windows.

This project implements ONE of them, FLPM, in plain Python. FLPM is the paper's
Algorithm 1 (find the windows) plus Algorithm 2 (verify them). The program also
contains a brute-force matcher, used only to check that FLPM gives the same answers.

The algorithm is exact string matching. It works on any alphabet. The paper's DNA
pattern is used as one of the test cases because that is the paper's own example.


FOLDER CONTENTS
---------------
README.txt                              this file
requirements.txt                        dependencies (the program itself needs none)
src/Python_Implementation.py            the implementation, 99 lines
slides/Pattern_Matching_Presentation.pptx   20-slide deck
slides/Pattern_Matching_Presentation.pdf    the same deck as PDF, for quick viewing
slides/Voiceover_Script.txt             the exact words to read, 20 paragraphs, one per slide
slides/voiceover_slides/Slide_01.txt ... Slide_20.txt   the same words split into one
                                        short text file per slide, for recording one file at a time
                                        (slides 1-4 are already recorded; see voiceover_slides/_INDEX.txt)
docs/Project_Explanation_Egyptian_Arabic.docx   full explanation in Egyptian Arabic
docs/Project_Explanation_Egyptian_Arabic.pdf    same document as PDF
docs/Discussion_Questions.docx          25 expected professor questions with answers
docs/Discussion_Questions.pdf           same document as PDF
docs/Research_Paper_Information.docx    citation, verification details, references
docs/Research_Paper_Information.pdf     same document as PDF
docs/*.md                               Markdown copies of the three documents
build/build_deck.py                     script that generates the deck (optional)
build/build_docs.py                     script that generates the documents (optional)


HOW TO RUN
----------
    python3 src/Python_Implementation.py

Python 3.6 or newer. No third-party libraries. No input files needed: the test
data is written inside the program.

What it prints, for each test case: the text, the pattern, the candidate windows,
the positions where the pattern was found, the brute-force answer, and whether the
two agree.


SLIDES AND VOICEOVER
--------------------
The deck is 20 slides, one topic per slide: title, introduction, problem statement, what the
problem costs, motivation, objectives, related work, methodology, the FLPM algorithm in code,
one input traced through both phases, the paper's three algorithms, the paper's dataset and
setup, the paper's setup next to ours, the paper's original results, our implementation, the
workflow, our results, limitations and what comes next, conclusion, and references.

Slides 1 to 5 (title, introduction, problem statement, what the problem costs, motivation)
keep the wording they had when the first recording was made. Slide 6 states the five things
the audience should be able to do by the end of the talk.

The voiceover is 20 paragraphs, one per slide, in slides/Voiceover_Script.txt. Slides 1 to 4
are marked in that file as already recorded and their wording has not been touched. Slide 15
describes the program on its merits and says nothing about how many lines it has. The same
paragraphs are split into slides/voiceover_slides/, one short text file per slide, so each
slide can be recorded as its own audio file; _INDEX.txt there says which are already recorded.


SAMPLE OUTPUT (real output of one run)
--------------------------------------
1. Paper example (pattern AAGCGTA, 52 DNA symbols)
  text    : ATCGTTACTGGTAATGCTAAAGTTGAAGCGTAAGATGTAGAAGCTGGACGTG
  pattern : AAGCGTA
  windows : [0, 6, 12, 13, 19, 20, 25, 26, 32, 34, 41] ( 11 candidates )
  matches : [25]
  brute   : [25]
  agree   : True

6. 300 random tests agree with brute force: True


WHAT IS OURS AND WHAT IS THE PAPER'S
------------------------------------
Ours: the Python code, its output, the deck, the documents, and every number in
the "Our Results" slide.

The paper's: the three algorithms and their design, and every timing or comparison
result quoted in the deck. Those are labelled as the paper's wherever they appear.
We did not reproduce the paper's timing experiments, and we do not claim to. The
paper's experiments were C code on a 32-bit 2.2 GHz machine with the human
reference genome as the text; ours are Python on small test strings.


WHAT WE IMPLEMENTED, AND WHAT WE DID NOT
----------------------------------------
Implemented: FLPM (paper's Algorithm 1 and Algorithm 2), plus a brute-force checker
and a test harness.

Not implemented: PAPM (word-based comparison) and LFPM (least frequent word).
No GUI. No third-party libraries. No classes.


VERIFICATION NOTES
------------------
The paper's publication details (title, authors, journal, volume, pages, year, DOI,
open-access status) were checked against Crossref and the IEEE Xplore page, and the
published PDF was downloaded and read.

Indexing: the journal is published by IEEE, which is what the assignment requires.
No Scopus indexing claim is made anywhere in this project, because it was not
independently verified.

Correctness: the program is checked against brute force on the paper's example, on
edge cases (no match, match at the very end, pattern longer than the text, single
symbol pattern) and on 300 random cases. All agreed.


LIMITATIONS
-----------
- Only one of the paper's three algorithms is implemented.
- Test texts are small, so the output shows correctness, not speed.
- No timing comparison with the paper's results is made or claimed.
- Worst-case complexity of FLPM is O(n*m), as the paper itself states.
