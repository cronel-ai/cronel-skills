# Widget tests

Read in the source of the test library of Flutter 3.50.4.

## The test world differs from a phone

| In a test | So |
|---|---|
| The screen is 800 × 600 | a layout for phones is not what you test; set the size |
| Time stands still until you pump | nothing animates or finishes by itself |
| Every request through `HttpClient` gets the answer 400 | hand the widget a fake client |
| A tap beside the target only prints a warning | the test goes on and fails later, somewhere else |

Set a phone size and put it back:

```dart
tester.view.physicalSize = const Size(1080, 2340);
tester.view.devicePixelRatio = 3;
addTearDown(tester.view.reset);
```

## Choose the right pump

- `pump()` draws one frame. Use it after `setState` or a tap that changes something at once.
- `pump(const Duration(milliseconds: 300))` moves the clock. Use it for an animation whose length you know.
- `pumpAndSettle()` goes on until no frame is planned. With an endless animation, such as a loading spinner, that never happens, and it fails with "pumpAndSettle timed out".

```dart
// Fails while the spinner turns
await tester.tap(find.text('Save'));
await tester.pumpAndSettle();

// Works
await tester.tap(find.text('Save'));
await tester.pump();                                   // the spinner appears
expect(find.byType(CircularProgressIndicator), findsOneWidget);
fakeApi.complete();
await tester.pump();                                   // the answer arrives
expect(find.text('Saved'), findsOneWidget);
```

Do not cure a timeout with a longer timeout. Find out what keeps asking for frames.

## Frequent messages

- **"A Timer is still pending even after the widget tree was disposed"**: the widget started a timer and did not cancel it. Often this is a real leak: cancel it in `dispose()`. Otherwise pump past its end.
- **"No Material widget found"**: put the widget under test into a `MaterialApp` with a `Scaffold`, from the same library as the widget.
- **The test hangs at an `await`**: real file or network work does not finish under the simulated clock. Put it in `await tester.runAsync(() async { … })`, or better, replace it with a fake.

## What to check

Look for what a user sees: text, a label, a role. `find.byType(SomePrivateWidget)` breaks with every tidy-up. Scroll a list with `tester.scrollUntilVisible` before you look for a row far down, because lazy lists build only what is near the screen.

Compare pictures (golden files) only on the system on which they were made. Fonts and edges differ from one operating system to another. If the project keeps them, regenerate them where CI does, with `flutter test --update-goldens`, and look at every changed picture before you accept it.

A plugin has no native side in a widget test. Use the fake the plugin ships, or put your own class around the plugin. What needs the real plugin belongs in `integration_test/`, on a device.
