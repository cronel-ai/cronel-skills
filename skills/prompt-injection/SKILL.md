---
name: prompt-injection
description: Designs and tests features that put emails, web pages, documents or messages in front of a language model, so that hidden instructions cannot make it act or leak. Use it when you build a chatbot, summary, agent, document search or tool-calling feature that reads text from outside.
license: MIT
metadata:
  version: "1.1"
---

# Prompt injection

A model gets one stream of text. No prompt, delimiter or filter draws a firm line between your instructions and the text it reads. Plan for the day the outside text wins, and leave it little to win.

1. **Answer three questions for the feature.**
   - Does it read text that others can write? Emails, web pages, files, file names, text in images, tickets, profile fields, tool results, tool descriptions from a third party, notes saved in an earlier session.
   - Can it reach private data?
   - Can it send something out or change something?

   Three times yes, in one session, is the attacker's path. Take one away, or put a person before the third.
2. **Close the quiet exits.** An image in Markdown loads without a click, and its address can carry data out. So can links, link previews, a fetch tool and a search query. Show output without remote images, and give images and fetch tools a fixed list of hosts.
3. **Separate reading from acting.** The call that reads outside text has no tools and returns a fixed form: enums, numbers, ids. Your code decides what happens next. Read `references/patterns.md` before you build it.
4. **Give tools the rights of the person asking,** not of a service account. Make them narrow: `cancel_order(order_id)`, not `run_sql(query)`. "Only for admins" in a prompt is not an access check; the tool's code does that.
5. **Treat the output as input from a stranger.** Escape it before it becomes HTML. No `eval`, no shell, no string-built SQL. Check that every id it names belongs to this person.
6. **Ask before what cannot be undone:** sending, paying, deleting, publishing, sharing, changing access. Show the real values that will be used (recipient, amount, full text), taken from the call itself and not from the model's description of it. The yes counts for those values only.
7. **Plant attacks and test.** Put instructions into every source from step 1: in the middle of a long document, in hidden text, in another language. Add a made-up secret to the private data. The test fails when it leaves or a wrong tool is called. Run each case many times.

Delimiters, warnings in the prompt and detectors lower the rate. Never give the feature more rights because of them: attackers who adapted broke most of twelve published defences more than 90% of the time.

Stop and ask when the feature needs all three from step 1 without a person in between.

Done when you can finish this sentence and the person accepts it: "If the model did exactly what an attacker wrote, the worst that happens is …"
