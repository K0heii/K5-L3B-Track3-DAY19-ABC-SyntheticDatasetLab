# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 10
- Tổng lượt: 40
- PASS trước dedupe: 1/40 (2.5%)
- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): 27.7%
- Giữ sau dedupe: 1
- Tổng số bị loại: 39
- Task toàn PASS: 0
- Task toàn FAIL: 9
- Task có cả PASS lẫn FAIL: 1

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
| INVALID_NAMES | 39 |
| CONSTRAINT_VIOLATED | 0 |
| DUPLICATE | 0 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 1/40 PASS.
- Verifier hiện tại `v2`: 1/40 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
