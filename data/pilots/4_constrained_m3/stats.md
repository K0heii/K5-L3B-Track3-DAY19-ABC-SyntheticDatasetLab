# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 10
- Tổng lượt: 40
- PASS trước dedupe: 8/40 (20.0%)
- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): 13.3%
- Giữ sau dedupe: 8
- Tổng số bị loại: 32
- Task toàn PASS: 0
- Task toàn FAIL: 4
- Task có cả PASS lẫn FAIL: 6

## Cấu hình ghi trong dữ liệu thô

| Model | Temperature | Max tokens | Số lượt |
| --- | --- | --- | ---: |
| HuggingFaceTB/SmolLM2-360M-Instruct | 0.9 | 24 | 40 |

## Lý do loại

| Mã | Số lượt |
| --- | ---: |
| EMPTY | 0 |
| PARSE_ERROR | 0 |
| MULTIPLE_ANSWERS | 0 |
| INVALID_NAMES | 0 |
| CONSTRAINT_VIOLATED | 32 |
| DUPLICATE | 0 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 8/40 PASS.
- Verifier hiện tại `v2`: 8/40 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
