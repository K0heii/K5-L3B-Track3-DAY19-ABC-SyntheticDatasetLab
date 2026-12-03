# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): `ABC`
- Lớp: `L3B`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): `https://github.com/K0heii/K5-L3B-Track3-DAY19-ABC-SyntheticDatasetLab`
- Task nhóm chọn: `[Chưa chốt — PHẢI chốt trước buổi học, không để sang 15 phút đầu]`
- Kiểu task: `[single-turn (1 prompt → 1 câu trả lời) | multi-turn (nhiều step)]` — mặc định **single-turn** nếu không có lý do khác (bỏ `step()`, đỡ tốn thời gian).

Tiêu chí chọn task (task phải đạt đủ cả 4):
1. **Máy chấm được:** đúng/sai kiểm bằng code, không cần người đọc (ví dụ: có đáp án tính được, hoặc ràng buộc kiểm được).
2. **Sinh được theo `seed`:** cùng `seed` ra cùng đề; có ≥ 50 seed khác nhau.
3. **Độ khó ở giữa với model nhỏ (0.5B–8B):** model lúc đúng lúc sai (xem mục Mục tiêu số liệu bên dưới).
4. **Đáng làm:** dataset sinh ra dùng được cho việc gì đó (huấn luyện/đánh giá kỹ năng cụ thể) — lý do này ghi vào README.

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Vai được chia theo hai phần của lab và 4 tiêu chí chấm trong [RUBRIC.md](RUBRIC.md):

- **Environment:** task, `reset(seed)` / `actions` / `step(action)`, lời giải tham chiếu (`reference_solution`) để kiểm tra task giải được và chỉnh độ khó ở mức giữa.
- **Verifier & Red-team:** code `verify(task, response)` trả `PASS` hoặc `FAIL` kèm lý do cụ thể; thiết kế các ca thử lừa verifier (exploit/edge cases), ghi lại kết quả, vá nếu lách được và kiểm định lại.
- **Dataset & README:** chạy pipeline sinh rollout từ model (`sinh → chấm → lọc/dedupe`), xuất dataset (mẫu giữ + mẫu bị loại kèm lý do), tính số liệu trung thực có thể tái lập và tổng hợp README một trang.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
| 1 | Nguyễn Như Duy An | 2A202603783 | Environment (Task, State/Action/Reset, Reference Solution) |
| 2 | Lưu Nguyễn Chí Đức | 2A202603923 | Verifier & Red-team (Verify PASS/FAIL + Lý do, Thử lừa & Vá) |
| 3 | Đào Văn Hiệp | 2A202603813 | Dataset & README (Pipeline Sinh–Chấm–Lọc, Thống kê & Báo cáo) |

## Kế hoạch phối hợp (105 phút)

Để 3 người làm song song không bị chặn nhau, nhóm thống nhất sớm **giao diện chung (contract)** ở 15 phút đầu:
- `env.reset(seed) -> task, prompt` (cùng `seed` ra cùng task; `task` là dict chứa đủ thông tin để chấm).
- `env.step(action) -> state, obs, done, info` — **chỉ dùng nếu task multi-turn**; single-turn thì bỏ.
- `verify(task, response) -> {"verdict": "PASS" | "FAIL", "reason": str}`; `response` là chuỗi (single-turn) hoặc list step (multi-turn).
- `reason` lấy từ **bảng mã lý do cố định** do Đức chốt ở 0–15' (ví dụ `OK`, `EMPTY`, `PARSE_ERROR`, `WRONG_ANSWER`, `CONSTRAINT_VIOLATED`, `MULTIPLE_ANSWERS`), kèm chi tiết sau dấu `:` (ví dụ `WRONG_ANSWER: got 12, expected 15`). Pipeline đếm theo mã, nên không đổi tên mã giữa chừng.
- Định dạng lưu: JSONL, mỗi dòng một lượt: `task_id`, `seed`, `sample_idx`, `prompt`, `model`, `temperature`, `response`, `verdict`, `reason`, `verifier_version`.

**Hiệp không chờ env/verifier:** ở 15–45' viết pipeline dựa trên stub đúng contract (`reset` trả đề giả, `verify` luôn `FAIL: STUB`), đến 45' chỉ cần thay import bằng code thật.

### Cấu trúc repo & tái lập (chốt ở 0–15')

```
src/env.py              # reset(seed), (step), reference_solution
src/verifier.py         # verify(task, response), VERSION
src/generate.py         # gọi model, ghi data/raw.jsonl (chưa chấm)
src/filter_and_stats.py # chấm lại raw bằng verifier hiện tại → kept/rejected + in bảng số liệu
tests/test_verifier_redteam.py
config.json             # model, temperature, seed_start, N, k, max_tokens — mọi script đọc từ đây
requirements.txt
run_all.py              # chạy: kiểm env → generate → filter_and_stats
data/raw.jsonl, data/dataset_kept.jsonl, data/dataset_rejected_samples.jsonl, data/stats.md
```

