// Cloudflare Worker: নির্ধারিত সময়ে GitHub Actions চালু করে।
// Secrets: GITHUB_TOKEN, GITHUB_REPO (যেমন Ripakhan1234/Facebook_page_automation-)
// Cron Trigger: Settings > Triggers থেকে সময় দিন।

export default {
  async scheduled(event, env, ctx) {
    ctx.waitUntil(dispatch(env, "STATUS"));
  },
  async fetch(request, env) {
    const url = new URL(request.url);
    const command = url.searchParams.get("command") || "STATUS";
    const result = await dispatch(env, command);
    return new Response(JSON.stringify(result), { headers: { "Content-Type": "application/json" } });
  },
};

async function dispatch(env, command) {
  const res = await fetch(
    `https://api.github.com/repos/${env.GITHUB_REPO}/actions/workflows/automation.yml/dispatches`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${env.GITHUB_TOKEN}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "facebook-page-automation",
      },
      body: JSON.stringify({ ref: "main", inputs: { command } }),
    }
  );
  return { status: res.status, command };
}
