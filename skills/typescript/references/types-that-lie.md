# Types that lie

Each of these compiles under `strict` and can be wrong when it runs.

**A narrower type does not remove fields.**
```ts
const pub: PublicUser = user;      // fine for the compiler
return Response.json(pub);         // sends user.passwordHash too
```
Extra fields are reported only on an object literal written in place. Build the object field by field, or let a schema strip it. (Zod's `z.object` drops unknown keys on `parse`; other libraries may keep them.)

**An index always "exists".** `const first = rows[0]` has type `Row` even when `rows` is empty. The same goes for `Record<string, T>`: use `Partial<Record<string, T>>` or a `Map`.

**A type guard is trusted, not checked.**
```ts
function isUser(x: unknown): x is User {
  return typeof x === "object";    // compiles; null passes too
}
```
Test every field you will use, and `x !== null`. For a simple check leave the return type out: since 5.5 the compiler works out the guard itself, and `rows.filter(r => r !== undefined)` narrows.

**`as` and `!` hide the missing part.** `{} as Config` has no fields. `user!.id` moves the crash one line down. When a value really cannot be missing, throw with a message that says why:
```ts
const user = users.get(id);
if (!user) throw new Error(`No user ${id} in the loaded page`);
```

**`Object.keys(x)` returns `string[]` on purpose.** The object may carry more keys than its type says. Cast to `keyof T` only for an object that you built in the same file.

**A `Date` does not survive JSON.** A response type with `createdAt: Date` is false: it arrives as a string. Describe what is sent, and convert it at the border. `Map`, `Set`, `undefined` and `bigint` are lost or refused too.

**Large ids lose digits.** A 64-bit id read as `number` changes above 9,007,199,254,740,991, inside `JSON.parse` already. Send such ids as strings.

**Methods are checked less strictly than function fields.**
```ts
interface A { save(x: Dog): void }    // accepts a function that needs a Poodle
interface B { save: (x: Dog) => void } // refuses it
```
Write callbacks as function fields.

**`readonly` stops at the first level**, and another name for the same object can still change it.

**A forgotten `await` is often silent.** `list.forEach(async …)` returns before the work is done, and an error in it is lost. The compiler does not report it; the lint rule `no-floating-promises` reports the common cases. Use `for … of` with `await`, or `Promise.all` over `map`.

**Two strings are the same type.** `transfer(fromId, toId)` accepts them swapped. When mixing them up costs something, pass an object with names, or mark the type:
```ts
type AccountId = string & { readonly __brand: "AccountId" };
```
Create it in one place only, right after the check.

## When the error message is long

Read the last line first; it names the field that does not fit. Then give the two sides a name and compare them in a small file:
```ts
const check: Expected = {} as Actual;
```
Do not add type parameters until the message goes away. If a type needs more than a few lines of conditional types, write the plain version twice.
