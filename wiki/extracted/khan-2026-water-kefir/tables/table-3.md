# Table 3 — khan-2026-water-kefir

**Caption (verbatim):** Table 3 | Details of tools for GEM reconstruction and analysis

**Page:** 9 (PDF page index)
- read_via: visual, text-layer
- read_via notes: Printed sideways. The coordinate rebuild put the superscript reference markers of the Database column into the neighbouring row, so **this table was transcribed by hand from the 200 dpi render of page 9** and the rebuild kept only as a cross-check. Every cell was read from the render.
- tool: see the note above

| Tool | Underlying Approach | Genome Annotation | Gap-filling | Community modelling | Database | Reference |
|---|---|---|---|---|---|---|
| Pathway Tools | Bottom-up | No | Yes, via MetaFlux module | Yes | Metacyc212 | 213 |
| ModelSEED | Bottom-up | Yes, via RAST214 | Yes | Not directly | ModelSEED215 | 216 |
| ModelSEED 2.0 (available through KBase) | Bottom-up | Yes, via RAST214 | Yes, highly conservative and limited by organism-specific templates | Not directly | ModelSEED215 | 217 |
| CarveMe | Top-down | No | Yes | Yes | BIGG218 | 117 |
| gapseq | Bottom-up | No | Yes, using network and sequence homology to reference database and proprietary Linear Programming-based algorithm | Yes | Own databases, built on UniProt219 and TCDB220 as well as the ModelSEED database215 | 107 |
| RAVEN Toolbox 2.0 | Bottom-up | No | Yes | No | MetaCyc212 and KEGG221 | 222 |
| Merlin 4.0 | Bottom-up | Yes, via plugins | Yes, via plugins | Not directly | KEGG221, ModelSEED215, UniProtKB163, TCDB220 | 223 |
| Reconstructor | Bottom-up | No | Yes, via parsimonious flux balance analysis (pFBA)224 | Not directly | Modified ModelSEED215 database | 225 |
| AuReMe | Bottom-up | Yes, via Pathway Tools outputs | Yes, via Meneco108 | Yes, via Metage2Metabo126 | BiGG218, ModelSEED215, MetaCyc212, KEGG221 | 226 |

**Footnotes:** none printed.

**Notes on reading**
- 9 data rows.
- Superscript reference markers are kept inline as printed digits (e.g. `RAST214` is RAST with reference 214), because the table gives no other way to tell a tool's name from its citation.