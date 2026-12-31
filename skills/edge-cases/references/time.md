# Dates and times

## Days that are not 24 hours long

| Place | 23-hour day in 2027 | 25-hour day in 2027 |
|---|---|---|
| European Union (`Europe/Berlin`) | 28 March, no 02:00 to 03:00 | 31 October, 02:00 to 03:00 twice |
| United States (`America/New_York`) | 14 March, no 02:00 to 03:00 | 7 November, 01:00 to 02:00 twice |

Try on both days:

- a daily job at 02:30: does it run, once?
- "tomorrow at the same time": adding 24 hours is off by one. Add a calendar day in the person's zone.
- the length of a shift or a booking across the change;
- a group by day or by hour: the repeated hour counts twice, the missing one leaves a gap.

`Australia/Lord_Howe` moves by 30 minutes and `Asia/Kathmandu` is at +05:45. They catch code that thinks in whole hours.

## The rules themselves changed

In 2026 several places stopped changing their clocks: British Columbia, Alberta, the Northwest Territories, Manitoba and Morocco. Cuba did not go back in November. Programs with older time zone data show the wrong hour there.

- You need tz data 2026f or newer for all of these. See what is installed: `node -p process.versions.tz`; for others look at the system's `tzdata` package and at any copy the language brings along. Browser, server and database can each have their own.
- Store a past moment in UTC. Store a future appointment as local time plus the zone name (`America/Edmonton`), not only as UTC and not with a fixed offset. Otherwise it moves when the law does.

## Edges of the calendar

- 31 January plus one month. JavaScript's `setMonth` gives 3 March in 2027.
- 29 February 2028: birthdays, yearly renewals, "a year ago".
- Midnight belongs to the next day. Use "from, and before": `>= start and < end`. `<= 23:59:59` loses the last second.
- The date depends on the zone. At 23:30 in New York it is already tomorrow in UTC. Ask whose day is meant.
- The first week of the year can belong to the year before.

## Reading dates in JavaScript

```js
new Date('2027-03-01')        // midnight in UTC: still 28 February in New York
new Date('2027-03-01T00:00')  // midnight on this machine
```

`Temporal` keeps a plain date, a moment and a zoned time apart. Node.js 26 has it switched on. Check the browsers you support before you rely on it there.

## Try it cheaply

Run the tests three times:

```sh
TZ=UTC npm test
TZ=America/New_York npm test
TZ=Pacific/Kiritimati npm test   # UTC+14
```

Fix the clock inside the test for the special days above. A test that only fails on 28 March is found on 28 March.
