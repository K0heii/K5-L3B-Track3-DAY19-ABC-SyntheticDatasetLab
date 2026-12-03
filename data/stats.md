# Thống kê dataset xếp chỗ

- Verifier hiện tại: `v2`
- Tổng số task: 50
- Tổng lượt: 200
- PASS trước dedupe: 72/200 (36.0%)
- Giữ sau dedupe: 64
- Tổng số bị loại: 136
- Task toàn PASS: 4
- Task toàn FAIL: 20
- Task có cả PASS lẫn FAIL: 26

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
| CONSTRAINT_VIOLATED | 128 |
| DUPLICATE | 8 |

## So sánh verifier trên cùng dữ liệu thô

- Verifier đối chiếu `v1`: 72/200 PASS.
- Verifier hiện tại `v2`: 72/200 PASS.
- PASS → FAIL: 0
- FAIL → PASS: 0
