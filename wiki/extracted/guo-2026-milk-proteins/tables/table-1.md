# Table 1

- pages: 11-12 (PDF page index); printed rotated 90° (landscape)
- data file: `table-1.csv`
- read_via: text-layer, visual
- read_via notes: cell text comes from the PDF text layer; because the table is printed rotated,
  every cell was laid out and verified against 230 dpi renders of the upright table, and a script
  then checked that every rotated word on the table pages occurs in the CSV.

## Caption (verbatim)

> **TABLE 1** | Progress in the development of precision-fermented milk proteins over the past 5 years.

## Table

| Protein | Source | Host | Engineering strategy | Expression level | Key outcome | References |
|---|---|---|---|---|---|---|
| αs1-Casein | Bovine | Escherichia coli | Recombinant αs1-casein achieved bovine-like phosphorylation via Bacillus subtilis kinases PrkD and YabT | Not reported | Native phosphorylation reconstituted; Ca2+-binding and stability approached native | Balasubramanian et al. (2025) |
| αs1-Casein | Bovine | Bacillus subtilis | Genome-reduced Bacillus strains enable recombinant-protein production | 12-L fed-batch fermentation 56.9 mg/L | ζ-Potential and particle-size distribution closely matched native | Biermann et al. (2025) |
| αs1-Casein | Human | Bacillus subtilis | A tightly controlled T7-BOOST expression system in Bacillus subtilis |  | Enabled secretory casein production in Bacillus subtilis | Y. Wu et al. (2023) |
| αs1-Casein | Human | Escherichia coli | Use lignocellulosic hydrolysates as a carbon source | 2-L bioreactor yield 1.45 g/L | Demonstrated low-cost-feedstock feasibility for casein | Y. Wang et al. (2021) |
| α-LA | Human | Komagataella phaffii | Coexpression of disulfide isomerase | 3-L bioreactor yield: 0.056 g/L | PDI coexpression aided correct folding (+ 27% titer) | (M. Deng et al. 2022) |
| α-LA | Human | Nicotiana tabacum cv. Perega | First expression of α-LA in tobacco | 2.34 mg/g | First α-LA in tobacco chloroplast; native-like folding and activity | Ehsasatvatan and Kohnehrouz (2026b) |
| α-LA | Human | Komagataella phaffii | Methanol-free protein expression | 3-L bioreactor yield: 0.6 g/L | Food-grade-compatible, methanol-free route | X. Wang, Zhang, et al. (2025) |
| α-LA | Human | Nicotiana tabacum cv. Perega | Freeze-dried tobacco chloroplast expression system | 66.5 mg/g | Stable, functional α-LA from freeze-dried chloroplasts | Ehsasatvatan and Kohnehrouz (2026a) |
| α-LA | Human | Bacillus subtilis | Screening of promoters and signal peptides | 122.04 µg/mL | Bacterial titers trail yeast systems substantially | Zhu et al. (2024) |
| β-lactoglobulin | Bovine | Trichoderma reesei |  | 1-L bioreactor yield: 1 g/L | CD-confirmed native-like secondary structure; emulsification comparable to native | Aro et al. (2023) |
| β-Lactoglobulin | Bovine | Trichoderma reesei | Fermentation-condition optimization (pH 6.9, 36°C, C-factor 1.23×) | Not reported | Carbon-conversion efficiency > 70%; sustainable-process focus | M. B. Nielsen et al. (2025) |
| Lactoferrin | Porcine | Komagataella phaffii | Novel glucose-inducible expression system | 5-L bioreactor yield 2.8 g/L | More than 30-fold over conventional methanol induction (87 mg/L) | Yen et al. (2024) |
| Lactoferrin | Human | Nicotiana benthamiana | Higher plants function as “green bioreactors” | 40 µg/g | Antibacterial activity confirmed | Miura et al. (2023) |
| Lactoferrin | Human | Komagataella phaffii | Signal-peptide screening and coexpressed protein kinases | 3-L bioreactor yield:3.1 g/L | Secretion- and trafficking-pathway engineering | L. Wang, Li, et al. (2024) |
| Lactoferrin | Human | Trichoderma reesei | First use of Trichoderma reesei as an expression platform | 5-L bioreactor yield:1.349 g/L | First T. reesei LF platform; improved folding and secretion | C. Hu et al. (2025) |
| Lactoferrin | Human | Aspergillus niger | Filamentous-fungal expression | 5-L fermenter achieved:1.02 g/L | A. niger as an LF expression platform | Y. Tang et al. (2026) |

## Notes

- The table is printed **rotated 90°** across pages 11 and 12, with the header repeated on page 12
  under "TABLE 1 | (Continued)".
- Row 3 (αs1-casein, human, *Bacillus subtilis*) has an **empty Expression level cell** and row 10
  (β-lactoglobulin, bovine, *Trichoderma reesei*) an **empty Engineering strategy cell** in the printed
  table; both are left empty here rather than filled in.
- The printed table writes the temperature in row 11 with the LaTeX ring glyph ("36◦C"), which is the
  text layer's encoding of the degree sign; it is recorded here as "36°C", the printed form.
- α-LA is the article's abbreviation for α-lactalbumin; LF for lactoferrin. Both are expanded in the
  body text, not in the table.

## Footnotes and abbreviations

No footnotes or abbreviation key are printed with this table.
