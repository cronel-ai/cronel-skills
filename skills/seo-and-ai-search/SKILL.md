---
name: seo-and-ai-search
description: Makes public pages readable for search engines and AI answers, with the right status codes, titles, canonical addresses and crawler rules, and looks at every page the way a crawler does. Use it when you launch or change a public site, blog, shop or docs, change addresses, or when pages are missing from Google or from AI answers.
license: MIT
metadata:
  version: "1.0"
---

# Found by search

A crawler sees what the server sends, not what your component meant. Much advice in circulation is out of date.

1. **Sort the pages** into public and not: sign-in areas, previews, test systems, endless filter combinations. Leave closed what is closed on purpose. If you cannot tell, ask.
2. **Look at one page of each kind from outside.** It works on `localhost` as well, with a production build:
   ```sh
   u=https://example.com/pricing
   curl -sSL -D head.txt -o page.html -w '%{http_code} %{num_redirects} %{url_effective}\n' "$u"
   grep -i '^x-robots-tag' head.txt
   grep -oiE '<title[^>]*>[^<]*|<(meta|link)[^>]*(canonical|hreflang|robots|description)[^>]*>' page.html
   grep -c 'words a visitor reads there' page.html              # 0: the text needs JavaScript
   curl -s -o /dev/null -w '%{http_code}\n' https://example.com/no-such-page   # expect 404
   ```
3. **Send the important things in the first HTML:** text, title, canonical, `noindex`, links. Google runs JavaScript later, and not every crawler does. A link is an `<a href="/path">`, not a button and not `#/path`.
4. **Give each page one address and its own title.** The canonical names the page itself, in full. One set in a shared layout can declare every page a copy of the home page.
5. **Hide a page with one tool, not two.**
   ```
   robots.txt: Disallow: /old + <meta name="robots" content="noindex">   wrong: nobody may read the noindex
   <meta name="robots" content="noindex">, not blocked                    right
   ```
   A blocked address can still be listed without text. What is secret needs a sign-in.
6. **In `robots.txt` a crawler follows only the group that fits it best.** Rules under `User-agent: *` no longer count for a crawler that has its own group; repeat them there.
7. **Ask the person two questions about AI:** may answers show the site, and may models be trained on it? Often these are different crawlers: `OAI-SearchBot` searches, `GPTBot` trains. `Google-Extended` has no effect on Google Search. Take the names from each maker's page.
8. **Leave out what does nothing:** `llms.txt`, special AI markup or text cut into pieces for Google; FAQ markup for larger results (gone since May 2026); `priority` and `changefreq` in a sitemap; a `lastmod` that is only the build time. Keep an `llms.txt` that is there; other tools may read it.

Before you change addresses, add a language, build a sitemap or structured data, or work on a single-page app, read `references/addresses-and-languages.md`.

Do not promise a place in the results. Search Console belongs to the person.

Done when step 2 shows, for each kind of page, the right status, one title, one canonical and the text, and hidden pages are hidden in one way.
