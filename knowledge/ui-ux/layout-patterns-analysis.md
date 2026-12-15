# Quantitative evidence

Retrieve a row when the task is to understand measured data. Start from the decision, unit, population, time window, comparison baseline and data quality. Use an aligned table for exact lookup or a sentence for a single fact. Keep uncertainty, data freshness and the source visible where they can change the decision.

| ID | Appropriate question and form | Reject when | Small screens and verification |
| --- | --- | --- | --- |
| A01 Trend | What changed over ordered time? Line or connected points with real intervals. | Unordered categories or false continuity across missing samples. | Label units, interval, gaps and important endpoints directly. Verify time zones and skipped intervals. |
| A02 Ranked comparison | Which values differ? Aligned bars from zero or labeled dots on an explicit common scale. | A selected zoom exaggerates a tiny difference or the order must remain stable during live updates. | Keep labels next to values. Preserve ties, negative signs and comparison order. |
| A03 Composition | How is one whole divided? Directly labeled segments with a common denominator. | Categories overlap, denominators vary without disclosure, or small differences drive the task. | Show totals, unknowns and rounding. Switch to aligned rows for precise comparison. |
| A04 Distribution | How variable are results? Histogram or dot plot with declared bins and sample size. | Bins imply unsupported precision or a tiny sample masks individual outcomes. | Preserve outliers and meaningful boundaries. Verify bin edges and missing observations. |
| A05 Relationship | How do two measures vary together? Scatterplot with clear units and selectable observations. | A claimed cause rests on correlation or aggregation conceals different populations. | Supply an equivalent table or summary and non-hover access to details. Check overlapping marks. |
| A06 Aligned small multiples | How do groups differ over the same interval? Repeated charts with shared axes. | Unequal time windows or independently scaled panels suggest a false comparison. | Keep compared groups together or use paired rows. Check scale, order and consistent missing-data treatment. |

Distinguish zero, absent, stale, suppressed and estimated values. Validate source values against the rendered marks and text. Use labels, shape or line style alongside color. Provide keyboard access to interactive marks or an equivalent accessible query. Do not announce each streaming tick. Respect access restrictions in tables, summaries, exports and tooltips alike.
