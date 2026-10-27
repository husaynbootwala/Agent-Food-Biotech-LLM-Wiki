# Equations — du-2024-synthetic-promoter

Every display equation in the source, in reading order. **The source numbers only the first one, as
"(Equation 1)"**; the labels E1–E15 are this extraction's own, so that every equation can be cited.
E2–E15 carry no number in the paper; cite one by its page and by the sentence that introduces it.

All were read from 300 dpi renders of the PDF pages, because the text layer of this file encodes the mathematical fonts as control characters and mis-maps the ordinary
ones (`(` → `ð`, `)` → `Þ`, `|` → `j`, `θ` → `q`, `β` → `b`, `α` → `a`, `−` → dropped); see `audit.md`.

`read_via: visual` for every equation on this page.

---

## E1 — the training objective of the two-model framework (p. 3, §AI-assisted promoter design process…)

Printed over three lines, with the number set beside the middle line:

$$ \widehat{\theta} = \operatorname*{argmax}_{\theta} p_\theta(X_0|z) $$

$$ \widehat{\phi} = \operatorname*{argmax}_{\phi} q_\phi(Y_0|X_0) \qquad \text{(Equation 1)} $$

$$ X_{new} = p_{\widehat{\theta}}(z),\; Y_{new} = q_{\widehat{\phi}}(X_{new}) $$

- `p` — the generative model, trained "on dataset X₀, consisting of multiple *E. coli* sequences".
- `q` — the predictive model, trained "on paired dataset (X₀, Y₀)".
- `X₀` — the training sequences; `Y₀` "symbols the corresponding expression levels of X₀".
- `z` — "follows a hidden latent distribution for generation, e.g., uniform distribution or normal
  distribution".
- `θ` — "symbols the trainable parameters of the generator *p*"; `φ` — "symbols the parameters of the
  predictor *q*".
- `X_new`, `Y_new` — the generated promoters and their predicted expression levels.

The third line is set lower than the pair above it and carries no number of its own; the label
"(Equation 1)" is centred on the group. Taken here as one numbered equation of three lines.

---

## E2 — heat-map value (p. 6, §MDM decouples the weak signal mixing)

$$ val \;=\; -\log_2 H\left(dist_{gen},\, dist_{ori}\right) $$

- `val` — "value of each element" of the heat map.
- `H` — the cross-entropy.
- `dist_gen` — "the gap distribution of generated sequences".
- `dist_ori` — the gap distribution of "original sequences".

The sentence introducing it: "value of each element (*val*) equals the negative logarithm of the
cross-entropy (*H*) between the gap distribution of generated sequences (*dist*~gen~) and original
sequences (*dist*~ori~)".

---

## E3 — forward (noising) state transition (p. 12, §MDM training process)

$$ q(\mathbf{x}_t \mid \mathbf{x}_{t-1}) \;=\; \mathcal{C}\!\left(\mathbf{x}_t \;\middle|\; (1-\beta_t)\mathbf{x}_{t-1} + \frac{\beta_t}{K}\right) $$

- `x_t` — at each time step *t*, "a vector **x**~t~ is represented in a one-hot encoded format, where
  **x**~t~ ∈ {0,1}^K^. Specifically, for category *k*, x~k~ = 1, and x~j~ = 0 for *j* ≠ *k*."
- `β_t` — "determines the probability of uniformly resampling a category".
- `K` — "the number of categories, which in this case is 4 bases for DNA (A, T, C, G)".
- `C` — "denotes a conditional categorical distribution with defined parameters".

---

## E4 — cumulative noise schedule (p. 12, set inline between the two display equations)

$$ \alpha_t \;=\; 1-\beta_t, \qquad \overline{\alpha}_t \;=\; \prod_{\tau=1}^{t}\alpha_\tau $$

- `α_t`, `ᾱ_t` — defined only by this expression; the paper gives them no words of their own.

---

## E5 — marginal of the forward process (p. 12)

$$ q(\mathbf{x}_t \mid \mathbf{x}_{t-1}) \;=\; \mathcal{C}\!\left(\mathbf{x}_t \;\middle|\; \overline{\alpha}_t \mathbf{x}_0 + \frac{1-\overline{\alpha}_t}{K}\right) $$

- Symbols as in E3 and E4.
- **As printed.** The left-hand side reads `q(x_t | x_{t-1})`, identical to E2, although the sentence
  that introduces it says "the conditional distribution of **x**~t~ can be defined by **x**~0~" — i.e.
  `q(x_t | x_0)`. Recorded in `gaps.md`; nothing was corrected here.

---

## E6 — variational bound on the log-likelihood (p. 12)

$$ \log p_\theta(\mathbf{x}_0) \;\geq\; \mathbb{E}_q\Big\{ \log p_\theta(\mathbf{x}_0\mid \mathbf{x}_1) \;-\; KL\big[q(\mathbf{x}_T\mid \mathbf{x}_0)\,\big\|\,p_\theta(\mathbf{x}_T)\big] \;-\; \sum_{t=2}^{T} KL\big[q(\mathbf{x}_{t-1}\mid \mathbf{x}_t,\mathbf{x}_0)\,\big\|\,p_\theta(\mathbf{x}_{t-1}\mid \mathbf{x}_t)\big] \Big\} $$

- `p_θ` — the generative (reverse, denoising) model with parameters θ.
- `q` — the fixed forward trajectory of E2/E4.
- `T` — the number of diffusion steps (set to 100 in this work, p. 12).
- `KL[·‖·]` — "the Kullback-Leibler divergence (KL divergence)".

