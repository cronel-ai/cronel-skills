| Claim | Source | Version | Checked |
|---|---|---|---|
| Exact match from the start; order of tools, system, messages; minimum length without an error; price of writing and reading; lifetime; parallel requests; what makes it invalid | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | current | 2026-12-31 |
| The same for the second provider: minimum, writes above the input price, lifetime, key for routing, usage fields | https://developers.openai.com/api/docs/guides/prompt-caching | current | 2026-12-31 |
| The same for the third provider: order of the request, thinking level first, writes to cost more from 2027-01-12 | https://ai.google.dev/gemini-api/docs/caching | current | 2026-12-31 |
| Batches at half the price within 24 hours, results in another order, expired requests | https://platform.claude.com/docs/en/build-with-claude/batch-processing, https://developers.openai.com/api/docs/guides/batch, https://ai.google.dev/gemini-api/docs/batch-api | current | 2026-12-31 |
| Reasoning counts as output; a low limit can end without visible text and still cost | https://developers.openai.com/api/docs/guides/reasoning, https://ai.google.dev/gemini-api/docs/thinking | current | 2026-12-31 |
| Claude: a changed prompt, tool or message can give 400 on models that keep their reasoning | https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks | current | 2026-12-31 |
| GPT: what counts as a change, dropped reasoning, compaction | https://developers.openai.com/api/docs/guides/keep-prefix-unchanged | current | 2026-12-31 |
| Claude: a mark looks back 20 blocks | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | current | 2026-12-31 |
| Tokens differ between models; count with the target model; tool definitions count | https://platform.claude.com/docs/en/build-with-claude/token-counting, https://developers.openai.com/api/docs/guides/token-counting | current | 2026-12-31 |
| Spending and rate limits, waiting time after a refusal | https://platform.claude.com/docs/en/api/rate-limits | current | 2026-12-31 |

The calculation in `references/caching.md` uses 1.25, 2 and 0.1 as an example. These are multipliers seen on 2026-12-31; check them before you rely on them.
