# Sliding window on sums, and the case where it's wrong

I think most people reach for a sliding window as soon as a question says "subarray", and that's fair enough because it's quick to write. The trouble is that when it doesn't fit the problem you probably won't get a slow answer, you'll get a wrong one, and nothing in the output tells you so. I've put three small functions here (two windows and one deque version), along with tests that check each of them against a brute force.

```python
from window import longest_at_most, shortest_at_least_window, shortest_at_least

longest_at_most([3, 1, 2, 1, 4, 1, 1], 5)   # 3
shortest_at_least_window([1, -5, 4, 4], 8)  # 0, which is wrong
shortest_at_least([1, -5, 4, 4], 8)         # 2, the run [4, 4]
```

Here's why it works, as far as I can see. It's all down to the numbers being positive. If you add one on the right, the sum goes up, and if you drop one off the left, it goes down, so when a window's already too big there's no point making it longer, and the left edge never has to come back. Every index gets added once and dropped once at most, so you're doing about 2n steps where the double loop would look at something like n²/2 runs (which on a million numbers is the difference between instant and over an hour).

Now try `[1, -5, 4, 4]` and ask for the shortest run summing to at least 8. The window adds 1, then -5, then both 4s, gets to a running total of 4 and never sees 8, so it reports that there's no answer, even though the last two entries obviously work. Dropping the -5 from the left would have raised the sum, and the window has no way of knowing that. `shortest_at_least` gets it right with prefix sums and a deque of candidate starts, and it's still O(n).

My habit before using a window is to say the rule out loud ("if this window is too big, so is every bigger one") and check that it's actually true for the problem in front of me. If it isn't, I'd use prefix sums instead.

## Tests

If you run `python3 -m unittest test_window` you'll get the lesson's example and that counterexample first, and then I throw 3,000 random lists of positive numbers at it and 3,000 with negatives in, checking each answer against just trying every run. I didn't want to trust my own argument without that. There's nothing to install apart from Python.

I go through the same argument step by step, with the window drawn as it moves, in the free lesson at https://academicquant.co.uk/coding-sliding-window-why?utm_source=github&utm_medium=post&utm_campaign=github-sliding-window-invariant

MIT licence.
