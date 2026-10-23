# Table 3

**Caption (verbatim):** Table 3. Structure-based tools for enzyme design in the food industry.

- page: 7
- read_via: text-layer, visual
- tool: cell text from the PDF text layer (PyMuPDF 1.28.2); structure from Docling 2.140.0, corrected against a 200 dpi render
- CSV: `table-3.csv` (12 data rows, 4 columns)
- illegible cells: none

| Method | Application | Tools | Website |
|---|---|---|---|
| Docking | Glutaminase (Wang et al., 2021), Amidase (Yao et al., 2022) | Discovery Studio (Spassov and Yan, 2008) | Local installation |
| Docking | Serine protease (Wang et al., 2023a), Asparaginase (Zhou et al., 2022) | AutoDock (Morris et al., 2009) | http://autodock.scripps.edu/ |
| Docking | Fructosyltransferase (Xia et al., 2022), Esterase (Roda et al., 2021) | Glide (Friesner et al., 2004) | Local installation |
| MD | Protease (Wang et al., 2023a), Asparaginase (Zhou et al., 2022), Mannanase (Tan et al., 2023) | Amber (Case et al., 2005) | https://ambermd.org/tutorials/ |
| MD | Inulosucrase (Ni et al., 2021), Lipase (Xu et al., 2023) | Gromacs (Pronk et al., 2013) | http://www.gromacs.org |
| MD | Fructosyltransferase (Xia et al., 2022) | CHARMM (Brooks et al., 1983) | https://academiccharmm.org/ |
| MD | Sucrose Phosphorylase (Xia et al., 2021b) | NAMD (Phillips et al., 2005) | https://www.ks.uiuc.edu/Research/namd/ |
| Folding free energy | Pullulanase (Bi et al., 2020) | I-Mutant (Capriotti et al., 2005) | https://folding.biofold.org/i-mutant/i-mutant2.0.html |
| Folding free energy | Alginate lyase (Zhang et al., 2022), Lytic polysaccharide monooxygenase (Guo et al., 2020) | Dezyme (Dehouck et al., 2011) | https://soft.dezyme.com/ |
| Folding free energy | Pullulanase (Chen et al., 2015), Lipase (Chen et al., 2015), | FoldX (Schymkowitz et al., 2005) | Local installation |
| Folding free energy | Alginate lyase (Zhang et al., 2022) | DDG (Liu and Kuhlman, 2006) | https://protein.org.cn/ddg.html |
| Folding free energy | Glycosyltransferase (Chen et al., 2022) | FireProt (Musil et al., 2023) | http://loschmidt.chemi.muni.cz/fireprotweb |

**Notes:**
- Merged cells: the Method column is printed once per group (Docking: rows 1–3; MD: rows 4–7; Folding free energy: rows 8–12) and is repeated here on every row.
- URLs are wrapped over several lines in the PDF; they are joined here without the line-break spaces.
- The Application cell of the FoldX row ends with a stray comma as printed ("Lipase (Chen et al., 2015),").
- Docling split the Protease/MD row across two rows and attached URL fragments to neighbouring rows; corrected from the render (visual).
