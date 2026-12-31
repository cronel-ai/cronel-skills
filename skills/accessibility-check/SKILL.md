---
name: accessibility-check
description: Checks a changed screen for keyboard use, screen readers, contrast and text size. Use it when a task changes anything a person sees or presses.
license: MIT
metadata:
  version: "1.0"
---

# Accessibility check

Check the screens the change touches, not the whole product.

1. **Keyboard.** Every control can be reached, used and left with the keyboard alone, in the order it is read. The focus is always visible. A dialog takes the focus, keeps it, and gives it back when it closes.
2. **Names.** Every control has a name a screen reader says. An icon without text needs one; a decorative picture is hidden. Use the platform's own controls before you build one: they bring the role and the state with them.
3. **State.** Selected, expanded, busy and wrong are said, not only shown. An error names the field and what to do.
4. **Contrast and colour.** Text has a contrast of at least 4.5:1, large text and the edges of controls 3:1. Colour is never the only sign.
5. **Size and motion.** Text can be made twice as large without anything being cut off. Motion stops when the person asked the system for less of it.

Write a test for each point the project's test tools can check. List the ones only a person can check, each with the exact step.
