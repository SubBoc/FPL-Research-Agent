# Located Bruno Fernandes test and retrospective verification

Recorded 23 November 2026. The original trace is a previously exposed V3 run,
not a new held-out evaluation. The owner now reports a manual CSV-filter check
of a remembered Bruno result; that attestation and its limits are
[preserved separately](../../../submission/owner_accounts/2026-11-23_verification_and_lessons.md).

## Original prompt and response

The [trace](../traces/20261119-175418-c46a36cea301482fbba6c3f19b697730.json), produced
by `app/run_search_agent.py`, contains this exact prompt:

> Give me the top performer in terms of points across all positions in gw 29-38. Unlimited budget

Saved answer:

> Bruno Fernandes (Man Utd) was the top performer: 77 points across GW29–38, with 900 minutes. This covers MID and FWD players meeting the 180-minute minimum; his recorded price was £10.4m at GW38. Historical data only—no forecast or injury information.

The trace requested model `auto`; actual routing IDs per step are extracted into
the new verification report. Sampling controls and seeds were not exposed.
No hosted model was called again to locate or numerically verify this record.

The owner recalls a top-midfielder/last-ten question approximately. This saved
run has the corresponding interval and winner, but different wording. It is a
likely match, not an exact recovered copy of the recalled prompt.

## Reference calculation

Producer: [`verification/v3/check_bruno_last_ten.py`](../../../../verification/v3/check_bruno_last_ten.py).
Its [fixed criteria](../verification/bruno_last_ten_protocol_2026-11-23.json)
precede this recomputation, but follow exposure to the original result.

- [Numerical report](../verification/bruno_last_ten-20261123T135119Z-cfe0fe19/report.json)
- [Row-count and transformation log](../verification/bruno_last_ten-20261123T135119Z-cfe0fe19/row_counts.txt)
- [Bruno fixture rows for inspection](../verification/bruno_last_ten-20261123T135119Z-cfe0fe19/winner_fixture_rows.csv)
- [Final verifier run with source fingerprint](../verification/bruno_last_ten-20261123T135943Z-0da53a39/report.json)

The final run retains the same numerical outcome and scope assessment. The
earlier run remains preserved; no old result is overwritten.

The verifier reads the taxonomy, validates the raw source fingerprint and schema,
compares all columns within repeated player-fixture keys before removing only
fully identical copies, and aggregates distinct fixtures. It independently
rebuilds period-end player context, eligibility and ordered shortlists using
pandas, without importing the app's calculation tools. It compares the complete
eligible pool ordering and every returned player statistic against the trace.

**Numerical outcome: PASS within the traced MID/FWD scope and stated defaults.**
The reference calculation confirms Bruno's points, minutes, price and price
gameweek, and his position at the head of the eligible midfielder ranking.
The report also checks the returned forward shortlist. The raw CSV fingerprint
is unchanged after execution.

**Scope outcome: PARTIAL_SCOPE.** The prompt asks for all positions; only MID
and FWD searches are recorded. The answer discloses the restriction. Passing
numerical checks does not establish that the original unrestricted task was
fully completed, or that goalkeeper/defender research is supported by this app.

## Human and automated evidence

The owner's manual-check statement establishes what the owner reports doing.
Exact filter settings, duplicate treatment and a contemporaneous worksheet are
not available. It must not be rewritten as a new owner execution of this script
or an exact attestation to every field in this located trace.

This later automated check establishes numerical consistency of the saved result
against the supplied raw file under the recorded rules. It does not validate the
source externally, measure general accuracy or provide untouched final cases.
The original trace and earlier verification outputs remain unchanged.
