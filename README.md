# LAB 19 · Dataset câu đố xếp chỗ

[Đề bài](LAB_BRIEF.md) · [Tiêu chí chấm](RUBRIC.md) · [Thiết kế và phân công](TEAM.md)

## Task và verifier

Model nhận một đề xếp năm người vào một hàng ghế và trả thứ tự từ trái sang phải, ví dụ `Answer: B, D, A, C, E`. Mỗi đề chính thức dùng hai ràng buộc được lấy theo seed từ một cách xếp hợp lệ. Bộ giải vét cạn đếm số nghiệm và xác nhận cả 50 đề đều có nghiệm.

Verifier kiểm tra định dạng, mỗi người xuất hiện đúng một lần và từng ràng buộc. Mọi cách xếp hợp lệ đều được chấp nhận. Trong bộ kiểm thử của nhóm, v1 chấp nhận đáp án hợp lệ dù còn văn bản sau dòng đáp án. V2 yêu cầu dòng đáp án đứng cuối phần nội dung, đồng thời chấp nhận chữ thường và khoảng trắng quanh tên.

## Pipeline và kết quả

Pipeline lưu từng lượt trong `data/raw.jsonl`, chấm lại từ đề đã lưu, giữ mẫu PASS và loại bản trùng trong cùng `task_id` sau khi chuẩn hóa chữ thường và khoảng trắng. Pipeline xuất `data/dataset_kept.jsonl`, tối đa ba mẫu mỗi lý do vào `data/dataset_rejected_samples.jsonl`, và tự tính `data/stats.md`. Mẫu trùng có verdict của verifier là PASS và lý do loại khỏi dataset là `DUPLICATE`.

Lần chạy thử với 5 ràng buộc có 40/40 phản hồi thiếu tiền tố bắt buộc. Lần chính thức giảm xuống 2 ràng buộc và giới hạn các chuỗi đầu ra ở định dạng `Answer:` có đủ tên. Giới hạn này cho phép mọi hoán vị, kể cả cách xếp sai.

Cấu hình chính thức dùng [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) qua Transformers trên CPU, temperature `0.9`, seed đề `0–49`, 4 lượt mỗi đề và tối đa 24 token mỗi lượt. Revision của model và seed lấy mẫu được ghi cùng dữ liệu thô.

**Kết quả.** 200 lượt trên 50 đề. Verifier chấm PASS 72 lượt (36,0%) và FAIL 128 lượt do vi phạm ràng buộc. Sau khi loại 8 bản trùng, dataset giữ 64 mẫu. Có 4 đề toàn PASS, 20 đề toàn FAIL và 26 đề có cả hai. V1 và v2 cùng chấm PASS 72 lượt trên tập chính thức. Xem [thống kê](data/stats.md), [dữ liệu thô](data/raw.jsonl), [mẫu giữ](data/dataset_kept.jsonl) và [6 mẫu bị loại](data/dataset_rejected_samples.jsonl).

## Tái lập

Chạy từ thư mục gốc với Python 3.10 trở lên. Tập đã nộp được sinh trước khi tích hợp bộ sinh đề của nhóm. `raw.jsonl` giữ nguyên prompt và phản hồi của lần chạy, cùng ràng buộc tương đương theo cấu trúc của nhóm. Lệnh sinh mới dùng bộ sinh đề của nhóm và lưu vào thư mục riêng. Lần sinh đầu cần tải trọng số model.

```text
python -m pip install -r requirements.txt
python run_all.py --data-dir .cache/new_run --baseline-module src.verifier_v1
```

Chạy `python run_all.py --skip-generate --baseline-module src.verifier_v1` để tính lại toàn bộ số liệu từ raw mà không tải model. Sau khi cài pytest, chạy `python -m pytest` để kiểm tra verifier và khả năng giải được của các đề.

## Giới hạn

Dataset bao phủ cách xếp cuối cùng trên đề năm ghế. Kết quả chính thức đo chất lượng cách xếp khi định dạng đầu ra đã được kiểm soát. Bộ kiểm thử riêng kiểm tra phản hồi sai định dạng. Lưu dữ liệu thô để tái lập số liệu chấm, vì sinh lại trên máy khác có thể cho phản hồi khác.

AI coding assistant: Codex hỗ trợ triển khai environment, verifier, pipeline, kiểm thử và soạn README.
