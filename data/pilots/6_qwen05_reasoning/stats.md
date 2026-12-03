# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 3
- Tổng lượt: 12
- PASS trước dedupe: 0/12 (0.0%)
- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): 30.0%
- Giữ sau dedupe: 0
- Tổng số bị loại: 12
- Task toàn PASS: 0
- Task toàn FAIL: 3
- Task có cả PASS lẫn FAIL: 0

## Cấu hình ghi trong dữ liệu thô

| Model | Temperature | Max tokens | Số lượt |
| --- | --- | --- | ---: |
| Qwen/Qwen2.5-0.5B-Instruct | 0.9 | 400 | 12 |

## Lý do loại

| Mã | Số lượt |
| --- | ---: |
| EMPTY | 0 |
| PARSE_ERROR | 12 |
| MULTIPLE_ANSWERS | 0 |
| INVALID_NAMES | 0 |
| CONSTRAINT_VIOLATED | 0 |
| DUPLICATE | 0 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 0/12 PASS.
- Verifier hiện tại `v2`: 0/12 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
