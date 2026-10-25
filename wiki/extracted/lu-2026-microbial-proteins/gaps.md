# Gaps — lu-2026-microbial-proteins

Discrepancies and losses that extraction did not resolve. None of them is missing text: the
extraction is complete (29/29 pages, 5/5 figures, 2/2 tables, 213/213 references, 50/50 headings,
no equations). These are inconsistencies inside the article itself, or limits on what it lets a
reader check.

- 1. **The file holds 29 pages, but its own footers run to "30".** Every page is numbered "*N* of
  30" and the file ends at "29 of 30". The reference list ends cleanly at the last alphabetical
  entry (Zhuang et al. 2016, p. 29), and no section is cut off, so nothing readable is known to be
  missing; the 30th page of the published article is simply not in `raw/` and cannot be checked.

- 2. **The thaumatin host differs between the text and Table 1.** The body text attributes the
  "2–2.5-fold increases in secretion efficiency" to "*Aspergillus awamori* strains engineered with
  BiPA chaperone overexpression (Table 1; Lombraña et al. 2004)" (§2.2.1, p. 8), and the reference
  itself is titled "…*Aspergillus awamori* Thaumatin Secretion by Modification of bipA Gene
  Expression" (p. 27). Table 1 gives the host for the same study as *A. oryzae* (p. 5). The two
  cannot both be right; the article never reconciles them. Recorded in the register as
  `thaumatin-host-awamori-vs-oryzae`.

- 3. **Figure 5 presents pending EU applications as authorizations.** Its caption says the figure
  shows jurisdictions "where specific products derived from microbial synthesis have received
  regulatory authorization", and the EU callout lists soybean hemoglobin, thaumatin and whey
  protein without distinction. Table 2 and §4.5.2.1 (p. 21) state that in the EU only thaumatin is
  approved, while S-Hb "remains pending" and whey protein "remains under evaluation". Recorded in
  the register as `eu-approval-status-figure-vs-table`.

- 4. **Table 1's protease row omits a reference the text cites for its own number.** The text gives
  the 12,870 mg/L protease yield in *P. pastoris* as "(Table 1; Ma et al. 2016)" (§2.5.1, p. 13),
  but the References cell of that row names only Zhu et al. (2016), whose study is the *E. coli*
  figure in the same row. Ma et al. (2016) is in the reference list (p. 27). The number itself is
  not in doubt, only its attribution inside the table.

- 5. **Four Table 1 rows have an empty strategy cell.** Human, porcine and bovine hemoglobin and
  bovine myoglobin carry no "Strategies for production optimization" entry. The cells are blank in
  the printed table, not lost in extraction, and the article uses no "not reported" marker for
  them.

- 6. **Several Table 1 cells give fewer entries than hosts.** Porcine and bovine myoglobin, bovine
  β-casein, lysozyme and protease each list two hosts but a single "Secretory expression" value,
  so it cannot be told from the table whether the value applies to both hosts or only one.

- 7. **`N.D.` is used without a key.** The bovine chymosin row's titer reads "N.D."; neither the
  table, its caption nor the text says what it stands for, and §2.5.1 (p. 13) gives no titer for
  that study either.

- 8. **Titers are reported in incommensurable units.** Table 1 mixes mg/L, U/mL, U/mg and
  nmol/g DCW, and the enzyme-activity units are never defined (no substrate, temperature or pH for
  a unit definition). The protease row even mixes the two within one row (5200 ± 230 U/mL;
  12,870 mg/L). Values in different units are not comparable, and the wiki does not compare them.

- 9. **No condition is given for almost any number.** Table 1 states a host and a titer; except
  where the text adds a vessel size (5-L bioreactor, 5-L fermenter, jar fermenter, flask), no
  temperature, pH, medium, feeding regime or duration is given for any value in the article. Every
  quantitative value is second-hand from the cited primary study and cannot be traced further from
  this source.

- 10. **There is no data-availability statement.** The back matter has Author Contributions,
  Acknowledgments and Conflicts of Interest only (p. 23), so the review states no underlying data.

- 11. **Three proteins and four hosts appear only in figures.** Figure 2 labels superoxide
  dismutase, hydrophobins and oleosins; Figure 3 labels *H. polymorpha*, *L. lactis*,
  *Streptomyces* and *K. lactis* in its host panel. None of them is discussed in the body text or
  in Table 1, and no property or titer is attached to them anywhere in the article.

- 12. **One Table 1 value has no counterpart in the text.** The silk-protein row gives 201 mg/L for
  Connor et al. (2023); §2.6.1 (p. 13) describes that study only in relative terms ("4–33 times
  higher than conventional BL21(DE3)", "sevenfold"). The absolute value exists only in the table.

- 13. **Typographical slips in the source, recorded so a reader does not take them for extraction
  errors.** "indicating a indusial high-level production" (§2.5.1, p. 13; "industrial" is meant);
  "Pollution like hormones, antibiotics,etc." printed without a space in Figure 1; the Figure 4
  caption writes "safety–toxicity" where its own column title bar reads "Safety and toxicity
  issues"; Figure 4's solution boxes read "contaminant" where "contaminants" is meant. None of them
  changes a statement the wiki makes.

- 14. **The United States approval status of precision-fermented casein is given both ways.**
  §2.3.1 (p. 9) says "GRAS approval in the United States for PF-derived casein remains pending (GRAS
  Notice (GRN) No. 1228)", and Table 2's US cell does not list casein (p. 21); §4.5.2.2 (p. 22) says
  "New Culture has approval for PF casein", and Figure 5 prints "Casein" in the United States
  callout (p. 22). Recorded in the register as `us-casein-approval-pending-versus-granted`.
