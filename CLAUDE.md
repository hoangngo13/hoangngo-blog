# hoangngo-blog

Blog cá nhân (Jekyll, build sẵn bởi GitHub Pages từ nhánh `main`, thư mục gốc) đăng bản tóm tắt và diễn giải tiếng Việt các bài viết từ https://claude.dev/.

## Quy tắc nội dung
- Mỗi bài là bản tóm tắt + diễn giải tiếng Việt chi tiết, **không** dịch nguyên văn toàn bài. Giữ nguyên lệnh, cấu hình, số liệu, tên tính năng.
- Luôn ghi nguồn: front matter `source_url`, `original_title`, `author` (layout tự hiện hộp "Nguồn").
- Cuối bài có mục `## Checklist thực hành` dạng `- [ ]`.
- Thuật ngữ giữ tiếng Anh: agent, harness, skill, hook, subagent, effort, eval, prompt, context, cache, PR, CI.

## Thêm bài mới
- File: `_posts/YYYY-MM-DD-<slug gốc trên claude.dev>.md` (slug trùng URL gốc `https://claude.dev/blog/<slug>/`), ngày = ngày đăng gốc.
- Front matter bắt buộc: `title` (tiếng Việt), `original_title`, `author`, `category` (một trong agents, engineering, playbooks, skills, tutorials), `date` (`YYYY-MM-DD HH:MM:SS +0700`), `original_read_time`, `source_url`, `summary`.
- Danh sách bài gốc: https://claude.dev/ , /page/2/ , /page/3/ ... Bài đã đăng = các `source_url` trong `_posts/`.
- claude.dev bị chặn với curl trong container; đọc bằng WebFetch.
- Kiểm tra build: `jekyll build` (cần gem jekyll, kramdown-parser-gfm).
- Commit thẳng lên `main` với message `post: <slug>`.
