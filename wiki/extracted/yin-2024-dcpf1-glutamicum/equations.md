# Equations — yin-2024-dcpf1-glutamicum

**No display equation is printed anywhere in this article.** One formula is given, run into the text of
§2.6, and it is recorded here because the wiki cites the quantity it defines.

`read_via: visual` (checked against a 450 dpi crop of page 3; the text layer renders it correctly but
flattens the subscript of OD₅₆₂).

---

## E1 — dry cell weight from optical density (p. 3, §2.6. Cell Growth and Metabolite Analysis)

$$ DCW = 0.6495 \times OD_{562} - 2.7925 $$

- `DCW` — "the dry cell weight (DCW) per liter", so the result is in grams per litre (the unit is not
  printed; it follows from "per liter" in the same sentence; ingest inference).
- `OD₅₆₂` — "the biomass of fermentation samples at different time points was achieved by measuring
  OD~562~ using a spectrophotometer (UV-1900, Shimadzu, Japan)". Printed in this formula as `OD562`
  without the subscript, and as OD~562~ elsewhere on the page.
- The coefficients are stated to come from elsewhere: the formula is "an experimentally determined
  formula", cited to reference 31. They were not fitted in this work.
- **Note on its range.** A linear fit with a negative intercept returns a negative dry weight below
  OD₅₆₂ ≈ 4.3 (2.7925 ÷ 0.6495; ingest arithmetic), so it is an operating-range formula for dense
  culture, not a general calibration. The article does not state a validity range.
