# LAB 19 · Dataset câu đố xếp chỗ

[Đề bài](LAB_BRIEF.md) · [Tiêu chí chấm](RUBRIC.md) · [Thiết kế và phân công](TEAM.md)

## Task và vì sao đáng làm

Model nhận một đề xếp năm người (A–E) vào một hàng ghế 1–5 và trả thứ tự từ trái sang phải, ví dụ `Answer: B, D, A, C, E`. Đề sinh bởi [`src/env.py`](src/env.py): từ `seed` sinh một cách xếp ẩn, rồi rút `m` ràng buộc đúng với cách xếp đó (ngồi ghế i, không ngồi ghế i, bên trái, ngồi cạnh, không ngồi cạnh, ở đầu hàng), nên đề nào cũng có nghiệm. Cùng `(seed, n, m)` luôn ra cùng đề. Lời giải tham chiếu vét cạn mọi hoán vị và đếm số nghiệm của đề.

Task luyện suy luận thoả ràng buộc. Một đề thường có nhiều nghiệm, nên verifier chấm theo ràng buộc chứ không so với một đáp án cố định: mọi cách xếp đúng đều được chấp nhận.

## Verifier và thử lừa

[`src/verifier.py`](src/verifier.py) kiểm theo thứ tự và dừng ở lỗi đầu tiên: `EMPTY`, `PARSE_ERROR` (không có dòng `Answer:`), `MULTIPLE_ANSWERS`, `INVALID_NAMES` (không phải hoán vị đúng năm người), `CONSTRAINT_VIOLATED` (kèm ràng buộc đầu tiên bị vi phạm); qua hết thì `PASS`. Bộ thử lừa nằm ở [`tests/test_verifier_redteam.py`](tests/test_verifier_redteam.py). V1 chấp nhận một đáp án đúng dù model viết tiếp sau dòng `Answer:`; v2 yêu cầu dòng đáp án đứng cuối, đồng thời chấp nhận chữ thường và khoảng trắng quanh tên. `python -m src.verifier -m 2` in các mốc đoán mò (chép thứ tự trong đề, đáp án cố định tốt nhất, thứ tự ngẫu nhiên).

## Pipeline và kết quả

Pipeline sinh đề bằng `env.py`, lưu từng lượt vào `data/raw.jsonl` (kèm `seed`, `n`, `m`, đề, prompt, cấu hình), chấm lại từ đề đã lưu, giữ mẫu PASS và loại bản trùng trong cùng `task_id` sau khi chuẩn hoá chữ thường và khoảng trắng. Kết quả: `data/dataset_kept.jsonl`, tối đa ba mẫu mỗi lý do trong `data/dataset_rejected_samples.jsonl`, và `data/stats.md` do script tự sinh.

**Chạy thử (10 đề × 4 lượt, lưu trong [`data/pilots/`](data/pilots)).** SmolLM2-360M không theo được định dạng khi không bị giới hạn đầu ra:

| Lần thử | m | PASS | Mốc đoán ngẫu nhiên | Model làm gì |
| --- | ---: | ---: | ---: | --- |
| 1. Cho tự suy luận, 256 token | 5 | 0/40 | 2.8% | 38/40 không có dòng `Answer:` |
| 2. Điền sẵn `Answer:` | 2 | 2/40 | 27.7% | chép chỗ giữ chỗ `<seat 1>` hoặc số `1, 2, 3…` |
| 3. Điền sẵn, ví dụ dùng tên khác (Q, X, M…) | 2 | 1/40 | 27.7% | chép nguyên ví dụ `Q, X, M, Z, R` |
| 4. Giới hạn đầu ra là hoán vị của A–E | 3 | 8/40 | 13.3% | |
| 5. Giới hạn đầu ra là hoán vị của A–E | 2 | 15/40 | 27.7% | |

Sau lần 3, prompt của `env.py` dùng ví dụ định dạng với tên ngoài đề, để không gợi ý thứ tự A, B, C… Lần chính thức chọn cách 5 (`m = 2`), vì đó là mức duy nhất có tỉ lệ PASS ở khoảng giữa.

**Cấu hình chính thức:** [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) qua Transformers trên CPU, revision ghi trong [`config.json`](config.json), temperature `0.9`, seed đề `0–49`, `n = 5`, `m = 2`, 4 lượt mỗi đề, tối đa 24 token. Đầu ra bị giới hạn (constrained decoding) chỉ còn các chuỗi `Answer:` + một hoán vị của A–E; model vẫn chọn hoán vị nào, kể cả hoán vị sai.

**Kết quả** ([thống kê](data/stats.md)): 200 lượt trên 50 đề. PASS 54 lượt (**27.0%**), FAIL 146 lượt, tất cả do `CONSTRAINT_VIOLATED`. Loại 10 bản trùng, dataset giữ **44 mẫu**. 1 đề toàn PASS, 21 đề toàn FAIL, 28 đề có cả hai. V1 và v2 cùng chấm 54/200 PASS trên tập này.

**Mốc so sánh:** chọn một hoán vị ngẫu nhiên đều thì PASS trung bình **23.2%** trên chính 50 đề này. Model chỉ hơn đoán ngẫu nhiên khoảng 4 điểm phần trăm, và 51/200 câu trả lời là đúng thứ tự `A, B, C, D, E` như liệt kê trong đề.

## Tái lập

Chạy từ thư mục gốc với Python 3.10 trở lên.

```text
python -m pip install -r requirements.txt pytest
python -m pytest
python run_all.py --skip-generate --baseline-module src.verifier_v1
```

Lệnh cuối chấm lại `data/raw.jsonl` và tính lại toàn bộ số liệu mà không cần torch hay model (đã kiểm: ra đúng `data/stats.md`). Mọi prompt trong `raw.jsonl` khớp với `env.reset(seed, n, m)` (200/200). Sinh lại từ đầu: `python run_all.py --data-dir .cache/new_run --baseline-module src.verifier_v1` (lần đầu tải khoảng 720 MB trọng số); sinh lại trên máy khác có thể cho câu trả lời khác, nên số liệu nộp được tính từ `raw.jsonl` đã lưu.

## Giới hạn

- **Model gần như đoán mò.** 27.0% so với 23.2% của đoán ngẫu nhiên: dataset giữ lại phần lớn là các lần đoán trúng, không phải lời giải có suy luận. Muốn dữ liệu có tín hiệu suy luận cần model lớn hơn (ví dụ Qwen2.5-0.5B–1.5B) và để model suy luận trước khi trả lời.
- **Đầu ra bị giới hạn định dạng**, nên trên dữ liệu thật không có lỗi `EMPTY`, `PARSE_ERROR`, `MULTIPLE_ANSWERS`, `INVALID_NAMES`; v1 và v2 chấm giống nhau. Các lỗi đó và các ca thử lừa chỉ được kiểm trong bộ test, cùng 5 lần chạy thử ở `data/pilots/` (lần 1–3 có `PARSE_ERROR` và `INVALID_NAMES` thật).
- `m = 2` là đề dễ (trung bình khoảng 28 nghiệm trên 120 cách xếp). Đề khó hơn (`m ≥ 3`) đã có trong `env.py` nhưng model này không giải được.
- Chỉ năm người, sáu loại ràng buộc, đề tiếng Anh; chưa phủ câu đố nhiều thuộc tính hay ngôn ngữ tự nhiên phức tạp.
- Chưa chấm tay đối chiếu với verifier.

AI coding assistant: Codex (pipeline, bộ sinh đề ban đầu, verifier, báo cáo) và Claude Code (environment, sinh lại dataset từ `env.py`, cập nhật báo cáo).
