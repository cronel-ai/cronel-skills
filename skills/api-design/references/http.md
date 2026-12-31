# HTTP details

If the project already does one of these differently, stay with the project. Two styles in one interface are worse than either.

## Methods

- `GET` changes nothing. Browsers, caches and link previews call it without asking.
- `PUT` replaces the whole object, `PATCH` changes parts. Both, and `DELETE`, may arrive twice.
- **`PATCH` has to tell "leave it" from "clear it".** In JSON Merge Patch (RFC 7396), a missing field stays and `null` removes. Many typed languages read both as "empty", and then an update of the name deletes the phone number. Test exactly that.
- A search with a long filter does not fit into an address. Use `POST /orders/search`. The new method `QUERY` (RFC 10008, June 2026) is made for it, but check each proxy, client and framework in between before you rely on it.

## Status codes

| Code | When |
|---|---|
| 201 | Created; give the object or its address |
| 202 | Accepted, not done. Give an address where the caller can see the state |
| 400 | Cannot be read, or the wrong shape |
| 401 / 403 | Not logged in / logged in, but not allowed |
| 404 | Not there. Also for an object of another account, so that nobody can test which ids exist |
| 409 | Does not fit the present state, such as a second cancel or an old version |
| 422 | Readable, but the content is not valid. Some projects use 400 for this; do the same as they do |
| 429 | Too many calls; add `Retry-After` |

Never answer 200 with an error in the body. Clients, monitoring and caches all count it as a success.

## Errors

RFC 9457 defines `application/problem+json` with `type`, `title`, `status`, `detail` and fields of your own. Good for a new interface:

```json
{
  "type": "https://api.example.com/problems/out-of-stock",
  "title": "Out of stock",
  "status": 409,
  "code": "out_of_stock",
  "errors": [{ "field": "items[2].quantity", "code": "too_many", "max": 3 }]
}
```

Report all invalid fields at once, not one for each try. Add the request's id, so that support can find it.

## Paging

- `page=7` skips or repeats rows when something is added meanwhile, and the database still walks over everything it skips.
- For long or busy lists, continue after the last row: order by a field **and a unique one**, and give the caller a page token:

```sql
select * from orders
where account_id = $1 and (created_at, id) < ($2, $3)
order by created_at desc, id desc
limit 51;   -- 50 to show, one to know if there is more
```

- Without the `id` in the order, rows with the same time get lost between two pages.
- The token is opaque text. A caller who can read it will build one.
- Say when the list has ended. Leave out the total unless somebody needs it; counting can cost more than the page.

## Two people change the same object

Give a version (`ETag` or a field) and expect it back (`If-Match`). If it is old, answer 412 for the header or 409 for a field. Without this, the last one wins and nobody notices.

## Taking something away

1. Mark it in the documentation and in the answer: `Deprecation: @1798761600` (RFC 9745, a time in seconds) and `Sunset: Thu, 01 Jul 2027 00:00:00 GMT` (RFC 8594).
2. Log who still calls it, by account. Write to them.
3. When the owner agrees, switch it off for an hour as a test, on a day when people work. Then for good.

A version in the address (`/v2/`) is for a break that cannot be avoided. You then run both, with all fixes twice.

## Not a standard yet

`Idempotency-Key` and the `RateLimit` headers are drafts at the end of 2026, though many services use them. Write down how yours behave.
