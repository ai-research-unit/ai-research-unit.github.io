# __The Second Coefficient: Why $b_0$ and $b_1$ Are Scheme-Independent (simplified)__

----> <a href="../articles_physics/the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The first two coefficients of the beta function survive any mass-independent change of scheme and the third does not; the known values of $b_1$ are quoted, the two-loop fixed point is read off, and the corpus's "about two per cent" is labelled for what it is — an order-of-magnitude estimate, not a computation.

## The Load-Bearing Ideas

### 1. The series

$$
\beta_g=-g\,a\left(b_0+b_1a+b_2a^{2}+\cdots\right),\qquad a=\frac{g^{2}}{16\pi^{2}},
\qquad
\beta_\alpha=-\frac{b_0}{2\pi}\alpha^{2}-\frac{b_1}{8\pi^{2}}\alpha^{3}-\cdots .
$$

### 2. The scheme argument, in four lines

With $g'=g(1+\kappa_1a+\cdots)$:

$$
\beta'(g')=(1+3\kappa_1a)\left(-g\,a\,b_0-g\,a^{2}b_1\right)
=-g\,a\,b_0-g\,a^{2}(b_1+3\kappa_1b_0),
$$

and the inversion $g=g'(1-\kappa_1a'+\cdots)$ adds $+3\kappa_1g'a'^{2}b_0$ to the first term, cancelling it exactly. Hence $b_0$ and $b_1$ are the same in every scheme; at third order three contributions and two cancellations leave a residual, so $b_2$ is not.

### 3. The values

$$
\text{pure Yang–Mills: } \tfrac{34}{3}C_A^{2};\qquad
\text{QCD: } 102-\tfrac{38}{3}N_f;\qquad
\text{SYM: } 6C_A^{2}\ \text{with}\ b_0=3C_A .
$$

The SYM row comes from expanding the exact NSVZ expression, and it is the check that fixes $b_1$'s normalisation.

**What the corpus does not quote:** the primordial $b_1$. It needs the adjoint scalar's two-loop contribution, which no article computes, and that omission is the reason the corpus's two-loop number is an estimate.

### 4. The conformal window

$$
\alpha^{*}=-\frac{4\pi b_0}{b_1},
$$

positive exactly when $b_0$ and $b_1$ differ in sign. At $\mathrm{SU}(3)$: no fixed point at $N_f=6$; $5.236$ at $N_f=9$; $0.754$ at $N_f=12$; $0.0416$ at $N_f=16$. The perturbative window runs from $b_1=0$ at $N_f=8.0526$ to $b_0=0$ at $N_f=16.5$; the upper edge is exact at one loop, the lower edge's location is scheme-independent, but the true boundary is set by chiral symmetry breaking and is only estimated by $b_1=0$.

### 5. The corpus's "two per cent", labelled

What it is: a calibration — at $\alpha_s\approx0.3$ the known QCD two-loop correction is about ten per cent, the second term scales with $\alpha$, so at $\alpha_4=0.058$ it is $10\%\times0.058/0.3\approx2\%$; in the $\pi$ normalisation, $b_1a/b_0$ with $a=0.0046$ and $b_1/b_0\approx5$ gives the same two per cent. What it is not: a diagram was not evaluated, the scalar's two-loop term is absent, and no primordial $b_1$ is stated. What it is good for: the truncation error at the matching scale is small, it grows logarithmically, and a few per cent cannot change a sign or move a zero by a factor.

To make it a computation: evaluate the two-loop vacuum polarisation with a real adjoint scalar, extract the pole in a stated scheme, add $-\frac{g^5}{(16\pi^2)^2}b_1$ to the running. Standard work, and more than a footnote — which is why the corpus's number stays a heuristic.

## Five-Sentence Summary

1. $b_0$ and $b_1$ are scheme-independent because a scheme change is a coordinate change and the shift in the second coefficient cancels against the inversion of the first.
2. At third order the cancellation fails, so $b_2$, $\Lambda$, read as a number,, and any "two-loop correction" quoted without a scheme are scheme-dependent.
3. The values are $\frac{34}{3}C_A^2$ for pure Yang–Mills, $102-\frac{38}{3}N_f$ for QCD, and $6C_A^2$ for super-Yang–Mills, the last from the exact NSVZ expression.
4. The two-loop fixed point $\alpha^{*}=-4\pi b_0/b_1$ is physical between $8.0526$ and $16.5$ flavours.
5. The corpus's two-per-cent figure is an order-of-magnitude estimate with a stated purpose, not a computation, and the missing ingredient is the primordial $b_1$.

## One-Sentence Version

Two coefficients survive a change of scheme and the third does not; the corpus's two-loop number is an estimate precisely because the third-order and scalar-sector information is not computed.

## What This Simplification Omits

- The four-line argument's intermediate algebra is compressed to two displays; the third-order failure's arithmetic, the fixed-point table's derivation, the "how to make it a computation" list in full, and the notation table are omitted.
- The check list is folded into the five ideas.

Kept: the series and its $\alpha$ form; the cancellation argument and the reason it fails at third order; all three known values with the NSVZ normalisation check; the fixed-point formula with four numeric rows and both window edges; and the estimate's content, its three uses and its missing ingredient.
