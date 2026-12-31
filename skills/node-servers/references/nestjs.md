# NestJS

Newest: 12.8. Version 12 came in August 2026. Coming from 10 or older, go to 11 first.

## Validation that looks active and is not

`ValidationPipe` checks only what is a class while the program runs. All of these pass everything:

```ts
import type { CreateUserDto } from "./dto";       // the type is gone at run time
create(@Body() body: CreateUserInterface) {}      // so is an interface
createMany(@Body() users: CreateUserDto[]) {}     // the elements are not checked
```

- Import the class normally. For a list use `new ParseArrayPipe({ items: CreateUserDto })`.
- Nested objects need `@ValidateNested()` and `@Type(() => Address)`.
- Without `whitelist: true`, fields that the class does not know go through to your code. `forbidNonWhitelisted: true` refuses them.
- `@IsOptional()` lets `null` through as well as a missing field. So does `PartialType()`.
- In 12, `@Body({ schema })` only attaches the schema. It is checked when `StandardSchemaValidationPipe` is registered.

Send one wrong body to each new route. It is the quickest proof.

## Where a guard or filter counts

- `useGlobalGuards()`, `useGlobalPipes()` and `useGlobalFilters()` in `main.ts` cannot inject anything. Tests that build the app from the module do not have them either, unless the test sets them. Register `APP_GUARD`, `APP_PIPE` or `APP_FILTER` in a module.
- In a hybrid app, no global guard, pipe or filter reaches the connected microservices, not even with `APP_GUARD`, unless you connect them with `{ inheritAppConfig: true }`.
- Order: middleware, guards, interceptors, pipes, handler. A guard therefore sees the body before it is checked.
- An error in middleware reaches only global filters.
- A provider with `Scope.REQUEST` makes everything that uses it request-scoped too. Passport strategies and cron controllers must not depend on one.

## From 11 to 12

- `nest upgrade --dry-run` shows the plan; without the flag it also does the mechanical part. Read the notes that it prints.
- The packages are ES modules only. A CommonJS app may stay as it is on Node 20.19 or 22.12 and later. On AWS Lambda set `NODE_OPTIONS=--experimental-require-module`.
- Jest can load version 12 only on Node 24.9 or later (`ERR_REQUIRE_ASYNC_MODULE`). Otherwise use a newer Node for the tests, or Vitest.
- In a CommonJS app, `err instanceof AxiosError` is false for errors from `HttpService`. Use `axios.isAxiosError(err)`. Global `axios.defaults` and interceptors do not reach it either.
- `subscriptions-transport-ws` is gone; use `graphql-ws`.

## Running it

- **Shutdown hooks are off** until `app.enableShutdownHooks()`. Without it, `SIGTERM` ends the process and `onModuleDestroy` never runs.
- An open event stream keeps `app.close()` waiting. End the streams yourself, or set `forceCloseConnections: true`, which also cuts requests that still run.
- **Raw body for webhooks:** `NestFactory.create(AppModule, { rawBody: true })`, then `req.rawBody`. It does not work with `bodyParser: false`.
- **Body limit** with Express is 100 kB: `app.useBodyParser("json", { limit: "1mb" })`.
- For proxy settings and errors read the part about the adapter below NestJS in `references/express-and-fastify.md`.