"Since the trajectory *q* is well defined, the Kullback-Leibler divergence (KL divergence) between
q(**x**~T~|**x**~0~) and p~θ~(**x**~T~) is approximately zero."

---

## E7 — total training loss (p. 12)

$$ L \;=\; \mathbb{E}_q\Big\{ -\log p_\theta(\mathbf{x}_0\mid \mathbf{x}_1) \;+\; \sum_{t=2}^{T} KL\big[q(\mathbf{x}_{t-1}\mid \mathbf{x}_t,\mathbf{x}_0)\,\big\|\,p_\theta(\mathbf{x}_{t-1}\mid \mathbf{x}_t)\big] \Big\} \;=\; \sum_{t=1}^{T} L_{t-1} $$

- `L` — "the total loss".
- `L_{t-1}` — "the KL loss at denoising step for **x**~t−1~".

---

## E8 — per-step loss (p. 12)

$$ L_{t-1} \;=\; KL\big[q(\mathbf{x}_{t-1}\mid \mathbf{x}_t,\mathbf{x}_0)\,\big\|\,p_\theta(\mathbf{x}_{t-1}\mid \mathbf{x}_t)\big] \;=\; KL\big[q(\mathbf{x}_{t-1}\mid \mathbf{x}_t,\mathbf{x}_0)\,\big\|\,q(\mathbf{x}_{t-1}\mid \mathbf{x}_t,\widehat{\mathbf{x}}_0)\big], \quad t = 1,2,\ldots,T-1 $$

- `x̂_0` — the transformer's prediction of **x**~0~: "we employed transformer-based models to predict
  **x̂**~0~ from **x̂**~t~ and timestep *t*, through **x̂**~0~ = μ(**x**~t~, *t*). This prediction is used
  to parameterize p~θ~(x~t−1~|x~t~)."

---

## E9 — the t = 0 term in closed form (p. 12)

$$ L_0 \;=\; -\log p_\theta(\mathbf{x}_0\mid \mathbf{x}_1) \;=\; -\sum_{K} x_{0,k}\log \widehat{x}_{0,k} \;=\; \sum_{K} x_{0,k}\big[\log x_{0,k} - \log \widehat{x}_{0,k}\big] \;=\; KL\big[\mathcal{C}(\mathbf{x}_0)\,\big\|\,\widehat{\mathbf{x}}_0\big] $$

- `x_{0,k}`, `x̂_{0,k}` — the *k*-th component of the one-hot input and of the prediction.
- Introduced as: "this format also works for L~0~, since the categorical posterior can be computed in
  closed-form".

---

## E10 — the transformer recurrence over timesteps (p. 12)

$$ h_t \;=\; \psi\big(h_{t-1} + n(t)\big), \qquad h_0 = m(\mathbf{x}_0), \qquad t = 1,2,3,\ldots,T $$

- `m(x_0)` — "we tokenized **x**~0~ using one-hot encoding and then applied positional embedding,
  yielding the result *m*(**x**~0~)".
- `n(t)` — "we utilized positional embedding for all time steps *t*, ultimately obtaining the embedding
  of *n*(*t*)".
- `h_{t-1}` — "used to represent the embedding at timestep *t* − 1".
- `ψ` — "to symbol all the model blocks".

---

## E11 — per-replicate Jensen–Shannon divergence of GC content (p. 14, §Comparisons of GC content)

$$ js\_div(i) \;=\; \tfrac{1}{2} KL(P_i \,\|\, M_i) \;+\; \tfrac{1}{2} KL(Q_i \,\|\, M_i) $$

- `P_i`, `Q_i` — "the random selections of *n* = min(len(*P*), len(*Q*)) samples from GC content lists
  *P* and *Q*, respectively" (one list from the natural benchmark, one from the model).
- `M_i` — "the average of *P*~i~ and *Q*~i~".
- "The calculation of KL divergence is through Python package scipy."

---

## E12 — averaged JS divergence across seeds (p. 14)

$$ avg\_js \;=\; \frac{1}{K}\sum_{i=1}^{K} js\_div(i) $$

- `K` — here "*K* = 3 indicates the totaling 3 different random seeds". (Note that `K` also denotes the
  number of DNA categories in E2–E4; the paper reuses the letter.)

---

## E13 — nearest-neighbour edit distance within a sample (p. 14, §Comparisons of data diversity)

$$ min\_dist(i) \;=\; \min_{j \neq i} \text{Levenshtein}\big(seq_i,\, seq_j\big) $$

- `seq_i`, `seq_j` — sequences within one sampling set.
- Levenshtein distance computed with "the Python package Levenshtein".

---

## E14 — sampling diversity (p. 14)

$$ avg\_dis(\text{MDM},\, seed = k) \;=\; \frac{1}{N}\sum_{i=1}^{N} min\_dist(i) $$

- `N` — the sampling scale; the worked case is "MDM sampling with a sampling scale of *N* = 10,000 and
  a random seed of *k*".
- `k` — the random seed; 100 distinct seeds were used per model.

---

## E15 — relative promoter activity (p. 15, §Intensity measurement)

$$ S \;=\; \frac{(F/OD)_{clone} - (F/OD)_{blank}}{(F/OD)_{BBa\_J23119} - (F/OD)_{blank}} $$

- `F` — fluorescence intensity of the sfGFP reporter, excitation 485 nm, emission 510 nm.
- `OD` — optical density at 600 nm.
- `clone` — the *E. coli* sample carrying the promoter under test.
- `blank` — the blank well.
- `BBa_J23119` — the reference promoter the activity is expressed relative to.
- "Relative promoter activities were calculated as:" — the paper gives no name for *S* beyond that.
