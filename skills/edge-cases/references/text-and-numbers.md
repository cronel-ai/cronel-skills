# Text and numbers

## One character has several lengths

The emoji of a family of three (woman, woman, girl) is one character to a reader:

| Counted in | Length | Who counts like this |
|---|---|---|
| what a person sees | 1 | `Intl.Segmenter` |
| code points | 5 | Python `len`, PostgreSQL `varchar(n)` |
| UTF-16 units | 8 | JavaScript `.length`, the `maxlength` attribute |
| UTF-8 bytes | 18 | files, network limits, many columns and headers |

So the form, the server and the column can disagree about "at most 50". Try a value that is exactly at the limit and made of emoji. Cutting text with `slice` can leave half a character behind.

## The same text that is not equal

- `é` can be one code point or `e` plus an accent. They look the same and compare as different. File names and pasted text often bring the second form. Normalise to NFC where text comes in, and before you compare or check for duplicates.
- Lower case can change the length: `'İ'.toLowerCase()` has length 2 in JavaScript. `'ß'.toUpperCase()` is `SS`. In Turkish, `I` and `i` are not a pair. Do not use lower case to compare names of settings, file types or codes with the user's locale.
- Spaces: a non-breaking space from a web page, a line break at the end of a pasted code.
- PostgreSQL text cannot hold the character with code zero. The insert fails.

## Names and files

- Names with an apostrophe, a hyphen, one letter, no family name, or longer than the design.
- File names with spaces, `#`, `%`, a leading dash, or that differ only in upper and lower case. The usual file systems of macOS and Windows treat those as one file, Linux does not.
- Text written from right to left next to a number.

## Numbers

- JavaScript is exact for whole numbers up to 9,007,199,254,740,991. A larger id that arrives as a JSON number is changed without a word. Send it as text.
- `0.1 + 0.2` is not `0.3`, and `(1.005).toFixed(2)` is `1.00`. Count money in the smallest unit. Some currencies have no decimals, some have three.
- Split 10.00 into three parts and add them up again.
- PostgreSQL `integer` ends at 2,147,483,647. Counters, ids and milliseconds get there.
- What the reader does with `''`, `' '`, `'1,5'`, `'1e3'`, `'-0'` and `'12abc'`. JavaScript: `Number('')` is `0`, `parseInt('12abc')` is `12`.
- A percentage of nothing: dividing by a count of zero gives `NaN` or an error.
- `Math.max()` of an empty list is `-Infinity`; Python's `max([])` raises an error.

## Large amounts

Try the size you expect in two years, once. Look at memory, at the number of queries, and at whether the whole list is held at the same time.
