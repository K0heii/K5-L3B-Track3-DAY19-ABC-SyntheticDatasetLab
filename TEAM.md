# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): `ABC`
- Lớp: `L3B`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): `https://github.com/K0heii/K5-L3B-Track3-DAY19-ABC-SyntheticDatasetLab`
- Task nhóm chọn: `[Chưa chốt — cập nhật sau khi nhóm thống nhất đề tài]`

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Vai được chia theo hai phần của lab và 4 tiêu chí chấm trong [RUBRIC.md](RUBRIC.md):

- **Environment:** task, `reset(seed)` / `actions` / `step(action)`, lời giải tham chiếu (`reference_solution`) để kiểm tra task giải được và chỉnh độ khó ở mức giữa.
- **Verifier & Red-team:** code `verify(state)` trả `PASS` hoặc `FAIL` kèm lý do cụ thể; thiết kế các ca thử lừa verifier (exploit/edge cases), ghi lại kết quả, vá nếu lách được và kiểm định lại.
- **Dataset & README:** chạy pipeline sinh rollout từ model (`sinh → chấm → lọc/dedupe`), xuất dataset (mẫu giữ + mẫu bị loại kèm lý do), tính số liệu trung thực có thể tái lập và tổng hợp README một trang.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
| 1 | Nguyễn Như Duy An | 2A202603783 | Environment (Task, State/Action/Reset, Reference Solution) |
| 2 | Lưu Nguyễn Chí Đức | 2A202603923 | Verifier & Red-team (Verify PASS/FAIL + Lý do, Thử lừa & Vá) |
| 3 | Đào Văn Hiệp | 2A202603813 | Dataset & README (Pipeline Sinh–Chấm–Lọc, Thống kê & Báo cáo) |

## Kế hoạch phối hợp (105 phút)

Để 3 người làm song song không bị chặn nhau, nhóm thống nhất sớm **giao diện chung (contract)** ở 15 phút đầu:
- `env.reset(seed) -> state, prompt` (cùng `seed` ra cùng task).
- `env.step(action) -> state, obs, done, info`.
- `verify(task, trajectory_or_state) -> {"verdict": "PASS" | "FAIL", "reason": str}`.
- Định dạng lưu trajectory: JSONL (`task_id`, `seed`, `prompt`, `model`, `response`/`steps`, `verdict`, `reason`).

| Mốc thời gian | Nguyễn Như Duy An (Environment) | Lưu Nguyễn Chí Đức (Verifier & Red-team) | Đào Văn Hiệp (Dataset & README) |
| --- | --- | --- | --- |
| **0–15'** | Cả nhóm chốt task, phạm vi seed, format input/output và contract giữa Env – Verifier – Pipeline. | | |
| **15–45'** | Code `env` (`reset`, `step`, `actions`) + `reference_solution`; kiểm chứng 100% seed đều giải được. | Code `verifier` (`PASS`/`FAIL` + mã lý do) + unit test trên ca đúng/sai mẫu. | Chuẩn bị runner gọi model (Ollama/Colab/API free), format JSONL, script chấm & đếm thống kê. |
| **45–70'** | Chạy thử 10 task mẫu cùng Hiệp để chỉnh độ khó (tránh toàn PASS hoặc toàn FAIL). | Red-team verifier (ít nhất 4–5 ca biên: output rỗng, hằng số, liệt kê nhiều đáp án, vi phạm ràng buộc giữa chừng…); vá `v2` nếu bị lách. | Chạy sinh rollout chính thức (`N` task × `k` lượt), lưu toàn bộ output thô để có thể chấm lại. |
| **70–95'** | Hỗ trợ rà soát task toàn FAIL (xác nhận do model chứ không do task hỏng). | Chấm lại toàn bộ pool bằng verifier bản cuối; chấm tay ngẫu nhiên ~20–30 mẫu để kiểm độ khớp verifier. | Lọc/dedupe dataset, xuất file mẫu giữ + file mẫu bị loại kèm lý do, sinh bảng số liệu và viết README một trang. |
| **95–105'** | Cả nhóm chạy lại lệnh tái lập từ đầu, kiểm tra số liệu khớp file dataset, hoàn thiện mục Cá nhân trong `TEAM.md` và nộp bài (12:45–13:00). | | |

## Cá nhân

Mỗi thành viên cập nhật kết quả thực tế (không bịa số liệu; phần chưa chạy ghi rõ tình trạng) vào đúng mục của mình bên dưới trước khi nộp.

## NguyenNhuDuyAn-2A202603783

### Phần việc phụ trách

