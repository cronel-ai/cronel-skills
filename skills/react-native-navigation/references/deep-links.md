# Links into the app

There are two kinds. `example://orders/42` works only when the app is installed, and another app can claim the same scheme; which of them opens is then undefined. `https://example.com/orders/42` opens the app when the domain vouches for it and the website otherwise. Use the second kind for everything you send to people, and never put a secret into the first kind.

## Connect the paths

React Navigation:

```ts
const linking = {
  prefixes: ['example://', 'https://example.com'],
  config: {
    screens: {
      OrdersTab: {
        initialRouteName: 'Orders',   // gives back a place to go
        screens: { Orders: 'orders', Order: 'orders/:id' },
      },
      NotFound: '*',
    },
  },
};
```

The screen named by `initialRouteName` gets no parameters from the link. It has to work without any.

Expo Router builds the paths from the files. To change addresses that come from outside (old website paths, links of another service), use `app/+native-intent.tsx` with `redirectSystemPath({ path, initial })`. It runs before the app is ready: no session, no hooks, and it must not throw. Catch everything and return a safe path.

## iOS

- The file `https://example.com/.well-known/apple-app-site-association` has no extension, is served over HTTPS and must not redirect.
- Apple's servers fetch it, not the phone. A change can take a day to arrive there. While testing on a development build, use `applinks:example.com?mode=developer`.
- With the scene life cycle, which Xcode 27 demands, links reach the `SceneDelegate` instead of the `AppDelegate`. There are three ways in, and all three need forwarding to `RCTLinkingManager`: the connection options (app was closed), `openURLContexts` (scheme, app open) and `continue userActivity` (https, app open). If links work only while the app is open, the first one is missing.

## Android

- The intent filter needs `android:autoVerify="true"`, and `https://example.com/.well-known/assetlinks.json` has to contain the SHA-256 of the key that signs what people install. With Play App Signing that is Google's key from the Play Console, not your upload key. This is why links work in your own build and not from the store.
- Ask the phone what it thinks:

```sh
adb shell pm verify-app-links --re-verify com.example.app
adb shell pm get-app-links com.example.app      # look for "verified"
```

## Test

```sh
xcrun simctl openurl booted "https://example.com/orders/42"
adb shell am start -W -a android.intent.action.VIEW -d "https://example.com/orders/42" com.example.app
```

Naming the package in the second command skips the verification. Leave the package out to see whether the app is really chosen.

Try each link in six states: app closed, in the background, already on that screen; each signed in and signed out. Add these addresses: an id that does not exist, an id of somebody else, a missing id, a path with an encoded sign such as `%2F`.

On iOS, tap a link in Notes. Holding it shows whether the app is offered. An address typed into the browser never opens the app, and neither does a link on a page of the same domain.

## Push messages

A push that opens a screen is a link too. Send a path in the data and use the same code. Handle the push that started the app separately from one that arrives while it runs, and make sure that each is handled once.
