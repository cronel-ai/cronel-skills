# What it can cost

Prices and limits change. Look at the provider's price page on the day, and name the date. What stands here was checked on 31 December 2026.

## Find the part that grows

Ask of each service: what is counted, who can make the number rise, and what happens at the limit? A stranger can cause requests, traffic, picture processing, function time, emails, text messages and calls to a language model. Those need a limit in your own app first: per user, per address, per day.

Calculate three cases for the person: quiet month, expected month, somebody calls the most expensive address in a loop for a night.

## An alert is not a limit

| Provider | What it does |
|---|---|
| AWS Budgets | Sends a message. The numbers are updated up to three times a day, so a night can pass first. It can also run an action, such as taking away rights, if you set that up |
| Google Cloud | An ordinary budget only alerts. For some services there is a "spend cap budget" that stops one service in one project |
| Vercel | A budget can pause production. That has to be switched on, takes some minutes, and storage goes on costing |
| Cloudflare Workers | A spending limit rejects new calls. It counts for the whole account, so a test Worker can switch off production. It does not cover KV, R2 or Durable Objects |

Whether the app should go down at the limit or cost more is the person's decision. Ask it plainly: "At 50 a month, stop or go on?" They set it up, because it concerns their money.

## What costs while nobody visits

- **AWS NAT gateway:** charged by the hour and by the gigabyte (0.045 dollars each in the documentation's example, that is about 33 dollars a month before any traffic). A small app often does not need one. For S3 and DynamoDB, a gateway endpoint avoids the way through it.
- **Public IPv4 addresses on AWS:** 0.005 dollars an hour each, used or not.
- **CloudWatch logs** are kept for ever unless you set a time.
- Databases, load balancers and disks that a trial left behind. A stopped machine still has its disk.
- Preview environments with a database of their own.

After every trial, list what was made and ask whether it can go. Delete nothing without a yes (`safe-commands` skill).

## Choose small

- One host that runs the app and its database is easier to understand and to pay for than five services. Take more when a number shows that you need it.
- Compare at your own numbers. Paying per request is cheap when little happens and expensive under steady load; a small fixed server is the other way round.
- Free plans: look for sleeping apps, databases that get paused or deleted when unused, missing backups, and whether commercial use is allowed.
- Do not sign a one-year commitment before there are three months of real numbers.

## After the start

Look at the bill after two days, after a week, and after the first full month. Compare with the calculation. A difference you cannot explain is a bug until you have found it.

Give everything a label with the project and the environment, so that the bill can be split.
