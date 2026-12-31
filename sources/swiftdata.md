Current on 2026-12-31: iOS 27.2, Xcode 27. Read with SwiftData as of the iOS 27 SDK. What to do when a store cannot be opened, how to test a migration, and how to treat duplicates after a sync are our judgement. Not found on Apple's pages, and worded with care for that reason: that properties need a default or have to be optional for iCloud, and what signing out of iCloud does to the data on the device.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Only the main context saves by itself | https://developer.apple.com/documentation/swiftdata/modelcontext/autosaveenabled | iOS 17 | 2026-12-31 |
| `ModelContainer` and `PersistentIdentifier` are `Sendable`, `ModelContext` and models are not | https://developer.apple.com/documentation/swiftdata/modelcontainer, https://developer.apple.com/documentation/swiftdata/persistentidentifier, https://developer.apple.com/documentation/swiftdata/modelcontext, https://developer.apple.com/documentation/swiftdata/persistentmodel | iOS 17 | 2026-12-31 |
| Look up a model in an actor | https://developer.apple.com/documentation/swiftdata/modelactor/subscript(_:as:) | iOS 17 | 2026-12-31 |
| Identifiers are temporary until saved | https://developer.apple.com/documentation/swiftdata/persistentidentifier/istemporary | iOS 27 for the property | 2026-12-31 |
| Deleting sets the other side to `nil` by default; `@Transient`, choosing the container, storage in memory | https://developer.apple.com/documentation/swiftdata/preserving-your-apps-model-data-across-launches | iOS 17 | 2026-12-31 |
| An insert with an existing unique value updates | https://developer.apple.com/documentation/swiftdata/maintaining-a-local-copy-of-server-data | iOS 17 | 2026-12-31 |
| What came with which version | https://developer.apple.com/documentation/updates/swiftdata | iOS 18, 26, 27 | 2026-12-31 |
| Versioned schemas, simple and custom steps, `originalName`, unique needs a custom step | https://developer.apple.com/videos/play/wwdc2023/10195/ | iOS 17 | 2026-12-31 |
| Which changes can be inferred | https://developer.apple.com/documentation/coredata/migrating-your-data-model-automatically | the layer below SwiftData | 2026-12-31 |
| iCloud: capabilities, limits of the model, schema only grows, first container in the entitlements, `initializeCloudKitSchema` in debug builds, `.none` | https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices | iOS 17 | 2026-12-31 |
| App Store apps see only the production schema | https://developer.apple.com/documentation/cloudkit/deploying-an-icloud-container-s-schema | read on the day | 2026-12-31 |
| Sync works in debug but not in TestFlight; limits that put sync off for hours | https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer | read on the day | 2026-12-31 |
