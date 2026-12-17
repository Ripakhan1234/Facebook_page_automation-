# সেটআপ নির্দেশনা (মোবাইল)

## ধাপ ১: GitHub
1. GitHub-এ repository `facebook-page-automation` তৈরি করুন (Private রাখুন)।
2. Repository > Settings > Secrets and variables > Actions-এ গিয়ে নিচের Secret যোগ করুন (পরে ধাপে ধাপে):
   - `FB_PAGE_ID`
   - `FB_PAGE_ACCESS_TOKEN`
   - `CLAUDE_API_KEY` (শুধু যখন প্রয়োজন হবে)
   - `GEMINI_API_KEY` (শুধু যখন প্রয়োজন হবে)

## ধাপ ২: Cloudflare
1. Cloudflare-এ অ্যাকাউন্ট খুলুন (Free Plan)।
2. Workers & Pages > Create > Worker-এ `cloudflare/worker.js`-এর কোড পেস্ট করুন।
3. Worker Settings > Variables and Secrets-এ যোগ করুন:
   - `GITHUB_TOKEN` (Fine-grained token, শুধু এই repo-তে Actions write permission)
   - `GITHUB_REPO` (উদাহরণ: `Ripakhan1234/Facebook_page_automation-`)
4. Settings > Triggers > Cron Triggers-এ সময় দিন (উদাহরণ: `0 */6 * * *`)।

## ধাপ ৩: Gmail ও Facebook
পরবর্তী ধাপে `docs/API_SETUP.md` অনুসরণ করুন। এখন এগুলো দরকার নেই।

## গুরুত্বপূর্ণ
- `.env` ফাইল কখনো GitHub-এ আপলোড করবেন না।
- কোনো token কোথাও শেয়ার করবেন না।
