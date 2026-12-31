# Expo Router

Checked with SDK 58. Compare with the `expo-router` version in the project. Before SDK 56 many of these names do not exist.

## Old and new

| Older code | From SDK 58 |
|---|---|
| `import { router } from 'expo-router'` in a component | `const router = useRouter()`. The global one throws before the first render |
| `navigation.navigate('(tabs)', { screen: 'feed' })` | `router.push('/feed')`. `screen` and `params` are now ordinary parameters and lead nowhere |
| A child reads a parameter of its parent | Put the value into the address of the child |
| `<Stack initialRouteName="index">` | `export const unstable_settings = { anchor: 'index' }` in that layout |
| `redirect` or `initialParams` on a `Screen` | `<Redirect href="…" />` in the route file, or `Stack.Protected` |
| `freezeOnBlur` | `activityEnabled` |
| Tabs that appear by themselves | Tabs and drawers show only the screens you declare |

SDK 56 already moved the imports. A codemod does most of it. Commit first, then look at the diff:

```sh
npx expo-codemod sdk-56-expo-router-react-navigation-replace src
```

By hand: `@react-navigation/native` becomes `expo-router/react-navigation`, `/bottom-tabs` becomes `expo-router/js-tabs`, `/stack` becomes `expo-router/js-stack`.

## Back after a link

Someone opens `/orders/42` from a message. Without an anchor there is nothing below that screen, and back leaves the app.

```tsx
// app/orders/_layout.tsx
import { Stack } from 'expo-router';

export const unstable_settings = { anchor: 'index' };

export default function OrdersLayout() {
  return <Stack />;
}
```

- The anchor applies when the app starts with a link. For a jump inside the app, ask for it: `router.push('/orders/42', { withAnchor: true })`.
- The anchor does not choose the first screen of the app. The address does: `/` is `index.tsx`.

## Session

```tsx
<Stack>
  <Stack.Protected guard={isSignedIn}>
    <Stack.Screen name="(app)" />
  </Stack.Protected>
  <Stack.Protected guard={!isSignedIn}>
    <Stack.Screen name="sign-in" />
  </Stack.Protected>
</Stack>
```

- While the stored session is loading, keep the splash screen. Otherwise a signed-in person sees the sign-in screen for a moment.
- A link to a protected route is lost: the app shows the anchor or the first allowed screen. If people should continue where they wanted to go, remember the address, sign in, then open it. Accept only addresses inside your app.

## Tabs

A declared tab with `href: null` has no button, but links still open it. If they must not, protect it.

## Typed routes

Turn on `experiments.typedRoutes` in the app config. It is still marked as beta.

- The types are written by the development server and ignored by git. On a build server run `npx expo customize tsconfig.json` before the type check, or it fails there.
- Give dynamic routes as an object, so that a wrong name is an error:

```tsx
<Link href={{ pathname: '/orders/[id]', params: { id: order.id } }}>Open</Link>
```

- Relative paths are not typed.

`useLocalSearchParams<{ id: string }>()` is a promise you make, not a check. A link can carry `?id=1&id=2`, which gives an array.

## Files

- Every file in `app` is a route. Keep components, hooks and tests elsewhere.
- Groups in brackets such as `(app)` do not appear in the address. Two groups with the same file name inside share one address, so a link cannot say which of them it means.
- `+not-found.tsx` is what an old or mistyped link shows. Give it a way back to the start.
