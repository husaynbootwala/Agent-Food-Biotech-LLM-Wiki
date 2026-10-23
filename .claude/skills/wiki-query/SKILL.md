---
name: wiki-query
description: "Answer questions from the LLM wiki with citations back to the sources (§8.3), and save a useful answer as a synthesis section when the user agrees. Use when the user asks a question about the wiki's topic, its sources or its entities."
---

# Query: answering from the wiki

Answering needs only this skill. To save an answer, also load `wiki-page-format`.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

### 8.3 Query
1. Start at `wiki/index.md`, read the relevant pages, and follow links.
2. Answer from the wiki. Cite wiki pages plus their underlying source locators, e.g. "BERT is
   bidirectional ([[bert]], from [[devlin-2018-bert]] §3.1, p. 4)".
   - For detail the pages summarize (a full table, a figure panel, an exact sentence), read the
     source's extraction folder (`EXTRACTION_DIR/<slug>/`) and cite the source locator, not the file.
   - **Numbers:** give each with its unit, organism or strain, scale and conditions. When comparing
     numbers across sources, state how the conditions and scales differ (§7.7).
3. If the wiki doesn't cover the question, say so. You may check `raw/` (or an extraction folder of a
   source not yet ingested) directly, but say the answer came from the raw source and offer to ingest it.
4. Mention relevant register entries (contradictions and open questions).
5. If the answer is a useful synthesis, offer to save it. If the user agrees:
   - **Where:** a section `## Synthesis: <short question>` on the most relevant entity page, placed
     before "Relationships". Do not create a new page type, folder or top-level page for it (lint
     rejects them), and never write answers into `EXTRACTION_DIR`. If no entity page fits, say so and
     ask the user.
   - **Content:** every claim keeps its source citation, and the section carries a
     `(synthesis; <locators>)` label (§7.5). Note the date it was written, since later ingests may make
     it outdated.
   - **Links:** other entity pages the answer covers get a one-line pointer, e.g. "Compared with X in
     the synthesis section of [[page]]". Link the page, not the heading: headings with punctuation
     don't make reliable anchors.
   - **Record:** bump `updated`, keep `sources` in line with the citations, and log it as `query`.
