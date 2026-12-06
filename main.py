"""Write the competition entry: one line of Python that tests primality
with a regular expression, and prints every prime below 50.

The trick: '1' * n is the number n written in unary. The regex
^1?$|^(11+?)\1+$ matches exactly when n is 1, or when the unary string
can be split into equal blocks of length >= 2 -- i.e. when n is composite.
So a non-match means n is prime. No arithmetic, no loop over divisors:
the regex engine itself does the factorisation.
"""

import os

ENTRY = r"""import re;print([n for n in range(2,50) if not re.match(r'^1?$|^(11+?)\1+$','1'*n)])"""

# The entry must be a single line of runnable Python, 1-500 characters.
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 500
compile(ENTRY, "<entry>", "exec")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
