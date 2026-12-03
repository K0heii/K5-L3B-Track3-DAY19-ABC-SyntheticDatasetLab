# LAB 19 · Dataset câu đố xếp chỗ

[Đề bài](LAB_BRIEF.md) · [Tiêu chí chấm](RUBRIC.md) · [Thiết kế và phân công](TEAM.md)

## Task

Model xếp năm người A–E vào ghế 1–5 theo `m` ràng buộc (ngồi ghế i, không ngồi ghế i, bên trái, ngồi cạnh, không ngồi cạnh, ở đầu hàng) và trả dạng `Answer: B, D, A, C, E`. [`src/env.py`](src/env.py) sinh một cách xếp ẩn từ `seed` rồi rút ràng buộc đúng với nó, nên đề nào cũng có nghiệm. Một đề thường có nhiều nghiệm, nên verifier chấm theo ràng buộc chứ không so với một đáp án cố định.

**Vì sao đáng làm:** task luyện suy luận thoả ràng buộc nhiều bước, loại kỹ năng model nhỏ hay sai. Đề sinh vô hạn theo `seed`, độ khó chỉnh bằng `n` và `m`, và đúng sai kiểm hoàn toàn bằng code: mọi cách xếp thoả luật đều được chấp nhận, nên không thể ăn điểm bằng cách khớp chuỗi với một đáp án mẫu.

## Verifier và thử lừa

[`src/verifier.py`](src/verifier.py) dừng ở lỗi đầu tiên: `EMPTY`, `PARSE_ERROR`, `MULTIPLE_ANSWERS`, `INVALID_NAMES`, `CONSTRAINT_VIOLATED`; qua hết thì `PASS`.

Bộ thử lừa ([`tests/test_verifier_redteam.py`](tests/test_verifier_redteam.py)): v1 cho PASS một dòng `Answer:` đúng dù model viết tiếp để rút lại, đưa đáp án khác hoặc chưa kết luận. V2 yêu cầu dòng `Answer:` đứng cuối, nếu không là `PARSE_ERROR`. Câu trả lời rỗng, nhiều cách xếp, lặp hoặc thiếu tên, `Person A`, chữ `А` Cyrillic, tự khai `verdict: PASS` đều FAIL từ v1.

Đối chiếu trên 25 mẫu ngẫu nhiên của dữ liệu chính thức: một thành viên chấm tay mù (không xem kết quả verifier) khớp verifier **25/25** ([bảng](data/spotcheck_human.md), tính lại bằng `python -m src.spotcheck compare`); Claude Code chấm cùng 25 mẫu cũng khớp 25/25 ([bảng](data/spotcheck_claude.md)). Chỉ 4/25 mẫu là PASS, nên phép đối chiếu này kiểm ca FAIL kỹ hơn ca PASS.

## Kết quả chính thức

SmolLM2-360M-Instruct (revision trong [`config.json`](config.json)), temperature `0.9`, seed `0–49`, `n = 5`, `m = 2`, 4 lượt mỗi đề, tối đa 24 token. Đầu ra bị giới hạn là `Answer:` + một hoán vị của A–E, kể cả hoán vị sai.

- 200 lượt: **54 PASS (27.0%)**, 146 `CONSTRAINT_VIOLATED`. Loại 10 bản trùng, giữ **44 mẫu** ([thống kê](data/stats.md)).
- 1 đề toàn PASS, 21 đề toàn FAIL, 28 đề có cả hai. V1 và v2 chấm giống nhau.
- Mốc đoán mò trên chính 50 đề: ngẫu nhiên **23.2%**, chép thứ tự trong đề 22%, đáp án cố định tốt nhất (chọn sau khi biết đề) 34%. 51/200 câu trả lời là `A, B, C, D, E`.

## Các lần chạy khác

