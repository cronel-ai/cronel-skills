---
name: swiftdata
description: Stores app data with SwiftData on Apple platforms without losing what people already have, across background work, model changes and iCloud. Use it when you add or change a @Model class, write a query, import or save in the background, change a model that has shipped, or turn on iCloud sync for it.
license: MIT
metadata:
  version: "1.0"
---

# SwiftData

The only copy of the data is often the one on the phone. A mistake in a model reaches it with the next update, and there is no server to repair it from.

1. **Look first:** the lowest iOS version the app supports, where the `ModelContainer` is made, all `@Model` classes, whether a `SchemaMigrationPlan` exists, and whether the entitlements name an iCloud container. `#Index` and `#Unique` need iOS 18, inheritance between models iOS 26, `ResultsObserver` and queries with sections iOS 27.
2. **Changing a model that has shipped?** Read `references/migration.md` before you touch the class. Ask which versions are with users; a migration has to start from each of them.
3. **Save yourself outside the main context.** The main context saves by itself, every other one does not:
   ```swift
   @ModelActor
   actor Importer {
       func add(_ rows: [TripRow]) throws {
           for row in rows { modelContext.insert(Trip(row)) }
           try modelContext.save()   // without this nothing is kept
       }
   }
   ```
4. **Hand over the identifier, never the model.** Models and contexts stay on the actor they come from.
   ```swift
   // Wrong: a model from the main actor in another task
   Task.detached { trip.name = name }

   // Right
   try await importer.rename(trip.persistentModelID, to: name)
   // in the actor: guard let trip = self[id, as: Trip.self] else { return }
   ```
   Before the first save the identifier is temporary. Save, then pass it on or store it.
5. **Say what happens on delete.** By default the children stay and only lose their parent. If they belong to it:
   ```swift
   @Relationship(deleteRule: .cascade, inverse: \Day.trip) var days: [Day] = []
   ```
6. **Know what unique does.** Inserting an object whose `@Attribute(.unique)` value exists already changes the stored one, at the save and without an error. That is handy for data from a server and a trap for what people type in. It does not work with iCloud.
7. **iCloud can switch itself on.** If the entitlements name a container, SwiftData syncs by default. For an app that uses CloudKit for something else, pass `cloudKitDatabase: .none`. Before you turn sync on, read `references/icloud.md`.
8. **Do not swallow errors.** `try?` around `save()` hides lost data. If the container cannot be opened, show it and keep the file.

**Stop and ask** before you delete or recreate a store, drop a property that holds data, or turn on iCloud. Never delete the store to make an error go away, not in code that ships either.

Done when tests run against a container in memory (`ModelConfiguration(isStoredInMemoryOnly: true)`), and, after a model change, an installed older version with real data was updated and everything was still there.
