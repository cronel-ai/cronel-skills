# Languages

## Plural forms

| Language | Forms that need a text |
|---|---|
| Japanese, Chinese, Korean, Vietnamese, Thai | `other` |
| English, German, Dutch, Swedish, Turkish | `one`, `other` |
| French, Spanish, Italian, Portuguese | `one`, `many`, `other` |
| Russian, Ukrainian, Polish | `one`, `few`, `many`, `other` |
| Arabic, Welsh | `zero`, `one`, `two`, `few`, `many`, `other` |

Ask the machine instead of guessing: `new Intl.PluralRules("pl").resolvedOptions().pluralCategories`.

- `one` is a name, not the number 1. In Russian it also covers 21 and 31; in French also 0 and 1.5. So never write the digit into the `one` text: "You have a file" is wrong for 21.
- **A special text for 0 depends on the library.** In ICU messages write `=0`; there `zero` works only in languages that have it, and in English 0 is `other`. In i18next the key ending `_zero` wins for 0 in every language, and `=0` means nothing.
- i18next picks a form only when the number is passed as `count`. Before 27.1 a missing `_many` did not fall back to `_other`, so a million files in French showed the wrong text.
- Turkish keeps the noun in the singular after a number: "3 dosya", not "3 dosyalar". Both forms are often the same text.
- Places (1st, 2nd, 3rd) have their own rules: `type: "ordinal"` or `selectordinal`.

## Upper and lower case

| Code | Result | Trouble |
|---|---|---|
| `"istanbul".toUpperCase()` | `ISTANBUL` | Turkish needs `İSTANBUL` |
| `"TITLE".toLocaleLowerCase("tr")` | `tıtle` | Breaks a comparison with `title` |
| `"İ".toLowerCase().length` | 2 | One letter becomes two characters |
| `"straße".toUpperCase()` | `STRASSE` | Longer, and there is no way back |

- For people: `toLocaleUpperCase(locale)`. Better, write the text as it should appear.
- For keys, codes, file names and emails: the form without a locale. In JavaScript that is `toLowerCase()`. **In Java and C# `toLowerCase()` and `ToLower()` follow the computer's language**, so `"TITLE"` breaks on a Turkish machine. Use `toLowerCase(Locale.ROOT)` and `ToLowerInvariant()`.
- CSS `text-transform: uppercase` follows the `lang` attribute. With `<html lang="en">` a Turkish button gets the wrong I.
- Do not lower-case a word to fit it into a sentence. In German, "Datei" keeps its capital.
- A search field should find "Istanbul", "İstanbul" and "ıstanbul". Decide this once, on the server.

## Sorting and cutting

- `sort()` puts Ä and Ç after Z. Use `new Intl.Collator(locale).compare`.
- `"text".length` and `slice` can cut an emoji or a letter in two. Count what people see with `Intl.Segmenter`.
- Join lists with `Intl.ListFormat`: "a, b, and c", in Turkish "a, b ve c".

## Numbers, money and dates

The same values:

| Locale | Number | Percent | Money | Date |
|---|---|---|---|---|
| en-US | 1,234.5 | 25% | €1,234.50 | Dec 31, 2026 |
| de | 1.234,5 | 25 % | 1.234,50 € | 31.12.2026 |
| tr | 1.234,5 | %25 | €1.234,50 | 31 Ara 2026 |
| fr | 1 234,5 | 25 % | 1 234,50 € | 31 déc. 2026 |

- Never add `%` or a currency sign by hand.
- The yen has no decimals, the Kuwaiti dinar has three. Do not divide every amount by 100.
- Reading a typed number is harder than writing one: "1.234" is a thousand in German and about one in English. Ask in a field that shows the expected form.
- `new Date("2026-12-31")` is midnight in UTC and shows as 30 December in New York. A birthday or a due date has no time zone. Use `Temporal.PlainDate.from("2026-12-31").toLocaleString(locale)` where every supported browser and the server have it (browsers since December 2026, Safari last with 27.3). Otherwise keep it as text and format it with `timeZone: "UTC"`.
- The result may contain special spaces (U+202F, U+00A0) and changes with the version of the runtime. A test must not compare it with a typed text.
- The server and the browser may choose different locales and zones. Pass both, or the page flickers and React reports a mismatch.
- Thai and Persian locales use another calendar by default. If the year must be 2026, ask for `calendar: "gregory"`.
- The first day of the week differs. Read it from the locale or from the date library.
