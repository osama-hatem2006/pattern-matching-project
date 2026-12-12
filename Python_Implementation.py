"""
Python_Implementation.py - FLPM: First-Last Pattern Matching

Paper: Neamatollahi P., Hadi M., Naghibzadeh M., "Simple and Efficient Pattern
Matching Algorithms for Biological Sequences", IEEE Access 8:23838-23846, 2020.
DOI: 10.1109/ACCESS.2020.2969038

This file implements ONE of the paper's three algorithms: FLPM, which is
Algorithm 1 (find candidate windows) plus Algorithm 2 (verify them). It is
exact string matching on any alphabet. The results printed are ours.
Run:  python3 Python_Implementation.py
"""

import random


def find_windows(text, pattern):
    """Algorithm 1: a window is a start where the first and last symbols match."""
    m = len(pattern)
    windows = []
    count = 0
    while count <= len(text) - m:
        if text[count] == pattern[0] and text[count + m - 1] == pattern[-1]:
            windows.append(count)
        count += 1
    return windows


def verify_windows(text, pattern, windows):
    """Algorithm 2: check the inner symbols of every candidate window."""
    m = len(pattern)
    matches = []
    for start in windows:
        c = 1
        while c <= m - 2:
            if pattern[c] != text[start + c]:
                break
            c += 1
        if c == m - 1:
            matches.append(start)
    return matches


def flpm(text, pattern):
    """The whole algorithm: find windows, then verify them."""
    m = len(pattern)
    if m == 0 or m > len(text):
        return []
    if m == 1:
        return [i for i in range(len(text)) if text[i] == pattern[0]]
    return verify_windows(text, pattern, find_windows(text, pattern))


def brute_force(text, pattern):
    """Simple check-all-positions version, used only to test FLPM."""
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i:i + m] == pattern]


def show(title, text, pattern):
    print(title)
    print("  text    :", text)
    print("  pattern :", pattern)
    if len(pattern) > len(text):
        print("  pattern is longer than the text, so FLPM returns no match")
    else:
        windows = find_windows(text, pattern) if len(pattern) > 1 else []
        print("  windows :", windows, "(", len(windows), "candidates )")
    print("  matches :", flpm(text, pattern))
    print("  brute   :", brute_force(text, pattern))
    print("  agree   :", flpm(text, pattern) == brute_force(text, pattern))
    print()


def main():
    # 1. The paper's own example: pattern AAGCGTA in a 52-symbol DNA text.
    dna = "ATCGTTACTGGTAATGCTAAAGTTGAAGCGTAAGATGTAGAAGCTGGACGTG"
    show("1. Paper example (pattern AAGCGTA, 52 DNA symbols)", dna, "AAGCGTA")

    # 2. Any alphabet works, not only DNA.
    show("2. Plain text", "the quick brown fox jumps over the lazy fox", "fox")

    # 3. Edge cases.
    show("3. No match", "AAAACCCCGGGG", "TTTT")
    show("4. Match at the very end", "GGGGTTACGT", "ACGT")
    show("5. Pattern longer than the text", "ACG", "ACGTA")

    # 6. Random cross-check against brute force.
    random.seed(1)
    ok = True
    for _ in range(300):
        t = "".join(random.choice("ACGT") for _ in range(30))
        p = "".join(random.choice("ACGT") for _ in range(random.randint(1, 5)))
        if flpm(t, p) != brute_force(t, p):
            ok = False
    print("6. 300 random tests agree with brute force:", ok)

if __name__ == "__main__":
    main()
