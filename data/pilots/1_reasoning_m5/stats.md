# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 10
- Tổng lượt: 40
- PASS trước dedupe: 0/40 (0.0%)
- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): 2.8%
- Giữ sau dedupe: 0
- Tổng số bị loại: 40
- Task toàn PASS: 0
- Task toàn FAIL: 10
- Task có cả PASS lẫn FAIL: 0

## Cấu hình ghi trong dữ liệu thô

| Model | Temperature | Max tokens | Số lượt |
| --- | --- | --- | ---: |
| HuggingFaceTB/SmolLM2-360M-Instruct | 0.9 | 256 | 40 |

## Lý do loại

| Mã | Số lượt |
| --- | ---: |
| EMPTY | 0 |
| PARSE_ERROR | 38 |
| MULTIPLE_ANSWERS | 0 |
| INVALID_NAMES | 2 |
| CONSTRAINT_VIOLATED | 0 |
| DUPLICATE | 0 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 0/40 PASS.
- Verifier hiện tại `v2`: 0/40 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
