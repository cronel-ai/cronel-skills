---
name: match-the-design
description: Finds the colours, spacing, type, components and tone that a product already uses, builds the new screen from them and compares it side by side with an existing one. Use it when you add or change a page, dialog, card or component in a product that has a look, or when a screen looks generic or out of place.
license: MIT
metadata:
  version: "1.0"
---

# Match the design

The design is already decided; it is in the code. A new screen should look as if the same people had made it.

1. **Find where the look is written down:** a design guide in the project, the theme or token file, the folder with shared components. Searches for each kind of project: `references/find-the-look.md`.
2. **Pick two neighbours.** The existing screens closest to yours: a list for a list, a form for a form. Run the product and look at them; reading the code is not enough. Prefer recently changed screens. If they disagree, follow the newer one and say so.
3. **Write down what you will reuse, before the first line of code:** page width and margins, heading size, space between groups, corners, border or shadow, buttons and where they stand, icons, date format, how the texts speak.
4. **Build in this order:** a component that exists; a new variant of it; something new only when neither fits, and then name it to the person.
   ```tsx
   <div className="rounded-2xl bg-white p-6 shadow-lg">   // invented here
   <Card>                                                  // the product's own
   ```
   Take values by name, not by number: `var(--space-4)`, not `15px`. Add no font, icon set or component library.
5. **Take out what the product does not do.** These come from habit, not from this product: a gradient, purple as accent, everything in a card with a shadow, emoji as icons, a huge centred heading in a work tool, a line under the title that repeats it, three equal boxes in a row, things that fly in. Keep one only if a neighbour has it.
6. **Compare pictures.** Take the new screen and a neighbour at the same width, in light and dark, and put them side by side. Go through your list from step 3. When your eye is not sure, read the numbers from the browser.
7. **Fix or explain every difference.**

For the states of the screen use the `screen-states` skill; for whether everyone can use it, the `accessibility-check` skill.

If there is no design yet, ask for one product whose look the person likes. Then decide one accent colour, one font, one row of spacing steps and one corner size, put them in one file, and only then build.

When the person asks for a new look, this skill does not apply. Do what they ask, and say which existing screens will now look different.

Done when each colour, size and component in your change comes from the product or stands on a short list of new things with a reason, and you have compared the two pictures.
