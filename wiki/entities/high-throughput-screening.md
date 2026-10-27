---
title: "High-throughput screening"
type: entity
category: engineering-method
aliases: ["HTS"]
sources: [ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor]
created: 2026-10-26
updated: 2026-10-27
---

# High-throughput screening

**Definition:** The assay side of enzyme engineering, without which randomized libraries cannot be used:
"Enzymes can be assessed in parallel using various microplates, fluorescence reporter systems, and
automated liquid-handling systems" ([[ullah-2026-enzyme-engineering]] §2.4, p. 5).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§2.4, p. 5; §2.2, p. 5; §3.1, p. 6; Table 1, p. 4)

- **It is the rate-limiting half of [[directed-evolution]]:** "directed evolution often demands great
  resources due to the generally necessary extensive library construction and high-throughput
  screening. The outcome of this approach heavily depends on the availability of robust assays capable
  of pointing out improved variants at a rapid rate" (§2.2, p. 5). Table 1 lists "requires robust HTS
  assay" among directed evolution's limitations (Table 1, p. 4).
- **The supporting technologies named:** microplates, fluorescence reporter systems and automated
  liquid handling (§2.4, p. 5); "microfluidics, automated liquid-handling tools, and next-generation
  phenotyping" (§3.1, p. 6); and, in Table 1, FACS and droplet microfluidics (Table 1, p. 4). Expression
  systems that support it include bacterial, yeast and cell-free systems (§2.4, p. 5). See
  [[cell-free-protein-synthesis]].
- **Its effect on the classical cycle:** "All of these developments have resulted in a faster rate of
  the 'design−build−test' iterative cycle associated with 'classical enzyme engineering.'" (§2.4, p. 5).
  See [[design-build-test-learn-cycle]].
- **It is also a data generator, not only a filter.** Screening technologies "have created unique
  opportunities to rapidly test large libraries of enzyme variants, thereby exponentially increasing
  the rate at which biological data are generated" — the data that then train the models (§3.1, p. 6).
  Deep mutational scanning is named as the technique that turns this into "comprehensive landscapes
  that define how mutations affect enzyme function" (§3.1, p. 6).
- **Where the review wants it to go:** "a very tight integration of computational and experimental
  approaches, such as DBTL cycles, high-throughput screening, and robotic synthesis" (§5, p. 12). See
  [[biofoundry]].
- The review's framing is that semirational design exists partly to avoid this cost, since restricting
  the search "reduce[s] the experimental burden" (§2.3, p. 5; ingest observation).


### In [[chen-2020-terpenoid-flavor]]

- **It is named as the field's rate-limiting step, not as a solved tool.** "High-throughput (HT) assays
  are very important to speed-up the design-build-test-learn cycle. Currently, very few flavor and
  fragrance terpenoids can be detected in a high-throughput manner. As a result, most proof-of-concept
  HT strategies are limited to products such as colored carotenoids that can be easily screened"
  (§OUTLOOK, p. 8).
- **That limit explains the shape of the review's own results**: the products with the most engineering
  iterations behind them are the coloured ones — [[lycopene]] with five Table 2 rows and
  [[beta-carotene]] with three — while the volatile monoterpenoids, which need chromatography to
  measure, have fewer and smaller ones (ingest inference).
- **The proposed way out is a sensor, not a faster instrument**: "innovations such as
  compound-specific biosensors can address the challenge and enable metabolic engineers to embrace the
  full potential of HT strain engineering" (§OUTLOOK, p. 8).
- **Where screening was affordable, it paid well**: 9 geraniol synthases compared (>10-fold spread in
  titer), and CrtE, CrtB and CrtI homologues from 9, 5 and 7 hosts (§Translational…, p. 6). See
  [[terpene-synthase]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Library size this screening must handle for directed evolution | Very large (10⁶−10⁹) | variants | n/a | in vitro | as tabulated against other strategies | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |
| Beneficial mutations per screened round | 0.1−1 | % | n/a | in vitro | stated as typical | [[ullah-2026-enzyme-engineering]] §2.2, p. 5 |

## Relationships

- **used-by** [[directed-evolution]], [[semi-rational-design]], [[mlde]]
- **uses** [[cell-free-protein-synthesis]], microplates, fluorescence reporters, droplet microfluidics
  and automated liquid handling
- **part-of** the [[design-build-test-learn-cycle]] and, automated, of a [[biofoundry]]
- **contrasts-with** [[zero-shot-prediction]], which ranks variants before any assay is run

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.2, p. 5; §2.3, p. 5;
  §2.4, p. 5; §3.1, p. 6; §5, p. 12; Table 1, p. 4
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and Post-Translational Control…, p. 6; §OUTLOOK, p. 8
