# Retrieval in detail

Checked on 2026-12-31. Look up your database's and your embedding model's documentation for the installed version.

## Start simple

If the project has a database, use it. PostgreSQL with full-text search and the `pgvector` extension carries many projects well. A separate vector database is one more system to keep in step with the source.

Without an approximate index the search compares every row and is exact. For some tens of thousands of pieces that is often fast enough. Measure before you add an index.

## Joining keyword and vector results

The scores of the two are not comparable. Use the rank (reciprocal rank fusion):

```sql
with v as (
  select id, row_number() over (order by embedding <=> $1) as r
  from piece where tenant_id = $3 order by embedding <=> $1 limit 50
), k as (
  select id, row_number() over (order by ts_rank_cd(tsv, q) desc) as r
  from piece, websearch_to_tsquery('english', $2) q
  where tenant_id = $3 and tsv @@ q
  order by ts_rank_cd(tsv, q) desc limit 50
)
select id, sum(1.0 / (60 + r)) as score
from (select * from v union all select * from k) both_lists
group by id order by score desc limit 10;
```

Two traps in the keyword half: `websearch_to_tsquery` wants *every* word to match, so a whole question often finds nothing. Send the important words, joined with `or`. And choose the text search language of the documents, or word endings do not match.

## Approximate indexes and filters

- An approximate index trades some hits for speed. Compare its results with the exact ones for your test questions, and write down how many it misses.
- With pgvector, the filter is applied to what the index returns. A narrow filter can leave you with too few rows. From 1.0 (December 2026) an HNSW index keeps scanning until it has enough, up to a limit. On 0.8, turn that on with `set hnsw.iterative_scan = strict_order;`. For narrow filters, index the filter column or split the table by tenant.
- Rows without a vector are not in the index. A failed embedding job makes documents vanish quietly. Count them.

## Embeddings

- Use the same model and version for documents and questions. A new model means computing all vectors again; keep the model's name in a column.
- Some models want a different setting or prefix for a question than for a document. Missing it costs hits and gives no error.
- Compute again only when the text changed. Store a hash.

## When the right passage is not found

Look at a failed question by hand first. Then, in this order:

1. Is the passage in the index at all, and readable?
2. Does it make sense alone? Add the title and heading path. One published test had a model write one or two sentences of context for each piece, before both kinds of indexing. Failed searches fell by about half.
3. Does the question use other words than the text? Let the model rewrite the question, above all in a conversation, where "and for students?" means nothing alone.
4. Is it found, but on place 30? Fetch 50 to 100 and let a reranking model choose the best ten. It costs time; measure it.
5. Is it cut in two? Send the neighbouring pieces too, or the whole section.

Change one of these at a time and run the test questions again.

## What you send

Fewer good passages beat many weak ones. Models use the middle of a long input worst, so put the best passages first or last. Include the date of each document, and say which one wins when two disagree.

## Keeping it fresh

Store the source's id, version and time of change with each piece. When a document changes, replace all of its pieces in one transaction. Compare the list of source ids with the index from time to time: what is gone at the source has to go here too.
