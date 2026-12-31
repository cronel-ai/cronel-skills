# App Store

Checked on 31 December 2026. Look at Apple's page of upcoming requirements before you rely on a date.

## Dates

| From | What |
|---|---|
| 28 April 2026 | Built with Xcode 26 and the iOS 26 SDK or newer |
| 9 September 2026 | Minimum iOS version of the app is 13 or higher |
| April 2027 | iOS 27 SDK, minimum iOS version 15; screenshots for iPhone Duo when the app uses the iOS 27.1 SDK |

Built with Xcode 27 and the iOS 27 SDK:

- A UIKit app without the scene life cycle does not start. Open the installed build before you upload it.
- An app without a launch screen is refused. The `Info.plist` of the finished build needs `UILaunchScreen`, `UILaunchStoryboardName`, `UILaunchScreens` or `UILaunchStoryboards`.

## Why versions are refused

Over 40 percent of open problems are about completeness (guideline 2.1). Check these first:

| Guideline | Check |
|---|---|
| 2.1 | No crash, no placeholder text, no dead button. A test account that works, the server is running. Purchases are ready and the reviewer can find them |
| 2.3 | Screenshots show the app in use, not only a title picture. No other platform is mentioned. Describe hidden or new features in the review notes |
| 3.1.1 | Digital goods inside the app use in-app purchase. The exceptions differ by country; read the current text |
| 4.8 | If people sign in with an account from another service, offer an equal choice that asks for little data and can hide the email address |
| 5.1.1 | Someone who can create an account can delete it in the app. No sign-in for functions that need none. Where possible, there is another way when a permission is refused |
| 5.1.2 | Say it and ask first before personal data goes to third parties. AI services are named explicitly |

Permission texts name the feature and give an example. "Needs access to the camera" gets refused; "Takes the photo for your profile" does not.

## Numbers

The version (`CFBundleShortVersionString`) has to be higher than the last one on sale. The build number (`CFBundleVersion`) has to be new within that version. App extensions carry the same numbers as the app.

An upload that passed the tool can still be refused a few minutes later by email. Wait until the build appears as processed.

## Privacy

The privacy manifest gives a reason for certain system functions, also for those that SDKs call. The privacy answers in App Store Connect are a separate form. For the EU, the account needs its trader status.

An app that asks for tracking needs the expanded prompt in France, Germany, Italy, Poland and Romania (App Tracking Transparency, iOS 27.2).

## Texts

| Field | Limit |
|---|---|
| Name, subtitle | 30 characters each |
| Keywords | 100 **bytes**: é or ş counts twice. No name of another app or company |
| Promotional text | 170; can change without a new version |
| Description, what is new | 4,000 each, no HTML |

## Release

1. Choose "manual release" in the version. After approval it waits, and the person presses the button.
2. For an update, turn on the phased release: 1, 2, 5, 10, 20, 50 and 100 percent over seven days.
   - It affects only automatic updates. Anybody can get the new version by hand at once.
   - It can be paused, for 30 days altogether.
   - There is no way back to the old version. A fix is a new build with a new review.
3. A first version has no phased release. Use TestFlight to go slowly.

Half of the submissions are looked at within 24 hours and 90 percent within 48. For a serious fault in a live version, the person can ask for a faster review.

## After a refusal

1. Read the full message and the pictures. Repeat what the reviewer did, on the same kind of device, with the build they had.
2. If they misunderstood: answer in the message thread with steps or a short video. A new build is not needed.
3. If they are right: fix it, look for the same thing in the rest of the app, submit again and say what changed.
4. If the rule was applied wrongly, the person can appeal.

Do not hide a feature from review and turn it on later. That can cost the account.
