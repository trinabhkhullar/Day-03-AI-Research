# UPI Research Sprint

[Day overview](../)

## Problem

Since 2020, how has UPI changed retail digital payments in India? What evidence links its growth to small-ticket credit, and which risks has the RBI identified?

## Method

Save the original Perplexity answer with all citations. Ask first for NPCI or RBI data only, then for risks and criticisms with supporting sources. Open each citation. In the [source log](source_log.csv), score authority, accuracy, currency, purpose and traceability from 1 to 3 each. Record the sum out of 15 and justify inclusion.

| Criterion | 3 points | 2 points | 1 point |
| --- | --- | --- | --- |
| Authority | Primary institution or journal | Established press or research firm | Unknown author or informal post |
| Accuracy | Matches primary data | Rounding difference only | Conflicting or unsourced figures |
| Currency | Latest dated release | One release behind | Old or undated |
| Purpose | Informs with evidence | Offers commentary | Promotes a product |
| Traceability | Original opens | Original cited indirectly | Original cannot be located |

Recalculate two figures from NPCI or RBI data in the [verification log](verification.csv). Ask NotebookLM the same question using the strongest two sources. Compare depth, accuracy and coverage of RBI risks in 100 words.

## Results

The scoring rubric is ready. Growth rates and source scores remain unverified.

## What AI got wrong

No observed error is claimed. Check the difference between transaction count and rupee value, and between payment growth and evidence of additional lending.

## Verify a figure

Use one row per claim in the verification log. Record the original tool value and the figure from the primary release for the same period and unit. Link the specific release over HTTPS. For growth rates, save the starting value, ending value and calculation in the notes.

Leave `match` blank during research. Enter `Yes` only after opening the source and reproducing the value. Enter `No` and explain any discrepancy in the notes. The checks validate required fields and link format. Only a reader can confirm that the release supports the claim.
