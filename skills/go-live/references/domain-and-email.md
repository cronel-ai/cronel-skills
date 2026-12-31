# Domain and email

## Before you change DNS

1. Write down what is there: `dig +short example.com A`, and the same for `AAAA`, `CNAME`, `MX`, `TXT`, `NS`. The domain may already carry somebody's mailbox. Moving the name servers to another provider without copying `MX` and `TXT` stops the mail.
2. Look at the lifetime (`dig example.com A`, the number in the second column). If an address has to move, lower it a day before; the old value stays in caches for that long.
3. **Add the record before you ask for the name.** "Does not exist" is cached as well, for as long as the zone's SOA record says. Looking too early makes you wait longer.
4. Show the person the change as old and new, and wait for a yes. Often only they can enter it.

## Connecting

- The host tells you which record it wants. Take it from there, today. Old guides name old addresses.
- Decide on one main name, `example.com` or `www.example.com`, and redirect the other.
- **With a proxy in front, such as Cloudflare's orange cloud,** records that only prove something must not go through it. A `CNAME` for verification or DKIM that is proxied or "flattened" is not found by the provider.
- Test from outside: `https` on both names, `http` leads to `https`, the certificate is valid.
- Update what still names the old address: return addresses at login and payment providers, allowed origins, links in emails, the sitemap.
- **Staging often says `noindex`.** Check that production does not. The other way round, `robots.txt` does not take a page out of the search results: a page that may not be read cannot show its `noindex`.

## Email that arrives

Use a sending service, not your own server. Send from a part of the domain, such as `mail.example.com`, so that trouble with newsletters does not hurt the ordinary mailbox.

| Record | What goes wrong |
|---|---|
| SPF (`TXT`, `v=spf1 …`) | Only one per name. A second one makes both invalid. Add the new sender to the existing record. At most ten entries may cause lookups; more is an error as well |
| DKIM (`CNAME` or `TXT`) | Is behind a proxy, or cut off when pasted |
| DMARC (`TXT` at `_dmarc`) | Start with `p=none` and read the reports. Make it stricter only when all real senders pass |

Gmail asks every sender for SPF or DKIM. From 5,000 messages a day to Gmail it asks for SPF, DKIM and DMARC, and for one-click unsubscribe in marketing mail. The visible sender has to fit the domain in SPF or DKIM.

Do not trust the green tick in a dashboard. Send a message to a mailbox you can read and look at the header `Authentication-Results`: `spf=pass`, `dkim=pass`, `dmarc=pass`.

Then try the messages people depend on: confirm the address, reset the password, receipt. Do the links lead to the real address and not to `localhost`? What happens when an address does not exist?

In staging, make sure that no message can reach real people: a test mailbox or a list of allowed addresses.
