# Strategy

The bounty is a speed race among exact solvers, and every case meets at
least one bound with a fast exact method. So the solver chooses per case:

- Drop items heavier than the capacity and items of value 0.
- If every usable item fits, answer the total value (no table at all).
- With very many items, trim each weight group to the
  `floor(capacity / weight)` most valuable items — more of one weight can
  never be taken together. This collapses the 20,000-item, capacity-60
  shape to a few hundred items.
- Few usable items (at most 34) with huge capacity and values:
  meet in the middle — enumerate both halves by list doubling, prune one
  half to its Pareto frontier, binary-search the best partner per subset.
- Otherwise DP over capacities or DP over values, whichever table is
  smaller. Each item is applied as one list comprehension over the row
  (`max(dp[c], dp[c-w]+v)`), which runs several times faster than an
  explicit Python loop over the same cells.
- A Pareto-frontier merge remains as a fallback for any shape outside
  those bounds, so the answer is always exact.

Verified against brute force on 300 random small cases, the kit's four
public examples (including the practice test), and synthetic cases shaped
like the hidden ones (meet-in-the-middle n=28, value-DP n=500,
capacity-DP n=150/W=8000 and n=20000/W=60), all well inside the time caps.
