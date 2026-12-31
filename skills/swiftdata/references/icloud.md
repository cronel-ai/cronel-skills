# SwiftData with iCloud

Valid from iOS 17. SwiftData uses the person's private CloudKit database. You need the iCloud capability with CloudKit and a container, and Background Modes with "Remote notifications".

## What the model has to look like

| Not possible | Instead |
|---|---|
| `@Attribute(.unique)`, `#Unique` | look for an existing object before you insert, and merge duplicates that sync brings |
| a relationship that is not optional | `var days: [Day]? = []` |
| delete rule `.deny` | check in your own code |
| a relationship without a clear other side | name it with `inverse:` |

Then open the container once with sync on in a debug build and read the error, if there is one. It can name more, such as a property that is neither optional nor has a default. Changing a model that has shipped to fit these rules is a migration: read `migration.md` as well.

## The schema in the cloud only grows

CloudKit has a development and a production schema. Apps from TestFlight and the App Store use production. "Works from Xcode, not in TestFlight" almost always means that step 3 is missing.

1. Create the schema in development: run the app from Xcode, or call `initializeCloudKitSchema()` as Apple's article on syncing shows. Keep that call inside `#if DEBUG`.
2. Look at the record types in the CloudKit console.
3. **Bring it to production before the release,** or sync does nothing for users while it works for you. This is a click in the console for the owner of the account; prepare it and ask.
4. After that nothing can be deleted or changed in production, only added. So check names and types before, not after.

Old app versions stay in use and write to the same data. A new version has to live with records that lack the new field.

## An app that uses CloudKit already

SwiftData takes the first container in the entitlements. If your own code owns that container, the two do not go together:

```swift
// No sync by SwiftData
let local = ModelConfiguration(cloudKitDatabase: .none)

// Sync with a container of its own
let synced = ModelConfiguration(cloudKitDatabase: .private("iCloud.com.example.trips"))
```

## What to expect

- The system decides when to sync, and puts it off for hours if there are too many changes at once. Do not promise seconds, and split large imports.
- Two devices can create the "same" object while offline. Decide what makes two objects the same, and merge them in one place after a sync.
- The order in which objects arrive is open. A day may come before its trip, so the interface has to cope with an empty parent.
- Without an iCloud account the data stays on the device. That is no error.

## Test

Two real devices with the same account say more than the simulator. Try: create on one and wait on the other; sign out of iCloud and see what is left on the device; change the same object on both while offline; delete a parent on one while the other adds a child; update one device to the new version and leave the other on the old one.

Before you turn sync on for an app that has users, ask: their data leaves the phone, and the privacy details in the store may have to change.
