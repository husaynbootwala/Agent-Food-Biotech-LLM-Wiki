# Gaps — shi-2026-ai-enzyme-engineering

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory.

- **(1) A duplicated paragraph with an unresolved citation placeholder (p. 2).** The paragraph
  beginning "Industrial viability fundamentally hinges on operational robustness under extreme
  stressors" is printed twice in the left column of p. 2. The first copy ends "...requires a deep
  understanding of molecular determinants [ref A]." — an editorial placeholder that was never replaced
  by a reference number; the second copy carries the same sentence with the real citation (ref 15) and
  a shorter parenthesis, "(thermal, solvent resistance)", where the first has "—including thermal,
  halo, and solvent resistance—". Both copies are kept in `fulltext.md` as printed. Which version the
  authors intended is not determinable from the article.

- **(2) Figure 4 and the body text name different PLM examples (Fig. 4, p. 8; §4.2, p. 9).** The
  figure's panel 2 prints "Examples: ESM-1b, ProtTrans", while §4.2 discusses ESM3 (and §2.2 mentions
  "ESM-3 or ProtTrans"). ESM-1b appears nowhere in the text. The source does not say whether the figure
  refers to a different model generation deliberately.

- **(3) Three numbers for de novo design success are given without a stated relationship (§3.3, p. 6;
  §4.6, p. 10; Table 5, p. 11).** §3.3 says de novo platforms "achieve high success in generating
  foldable scaffolds (>60%)" with native-like catalytic efficiency at "<1−5%"; §4.6 reports
  "experimental folding success rates (30−80%)"; Table 5 gives RFdiffusion in silico success rates of
  42.5% (TIM barrels) and 54.1% (NTF2 folds) and experimental de novo binder success of 18−44%. The
  article does not state which measurement each range refers to, so the figures cannot be reconciled
  from the text alone (ingest observation).

- **(4) Typographic inconsistency in compound dashes (pp. 7, 11, and throughout).** The article sets
  most compound dashes as the minus-like U+2212 ("stability−activity", "structure−function"), but in
  several places the same construction is printed with a plain hyphen: "flexible loops−the transition
  zone-as the primary" (p. 7), and "negative data"-experimental results ... loss of function-limits
  the ability" (p. 11). Both forms are kept as printed; this changes no statement.

- **(5) "significantly advance" used as a noun phrase, twice (p. 1, p. 13).** "This significantly
  advance is powered by the exponential growth..." (§1) and "the significantly advance brought by AI is
  irreversible" (§6.3.2). Kept verbatim; an apparent slip for "significant advance".

- **(6) No supplementary material and no data-availability statement.** The article has no "Associated
  Content", "Supporting Information" or data-availability section, so nothing is referenced outside
  `raw/`. (Not a loss; recorded because the other sources in this wiki have one.)

- **(7) Reference 53 is cited for a quoted comparison whose wording is not attributed (§3.3, p. 6).**
  The "thrift store" / "bespoke tailoring" comparison is introduced as "Lauko et al. compare..." with
  quotation marks around the two phrases, but the article does not say whether the phrases are quoted
  from that paper or are the review authors' own. Quotations drawn from this passage in the wiki are
  cited to this review, not to the cited work.
