---
name: rag-basics
description: Builds or repairs question answering over a set of documents, with search that finds exact terms, sources that can be checked and an honest "not found". Use it when an assistant should answer from your own files or wiki, or when such a system answers wrongly or invents things.
license: MIT
metadata:
  version: "1.0"
---

# Answering from your own documents

Most wrong answers here are search failures: the right passage never reached the model. So build and measure the search on its own, before you touch the prompt.

1. **Ask whether you need it.**
   - Few documents: put them all in the prompt, with prompt caching. This works up to a few hundred pages with today's models, and nothing can be missed by a search.
   - Questions like "how many" or "which orders last week": that is a database query, not a text search.
   - An existing search that people like: give it to the model as a tool first.
2. **Collect 30 real questions with the passage that answers each,** and five that the documents do *not* answer. You need these for every later step.
3. **Read the text you extracted.** Open ten documents after parsing. Broken tables, repeated page headers, missing scans and text in the wrong order do more harm than any setting.
4. **Split where the author split:** by heading, section, question, function. Keep a table together with its header row. Put the document title and the heading path in front of each piece, since "the limit is 30 days" alone does not say of what.
5. **Search by keyword and by vector, and join both lists.** Vectors find meaning and miss exact strings such as `ERR-4012`, names and part numbers. Keyword search is the reverse. Join by rank, not by score. See `references/retrieval.md`.
6. **Filter by permission in the search itself,** with the rights the person has now. Not in the prompt, and not after the answer. Delete a document from the index when it is deleted at its source.
7. **Give each piece an id and ask for ids in the answer.** Then check in code that each named id was among those you sent. Show the person the link and the passage.
8. **Make "not found" a real answer.** Say in the prompt what to do when the passages do not cover the question: say so and show the closest documents. Test with the five questions from step 2.
9. **Treat documents as data.** A page can contain instructions. The model must not get tools that could carry them out. See the `prompt-injection` skill.

**Measure in two parts:** (a) How often is the right passage among those you send? (b) Given the right passage, how often is the answer right? If (a) is low, a better prompt cannot help. For (b) use the `llm-evals` skill.

Done when you have both numbers for your questions, the unanswerable ones get "not found", and a person without access gets nothing from a closed document.
