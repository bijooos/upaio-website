// Serves Google's Search Console verification file at its exact .html path
// (the static-asset handler would otherwise redirect /x.html to /x).
// Everything else goes straight to the static site in ./site.
const GOOGLE_FILE = "google9f16c50d2a97bf69.html";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/" + GOOGLE_FILE) {
      return new Response("google-site-verification: " + GOOGLE_FILE, {
        headers: { "content-type": "text/html; charset=utf-8" },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
