# Component tests

Checked with `@testing-library/react-native` 14.2, React Native 0.89 and Expo SDK 58. In a project with version 13 or older, keep its style.

## Set-up

| Project | Preset | Note |
|---|---|---|
| Expo | `jest-expo` | Install with `npx expo install`, so that the version fits the SDK |
| React Native 0.85 and newer | `@react-native/jest-preset` | An own package since 0.85. The old `react-native` preset is gone |

Version 14 needs React 19, React Native 0.78 and Node 22.13 or newer. It uses the package `test-renderer`. `react-test-renderer` is deprecated: remove it when nothing else needs it. The minor version of `test-renderer` belongs to a minor version of React, so read its peer dependencies before you install.

"Unexpected token" or "Cannot use import statement" in a file under `node_modules` means that a library ships untranslated code. Add that package to `transformIgnorePatterns`. Do not switch the transform off.

## A test

```tsx
import { render, screen, userEvent } from '@testing-library/react-native';

test('shows an error when the code is wrong', async () => {
  const user = userEvent.setup();
  await render(<CodeScreen verify={async () => ({ ok: false })} />);

  await user.type(screen.getByLabelText('Code'), '0000');
  await user.press(screen.getByRole('button', { name: 'Continue' }));

  expect(await screen.findByText('That code is not right.')).toBeOnTheScreen();
});
```

- Prefer `userEvent` to `fireEvent`. `fireEvent` calls a handler further up the tree when the element itself has none, so a test can pass although a real tap would do nothing.
- `findBy…` waits. `getBy…` does not. Use `queryBy…` only to check that something is absent.
- Wrap the component in the providers it needs with one helper for the whole project. Create a new store and a new query client for every test and turn retries off.

## Moving from 13 to 14

1. Add `await` to every call named in step 2 of the skill. Look at your own helpers first: a `renderWithProviders` has to return the promise.
2. `UNSAFE_…` queries, `update`, `getQueriesForElement` and the `concurrentRoot` option are gone. Use `rerender` and role queries.
3. Text outside `<Text>` now throws, as it does in the app. That is a real fault. Fix the component.
4. When everything passes, turn on the new event system. The old one will go away in version 15:

```ts
// jest setup file
import { configure } from '@testing-library/react-native';
configure({ eventSystem: 'modern' });
```

## Time

With fake timers, turn them on before you render and put them back afterwards. A test that hangs with fake timers is usually waiting for a real network call or a promise that nobody replaced.

## Expo Router

Test files do not belong in the `app` folder: every file there becomes a route. Since SDK 58 the helpers are asynchronous:

```tsx
import { renderRouter, screen, testRouter } from 'expo-router/testing-library';

test('opens a product', async () => {
  await renderRouter({ index: Home, 'product/[id]': Product });
  await testRouter.push('/product/7');
  expect(screen).toHavePathname('/product/7');
});
```

## Reanimated

Do not test every frame. Check the state before and after the animation, and look at the movement on a device.
