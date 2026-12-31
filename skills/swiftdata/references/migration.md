# Changing a model that people already have

Valid from iOS 17. When the app opens the store, SwiftData compares it with your classes and moves the data over. If it cannot, the container fails to open, and the app often stops at start for everybody who updates. New installs work, which is why it goes unnoticed.

## Is it a simple change?

| Change | Goes by itself? |
|---|---|
| New optional property, or a new one with a default value | yes |
| Property removed | yes, and its data is gone |
| New model class | yes |
| Rename, with `@Attribute(originalName: "start_date")` | yes |
| Rename without `originalName` | no: it is one removed and one new, and the data is gone |
| Another delete rule | yes |
| New property that is neither optional nor has a default | no |
| A value becomes unique | no: remove duplicates first |
| Another type, one property split into two, data moved elsewhere | no |

"By itself" does not mean untested.

## Keep the old shape

From the first change on, freeze every released version. Put the old classes, unchanged, into a versioned schema:

```swift
enum TripsV1: VersionedSchema {
    static let versionIdentifier = Schema.Version(1, 0, 0)
    static var models: [any PersistentModel.Type] { [Trip.self] }

    @Model final class Trip {
        var name: String
        var start_date: Date
        init(name: String, start_date: Date) { self.name = name; self.start_date = start_date }
    }
}
```

`TripsV2` holds the new classes, and `typealias Trip = TripsV2.Trip` keeps the rest of the app as it is. Copy the old classes from the commit of the release, not from memory. If V1 differs from what shipped, the plan does not fit the store.

## The plan

```swift
enum TripsPlan: SchemaMigrationPlan {
    static var schemas: [any VersionedSchema.Type] { [TripsV1.self, TripsV2.self] }
    static var stages: [MigrationStage] { [v1ToV2] }

    static let v1ToV2 = MigrationStage.custom(
        fromVersion: TripsV1.self, toVersion: TripsV2.self,
        willMigrate: { context in
            // still the old shape: remove duplicates before the name becomes unique
            let trips = try context.fetch(FetchDescriptor<TripsV1.Trip>())
            var seen = Set<String>()
            for trip in trips where seen.insert(trip.name).inserted == false {
                trip.name += " (2)"   // decide with the owner; do not simply delete
            }
            try context.save()
        },
        didMigrate: nil)
}

let container = try ModelContainer(for: Trip.self, migrationPlan: TripsPlan.self)
```

- `willMigrate` sees the old classes, `didMigrate` the new ones. To carry a value from one to the other, keep both properties for one version, or remember it between the two closures.
- For a simple step use `.lightweight(fromVersion:toVersion:)`.
- Every released version stays in `schemas`. Somebody will jump from the first to the newest.
- Name duplicates more carefully than here if there can be three of them.

## Test with a real old store

A test in memory proves nothing about migration.

1. Check out the last release, run it in the simulator, and enter data: many rows, empty fields, duplicates, the oldest version too.
2. Install the new build over it without deleting the app.
3. Count the rows and look at every changed property.
4. Better still, keep a small store file from each release in the test target. Copy it to a temporary folder, open it with the new container and the plan, and check it.

## When it fails for users

Do not ship a version that deletes the store and starts over. Leave the file where it is, tell the person that the data is there and could not be opened, and send a repaired plan. The old file is what the repair works on.
