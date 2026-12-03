# Spot-check by Claude Code (not a human hand check)

25 of the 200 rows in `data/raw.jsonl`, drawn with `random.Random(19).sample(range(200), 25)`.
Claude Code judged each answer from the rules and the seating before running the verifier on these rows.

| # | Raw line | Task / sample | Rules | Answer (seats 1-5) | Claude | Verifier v2 |
| --: | --: | --- | --- | --- | --- | --- |
| 1 | 6 | seat-n5-m2-s1 / 1 | B sits somewhere to the left of A.<br>E sits somewhere to the left of B. | B, D, C, E, A | F | F |
| 2 | 12 | seat-n5-m2-s2 / 3 | B sits directly next to C.<br>B sits at one end of the row. | D, E, A, B, C | F | F |
| 3 | 28 | seat-n5-m2-s6 / 3 | D sits directly next to C.<br>B sits in seat 5. | A, D, E, B, C | F | F |
| 4 | 31 | seat-n5-m2-s7 / 2 | C does not sit directly next to E.<br>B does not sit directly next to D. | C, D, E, A, B | P | P |
| 5 | 38 | seat-n5-m2-s9 / 1 | A does not sit in seat 2.<br>C sits in seat 5. | A, B, C, D, E | F | F |
| 6 | 52 | seat-n5-m2-s12 / 3 | D does not sit directly next to E.<br>B does not sit in seat 4. | B, A, C, D, E | F | F |
| 7 | 67 | seat-n5-m2-s16 / 2 | A sits somewhere to the left of D.<br>B sits in seat 3. | A, D, B, C, E | P | P |
| 8 | 69 | seat-n5-m2-s17 / 0 | B sits somewhere to the left of E.<br>C sits in seat 1. | A, B, C, D, E | F | F |
| 9 | 75 | seat-n5-m2-s18 / 2 | E sits directly next to C.<br>B sits at one end of the row. | B, C, D, E, A | F | F |
| 10 | 80 | seat-n5-m2-s19 / 3 | E sits at one end of the row.<br>B sits directly next to D. | A, C, E, B, D | F | F |
| 11 | 84 | seat-n5-m2-s20 / 3 | E sits in seat 4.<br>A sits somewhere to the left of E. | A, B, C, D, E | F | F |
| 12 | 89 | seat-n5-m2-s22 / 0 | E sits at one end of the row.<br>D does not sit directly next to A. | A, B, C, D, E | P | P |
| 13 | 101 | seat-n5-m2-s25 / 0 | A does not sit directly next to C.<br>B sits in seat 3. | A, B, C, D, E | F | F |
| 14 | 106 | seat-n5-m2-s26 / 1 | C sits directly next to E.<br>E sits directly next to A. | A, B, C, D, E | F | F |
| 15 | 131 | seat-n5-m2-s32 / 2 | D sits at one end of the row.<br>A sits at one end of the row. | A, D, E, B, C | F | F |
| 16 | 134 | seat-n5-m2-s33 / 1 | A sits in seat 3.<br>B sits directly next to D. | A, B, D, E, C | F | F |
| 17 | 136 | seat-n5-m2-s33 / 3 | A sits in seat 3.<br>B sits directly next to D. | D, C, B, A, E | F | F |
| 18 | 146 | seat-n5-m2-s36 / 1 | E does not sit in seat 3.<br>E sits in seat 4. | A, C, B, D, E | F | F |
| 19 | 150 | seat-n5-m2-s37 / 1 | D does not sit directly next to A.<br>B does not sit in seat 5. | B, C, D, A, E | F | F |
| 20 | 153 | seat-n5-m2-s38 / 0 | E sits at one end of the row.<br>E sits in seat 1. | A, B, D, C, E | F | F |
| 21 | 159 | seat-n5-m2-s39 / 2 | B sits directly next to E.<br>C does not sit in seat 4. | A, C, E, D, B | F | F |
| 22 | 174 | seat-n5-m2-s43 / 1 | E sits somewhere to the left of A.<br>D sits at one end of the row. | A, B, C, E, D | F | F |
| 23 | 183 | seat-n5-m2-s45 / 2 | E sits in seat 3.<br>E does not sit directly next to C. | A, D, E, B, C | P | P |
| 24 | 186 | seat-n5-m2-s46 / 1 | B sits somewhere to the left of D.<br>D sits directly next to B. | A, B, C, D, E | F | F |
| 25 | 187 | seat-n5-m2-s46 / 2 | B sits somewhere to the left of D.<br>D sits directly next to B. | A, B, C, E, D | F | F |

Agreement: 25/25 (4 judged P, 21 judged F).
