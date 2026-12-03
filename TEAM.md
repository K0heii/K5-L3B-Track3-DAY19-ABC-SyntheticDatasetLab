# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): `ABC`
- Lớp: `L3B`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): `https://github.com/K0heii/K5-L3B-Track3-DAY19-ABC-SyntheticDatasetLab`
- Task nhóm chọn: **Câu đố xếp chỗ ngồi theo ràng buộc (logic / constraint satisfaction)**
- Kiểu task: **single-turn** (1 prompt → 1 cách xếp), không cần `step()`.

### Mô tả task

`n` người (tên `A`, `B`, `C`, …) ngồi một hàng ghế đánh số 1..n từ trái sang phải. Đề cho một danh sách ràng buộc; model phải trả về một cách xếp thoả **tất cả** ràng buộc.

- **Sinh đề theo `seed`** (`random.Random(seed)`, không dùng random toàn cục):
  1. Sinh một hoán vị ngẫu nhiên làm **lời giải ẩn** → đảm bảo đề luôn có nghiệm.
  2. Rút `m` ràng buộc **đúng với lời giải ẩn** từ các loại: `X ngồi ở ghế i` · `X không ngồi ở ghế i` · `X ngồi bên trái Y` (không cần liền kề) · `X ngồi cạnh Y` · `X không ngồi cạnh Y` · `X ngồi ở một đầu hàng`.
  3. `reference_solution(task)` = brute-force mọi hoán vị (n ≤ 7 → ≤ 5040), trả về một nghiệm; đồng thời đếm số nghiệm để ghi vào `task` (đề có thể nhiều nghiệm — verifier chấp nhận mọi nghiệm đúng).
- **Định dạng trả lời bắt buộc** (ghi trong prompt): dòng cuối là `Answer: B, D, A, C, E` (thứ tự từ ghế 1 đến ghế n). Model được phép suy luận ở các dòng trên.
- **Núm chỉnh độ khó:** `n` (4–7) và `m` (số ràng buộc). Ít ràng buộc → nhiều nghiệm → dễ; nhiều ràng buộc kiểu "bên trái"/"không cạnh" → khó. Bắt đầu với `n=5, m=5`, chỉnh sau khi chạy 10 task mẫu ở phút 45.
- **Vì sao đáng làm:** dataset dạy suy luận thoả ràng buộc nhiều bước; verifier chấm **đúng ràng buộc** chứ không so một đáp án cố định, nên chấp nhận mọi lời giải hợp lệ và không bị lừa bằng cách đoán khớp chuỗi.

### Verifier (`verify(task, response)`)

Thứ tự kiểm, dừng ở lỗi đầu tiên:

| Mã lý do | Khi nào |
| --- | --- |
| `EMPTY` | response rỗng / chỉ khoảng trắng |
| `PARSE_ERROR` | không có dòng `Answer:` |
| `MULTIPLE_ANSWERS` | có nhiều hơn một dòng `Answer:` với nội dung khác nhau |
| `INVALID_NAMES` | có tên lạ, thiếu người, hoặc lặp tên (không phải hoán vị của đúng `n` người) |
| `CONSTRAINT_VIOLATED` | là hoán vị hợp lệ nhưng vi phạm ≥ 1 ràng buộc; chi tiết ghi ràng buộc đầu tiên bị vi phạm |
| `OK` | thoả mọi ràng buộc → `PASS` |

**Ca thử lừa dự kiến (red-team):** chép lại thứ tự tên trong đề (`A, B, C, D, E`); liệt kê nhiều cách xếp trên cùng dòng `Answer:`; lặp tên / thiếu người; viết thường hoặc thêm khoảng trắng, dấu chấm cuối dòng; dòng `Answer:` nằm giữa rồi đổi ý ở cuối; tên viết đầy đủ kiểu `Person A`; đáp án nằm trong code block.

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
- `reason` lấy từ **bảng mã lý do cố định** do Đức chốt ở 0–15' (bảng ở mục Verifier phía trên: `OK`, `EMPTY`, `PARSE_ERROR`, `MULTIPLE_ANSWERS`, `INVALID_NAMES`, `CONSTRAINT_VIOLATED`), kèm chi tiết sau dấu `:` (ví dụ `CONSTRAINT_VIOLATED: A must be left of C`). Pipeline đếm theo mã, nên không đổi tên mã giữa chừng.
- Định dạng lưu: JSONL, mỗi dòng một lượt: `task_id`, `seed`, `n`, `m`, `sample_idx`, `prompt`, `model`, `temperature`, `response`, `verdict`, `reason`, `verifier_version`. Khi chấm lại từ `raw.jsonl`, dựng lại đề bằng `env.reset(seed, n, m)` với `n`, `m` **của chính dòng đó** (không dùng mặc định hay `config.json`), để đổi config không làm sai số liệu cũ.