- **Một lệnh tái lập toàn bộ:** `pip install -r requirements.txt && python run_all.py`. Thêm cờ `--skip-generate` để chỉ chấm lại + tính số từ `data/raw.jsonl` có sẵn (người chấm không cần chạy model vẫn tính lại được số).
- `data/stats.md` do script sinh ra; số liệu trong README **copy từ file này**, không gõ tay.
- Ghi chính xác tên + phiên bản model (ví dụ tag Ollama `qwen2.5:1.5b`), temperature, khoảng seed vào `config.json`.

### Mục tiêu số liệu

- **Pass rate mục tiêu ≈ 0.3–0.7**, **k = 4** lượt/task → khoảng 60–75% task có cả PASS lẫn FAIL (công thức `1 − pᵏ − (1 − p)ᵏ` trong README lab).
- Nếu 10 task chạy thử ở 45' cho pass rate < 0.2 hoặc > 0.8: An chỉnh tham số độ khó trong `env.py` (không chỉnh verifier để ép số).
- **N mặc định = 50 task × k = 4 = 200 lượt.** Ở 45' đo thời gian 1 lượt; nếu `200 × thời gian/lượt` > 20 phút thì giảm N (tối thiểu 20) hoặc chuyển sang Colab/API free. Ghi N thực tế vào `config.json` và README.

### Quy tắc lọc / dedupe

- Giữ: `verdict == PASS`.
- Dedupe: chuẩn hóa `response` (strip, gộp khoảng trắng, chữ thường) rồi bỏ bản trùng **trong cùng `task_id`**; mẫu trùng bị loại với lý do `DUPLICATE`.
- `dataset_rejected_samples.jsonl`: lấy tối đa 3 mẫu cho **mỗi** mã lý do FAIL + `DUPLICATE`, để người đọc thấy đủ loại lỗi.
- Bảng số liệu tối thiểu: tổng lượt, số PASS, số giữ sau dedupe, số bị loại theo từng mã lý do, số task toàn PASS / toàn FAIL / có cả hai, kết quả verifier v1 vs v2 trên cùng pool.

### README nộp bài

- `README.md` hiện tại là đề lab. Khi nộp, Hiệp chạy `git mv README.md LAB_BRIEF.md` rồi viết `README.md` mới là báo cáo một trang (đầu báo cáo link tới `LAB_BRIEF.md`).
- Các mục: Task & vì sao đáng làm (An) · Verifier kiểm gì (Đức) · Thử lừa verifier: v1 vs v2 (Đức) · Số liệu từ `data/stats.md` (Hiệp) · Cách tái lập (Hiệp) · Giới hạn / dữ liệu còn thiếu (An, cả nhóm bổ sung).

### Quy tắc git

- Mỗi người làm trên nhánh riêng (`env`, `verifier`, `pipeline`), merge vào `main` qua PR; chỉ sửa file thuộc phần mình.
- `README.md` chỉ Hiệp commit (người khác gửi nội dung cho Hiệp); trong `TEAM.md` mỗi người chỉ sửa mục Cá nhân của mình.
- Commit `data/*.jsonl` (dataset là một phần bài nộp); không commit API key — để trong biến môi trường.

| Mốc thời gian | Nguyễn Như Duy An (Environment) | Lưu Nguyễn Chí Đức (Verifier & Red-team) | Đào Văn Hiệp (Dataset & README) |
| --- | --- | --- | --- |
| **0–15'** | Cả nhóm xác nhận task (đã chốt trước buổi), kiểu single/multi-turn, khoảng seed, bảng mã lý do, `config.json` và cấu trúc repo ở trên. Model đã được tải sẵn trên máy chạy. | | |
| **15–45'** | Code `env` (`reset`, `step` nếu multi-turn) + `reference_solution`; kiểm chứng 100% seed đều giải được (`reference_solution` qua `verify` đều PASS). | Code `verifier` (`PASS`/`FAIL` + mã lý do) + unit test trên ca đúng/sai mẫu. | Viết `generate.py` + `filter_and_stats.py` + `run_all.py` trên **stub** đúng contract; cài `requirements.txt`. |
| **45–70'** | Chạy thử 10 task mẫu cùng Hiệp, đo pass rate; chỉnh độ khó nếu ngoài khoảng 0.3–0.7. | Red-team verifier (ít nhất 4–5 ca biên: output rỗng, hằng số, liệt kê nhiều đáp án, vi phạm ràng buộc giữa chừng…); ghi kết quả v1, vá `v2` nếu bị lách. | Đo thời gian/lượt, chốt N; chạy sinh rollout chính thức (`N` task × `k` lượt), lưu toàn bộ output thô vào `data/raw.jsonl`. |
| **70–95'** | Rà soát task toàn FAIL (xác nhận do model chứ không do task hỏng); viết mục **Task & vì sao đáng làm** và **Giới hạn** của README. | Chấm lại toàn bộ pool bằng v1 và verifier bản cuối (để có số so sánh); chấm tay ngẫu nhiên ~20–30 mẫu để kiểm độ khớp verifier. | Lọc/dedupe, xuất file giữ + file bị loại kèm lý do, sinh `data/stats.md`, ráp README một trang. |
| **95–105'** | Cả nhóm chạy lại lệnh tái lập từ đầu, kiểm tra số liệu khớp file dataset, hoàn thiện mục Cá nhân trong `TEAM.md` và nộp bài (12:45–13:00). | | |

