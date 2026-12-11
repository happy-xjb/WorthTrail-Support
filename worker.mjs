const SITE_ORIGIN = "https://worthtrail.app";
const MARKDOWN = "text/markdown";
const HTML = "text/html";
const QUALITY = /^q=(0(?:\.[0-9]{0,3})?|1(?:\.0{0,3})?)$/i;

function prefersMarkdown(accept) {
  if (!accept) return false;
  // Commas and semicolons inside quoted media parameters do not delimit ranges.
  const ranges = accept.replace(/"(?:[^"\\]|\\.)*"/g, "''");
  if (ranges.includes('"')) return false;

  const weights = { [MARKDOWN]: 0, [HTML]: 0 };
  for (const range of ranges.split(",")) {
    const [type, ...parameters] = range.split(";").map((part) => part.trim());
    const mediaType = type.toLowerCase();
    if (!Object.hasOwn(weights, mediaType)) continue;

    const qualities = parameters.filter((parameter) => /^q(?:[ \t=]|$)/i.test(parameter));
    const quality = qualities.length === 1 ? QUALITY.exec(qualities[0]) : null;
    // Ignore malformed weights and take the highest valid weight for repeated ranges.
    if (qualities.length && !quality) continue;
    weights[mediaType] = Math.max(weights[mediaType], quality ? Number(quality[1]) : 1);
  }
  return weights[MARKDOWN] > 0 && weights[MARKDOWN] >= weights[HTML];
}

function withVaryAccept(upstream) {
  const response = new Response(upstream.body, upstream);
  const vary = response.headers.get("Vary")?.toLowerCase().split(",").map((name) => name.trim());
  if (!vary?.includes("accept") && !vary?.includes("*")) {
    response.headers.append("Vary", "Accept");
  }
  return response;
}

export default {
  async fetch(request, { ASSETS }) {
    const { method } = request;
    if (method !== "GET" && method !== "HEAD") return ASSETS.fetch(request);

    const url = new URL(request.url);
    const path = url.pathname
      .replace(/\/index(?:\.html)?$|([^/])\.html$/, "$1")
      .replace(/\/?$/, "/");
    if (path.startsWith("/assets/") || /(?:\.|%2e)[^/]*\/$/i.test(path)) {
      return ASSETS.fetch(request);
    }

    if (prefersMarkdown(request.headers.get("Accept"))) {
      url.pathname = path + "index.md";
      url.search = "";
      const markdown = await ASSETS.fetch(new Request(url, { method })).catch(() => null);
      if (markdown?.status === 200) {
        const response = withVaryAccept(markdown);
        response.headers.set("Content-Type", "text/markdown; charset=utf-8");
        response.headers.set("Link", `<${SITE_ORIGIN}${path}>; rel="canonical"`);
        response.headers.set("X-Content-Type-Options", "nosniff");
        return response;
      }
    }

    return withVaryAccept(await ASSETS.fetch(request));
  },
};
