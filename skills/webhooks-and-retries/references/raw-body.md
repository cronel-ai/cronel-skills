# The raw body in your framework

The signature covers the bytes that were sent. Most frameworks parse the body before your code runs, so each one has its own way to the original. First look whether the project already has a webhook route, and do it like there.

| Framework | The bytes | What gets in the way |
|---|---|---|
| Express | `express.raw({ type: "application/json" })` on the route; `req.body` is a `Buffer` | A global `express.json()` above it: then `req.body` is an object |
| Fastify | A parser with `parseAs: "buffer"`, see below | Without a plugin of its own, it changes every JSON route |
| NestJS | `NestFactory.create(AppModule, { rawBody: true })`, then `req.rawBody` | Does not work together with `bodyParser: false` |
| Next.js route handler | `await request.text()` | Calling `request.json()` first; a body can be read once |
| Hono | `await c.req.arrayBuffer()` | |
| FastAPI | `await request.body()` with `request: Request` | A model as parameter: a new field from the sender gives 422 before your check |
| Django | `request.body` | Reading `request.POST` or the stream before it can raise `RawPostDataException`. Needs `@csrf_exempt` |
| Laravel | `$request->getContent()` | A route in `web.php` answers 419. Use `api.php`, or take the path out of the check |
| Rails | `request.raw_post` | Needs `skip_forgery_protection` in this controller |
| PHP | `file_get_contents("php://input")` | `$_POST` stays empty for JSON |
| Phoenix | A `:body_reader` for `Plug.Parsers` that keeps a copy | Not used for multipart |

## Fastify

```ts
app.register(async (hooks) => {               // the parser holds only in here
  hooks.addContentTypeParser("application/json", { parseAs: "buffer" },
    (req, body, done) => done(null, body));
  hooks.post("/hooks/shop", async (req, reply) => {
    const event = verify(req.body, req.headers);
    // ...
  });
});
```

## FastAPI

```python
@router.post("/hooks/shop")
async def shop_hook(request: Request):
    body = await request.body()
    event = verify(body, request.headers)      # raises -> 400
```

## Whatever the framework

- **Turning off the CSRF check is right here, and only here.** The sender has no session; the signature takes its place. Do it for this one path, not for a whole prefix that may get other routes later.
- **Leave login middleware off this path as well.** The sender cannot log in, so a redirect to the login page loses the event.
- **Set a size limit** before you calculate the signature. Everybody can send to this address.
- Header names come in lower case in Node.js, and as `HTTP_X_SIGNATURE` in Django's `request.META` and in PHP's `$_SERVER`. `request.headers` in Django ignores upper and lower case.
- A proxy or a firewall in front can change the body too. If the signature fails only in production, log the length and a hash of the body, not its content, and compare them with the sender's log.
- **Keep one real delivery as a test file,** saved as bytes. An editor that adds a line break at the end breaks the signature.

## Test

Send the saved bytes through the whole app, with its middleware, not to the function alone. Then change one byte and expect 400. Then send valid JSON with other spaces and expect 400 as well: this one shows that you check the bytes and not the parsed object.
