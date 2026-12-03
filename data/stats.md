# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 50
- Tổng lượt: 200
- PASS trước dedupe: 54/200 (27.0%)
- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): 23.2%
- Giữ sau dedupe: 44
- Tổng số bị loại: 156
- Task toàn PASS: 1
- Task toàn FAIL: 21
- Task có cả PASS lẫn FAIL: 28

## Cấu hình ghi trong dữ liệu thô

| Model | Temperature | Max tokens | Số lượt |
| --- | --- | --- | ---: |
| HuggingFaceTB/SmolLM2-360M-Instruct | 0.9 | 24 | 200 |

## Lý do loại

| Mã | Số lượt |
| --- | ---: |
| EMPTY | 0 |
| PARSE_ERROR | 0 |
| MULTIPLE_ANSWERS | 0 |
| INVALID_NAMES | 0 |
| CONSTRAINT_VIOLATED | 146 |
| DUPLICATE | 10 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 54/200 PASS.
- Verifier hiện tại `v2`: 54/200 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
