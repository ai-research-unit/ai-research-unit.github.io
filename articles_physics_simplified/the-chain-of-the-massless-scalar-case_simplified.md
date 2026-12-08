# __The Chain of the Massless-Scalar Case: A Gaussian With Sixteen Zero Modes and the Determinant That Needs the Loop (simplified)__

----> <a href="../articles_physics/the-chain-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The chain's objects are the parent's; the scalar Gaussian is not. With both quadratics deleted the
Hessian vanishes at $\Xi=0$ on all sixteen components, so the free scalar is sixteen massless copies of one
field, every constant shift is a zero mode, and the free determinant diverges. With no mass anywhere the loop
expansion is organised by the quartics, and the one-loop potential is the first and only nontrivial term.

## The Load-Bearing Ideas

### 1. The functional

$$
Z[J]=\int\mathcal D\Xi\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,\mathcal Dc\,\mathcal D\bar c\;
\exp\Bigl(2\pi i\bigl(S+\text{sources}\bigr)\Bigr),\qquad W=-\frac{i}{2\pi}\ln Z,\qquad \Gamma=W-\int J\Phi .
$$

The measures, the sources, the ghost insertion and the fermion determinant
$\det(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1)$ are the parent's. Only the two quadratic terms are
missing from $S$.

### 2. The scalar Gaussian

$V$ is homogeneous of degree four, so $\partial^{2}V$ is homogeneous of degree two and vanishes at the origin:

$$
H(0)=0,\qquad S^{(2)}_{\text{free}}=\int\eta\,(-D^{2})\,\eta .
$$

The free scalar is sixteen copies of one massless field. No direction has a gap — the sibling case had one, and
that single mass was enough to give its determinant a scale.

### 3. The zero modes and the flat volume

A constant $\eta$ has $D^{2}\eta=0$, so every constant shift of the sixteen components is a zero mode; the
determinant vanishes and $Z_{\text{free}}$ is undefined without a finite volume and an infrared regulator. In a
finite volume

$$
Z_{\text{free}}=\prod_{k}\bigl(k^{2}\bigr)^{-8},
$$

and the $k=0$ factor is the divergence. The constant-mode integral is a non-compact flat direction, so the
free theory has no normalisable ground state in infinite volume; the quartic rescues the interacting one.

### 4. The loop counting, reorganised

The loop expansion is an expansion in $\frac{\lambda_{i}}{2\pi}$, $\frac{g_{4}^{2}}{2\pi}$ and $\frac{y^{2}}{2\pi}$, with logarithms
$\ln(k^{2}/\mu^{2})$; there is no mass to organise it by. So the one-loop coefficient is a sum of *squares* of
couplings — $\operatorname{tr}H^{2}$, $g_{4}^{4}\sum w^{2}$, $y^{4}$ — and never a sum of masses. The term that
is not a square is $B$, which carries the $\ln k_{i}$ and hence the direction dependence.

### 5. What the chain hands on

The tree $\Gamma$ is $S$; the one-loop $\Gamma$ is $\tfrac12\operatorname{STr}\ln$ of the quadratic operator; the
two-loop term is the first with a vertex. The chain's verdict is that the one-loop term is the whole quantum
content of the case, and it hands the computation to the regulator article and then to the effective-theory
article.

## What This Simplification Omits

- The checks list, the notation table, the discussion of the ordinary mass-counting and of the three functionals
  in the expansion, and further reading.

Kept: the functional with the parent's parts named; $H(0)=0$ with sixteen massless copies; the zero modes, the
product form and the flat volume; the reorganisation by quartics with the squares-of-couplings statement; and
the hand-off to the regulator and the effective theory.
