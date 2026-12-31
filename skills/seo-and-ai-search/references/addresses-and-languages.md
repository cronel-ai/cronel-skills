# Addresses, languages, sitemaps, structured data

## Changing addresses

1. Collect the old ones first: the sitemap, the routes, the server log, and the pages that Search Console lists. Afterwards they are hard to find.
2. Write a table from old to new. A page without a successor answers 404 or 410. Sending all of them to the home page counts as "not found" and annoys people.
3. Redirect on the server with 301 or 308. 302 and 307 say "only for now" and are a weak sign.
4. Go straight to the last address. A chain of old redirects grows with every move; rewrite the earlier ones.
5. Change canonical, `hreflang`, sitemap and your own links to the new addresses in the same release.
6. Keep the redirects for at least a year, better for good.

Check the whole table, not one line:

```sh
while read -r old new; do
  got=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' "$old")
  case "$got" in "301 $new"|"308 $new") ;; *) echo "$old: $got, expected $new" ;; esac
done < moved.txt
```

Search results need days to weeks to follow. Do not take the redirects back because nothing has moved on the second day.

## Several languages

- Each language has its own address. Do not switch by cookie or by the visitor's country alone; a crawler sees only one version then.
- Every version lists all versions, itself included, with full addresses. When two pages do not point to each other, the pair is ignored.
- `x-default` is for visitors whose language you do not have.
- The canonical stays within the language. A German page whose canonical is the English one asks to be left out.

```html
<link rel="canonical" href="https://example.com/de/preise">
<link rel="alternate" hreflang="de" href="https://example.com/de/preise">
<link rel="alternate" hreflang="en" href="https://example.com/en/pricing">
<link rel="alternate" hreflang="x-default" href="https://example.com/en/pricing">
```

## Sitemap

- Only addresses that answer 200, may be listed and are their own canonical.
- `lastmod` is the day the content really changed. If it changes with every build, Google stops believing it. Without a true date, leave it out.
- At most 50,000 addresses or 50 MB per file. `robots.txt` names it with the full address.

## `robots.txt` as a file

An error of the server (5xx) on `robots.txt` stops Google from crawling the site for hours; a 404 means everything is allowed. Google ignores `crawl-delay`. A `noindex` line in it has no effect. A test system needs a sign-in, or `X-Robots-Tag: noindex` on every answer. Check that this header does not travel to production.

## Single-page apps

- The server usually answers 200 for every path. For a thing that does not exist, go to an address that really answers 404, or add `noindex` with JavaScript.
- The other way round does not work: when the first HTML says `noindex`, Google may never run the script that takes it away.
- Set the canonical in the HTML or with JavaScript, not two different ones.
- Content that is fetched only after a click or while scrolling is not found. Give each part an address and a link.
- If pages have to be found by crawlers without JavaScript, render those pages on the server or at build time. Do not serve crawlers a special version.

## Structured data

- Look up today's list of supported types at the search engine; types come and go.
- Mark up only what a visitor can see on that page. Made-up ratings can lead to a penalty.
- It may change how a result looks. It does not promise that, and Google does not need it for its AI answers.
- Build the JSON with a serializer and escape `<`, or a product name can end the script block.

## Files that are not pages

PDFs and images have no `<meta>`. Use the header `X-Robots-Tag: noindex`.
