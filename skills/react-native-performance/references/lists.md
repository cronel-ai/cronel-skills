# Lists

First check that the list is virtualized at all. A `FlatList` or `FlashList` inside a `ScrollView` of the same direction renders every row. Put the content above it into `ListHeaderComponent`.

## Which list

Keep what the project uses until a release build shows that it is too slow. Then try FlashList. Version 2 runs only on the New Architecture.

## FlashList 2

What older examples get wrong:

- `estimatedItemSize`, `estimatedListSize` and `onBlankArea` no longer exist. Remove them.
- `MasonryFlashList` became the `masonry` prop.
- The type of the ref is `FlashListRef<T>`.
- `maintainVisibleContentPosition` is on by default. Look at it first when a list jumps or stays still after rows are added at the top.

It reuses row components: a row that leaves the screen gets a new `item` and keeps its state. Three rules follow.

```tsx
// Wrong: the next item shows the "liked" state of the previous one
const [liked, setLiked] = useState(item.liked);

// Right: the state starts again when the item changes
import { useRecyclingState } from '@shopify/flash-list';
const [liked, setLiked] = useRecyclingState(item.liked, [item.id]);
```

- **No `key` inside a row.** A key that changes with the item forces a new tree and ends the reuse. When you have to `map` in a row, take the key from `useMappingHelper().getMappingKey(id, index)`.
- **Tell rows apart.** When rows have very different layouts, return a type from `getItemType` so that an image row is not rebuilt as a text row.
- **Keep the props stable.** Version 2 updates rows whenever `renderItem`, `extraData` or another prop is a new object. Define them outside the component or let the React Compiler do it.

FlashList can look slower than `FlatList` in development. Compare them in release only.

## FlatList

Defaults: `initialNumToRender` 10, `maxToRenderPerBatch` 10, `updateCellsBatchingPeriod` 50 ms, `windowSize` 21, which means ten screens above and ten below.

| Problem | Change | The price |
|---|---|---|
| Too much memory, taps answer late | Smaller `windowSize` | Blank rows when scrolling fast |
| Blank rows | Larger `maxToRenderPerBatch` or `windowSize` | The JavaScript thread is busy longer |
| Slow first screen | `initialNumToRender` that just fills the screen | Blank space when it is too low |
| Rows of a fixed height | `getItemLayout` | Wrong positions when the height is not really fixed, for example with a large system font |

`removeClippedSubviews` detaches views but does not free them, so it is not a fix for memory.

## The row itself

This is where most of the time goes:

- Pass the few values a row shows, not the whole store. One change should render one row again.
- Request images in the size they are shown. A photo of 4000 pixels in a 60 point circle still has to be decoded.
- Move date and number formatters out of the row. Creating an `Intl` object per row is slow.
- Do not measure a row with `onLayout` and then set state from it.

## Loading more

`onEndReached` can fire again before the page has arrived. Keep a "loading" flag and a "no more pages" flag, and drop rows whose id is already in the list.

## Check

Fill the list with as many rows as the largest real account has. Fling to the end and back three times. Look for blank rows, a wrong "liked" or "selected" state after reuse, and jumps when a page arrives.
