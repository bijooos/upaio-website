# upaio.in

Static site for Upaio, served by a Cloudflare Worker (static assets) with auto-deploy from `main`.

- Edit `src/body.html` (page content) or `src/build.py` (head, SEO, schema, sitemap).
- Run `python3 src/build.py` to regenerate `site/`, then commit both.
- Cloudflare Workers Builds runs `npx wrangler deploy` on every push to `main`.
