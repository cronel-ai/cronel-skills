# Conflicts

A conflict exists when the server's record changed after the revision the person had seen. Notice it by comparing `base_rev`, not by comparing times.

## Choose a rule

| Data | Rule | What gets lost |
|---|---|---|
| Independent fields (name, phone, color) | Merge field by field: send only the changed fields | Only a double edit of the same field |
| Counter, stock, balance | Send the change ("minus 2"), not the result | Nothing |
| Set (tags, members, favorites) | Send "add" and "remove" | Nothing, if you decide which one wins |
| Order in a list | Send "after item X", keep a sort key between two neighbors | Exact order when two people move the same item |
| Long text | Keep both versions and let the person choose, or use a text merge library | Nothing |
| Status with rules (draft, sent, paid) | The server decides; a step that is not allowed is refused | The step, and the person is told |
| Whole record, rarely shared | The last one to reach the server wins | The earlier edit. Keep it in a history |

If the project has no rule yet, show the person this choice with an example from their data. It is a product decision.

"Last write wins" is fine when one person uses one device at a time. If you use it, take the order in which writes reach the server. A phone whose clock is a day ahead would otherwise win for a whole day.

## Server side

```sql
UPDATE notes
   SET body = :body, rev = rev + 1
 WHERE id = :id AND rev = :base_rev;
```

No row changed means a conflict or a deleted record. Look which, and answer 409 with the current record so that the device can apply the rule without a second request. Check the operation id before this, in the same transaction. Otherwise the repeat of a successful write looks like a conflict with itself.

## Deleting

- Keep a mark ("deleted at") instead of removing the row. A device that was offline has to learn about it. Without the mark, its next sync brings the record back.
- Edit against delete: decide which wins. For content people wrote, bringing it back with the edit is usually kinder than losing the edit.
- Remove marks after a period. A device that was away longer has to load everything again, not only the changes.

## Getting changes from the server

- Ask for "everything after this position". The position comes from the server and rises with each change. Times are not enough: two changes can share one, and a slow transaction can become visible with an older time after you have asked.
- Save the received rows and the new position in one transaction.
- Do not overwrite a record that has unsent entries. Keep the server's version next to it, send first, then apply the rule.
- Page through large results. After a page fails, continue from the last stored position.

## When access is gone

The person was removed from a project while offline. The server refuses their queued edits. Tell them, offer to copy the text, and remove the data they may no longer see.

## Tests

Write these as automated tests against a fake server that you can control:

1. The server saves, the answer is lost, the device sends again: one record.
2. Two devices edit different fields: both edits are there.
3. Two devices edit the same field: the result is what the rule says, on both devices, after both have synced.
4. One deletes, the other edits.
5. The device clock is one day ahead.
6. The app is closed after each single step of the sending loop.
