---
name: plan-interview
description: Questions the person about a plan or an idea, round by round, until no important decision is left to a guess, and then stops. Use it when somebody wants to be questioned about a plan, has an idea that is still vague, or asks what they have not thought of, before anything is written down or built.
license: MIT
metadata:
  version: "1.0"
---

# Plan interview

The facts are yours to find. The decisions belong to the person, and many of them have never been said aloud. Get those before code makes them expensive.

For one unclear point in a request, the `clarify-request` skill is enough. When everything is decided and only has to be written down, use the `write-spec` skill.

1. **Read first:** the plan, the code it touches, earlier decisions. What can be read or tried is not a question.
2. **List what the plan leaves open.** Look at: who needs it and what they do today, how success shows, what stays out, who may do what, data that already exists, what happens when it fails, what cannot be taken back, what it may cost. Cross out every point where all answers lead to the same work.
3. **Put the deciding ones first.** Do not ask what the export looks like while it is open whether there will be one.
4. **Ask in rounds** of three to five questions that do not depend on each other. If the person likes one at a time better, do that. Give each question its choices, your suggestion and the reason.
   - Wrong: "How should failed payments be handled?"
   - Right: "When a renewal cannot be paid, do we block at once or after seven days? I would take seven: a card that ran out is not a wish to leave. It needs one more e-mail."
5. **Work with the answers.** Say in one line what each settles. If it contradicts an earlier one, say so at once. If it names a solution, ask once what it is for. "I don't know" is an answer too: take your suggestion and mark it as an assumption.
6. **Keep the result outside the chat,** in the plan itself or where the project keeps its plans: decisions with their reason, assumptions, what stays out. A long conversation can be shortened, and then details from its beginning are lost.
7. **Stop** at the first of these:
   - nothing that is still open would change what gets built;
   - the last round brought only answers you had expected;
   - three rounds are over, or the person has had enough. Name what is open, and let them choose between one more round and starting with your assumptions.

If nobody is there to answer, do not answer for them. Leave the list with your suggestions, the deciding questions first.

An answer to the last question is not permission to build. Show the result and wait for a yes.

Done when the person has agreed to the written decisions, and every assumption is marked as one.
