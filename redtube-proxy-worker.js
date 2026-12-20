// Pornindex RedTube tile proxy (Cloudflare Worker).
// Why: RedTube's public API sends no CORS header, so browsers block
// direct calls from pornindex. This worker fetches it server-side and
// returns the JSON with CORS. It only ever calls api.redtube.com with a
// search term + page — it is not an open proxy.
// Deploy: paste into a Cloudflare Worker, then set REDTUBE_PROXY in
// index.html and categories/*.html to the worker URL.
export default {
  async fetch(request) {
    const url = new URL(request.url);
    const search = (url.searchParams.get('search') || '').slice(0, 80);
    const page = Math.min(100, Math.max(1, parseInt(url.searchParams.get('page') || '1', 10) || 1));
    if (!search) {
      return Response.json({ videos: [], count: 0 }, { headers: { 'Access-Control-Allow-Origin': '*' } });
    }
    const api = 'https://api.redtube.com/?' + new URLSearchParams({
      data: 'redtube.Videos.searchVideos', output: 'json',
      search, page: String(page), thumbsize: 'big', ordering: 'rating',
    });
    const upstream = await fetch(api, { headers: { 'User-Agent': 'Pornindex/1.0' } });
    const body = await upstream.text();
    return new Response(body, {
      status: upstream.status,
      headers: {
        'Content-Type': 'application/json; charset=utf-8',
        'Access-Control-Allow-Origin': '*',
        'Cache-Control': 'public, max-age=3600',
      },
    });
  },
};
