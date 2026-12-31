---
name: translations
description: Prepares an interface for several languages with whole sentences as messages, real plural rules, numbers, dates and money by locale, safe upper and lower case and layouts that survive long words and right-to-left text. Use it when you add text to a translated app, add a language, or see wrong plurals, dates or letters like İ and ß.
license: MIT
metadata:
  version: "1.1"
---

# Translations

English hides the problems: short words, two number forms, no cases, one direction.

1. **Look first:** which library, where the files are, which language is the source, who translates and with which tool. Follow the key names in use. Add new texts the way the project does.
2. **One message is one whole sentence.**
   ```js
   t("you_have") + " " + n + " " + t("files")          // wrong: fixes the English word order
   t("files.count", { count: n })                        // right
   ```
   The same goes for a sentence with a link inside, and for `"Delete " + type`: the noun may change its form.
3. **Do not share a key because the English is the same.** "Open" the button and "Open" the state are two words elsewhere. Add a note for the translator: where it stands, what fills the placeholder, how long it may be.
4. **Let the library choose the plural.** Never `count === 1 ? … : …`. A language has from one to six forms:
   ```
   {count, plural, =0 {No files} one {# file} other {# files}}      ICU messages
   "files_zero", "files_one", "files_other"                         i18next: one key per form
   ```
   Use the form that is in the files already. Before you write plurals or dates, read `references/languages.md`.
5. **Format with `Intl` or the library, always with a locale you pass in.** The currency comes from the data, never from the locale: 10 USD shown to a German is still 10 USD. Name the time zone as well.
6. **Never change case on translated text or without a locale.** Turkish has two letters i. German nouns stay capitalised in the middle of a sentence. Details are in the same file.
7. **Give the text room.** A label of up to ten letters may grow to three times its length. Right-to-left and layout: `references/layout.md`.
8. **Say who translated it.** You may draft. Mark drafts, and tell the person that legal, medical, payment and security texts need a human who speaks the language. Do not overwrite a text that a person has edited.

Keep placeholders, markup and product names exactly as they are. Choose the formal or informal "you" once per language, from the texts already there.

Check it:

- Compare keys and placeholders between all files with a script.
- Look at the screens in the longest language, in a right-to-left one if offered, and with 0, 1, 2, 5 and 21 items.
- Search your change for text outside the message files: alerts, placeholders, `aria-label`, page titles, emails, server errors.

Done when no key is missing, no sentence is glued together, and you have named the texts that still need a human.
