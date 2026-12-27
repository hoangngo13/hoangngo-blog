# Nguồn cho mục Thực Chiến AI Coding

Thư mục `notes/` không được build lên site. Cách chọn nguồn: xem mục "Thực Chiến AI Coding" trong `CLAUDE.md`.
Đánh dấu ★ = nguồn mạnh, đáng viết thành bài riêng.

## Đã dùng
(chưa có bài nào được đăng)

## Đã thấy, có thể dùng cho bài sau
- ★ Alexis Georges, "Building a software factory on our scariest code", LaunchDarkly, 03/08/2026. https://launchdarkly.com/blog/building-a-software-factory-on-our-scariest-code/
  Viết lại ~66.000 dòng React bằng Claude Code: 6 tuần, ngân sách 10K USD, "autonomy trap", đổi từ tự động hoàn toàn sang từng phase có người lái. Mới đọc bản tóm lược, cần đọc lại trang gốc. Hợp cho bài AI factory.
- ★ Addy Osmani, "Practical Loop Engineering", 14/08/2026. https://addyosmani.com/blog/practical-loop-engineering/
  Bốn loại loop, goal và loop trong Claude Code, maker-checker. Tác giả làm ở Anthropic, cần nói rõ. Mới đọc bản tóm lược.
- "Inside a software factory", Stack Overflow Blog, 20/11/2026. https://stackoverflow.blog/2026/11/20/dispatches-from-o-reilly-inside-a-software-factory/ (chưa đọc)
- "Touring Pulley's Software Factory", LessWrong. https://www.lesswrong.com/posts/Lrrnm3iujc6hgRXsC/touring-pulley-s-software-factory (chưa đọc)
- "Building a software factory", Runway. https://runway.com/news/engineering/building-a-software-factory (chưa đọc)
- "The Ralph Playbook", Clayton Farr. https://claytonfarr.github.io/ralph-playbook (chưa đọc)
- "Formal methods with Hillel Wayne", The Pragmatic Engineer. https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne (chưa đọc)
- "Can LLMs model real-world systems in TLA+?" (SysMoBench), ACM SIGOPS, 05/2026. https://www.sigops.org/2026/can-llms-model-real-world-systems-in-tla/ (chưa đọc)

## Ý tưởng cho các bài tiếp theo
1. AI factory trên codebase cũ: vì sao "tự động hoàn toàn" là cái bẫy (LaunchDarkly).
2. Agent loop: khi nào dùng goal, khi nào dùng loop, và điều kiện dừng (Osmani + một nguồn phản biện).
3. Deterministic simulation testing với agent: kiểm tra code thật thay vì model (Confluent, dùng trong bài đầu).
4. Spec trước, code sau: viết invariant bằng lời thường trước khi giao việc cho agent.
5. Agent review agent: maker-checker và giới hạn của nó.
