# Spot-check: hand labels

25 of the 200 rows in `data/raw.jsonl`, drawn with `random.Random(19).sample(range(200), 25)`.
Seats run 1 to 5 from left to right.
Write `P` or `F` in the last column from the rules and the answer only, before looking at any verdict.

| # | Raw line | Task / sample | Rules | Answer (seats 1-5) | Mine |
| --: | --: | --- | --- | --- | --- |
| 1 | 6 | seat-1 / 1 | A sits next to B.<br>A does not sit next to C. | A, B, D, C, E |  |
| 2 | 12 | seat-2 / 3 | C does not sit next to D.<br>D sits in seat 3. | A, D, B, E, C |  |
| 3 | 28 | seat-6 / 3 | A does not sit in seat 1.<br>B does not sit in seat 5. | A, E, B, D, C |  |
| 4 | 31 | seat-7 / 2 | A sits next to E.<br>B sits in seat 2. | A, B, C, D, E |  |
| 5 | 38 | seat-9 / 1 | C is somewhere to the left of E.<br>A does not sit in seat 1. | A, E, D, C, B |  |
| 6 | 52 | seat-12 / 3 | E sits in seat 3.<br>A does not sit in seat 1. | A, E, D, B, C |  |
| 7 | 67 | seat-16 / 2 | C does not sit in seat 4.<br>A does not sit next to B. | C, A, B, D, E |  |
| 8 | 69 | seat-17 / 0 | C does not sit in seat 1.<br>E is somewhere to the left of D. | A, D, E, C, B |  |
| 9 | 75 | seat-18 / 2 | C does not sit in seat 5.<br>C does not sit in seat 2. | A, E, B, D, C |  |
| 10 | 80 | seat-19 / 3 | E does not sit in seat 1.<br>A is somewhere to the left of E. | A, E, B, D, C |  |
| 11 | 84 | seat-20 / 3 | B sits next to C.<br>B sits at either end. | A, E, D, B, C |  |
| 12 | 89 | seat-22 / 0 | C does not sit next to E.<br>B does not sit in seat 3. | A, B, D, E, C |  |
| 13 | 101 | seat-25 / 0 | A does not sit in seat 3.<br>D sits in seat 1. | A, D, B, E, C |  |
| 14 | 106 | seat-26 / 1 | A sits next to C.<br>A does not sit in seat 3. | A, C, E, B, D |  |
| 15 | 131 | seat-32 / 2 | A is somewhere to the left of D.<br>A does not sit in seat 2. | A, D, E, B, C |  |
| 16 | 134 | seat-33 / 1 | A sits next to C.<br>C is somewhere to the left of D. | A, C, D, B, E |  |
| 17 | 136 | seat-33 / 3 | A sits next to C.<br>C is somewhere to the left of D. | A, D, C, B, E |  |
| 18 | 146 | seat-36 / 1 | A does not sit in seat 1.<br>A sits next to D. | A, D, B, E, C |  |
| 19 | 150 | seat-37 / 1 | A does not sit next to B.<br>E is somewhere to the left of A. | A, B, C, D, E |  |
| 20 | 153 | seat-38 / 0 | E sits in seat 2.<br>C sits next to E. | E, C, A, B, D |  |
| 21 | 159 | seat-39 / 2 | C does not sit in seat 4.<br>E does not sit in seat 4. | A, D, B, C, E |  |
| 22 | 174 | seat-43 / 1 | E does not sit in seat 2.<br>C sits next to D. | A, D, E, B, C |  |
| 23 | 183 | seat-45 / 2 | D does not sit in seat 3.<br>D does not sit in seat 5. | A, B, C, D, E |  |
| 24 | 186 | seat-46 / 1 | D is somewhere to the left of B.<br>A does not sit next to E. | A, B, D, E, C |  |
| 25 | 187 | seat-46 / 2 | D is somewhere to the left of B.<br>A does not sit next to E. | A, E, B, D, C |  |