**Hiệp không chờ env/verifier:** ở 15–45' viết pipeline dựa trên stub đúng contract (`reset` trả đề giả, `verify` luôn `FAIL: STUB`), đến 45' chỉ cần thay import bằng code thật.

### Cấu trúc repo & tái lập (chốt ở 0–15')

```
src/env.py              # reset(seed), (step), reference_solution
src/verifier.py         # verify(task, response), VERSION
src/generate.py         # gọi model, ghi data/raw.jsonl (chưa chấm)
src/filter_and_stats.py # chấm lại raw bằng verifier hiện tại → kept/rejected + in bảng số liệu
tests/test_verifier_redteam.py
config.json             # model, temperature, seed_start, N, k, n, m, max_tokens — mọi script đọc từ đây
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

- Thiết kế task & tập seed: task single-turn, `reset(seed, n=5, m=5) -> (task, prompt)`. `task` là dict gồm `task_id`, `seed`, `n`, `m`, `people`, `constraints` (6 loại: `at`, `not_at`, `left_of`, `next_to`, `not_next_to`, `end`), `hidden_solution`, `num_solutions`. Không có `step()` vì task chỉ một lượt. Seed hợp lệ: mọi số nguyên; đã kiểm 200 seed đầu (0..199).
- Lời giải tham chiếu & kiểm tra tính giải được: `reference_solution(task)` brute-force mọi hoán vị. `python -m src.env --check-seeds` trên seed 0..199 với `(n, m)` = (5,5), (4,4), (6,6), (7,7): **mọi seed tất định, giải được, lời giải tham chiếu thoả mọi ràng buộc**. Với (5,5), số nghiệm mỗi đề từ 1 đến 38 (18/200 đề có đúng 1 nghiệm).
- Hàm dùng chung cho verifier: `first_violation(task, order)` trả ràng buộc đầu tiên bị vi phạm (hoặc `None`). Đức có thể import để làm bước `CONSTRAINT_VIOLATED`; phần parse `Answer:` và kiểm hoán vị vẫn là việc của verifier.
- Điều chỉnh độ khó sau khi chạy thử 10 task mẫu: 5 lần chạy thử với SmolLM2-360M (lưu ở `data/pilots/`). Không giới hạn đầu ra thì model gần như không ra đáp án hợp lệ (0–2/40 PASS); có giới hạn đầu ra: `m=3` → 8/40, `m=2` → 15/40. Chốt `m=2`. Prompt đổi ví dụ định dạng sang tên ngoài đề (Q, X, M…) vì model chép nguyên chỗ giữ chỗ `<seat 1>`.
- Mục Task, vì sao đáng làm và Giới hạn: đã đưa vào [README.md](README.md).
- Chấm tay mù 25 mẫu dữ liệu chính thức ([data/spotcheck_human.md](data/spotcheck_human.md), cùng mẫu với bảng của Claude Code): khớp verifier 25/25 (`python -m src.spotcheck compare`).
- AI coding assistant (nếu có dùng): Claude Code (viết `src/env.py`, `tests/test_env.py`, nháp README).

### Bằng chứng

- Đường dẫn file / mã commit: [src/env.py](src/env.py), [tests/test_env.py](tests/test_env.py) · commit `32d54e0` (environment) và `2a1fc89` (sinh lại dataset từ `env.py`)
- Lệnh chạy kiểm chứng environment & lời giải tham chiếu: `python -m src.env --check-seeds` (thêm `-n 6 -m 6` để đổi độ khó), `python -m pytest tests/test_env.py`; xem một đề: `python -m src.env --show 0`
- Tình trạng chưa chạy (nếu có): Không có.

## LuuNguyenChiDuc-2A202603923

### Phần việc phụ trách

- **Phần 1 - Verifier & Red-team:** xây dựng code `verify(...)` trả `PASS`/`FAIL` kèm lý do rõ ràng; đóng vai "model lười" thử lừa verifier bằng các ca biên/exploit; vá verifier nếu bị lách và chấm lại toàn bộ pool; kiểm tra đối chiếu thủ công một tập mẫu ngẫu nhiên.
- **File dự kiến:** `src/verifier.py`, `tests/test_verifier_redteam.py`; mục **Verifier** và **Thử lừa verifier** trong `README.md`.

### Đóng góp cụ thể

- Verifier: PASS khi có dòng `Answer:`, các dòng `Answer:` không mâu thuẫn, liệt kê đúng mỗi người một lần, thoả mọi ràng buộc, và (v2) dòng cuối của câu trả lời là dòng `Answer:`. Mã FAIL: `EMPTY`, `PARSE_ERROR`, `MULTIPLE_ANSWERS`, `INVALID_NAMES`, `CONSTRAINT_VIOLATED`.
- Red-team (22 ca, gồm cả ca đúng để đối chứng): v1 bị lách khi model viết đáp án đúng rồi viết tiếp theo ba kiểu: rút lại đáp án, đưa đáp án khác không có nhãn, hoặc chưa kết luận. v2 vá bằng cách yêu cầu dòng `Answer:` đứng cuối (`PARSE_ERROR`). Đánh đổi: đáp án đúng kèm giải thích phía sau cũng bị FAIL.
- Trên dữ liệu chính thức (200 lượt), 6 lần chạy thử và lượt Qwen (200 lượt), v1 và v2 chấm giống nhau.
- Kiểm tra chéo tự động: bộ chấm thứ hai đọc luật từ prompt tiếng Anh khớp verifier trên 6000 cách xếp (50 seed, `m=5`).
- Đối chiếu mẫu ngẫu nhiên: Claude Code chấm 25 mẫu dữ liệu chính thức từ luật và câu trả lời trước khi chạy verifier trên các mẫu đó, khớp 25/25. Đây không phải chấm tay bởi người.
- Thử model khác: Qwen2.5-0.5B trên cùng 50 đề đạt 50/200 (đoán ngẫu nhiên 23.2%); tự suy luận trên 3 đề đạt 0/12. Sửa `src/hf_generate.py` để không cắt phần suy luận về dòng đầu khi không điền sẵn `Answer:`.
- AI coding assistant: Claude Code (viết verifier và bộ test, chạy thử lừa, chấm lại dữ liệu, chạy lượt Qwen, chấm đối chiếu, sửa `hf_generate.py`, soạn mục này).

### Bằng chứng

- [src/verifier.py](src/verifier.py), [tests/test_verifier_redteam.py](tests/test_verifier_redteam.py) · commit `6897e53`
- `python -m pytest tests/test_verifier_redteam.py`
- `python run_all.py --skip-generate --baseline-module src.verifier_v1` (so v1 và v2 trên cùng dữ liệu)
- `python -m src.verifier --count 50 -m 2` (mốc đoán mò trên 50 đề chính thức)
- [data/spotcheck_claude.md](data/spotcheck_claude.md), [data/qwen2.5-0.5b/stats.md](data/qwen2.5-0.5b/stats.md), [data/pilots/6_qwen05_reasoning/](data/pilots/6_qwen05_reasoning)
- Tình trạng chưa chạy: Qwen2.5-1.5B không nạp được trên máy chạy (hết page file).

## DaoVanHiep-2A202603813

### Phần việc phụ trách

- **Phần 2 — Dataset & README:** viết pipeline sinh, chấm, lọc trùng và tổng hợp số liệu. Soạn báo cáo một trang và chuyển đề bài cũ sang `LAB_BRIEF.md`.

### Đóng góp cụ thể

- Cấu hình đã chạy: Transformers trên CPU, `HuggingFaceTB/SmolLM2-360M-Instruct`, temperature `0.9`, seed 0–49, 50 task với 4 lượt mỗi task, đề sinh bằng `src/env.py` với `n=5, m=2`, đầu ra giới hạn là `Answer:` + một hoán vị của A–E.
- Pipeline lưu raw JSONL, chấm lại bằng verifier hiện tại, lọc trùng trong cùng task, lưu tối đa ba ví dụ mỗi lý do loại và sinh `data/stats.md`. Có tùy chọn so sánh hai phiên bản verifier trên cùng dữ liệu.
- Kết quả: 54/200 lượt PASS (27.0%; đoán ngẫu nhiên 23.2%), 44 mẫu giữ sau dedupe, 146 lượt sai ràng buộc và 10 bản trùng. Có 1 task toàn PASS, 21 task toàn FAIL và 28 task có cả hai. (Bản trước sinh bằng bộ sinh đề ban đầu, không phải `env.py`, nên đã sinh lại.)
- README mô tả giới hạn của việc chỉ chấm cách xếp cuối cùng và lọc trùng theo văn bản.
- AI coding assistant: Codex hỗ trợ viết pipeline, tạo bộ sinh đề ban đầu, chạy model, tích hợp environment và verifier của nhóm, kiểm thử và soạn báo cáo. Claude Code sinh lại dataset chính thức từ `src/env.py` (commit `2a1fc89`), thêm mốc đoán ngẫu nhiên vào `stats.md` và cập nhật README.

### Bằng chứng

- Mã nguồn và cấu hình nằm ở [src/generate.py](src/generate.py), [src/filter_and_stats.py](src/filter_and_stats.py), [run_all.py](run_all.py) và [config.json](config.json).
- Dataset chính thức nằm ở [data/raw.jsonl](data/raw.jsonl), [data/dataset_kept.jsonl](data/dataset_kept.jsonl) và [data/dataset_rejected_samples.jsonl](data/dataset_rejected_samples.jsonl). Số liệu lấy từ [data/stats.md](data/stats.md).
- Chạy mới với `python run_all.py --data-dir .cache/new_run --baseline-module src.verifier_v1`. Chấm lại tập nộp với `python run_all.py --skip-generate --baseline-module src.verifier_v1`.
