<!-- Audit reference. Part of the production-readiness-audit skill.
     Operating rules live in ../SKILL.md: audit read-only, evidence or silence,
     fix in severity order only with approval. -->

# SEO Crawlability & Discovery Audit

Audit the site's crawlability, indexability, and discoverability for search engines and AI crawlers.

---

## Sitemap

- [ ] Create a valid `sitemap.xml` if the application has indexable public pages.
- [ ] Include only canonical/indexable URLs (no duplicates, no redirected URLs).
- [ ] Do not include private dashboard/account/admin routes.
- [ ] Ensure URLs use the production domain.
- [ ] Keep sitemap under 50,000 URLs or 50MB uncompressed (split into sitemap index if needed).
- [ ] Add `<lastmod>` dates that reflect actual content updates.
- [ ] Reference sitemap in `robots.txt` and submit to Google Search Console.

## Robots.txt

- [ ] Audit `robots.txt` for correctness.
- [ ] Do not accidentally block legitimate search-engine crawling of public pages.
- [ ] Do not accidentally block AI crawlers unless there is an explicit product/legal requirement.
- [ ] Ensure the sitemap is referenced: `Sitemap: https://domain.com/sitemap.xml`.
- [ ] Make robots rules intentional and documented (comment why each rule exists).
- [ ] Do not block CSS/JS files needed for rendering.

## llms.txt

- [ ] Determine whether an `llms.txt` file is useful for this project.
- [ ] If appropriate, create a clean `/llms.txt` with a concise project description and key pages.
- [ ] Do not expose private information, secrets, internal APIs, authentication details, or unpublished content.
- [ ] Keep llms.txt factual and concise (under 500 words recommended).

## Favicon

- [ ] Add a proper favicon (`.ico`, or modern `.svg`/`.png` with `<link rel="icon">`).
- [ ] Verify the favicon works in production (no 404).
- [ ] Add appropriate icon metadata for Apple Touch Icon, Android Chrome, etc.
- [ ] Ensure no broken favicon requests appear in browser console.

## Indexability

- [ ] Verify `<meta name="robots" content="index, follow">` on indexable pages (or absence = default index).
- [ ] Verify `<meta name="robots" content="noindex">` on private/non-public pages.
- [ ] Check for accidental `noindex` on public pages (common SPA mistake).
- [ ] Verify that canonical URLs point to indexable versions.
- [ ] Check for redirect chains that waste crawl budget.

## Internal Linking

- [ ] All important public pages are reachable via internal links (no orphan pages).
- [ ] Navigation provides clear path to all primary sections.
- [ ] Breadcrumbs exist for deep content (3+ levels).
- [ ] Anchor text is descriptive (not "click here" or "read more").

## HTTP Status Codes

- [ ] Public pages return 200 (not 301/302 redirects, not 404, not 500).
- [ ] Moved pages use 301 (permanent) redirects, not 302 (temporary).
- [ ] Custom 404 page exists and is helpful (links to main sections, search).
- [ ] No soft 404s (page returns 200 but shows "not found" content).

## Crawl Budget

- [ ] No excessive redirect chains (> 3 redirects in sequence).
- [ ] No infinite crawl traps (pages that generate infinite URL variations).
- [ ] Paginated content uses proper rel="next"/rel="prev" or loads all content on one page.
- [ ] faceted navigation doesn't create duplicate URL variants.

---

## Verification

- [ ] Test sitemap with XML validator.
- [ ] Fetch robots.txt via `https://domain.com/robots.txt` and verify content.
- [ ] Use Google Search Console's URL Inspection tool on key pages.
- [ ] Check crawl stats in Google Search Console for errors.
- [ ] Verify no 404 errors in Google Search Console coverage report.
