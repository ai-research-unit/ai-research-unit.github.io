# __The Gauge Self-Interactions: Two Triple Vertices and Four Quartic Vertices Inside Four Field Strengths (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The four field strengths contain six interaction structures in the electroweak sector — two triple vertices and four quartic — and the gluon field strength contains the colour analogues of two of them, and no new constant appears: every coefficient is a product of couplings the quadratic pieces already carry.

$$
\{3g,4g\}\subset-\tfrac14GG,\qquad\{\gamma WW,\ ZWW,\ W^4,\ WWAA,\ WWZZ,\ WWAZ\}\subset-\tfrac12W_+W_-.
$$

Eight and not six because the gluon piece contributes the three-gluon and four-gluon vertices, the colour analogues of the first two; the census separates the six electroweak structures, which is why the piece count is forty-seven and the vertex count fifty-three. All eight are standard, and what the article adds is that the eight are one family with one tensor structure per pair of leg types.

**The block.** These structures are the gauge self-interactions inside $\mathcal L_1$: they are vertices within the four curvatures, not rows of their own, in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. The gluon pair: one number squared and one number

$$
\Gamma_{abc,\imath\jmath\rho}(k_1,k_2,k_3)=-g_sf_{abc}\bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\bigr],
$$

with all momenta incoming, $g_s$ the strong coupling and $f_{abc}$ the structure constants; the colour factor is the structure constant and nothing else, and the Lorentz structure is antisymmetric under exchange of two legs, as the colour factor is.

$$
\Gamma_{abcd,\imath\jmath\rho\sigma}=-i\,g_s^2\bigl[f_{abe}f_{cde}((g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho})+\text{two permutations}\bigr].
$$

The two coefficients are one number squared and one number: the four-gluon vertex is the square of the three-gluon vertex's colour factor because both come from the same commutator term. A theory with a three-gluon vertex of strength $\kappa g_s$ would have a four-gluon vertex of strength $\kappa^2g_s^2$, and the equality is the statement that the curvature is the commutator of one covariant derivative and not an independent object.

### 2. The electroweak triples: one tensor structure, two coefficients, one ratio

$$
\Gamma_{\gamma WW,\imath\jmath\rho}=i\hat e \bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\bigr],
$$

and the $Z$ rule is the same with $\hat e$ replaced by $\hat g\cos\theta_W$ (with $e$ the electric charge, $g$ the weak coupling and $\theta_W$ the mixing angle), so

$$
\frac{g_{ZWW}}{g_{\gamma WW}}=\frac{\hat g\cos\theta_W}{\hat e}=\frac{\cos\theta_W}{\sin\theta_W}=\cot\theta_W.
$$

There is no three-$W$ vertex because of charge conservation: three $W$ fields carry charges $\pm1$ and cannot sum to zero unless one is neutral, and the neutral member of the triplet is $W_{3}$, whose couplings are the $\gamma$ and $Z$ rules above — the absence is the $\mathrm{U}(1)_{\mathrm{em}}$ selection rule and not an artefact of normalisation.

### 3. The electroweak quartics: four structures, one tensor bracket, four coefficients

$$
\Gamma_{4V,\imath\jmath\rho\sigma}=-i\,c_{4V}\bigl[2\delta_{\imath\jmath}g_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}\bigr],
$$

with $c_{4V}$ one entry of the table and the indices $\imath\jmath$ on one $W$ pair, $\rho\sigma$ on the other.

| Structure | $c_{4V}$ | Written with $e$ and $\theta_W$ |
|---|---|---|
| $W_+W_-W_+W_-$ | $\hat g^2$ | $\hat e^2/\sin^4\theta_W$ is not the useful form; the coefficient is $\hat g^2$ |
| $W_+W_-AA$ | $\hat e^2$ | $\hat g^2\sin^2\theta_W$ |
| $W_+W_-ZZ$ | $\hat g^2\cos^2\theta_W$ | $\hat e^2\cot^2\theta_W$ |
| $W_+W_-AZ$ | $\hat e\hat g\cos\theta_W$ | $\hat e^2\cot\theta_W$ |

