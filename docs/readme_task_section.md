<!-- Draft by An for the final README (Hiệp pastes it in). "Giới hạn" needs the real run results: fill after 70'. -->

## Task: xếp chỗ ngồi theo ràng buộc

`n` người (A, B, C, …) ngồi một hàng ghế 1..n. Đề cho `m` ràng buộc (ngồi ghế i, không ngồi ghế i, bên trái, ngồi cạnh, không ngồi cạnh, ngồi ở đầu hàng); model phải trả về một cách xếp thoả tất cả, dòng cuối dạng `Answer: B, D, A, C, E`.

- **Sinh đề** (`src/env.py`): từ `seed` sinh một cách xếp ẩn, rồi rút `m` ràng buộc đúng với cách xếp đó → đề nào cũng có nghiệm. Cùng `(seed, n, m)` luôn ra cùng đề.
- **Lời giải tham chiếu:** brute-force mọi hoán vị (n ≤ 7 → ≤ 5040), đồng thời đếm số nghiệm của đề (`num_solutions`).
- **Kiểm chứng:** `python -m src.env --check-seeds` — mọi seed trong khoảng đều tất định, giải được, và lời giải tham chiếu thoả mọi ràng buộc.
- **Độ khó:** chỉnh bằng `n` và `m`. Với `n=5, m=5`, 200 seed đầu có số nghiệm từ 1 đến 38 (đa số 1–6).

**Vì sao đáng làm:** dataset luyện suy luận thoả ràng buộc nhiều bước. Đề có thể có nhiều nghiệm, nên verifier chấm theo ràng buộc chứ không so với một đáp án cố định: mọi lời giải đúng đều được chấp nhận, và không thể ăn điểm bằng cách đoán khớp chuỗi.

## Giới hạn

- Số liệu của lần chạy chính thức: xem [README](../README.md) và [thống kê](../data/stats.md).
- Chỉ có 6 loại ràng buộc, tên người là chữ cái A–G, tối đa 7 người: không phủ câu đố có ngôn ngữ tự nhiên phức tạp hay nhiều thuộc tính (kiểu câu đố Einstein).
- Ràng buộc được rút ngẫu nhiên, không chọn để đề có đúng một nghiệm; đề nhiều nghiệm thì dễ hơn. Có thể lọc theo `num_solutions` nếu cần đề khó.
- Đề chỉ bằng tiếng Anh.
