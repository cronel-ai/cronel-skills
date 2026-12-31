# Finding the look

## Where it is written

| Kind of project | Look for |
|---|---|
| Tailwind 4 | `@theme` in a CSS file. There may be no config file at all |
| Tailwind 3 and older | `tailwind.config.*`, under `theme` and `extend` |
| Plain CSS | `:root {` with `--` names, one more block for dark |
| Component library | The call that creates the theme: `createTheme`, `ThemeProvider`, `defineConfig` |
| Copied components | `components/ui/`; they belong to the project, so change them there |
| React Native | `theme.ts`, `colors.ts`, `StyleSheet.create` in shared components |
| iOS | `Assets.xcassets`, extensions of `Color` and `Font` |
| Android | `ui/theme/` with `Color.kt`, `Type.kt`, `Theme.kt` |
| Design tokens | `*.tokens.json`, with values under `$value` |
| Written for agents | `DESIGN.md`: values in YAML, reasons in the text. If the two disagree, the values count. If it disagrees with the running product, say so instead of mixing the two |

Look for a Storybook as well (`*.stories.*`), and for a brand or style guide in the documents.

## What is used most

The theme shows what is possible. Counting shows what the product does:

```bash
grep -rhoE '\b(p|px|py|gap|space-y|rounded|text|font|shadow)-[a-z0-9.]+' src --include='*.tsx' \
  | sort | uniq -c | sort -rn | head -40
grep -rhoE 'var\(--[a-z0-9-]+' src | sort | uniq -c | sort -rn | head -40
grep -rhoE "from ['\"][^'\"]*(components|ui)/[^'\"]+" src | sort | uniq -c | sort -rn | head -30
```

The first lines of each list are the house style. A value that appears once is an accident; do not copy it.

Then see how the shared component is used, not only how it is written: open three places that use `Button` and note which variant stands for the main action.

## What a picture shows and code does not

- How much empty space there is, and how many main buttons per screen. Usually one.
- Whether groups are parted by a line, by space or by a box.
- Where the title and the actions stand, and whether they stay in place while scrolling.
- What a table does on a narrow screen.
- How strong the colour is: on everything, or only on the thing to press.

## Reading numbers

In the console of the browser, on the old and on the new screen:

```js
const look = selector => {
  const s = getComputedStyle(document.querySelector(selector));
  return Object.fromEntries(["fontFamily", "fontSize", "fontWeight", "lineHeight", "color",
    "backgroundColor", "padding", "borderRadius", "boxShadow"].map(k => [k, s[k]]));
};
console.table({ heading: look("main h1"), button: look("main button") });
```

Most differences that feel "somehow wrong" are here: a weight of 600 beside 500, a line height, a grey that is a little too blue.

## Values that slipped in

Search your own change before you finish. Each hit needs a name from the theme or a reason:

```bash
git diff -U0 | grep -E '^\+' | grep -nE '#[0-9a-fA-F]{3,8}\b|rgba?\(|oklch\(|-\[[^]]+\]|[0-9]+px'
```

## Words

Take five buttons, three empty states and three error messages from the product. Note:

- "Save" or "Save changes"; "Delete" or "Remove".
- Capitals: only the first word, or Every Word.
- How it speaks to the reader, and whether it says "we".
- What a thing is called. If the product says "workspace", do not write "project".
- Whether messages end with a full stop.

New texts go where the others are. In a product with several languages that is the message file; see the `translations` skill.

## When the old screens are not good

Follow them anyway, unless you were asked to improve them. One better screen in a different style makes the product look worse. Note the problem and suggest a change for all screens at once. Exceptions are faults that lock people out, such as grey text that cannot be read: do it right in the new screen and say so.