- **Phần 1 — Environment:** thiết kế đề bài (task generator theo `seed`), cài đặt `reset(seed)` / `actions` / `step(action)`, và viết lời giải tham chiếu (`reference_solution`) để đảm bảo task giải được và có độ khó ở mức vừa phải (model lúc đúng lúc sai).
- **File dự kiến:** `src/env.py`, `src/tasks.py` (hoặc notebook/module tương ứng theo cấu trúc nhóm chốt).

### Đóng góp cụ thể

- Thiết kế task & tập seed: `[Cập nhật mô tả task, cấu trúc state/action, số lượng seed hợp lệ]`
- Lời giải tham chiếu & kiểm tra tính giải được: `[Cập nhật kết quả chạy reference_solution trên toàn bộ seed]`
- Điều chỉnh độ khó sau khi chạy thử 10 task mẫu: `[Cập nhật nếu có điều chỉnh]`
- AI coding assistant (nếu có dùng): `[Ghi rõ công cụ đã dùng hoặc "Không sử dụng"]`

### Bằng chứng

- Đường dẫn file / mã commit: `[Cập nhật link file và commit hash]`
- Lệnh chạy kiểm chứng environment & lời giải tham chiếu: `[Cập nhật lệnh tái lập, ví dụ: python -m src.env --check-seeds]`
- Tình trạng chưa chạy (nếu có): `[Ghi trung thực hoặc "Không có"]`

## LuuNguyenChiDuc-2A202603923

### Phần việc phụ trách

- **Phần 1 — Verifier & Red-team:** xây dựng code `verify(...)` trả `PASS`/`FAIL` kèm lý do rõ ràng; đóng vai "model lười" thử lừa verifier bằng các ca biên/exploit; vá verifier nếu bị lách và chấm lại toàn bộ pool; kiểm tra đối chiếu thủ công một tập mẫu ngẫu nhiên.
- **File dự kiến:** `src/verifier.py`, `tests/test_verifier_redteam.py`.

### Đóng góp cụ thể

- Các điều kiện verifier kiểm tra: `[Cập nhật danh sách điều kiện PASS và các mã lý do FAIL]`
- Các ca đã thử lừa verifier (red-team): `[Cập nhật từng ca đã thử, verifier v1 chấm gì, ca nào lọt và cách vá ở v2]`
- Kiểm tra chéo thủ công (spot-check): `[Cập nhật số mẫu chấm tay, tỉ lệ đồng ý với verifier, mô tả ca lệch nếu có]`
- AI coding assistant (nếu có dùng): `[Ghi rõ công cụ đã dùng hoặc "Không sử dụng"]`

### Bằng chứng

- Đường dẫn file / mã commit: `[Cập nhật link file và commit hash]`
- Lệnh chạy bộ test verifier & red-team: `[Cập nhật lệnh tái lập, ví dụ: pytest tests/test_verifier_redteam.py]`
- Tình trạng chưa chạy (nếu có): `[Ghi trung thực hoặc "Không có"]`

## DaoVanHiep-2A202603813

### Phần việc phụ trách

- **Phần 2 — Dataset & README:** xây dựng pipeline sinh rollout từ model (`sinh → chấm → lọc/dedupe`), lưu raw outputs + dataset đã lọc + mẫu bị loại kèm lý do; viết script tổng hợp số liệu để người khác tính lại được; biên tập `README.md` một trang (mô tả task, verifier, kết quả red-team, số liệu, giới hạn còn thiếu).
- **File dự kiến:** `src/generate.py`, `src/filter_and_stats.py`, `data/raw.jsonl`, `data/dataset_kept.jsonl`, `data/dataset_rejected_samples.jsonl`, `README.md`.

### Đóng góp cụ thể

- Cấu hình sinh dữ liệu: `[Cập nhật tên model, công cụ chạy, temperature, số task N, số lượt k/task, tổng số lượt]`
- Kết quả chấm & lọc: `[Cập nhật số lượt sinh, số PASS, số giữ sau dedupe, số bị loại theo từng lý do, số task toàn PASS / toàn FAIL / có cả PASS lẫn FAIL]`
- Giới hạn còn thiếu ghi trong README: `[Tóm tắt điểm dữ liệu chưa phủ hoặc hạn chế của verifier/model]`
- AI coding assistant (nếu có dùng): `[Ghi rõ công cụ đã dùng hoặc "Không sử dụng"]`

### Bằng chứng

- Đường dẫn file / mã commit: `[Cập nhật link file và commit hash]`
- Lệnh chạy lại thống kê / tái lập số liệu từ raw output: `[Cập nhật lệnh tái lập, ví dụ: python -m src.filter_and_stats data/raw.jsonl]`
- Tình trạng chưa chạy (nếu có): `[Ghi trung thực hoặc "Không có"]`
