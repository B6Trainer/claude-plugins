# Report format

```
# Animation review: <project name>

**<P> places** can change, in **<F> files to edit**. **<A> more files** will look different because they use an edited component.
Styles reviewed: <only the selected styles>. Stack: <stack>.

| Style | Places | Strong | Possible | Files to edit | Also affected |
|---|---|---|---|---|---|
| <title> | <n> | <n> | <n> | <n> | <n> |
| **Total (unique files)** | <P> | <n> | <n> | <F> | <A> |

## <Style title>

| Id | Control | Location | Fit | Effort | What changes |
|---|---|---|---|---|---|
| <id> | <name> | <path:line> | Strong | Small | <one line> |

Watch for: <risks and missing data, or leave out>

## Files to edit

- <path> - <place ids>

## Not recommended

- <style with zero places, or a conflict that was resolved> - <reason>

## Theme found

<one short paragraph: main colours, font, radii, dark mode, and where they are defined>
```

- The totals count each file once, so they can be lower than the sum of the column. Say so under the table when they differ.
- An edited file is never also counted as "also affected".
- List every file to edit. Don't shorten it to "and others".
- Never mention styles that the user didn't select.