| Lần chạy | m | PASS | Đoán ngẫu nhiên | Model làm gì |
| --- | ---: | ---: | ---: | --- |
| 1. SmolLM2, tự suy luận, 256 token | 5 | 0/40 | 2.8% | 38/40 không có dòng `Answer:` |
| 2. SmolLM2, điền sẵn `Answer:` | 2 | 2/40 | 27.7% | chép chỗ giữ chỗ |
| 3. SmolLM2, điền sẵn, ví dụ dùng tên khác | 2 | 1/40 | 27.7% | chép ví dụ `Q, X, M, Z, R` |
| 4. SmolLM2, giới hạn đầu ra | 3 | 8/40 | 13.3% | |
| 5. SmolLM2, giới hạn đầu ra | 2 | 15/40 | 27.7% | chọn làm cấu hình chính thức |
| 6. Qwen2.5-0.5B, tự suy luận, 400 token | 2 | 0/12 | 30.0% | cả 12 `PARSE_ERROR` |
| Qwen2.5-0.5B, giới hạn đầu ra, cùng 50 đề | 2 | 50/200 | 23.2% | giữ 44 mẫu |

Lần 1–5 dùng 10 đề × 4 lượt, lần 6 dùng seed 100–102 × 4 lượt, đều lưu trong [`data/pilots/`](data/pilots). Lượt Qwen trên 50 đề lưu trong [`data/qwen2.5-0.5b/`](data/qwen2.5-0.5b) ([cấu hình](config.qwen.json), batch 1, torch 2.15.0, transformers 5.22.2). Sau lần 3, prompt dùng ví dụ định dạng với tên ngoài đề để không gợi ý thứ tự A, B, C…

## Tái lập

```text
python -m pip install -r requirements.txt pytest
python -m pytest
python run_all.py --skip-generate --baseline-module src.verifier_v1
python run_all.py --skip-generate --baseline-module src.verifier_v1 --data-dir data/qwen2.5-0.5b
python -m src.verifier --count 50 -m 2
```

Hai lệnh `run_all.py` chấm lại dữ liệu đã lưu, chỉ cần thư viện chuẩn (không cần torch hay model). Phiên bản dùng để sinh: lượt SmolLM chạy với `requirements.txt` (torch 2.9.1, transformers 4.55.0); lượt Qwen chạy với torch 2.15.0, transformers 5.22.2 trên máy khác, nên sinh lại lượt Qwen bằng `requirements.txt` có thể cho câu trả lời khác. Mọi prompt chính thức khớp `env.reset(seed, n, m)` (200/200). Sinh lại từ đầu: `python run_all.py --data-dir .cache/new_run --baseline-module src.verifier_v1`; máy khác có thể cho câu trả lời khác.

## Giới hạn

- **Model gần như đoán mò.** SmolLM2: 54/200 so với kỳ vọng 46.5 nếu xếp ngẫu nhiên, khoảng 1.3 độ lệch chuẩn (`p = num_solutions/120`, `sd = √Σp(1−p) ≈ 5.7`). Qwen2.5-0.5B: 50/200, khoảng 0.6. Để Qwen tự suy luận thì 0/12; Qwen2.5-1.5B không nạp được trên máy chạy (hết page file). Mẫu giữ lại là cách xếp đúng, nhưng không cho thấy model có suy luận.
- Đầu ra giới hạn nên dữ liệu chính thức không có lỗi định dạng. Ba kiểu lách v1 chỉ có trong bộ test, chưa xuất hiện ở lần chạy nào.
- Chỉ chấm cách xếp cuối cùng, không chấm suy luận. Lọc trùng theo văn bản chuẩn hoá, nên cùng cách xếp viết khác định dạng sẽ tính hai mẫu.
- `m = 2` là đề dễ (trung bình khoảng 28 nghiệm trên 120 cách xếp).
- `env.py` có thể rút hai ràng buộc đối xứng; đề chính thức `seat-n5-m2-s5` vì vậy thực chất chỉ có một ràng buộc.
- Chỉ năm người, sáu loại ràng buộc, đề tiếng Anh.

AI coding assistant: Codex (pipeline, bộ sinh đề ban đầu, báo cáo) và Claude Code (environment, verifier và bộ thử lừa, sinh lại dataset từ `env.py`, lượt Qwen, chấm đối chiếu, cập nhật báo cáo).
