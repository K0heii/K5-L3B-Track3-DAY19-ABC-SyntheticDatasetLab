# Chấm tay đối chiếu verifier (người chấm)

Cùng 25 dòng với `data/spotcheck_claude.md`. **Không mở bảng đó và không chạy verifier trước khi chấm xong.**
Với mỗi dòng: đọc luật, xem ai ngồi ghế nào, ghi `P` nếu thoả **tất cả** luật, `F` nếu vi phạm ít nhất một luật.
Chấm xong chạy `python -m src.spotcheck compare` để so với verifier.

- Người chấm: `[Họ tên]`
- Thời gian chấm: `[...]`

| # | Raw line | Task / sample | Luật | Câu trả lời (ghế 1→5) | Người chấm (P/F) | Ghi chú |
| --: | --: | --- | --- | --- | :-: | --- |
| 1 | 6 | seat-n5-m2-s1 / 1 | B sits somewhere to the left of A.<br>E sits somewhere to the left of B. | 1:B · 2:D · 3:C · 4:E · 5:A |  |  |
| 2 | 12 | seat-n5-m2-s2 / 3 | B sits directly next to C.<br>B sits at one end of the row. | 1:D · 2:E · 3:A · 4:B · 5:C |  |  |
| 3 | 28 | seat-n5-m2-s6 / 3 | D sits directly next to C.<br>B sits in seat 5. | 1:A · 2:D · 3:E · 4:B · 5:C |  |  |
| 4 | 31 | seat-n5-m2-s7 / 2 | C does not sit directly next to E.<br>B does not sit directly next to D. | 1:C · 2:D · 3:E · 4:A · 5:B |  |  |
| 5 | 38 | seat-n5-m2-s9 / 1 | A does not sit in seat 2.<br>C sits in seat 5. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 6 | 52 | seat-n5-m2-s12 / 3 | D does not sit directly next to E.<br>B does not sit in seat 4. | 1:B · 2:A · 3:C · 4:D · 5:E |  |  |
| 7 | 67 | seat-n5-m2-s16 / 2 | A sits somewhere to the left of D.<br>B sits in seat 3. | 1:A · 2:D · 3:B · 4:C · 5:E |  |  |
| 8 | 69 | seat-n5-m2-s17 / 0 | B sits somewhere to the left of E.<br>C sits in seat 1. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 9 | 75 | seat-n5-m2-s18 / 2 | E sits directly next to C.<br>B sits at one end of the row. | 1:B · 2:C · 3:D · 4:E · 5:A |  |  |
| 10 | 80 | seat-n5-m2-s19 / 3 | E sits at one end of the row.<br>B sits directly next to D. | 1:A · 2:C · 3:E · 4:B · 5:D |  |  |
| 11 | 84 | seat-n5-m2-s20 / 3 | E sits in seat 4.<br>A sits somewhere to the left of E. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 12 | 89 | seat-n5-m2-s22 / 0 | E sits at one end of the row.<br>D does not sit directly next to A. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 13 | 101 | seat-n5-m2-s25 / 0 | A does not sit directly next to C.<br>B sits in seat 3. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 14 | 106 | seat-n5-m2-s26 / 1 | C sits directly next to E.<br>E sits directly next to A. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 15 | 131 | seat-n5-m2-s32 / 2 | D sits at one end of the row.<br>A sits at one end of the row. | 1:A · 2:D · 3:E · 4:B · 5:C |  |  |
| 16 | 134 | seat-n5-m2-s33 / 1 | A sits in seat 3.<br>B sits directly next to D. | 1:A · 2:B · 3:D · 4:E · 5:C |  |  |
| 17 | 136 | seat-n5-m2-s33 / 3 | A sits in seat 3.<br>B sits directly next to D. | 1:D · 2:C · 3:B · 4:A · 5:E |  |  |
| 18 | 146 | seat-n5-m2-s36 / 1 | E does not sit in seat 3.<br>E sits in seat 4. | 1:A · 2:C · 3:B · 4:D · 5:E |  |  |
| 19 | 150 | seat-n5-m2-s37 / 1 | D does not sit directly next to A.<br>B does not sit in seat 5. | 1:B · 2:C · 3:D · 4:A · 5:E |  |  |
| 20 | 153 | seat-n5-m2-s38 / 0 | E sits at one end of the row.<br>E sits in seat 1. | 1:A · 2:B · 3:D · 4:C · 5:E |  |  |
| 21 | 159 | seat-n5-m2-s39 / 2 | B sits directly next to E.<br>C does not sit in seat 4. | 1:A · 2:C · 3:E · 4:D · 5:B |  |  |
| 22 | 174 | seat-n5-m2-s43 / 1 | E sits somewhere to the left of A.<br>D sits at one end of the row. | 1:A · 2:B · 3:C · 4:E · 5:D |  |  |
| 23 | 183 | seat-n5-m2-s45 / 2 | E sits in seat 3.<br>E does not sit directly next to C. | 1:A · 2:D · 3:E · 4:B · 5:C |  |  |
| 24 | 186 | seat-n5-m2-s46 / 1 | B sits somewhere to the left of D.<br>D sits directly next to B. | 1:A · 2:B · 3:C · 4:D · 5:E |  |  |
| 25 | 187 | seat-n5-m2-s46 / 2 | B sits somewhere to the left of D.<br>D sits directly next to B. | 1:A · 2:B · 3:C · 4:E · 5:D |  |  |
