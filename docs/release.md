# Đóng gói và phát hành

## Kiểm tra local

Sau khi cài CLI hoặc thêm `src` vào `PYTHONPATH`, chạy:

```powershell
python -m unittest discover -s tests -v
python scripts/build_skill_zip.py
python -m pip install build
python -m build
```

- `frontend-harness-skill.zip` chứa thư mục `frontend-harness/` để giải nén vào thư mục skill của agent.
- Wheel chứa CLI, `SKILL.md` và playbook. Source distribution là đầu vào để build lại wheel.
- Workflow [CI](../.github/workflows/ci.yml) chạy test trên Windows và Linux với Python 3.10/3.14. Job đóng gói kiểm tra CLI sau khi cài wheel và lưu artifact cho lần chạy.

Trước khi phát hành, xác định giấy phép dự án, kiểm tra quyền với các tài nguyên kèm theo nếu có, rồi xác minh CI và nội dung ZIP/wheel từ đúng commit. GitHub Releases có thể đính kèm ZIP và wheel đã kiểm tra cùng ghi chú phiên bản. Workflow hiện lưu artifact để kiểm tra. Tạo tag và công bố release theo quyết định phát hành riêng.
