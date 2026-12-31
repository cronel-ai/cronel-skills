# What breaks whom

"Answer" is anything you send to others: a response, an event, a file. "Request" is anything they send to you.

| Change | In an answer | In a request |
|---|---|---|
| Add an optional field | Safe if readers ignore what they do not know | Safe |
| Add a required field | Safe, as above | Breaks |
| Remove a field | Breaks whoever reads it | Safe if you ignore it, breaks if you reject it |
| Required becomes optional, or may be `null` | Breaks | Safe |
| Optional becomes required | Safe | Breaks |
| Add a value to a fixed list | Breaks readers that know only the old values | Safe |
| Remove a value from a fixed list | Safe | Breaks |
| A larger limit or a longer text | May break storage and layout | Safe |
| A smaller limit | Safe | Breaks |
| Another type, for example a number that becomes text | Breaks | Breaks, unless you accept both |

No tool sees these, so look for them yourself: another unit or time zone, another default, another order of a list, another error code for the same case, a smaller page, a slower answer, a field that is now sometimes empty.

## Tools

- **OpenAPI:** `oasdiff breaking --fail-on ERR origin/main:openapi.yaml openapi.yaml`. It knows the direction. A new value in a response list counts as breaking unless the list is marked as open with `x-extensible-enum`. The file has to match the server: generate it from the code, or test the server's answers against it.
- **Protobuf:** `buf breaking --against '.git#branch=main'`. The rule set `FILE` is the default and the strictest. `WIRE_JSON` is the least you want when anything speaks JSON. `WIRE` covers the binary form only.
- Compare with the last **released** version. The main branch may already hold the change that breaks.

## Protobuf: binary and JSON are two contracts

- Never use a field number again. When you remove a field, reserve its number and its name.
- In the binary form, unknown fields are skipped and names do not matter. A rename is safe.
- In the JSON form, names are part of the message, and the standard parsers reject unknown fields. A rename and a removal break. A new field breaks a reader that is older than the sender.
- A new enum value is safe to transport, but not for code that handles a closed list.

## Events: who goes first

Messages stay in the log, so a new reader meets old messages and an old reader meets new ones.

| Mode in the schema registry | It promises | Upgrade first |
|---|---|---|
| `BACKWARD` (default) | The new schema reads old data | The readers |
| `FORWARD` | The old schema reads new data | The senders |
| `FULL` | Both | Any order |

Without `_TRANSITIVE`, only the last version is compared. If somebody can replay the log from the beginning, you need the transitive form.

## Pact, briefly

- Test the class that makes the call, not the screen above it.
- Name the state by its meaning ("an order that is already paid") and set it up on the sender's side.
- Switch on pending pacts for the sender. Otherwise a new wish of a reader breaks the sender's build.
