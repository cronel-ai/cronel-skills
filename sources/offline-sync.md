| Claim | Source | Version | Checked |
|---|---|---|---|
| Kinds of writes; the interface reads only the local source; queue with growing pauses | https://developer.android.com/topic/architecture/data-layer/offline-first | current | 2026-12-31 |
| WorkManager: periodic work at least 15 minutes apart, exponential backoff | https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work | current | 2026-12-31 |
| `expo-background-task`: 15 minutes, the system decides, stops when the app was closed on iOS | https://docs.expo.dev/versions/latest/sdk/background-task/ | SDK 58 | 2026-12-31 |
| `expo-sqlite`: `withTransactionAsync` includes other queries; the exclusive form uses a new connection, so `PRAGMA foreign_keys` does not apply in it | https://docs.expo.dev/versions/latest/sdk/sqlite/ | SDK 58 | 2026-12-31 |
| NetInfo: `isInternetReachable` can be `null` | https://github.com/react-native-netinfo/react-native-netinfo | 12.1.6 | 2026-12-31 |
| TanStack Query: `setMutationDefaults`, `resumePausedMutations`, `scope` | https://tanstack.com/query/latest/docs/framework/react/guides/mutations | 5 | 2026-12-31 |
| TanStack Query: stored state older than `maxAge` (24 hours) is thrown away | https://tanstack.com/query/latest/docs/framework/react/plugins/persistQueryClient | 5 | 2026-12-31 |

The rules for the queue, for conflicts and for deleting are our own engineering advice and depend on no tool version.
