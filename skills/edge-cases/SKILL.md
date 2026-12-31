---
name: edge-cases
description: Picks the few unusual inputs and moments that can really break a change, such as nothing, one, the limit, the same thing twice, a clock change or a failure halfway, and tries them. Use it when code works for the normal example and you want to know what else will reach it.
license: MIT
metadata:
  version: "1.0"
---

# Edge cases

Anyone can list fifty strange inputs. The work is to find the five that this change can meet and would get wrong.

1. **Take them from the code, not from a list.** Go through the change and mark every place where it decides, repeats, cuts, converts, writes or calls something. Each place has its own edges:

   | Place | Try |
   |---|---|
   | a comparison or a limit | the last value inside, the limit, the first value outside |
   | a list or a page | none, one, exactly one full page, one more than that |
   | a number | zero, negative, larger than the type or the column holds |
   | text | empty, only spaces, longer than the field, `é` in both forms, an emoji |
   | a date or a duration | the days on which the clocks change, the end of a month |
   | a lookup | a missing key, the same key twice |
   | a write | the same request twice, two people in the same second, a stop after the first of two steps |
   | a call to something else | slow, an error, a success with nothing in it, an answer after you gave up |

   Details: `references/time.md` for dates, `references/text-and-numbers.md` for text and amounts.
2. **Look at the real data** if you may read it: the longest name, rows with `null`, keys that repeat, the oldest record. It holds cases nobody thinks of. Read counts and lengths, not people's data.
3. **Keep the ones that matter.** Rank by how likely it is in real use and by what it costs: money, lost data, someone seeing what is not theirs. Drop a case when a type, a database constraint or a check at the entrance already makes it impossible. Name that guard, and see that it is there.
4. **Write down what should happen before you run it.** If the requirements do not say, that is a question for the person. Do not take today's behaviour as the answer.
5. **Run each one through the public entrance.** After a failure halfway, run the same thing again and look at what is stored. Half-finished work is found on the second run.
6. **Keep a test** for each case that failed and for each expensive one. The name of the test says the case.

Quiet ones that give no error:

- "All of them match" is true for an empty list.
- `sum` over no rows is `null` in SQL, not zero.
- A page sorted by a column with equal values shows some rows twice and others never.

Report the cases you tried with the result, and the ones you left out with the reason.