The four coefficients are one product: each is the product of the two couplings the corresponding pair of legs carries — the charged pair carries $g$ twice, through its two $W_{3}$ couplings, and the neutral pair carries whichever of $\hat e$ and $\hat g\cos\theta_W$ its two legs have, the $AZ$ entry carrying one of each. The ratio test is one line: $c_{WWAA}c_{WWZZ}=c_{WWZ}^2$, because the middle entry is a geometric mean — an identity checking that the four come from one square and not from four independent parameters.

### 4. Four families and eight monomials

The eight monomials group by tensor structure: one triple-gluon, one quartic-gluon, two triple electroweak sharing one structure, and four quartic electroweak sharing one structure — four families. It is the six electroweak structures that the census adds to the piece count, giving $47+6=53$. And the family is the useful unit because it is the object one gauge invariance constrains: the two triple electroweak couplings are tied by the same rotation angle and the four quartic ones by the same two couplings — counting families counts constraints, and counting monomials counts measurement channels.

### 5. Why no new constant

Gauge invariance, as a counting statement: the eight coefficients are functions of three numbers — $g_s$ for the gluon pair, and $e$ and $\theta_W$ for the six electroweak structures — and a theory with independent triple and quartic couplings would fail the Ward identities that the gauge invariance of the four kinetic pieces enforces.

The precise form: if the triple coupling is written $\kappa \hat g\cos\theta_W$ and the quartic $\hat g^2\cos^2\theta_W$, then $\kappa\neq1$ is a theory in which the curvature is not the commutator of the covariant derivative that couples to the fermions; the deviation is measurable, since it changes the $W$ pair production cross section, and the measurement is a measurement of $\kappa=1$ and not of a new parameter.

What the corpus's framework adds is nothing: the eight coefficients are imported with the rest, and the algebra's role is exhausted at the $\mathrm{U}(2)$ ceiling. The one structural statement it makes is that the gluon pair has no algebra element to live in.

### 6. What the structures cost

The pieces do not change — the four kinetic pieces are four rows of the forty-seven — but the vertex count does: four pieces, eight structures inside them, and $53=47+6$ vertices of the list. The eight are not eight parameters but eight functions of three: a reader who counts vertices and calls them parameters will overcount the theory by five, and the parameter count of eighteen constants is the correction.

## Five-Sentence Summary

1. The four field strengths hide eight interaction structures: two triple and four quartic in the electroweak sector, plus the three-gluon and four-gluon vertices as the colour analogues of the first two.
2. The four-gluon coefficient is the square of the three-gluon one because both descend from a single commutator term in the curvature.
3. The $\gamma WW$ and $ZWW$ rules share one tensor structure with ratio $\cot\theta_W$, and no three-$W$ vertex exists because charge conservation forbids it.
4. The four quartic coefficients are products of the couplings on their legs — $\hat g^2$, $\hat e^2$, $\hat g^2\cos^2\theta_W$, $\hat e\hat g\cos\theta_W$ — tied by $c_{WWAA}c_{WWZZ}=c_{WWZ}^2$.
5. All eight coefficients are functions of three numbers, so $\kappa=1$ is measured rather than chosen, the vertex count rises from $47$ to $53$, and counting vertices as parameters would overcount by five.

## One-Sentence Version

Eight gauge self-interaction vertices sit inside four kinetic pieces as products of only three couplings, with the four-gluon strength the square of the three-gluon one and the electroweak quartics tied together by a geometric-mean identity.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the QCD, $W$–$Z$ and $\mathrm{U}(2)$-ceiling articles.

Kept: the claim with both containment relations; the eight-versus-six explanation; the standing; both gluon vertices with their full tensor structures and the $\kappa$, $\kappa^2$ argument; both triple electroweak rules; the $\cot\theta_W$ ratio; the no-three-$W$ charge argument with $W_{3}$; the quartic tensor bracket; the full four-row coefficient table; the product-of-couplings explanation; the geometric-mean ratio test; the four-family grouping with $47+6=53$; the constraints-versus-channels remark; the three-numbers argument and the Ward-identity reason; the $\kappa\neq1$ measurable deviation and cross-section consequence; the framework-adds-nothing statement; the colocation argument; the pieces/structures/vertices counts; and the overcount-by-five warning.
