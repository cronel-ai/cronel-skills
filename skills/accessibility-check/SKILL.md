---
name: accessibility-check
description: Checks a changed screen for keyboard use, screen readers, contrast and text size. Use it when a task changes anything a person sees or presses.
license: MIT
metadata:
  version: "1.1"
---

# Accessibility check

Check the screens the change touches, not the whole product. On a web page, read `references/web.md` before you write or repair an error message, a dialog, a message that appears by itself, or a control of your own.

1. **Keyboard.** Every control can be reached, used and left with the keyboard alone, in the order it is read. The focus is always visible. A dialog takes the focus, keeps it, and gives it back when it closes.
2. **Names.** Every control has a name a screen reader says. An icon without text needs one; a decorative picture is hidden. Use the platform's own controls before you build one: they bring the role and the state with them.
3. **State.** Selected, expanded, busy and wrong are said, not only shown. An error names the field and what to do.
4. **Contrast and colour.** Text has a contrast of at least 4.5:1, large text (18 pt, or 14 pt bold) and the edges of controls 3:1. Colour is never the only sign.
5. **Size and motion.** Text can be made twice as large without anything being cut off. Motion stops when the person asked the system for less of it. What moves by itself for more than five seconds beside other content can be paused, stopped or hidden.

Write a test for each point the project's test tools can check. A clean result from such a tool is not a pass: it cannot tell whether a name makes sense or the order is right. List the points only a person can check, each with the exact step.