## Cá nhân

Mỗi thành viên cập nhật kết quả thực tế (không bịa số liệu; phần chưa chạy ghi rõ tình trạng) vào đúng mục của mình bên dưới trước khi nộp.

## NguyenNhuDuyAn-2A202603783

### Phần việc phụ trách

- **Phần 1 — Environment:** thiết kế đề bài (task generator theo `seed`), cài đặt `reset(seed)` / `actions` / `step(action)`, và viết lời giải tham chiếu (`reference_solution`) để đảm bảo task giải được và có độ khó ở mức vừa phải (model lúc đúng lúc sai).
- **File dự kiến:** `src/env.py`; mục **Task & vì sao đáng làm** và **Giới hạn** trong `README.md` (gửi nội dung cho Hiệp).

### Đóng góp cụ thể

- Thiết kế task & tập seed: `[Cập nhật mô tả task, cấu trúc state/action, số lượng seed hợp lệ]`
- Lời giải tham chiếu & kiểm tra tính giải được: `[Cập nhật kết quả chạy reference_solution trên toàn bộ seed]`
- Điều chỉnh độ khó sau khi chạy thử 10 task mẫu: `[Cập nhật nếu có điều chỉnh]`
- AI coding assistant (nếu có dùng): `[Ghi rõ công cụ đã dùng hoặc "Không sử dụng"]`

### Bằng chứng

- Đường dẫn file / mã commit: `[Cập nhật link file và commit hash]`
- Lệnh chạy kiểm chứng environment & lời giải tham chiếu: `[Cập nhật lệnh tái lập, ví dụ: python -m src.env --check-seeds (chạy reference_solution qua verify trên mọi seed)]`
- Tình trạng chưa chạy (nếu có): `[Ghi trung thực hoặc "Không có"]`

## LuuNguyenChiDuc-2A202603923

### Phần việc phụ trách

- **Phần 1 — Verifier & Red-team:** xây dựng code `verify(...)` trả `PASS`/`FAIL` kèm lý do rõ ràng; đóng vai "model lười" thử lừa verifier bằng các ca biên/exploit; vá verifier nếu bị lách và chấm lại toàn bộ pool; kiểm tra đối chiếu thủ công một tập mẫu ngẫu nhiên.
- **File dự kiến:** `src/verifier.py`, `tests/test_verifier_redteam.py`; mục **Verifier** và **Thử lừa verifier** trong `README.md`.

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
- **File dự kiến:** `src/generate.py`, `src/filter_and_stats.py`, `run_all.py`, `config.json`, `requirements.txt`, `data/raw.jsonl`, `data/dataset_kept.jsonl`, `data/dataset_rejected_samples.jsonl`, `data/stats.md`, `README.md` (đề cũ chuyển sang `LAB_BRIEF.md`).

### Đóng góp cụ thể

- Cấu hình sinh dữ liệu: `[Cập nhật tên model, công cụ chạy, temperature, số task N, số lượt k/task, tổng số lượt]`
- Kết quả chấm & lọc: `[Cập nhật số lượt sinh, số PASS, số giữ sau dedupe, số bị loại theo từng lý do, số task toàn PASS / toàn FAIL / có cả PASS lẫn FAIL]`
- Giới hạn còn thiếu ghi trong README: `[Tóm tắt điểm dữ liệu chưa phủ hoặc hạn chế của verifier/model]`
- AI coding assistant (nếu có dùng): `[Ghi rõ công cụ đã dùng hoặc "Không sử dụng"]`

### Bằng chứng

- Đường dẫn file / mã commit: `[Cập nhật link file và commit hash]`
- Lệnh chạy lại thống kê / tái lập số liệu từ raw output: `[Cập nhật lệnh tái lập, ví dụ: python run_all.py --skip-generate]`
- Tình trạng chưa chạy (nếu có): `[Ghi trung thực hoặc "Không có"]`
