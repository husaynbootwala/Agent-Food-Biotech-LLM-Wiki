# Equations — ren-2026-protein-generation

Three numbered/display equations are printed. All were read from 300–400 dpi renders of the page regions
(`read_via: visual`), because the PDF text layer breaks the display equations into scattered fragments
and drops the braces, norms and subscripts (see `audit.md`, discrepancy 1).

---

## Equation (1) — factorization of the conditional distribution

**Page:** 2 (PDF page index) · **Printed number:** (1) · **read_via:** visual (300 dpi render of the
page-2 right column)

$$ P(X \mid Y) = P(X, R \mid Y) = P(X \mid R, Y) P(R \mid Y), \tag{1} $$

Symbols, as the source defines them (§Method, p. 2):
- $X$ — an amino acid sequence; a one-hot vector of length $A$ per amino acid, so $X$ has dimension
  $L \times A$.
- $Y$ — "the corresponding annotation label or sequence type"; its dimension is $d$.
- $R := R(X)$ — "an intermediate abstraction of $X$"; a deterministic function mapping $X$ from the
  $(L \times A)$-dimensional space to an $m$-dimensional space, with $m \ll L \times A$.
- $L$ — sequence length (a typical length is given as $L = 2048$).
- $A$ — the number of amino acid types ($A = 21$, giving $2048 \times 21 = 43\,008$).

The source states the first equality "follows from the fact that $R = R(X)$ is a deterministic function
of $X$", and the second "follows from the standard factorization of joint probabilities" (§Method, p. 2).

---

## Equation (2) — cross-entropy loss for fine-tuning ESM-2

**Page:** 4 (PDF page index) · **Printed number:** (2) · **read_via:** visual (400 dpi render of the
page-4 right column)

$$ L_{\mathrm{CE}} = -E_{(X,Y) \sim p(x,y)} \big[ \log p\,(Y \mid X) \big]. \tag{2} $$

Symbols (§Method, Module 1, p. 4):
- $L_{\mathrm{CE}}$ — the cross-entropy (CE) loss used "to fine-tune the pretrained large protein
  sequence model ESM-2".
- $E_{(X,Y) \sim p(x,y)}$ — expectation over sequence–label pairs drawn from their joint distribution.
- $p(Y \mid X)$ — the classification network's predicted probability of the annotation given the
  sequence. The downstream task is to classify protein functions, with multi-class GO annotations as
  output.

Note (ingest observation): the PDF text layer renders this equation as three separate fragments
(" log p (Y | X)", "LCE = −E(X,Y)∼p(x,y)", ". (2)") in the wrong order; the LaTeX above follows the
printed line, verified on the render.

---

## Equation (3, unnumbered) — diffusion loss in Module 2

**Page:** 5 (PDF page index) · **Printed number:** none (display equation, not numbered) ·
**read_via:** visual (300 dpi render of the page-5 left column)

$$ L_{\mathrm{diff}}(\theta) = E_{t \sim [1,T],\, R \sim q_t} \big[ \lVert R_\theta(R, t, y) - r \rVert^2 \big], $$

Symbols, as the source defines them (§Method, Module 2, p. 5):
- $T$ — "the total number of diffusion time steps".
- $t$ — the time step, "encoded using a cosine embedding".
- $y$ — "a given condition" (the annotation).
- $R_\theta$ — "a decoder-only transformer [26] designed to generate the latent representation of a
  protein sequence, conditioned on the given annotation $y$".
- $r$ — the final latent representation, which the model predicts directly "rather than predicting the
  noise in the forward process as in the original diffusion model".
- $q_t$ — the forward-process distribution at step $t$ (the source does not define it in the main text;
  it refers to the Supplementary Materials for details of the diffusion model).

Note (ingest observation): the text layer splits this equation across three lines ("2",
"Rθ(R, t, y) −r", "Ldiff(θ) = Et∼[1,T],R∼qt , where T represents…"), losing the norm bars, the square
and the closing bracket. All were restored from the render.
