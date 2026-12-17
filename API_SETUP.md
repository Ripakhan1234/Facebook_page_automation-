# API সেটআপ

| সার্ভিস | কী লাগবে | কখন | স্ট্যাটাস |
|---|---|---|---|
| Meta / Facebook | FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN | Phase 2 | যাচাই বাকি |
| Claude API | CLAUDE_API_KEY | Phase 2+ | Free quota যাচাই বাকি |
| Gemini API | GEMINI_API_KEY | Phase 4+ | Free quota যাচাই বাকি |
| Cloudflare | GITHUB_TOKEN, GITHUB_REPO (Worker Secrets) | Phase 1 | সেটআপ বাকি |

প্রতিটি কী শুধু Secrets-এ রাখুন। কোডে বা GitHub ফাইলে লিখবেন না।
