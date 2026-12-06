# Zero Romance

Public-facing RSA concealment concept.

## Overview

Numbers negotiate via guess/estimate values. Instead of exact computation,
values are approximated through mutual guessing between numbers.

## Quick Start

```bash
python3 zero_romance.py
```

## Selftest

```
=== Zero Romance ===
Modulus: 3233
Input value: 42

Round 1: A_guesses_B=2225, B_guesses_A=2103, negotiated=1024
Round 2: A_guesses_B=1758, B_guesses_A=1813, negotiated=2749
Round 3: A_guesses_B=844, B_guesses_A=1017, negotiated=1603
Round 4: A_guesses_B=3025, B_guesses_A=2992, negotiated=1633
Round 5: A_guesses_B=2684, B_guesses_A=2662, negotiated=3111

Final romance value: 3111
Selftest: PASS
```

## License

MIT
