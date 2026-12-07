# __The Complete Action of a Model: The Integral of Any Density (simplified)__

----> <a href="../articles_physics/the-complete-action-of-a-model-the-integral-of-any-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Integrating one real scalar density over the four coordinates of the material four-position gives the action $S\equiv\frac1c\int_{\Omega}d^{4}r_{\Phi}\,\mathcal{L}$ with $[S]=\text{action}=[h]=ML^{2}T^{-1}=1$ — and for any density, not one model's — because the integral is linear, so every count of the density survives it, and its dimension is fixed twice over, by the density as an energy per volume and by the measure as four lengths with the conversion $1/c$ beside them, and every name in that count is one, so the action is a pure number.

## The Load-Bearing Ideas

### 1. The expression, and the four pieces in it

Four things stand in $S=\frac1c\int_{\Omega}d^{4}r_{\Phi}\,\mathcal{L}$ and each is a choice the rest of the article uses: $\mathcal{L}$ is one real scalar density on the material frame, an energy per volume; $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the volume element of the material four-position, four lengths; $1/c$ is the conversion that turns a temporal length into a time; and $\Omega$ is the region integrated over, with its boundary $\partial\Omega$. The temporal coordinate is the length $r'_{t}=ct'$ and not a time, so the measure carries $L^{4}$ and the seconds enter once, in front — and the older writing is the same number, since with $d^{4}x=dt'\,d^{3}r=(dr'_{t}/c)d^{3}r=d^{4}r_{\Phi}/c$ the two integrals differ only in where the conversion sits. The integral is linear: for $\mathcal{L}=\sum_{k}\mathcal{L}^{(k)}$, $S=\sum_{k}S^{(k)}$ — no coefficient changed, no row added, no row removed — so a reader who counts on the action counts the same rows as one who counts on the density, and that is why the model articles' counts are stated once, in the density.

### 2. The dimension is a count of three factors

Action is a dimension in its own right — the one in which $h$ is quoted — and the three factors are taken one at a time:

$$
[d^{4}r_{\Phi}]=L^{4},\qquad [1/c]=TL^{-1},\qquad [\mathcal{L}]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2},
$$

$$
[S]=[1/c]\,[\mathcal{L}]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1}=1,
$$

an action, an energy times a time, a momentum times a length; the exponents add and nothing else happens, and with $M=L=T=1$ the sum is one. The conversion and the measure together are $L^{4}\cdot TL^{-1}=L^{3}T$, a volume times a time — the four-volume of the older writing — and they meet the density exactly as the four-volume did: the $L^{-1}$ against the $L^{3}$ leaves $L^{2}$, the $T^{-2}$ against the $T$ leaves $T^{-1}$, and the mass stands alone; $ML^{2}T^{-1}$ is what the survivors multiply to, and at the Planck values it is one. The number four appears twice and is a parameter neither time — once as the four coordinates of $\tilde R_{\Phi}$, once in the length count of the density where three inverse lengths are divided out — and no row of any density is multiplied by four; a reader who finds a four in a coefficient has found a group's dimension or a count of fields. The consequence is that the number $2\pi S$ is a pure number.

### 3. Two constants, neither of them a parameter

$c$ stands in the measure as an exchange rate between a time and a length — $r'_{t}=ct'$ defines the fourth coordinate, so $c$ is the speed of light in Planck units and multiplies no field and no row, and at $c=1$ the rate is the identity. $h$ stands in the phase as an exchange rate between an action and a count — $2\pi S$ is the number of cycles in a configuration's phase, so $h$ is the action per cycle, and it is one. Each converts one thing into another and neither measures the strength of anything, which is why a density can be written without either and an action is read through both. $k_{B}$ is not here: it converts an energy into a temperature, stands in the thermal weight and not in the phase, and belongs to the thermal category — a reader expecting three constants should expect two, because a four-volume and a phase are the two objects the two constants convert. No row of any density is proportional to $h$ or $c$, but two kinds of coefficient carry them as units: a mass enters a quadratic row as its wave number $mc$, and a coupling enters a cubic row as $g\sqrt{c/(2\pi)}$ made dimensionless; the parameters themselves — masses, couplings, the vacuum expectation value, the mixing angles — are free of both, which is the corpus's statement that the density is classical and the constants are the units of its quantum reading.

### 4. What the integral adds

| what the integral adds | what the density has instead |
|---|---|
| a functional of the configuration over $\Omega$ | a function of one point |
| a variational principle, $\delta S=0$ | an expression with no extremum property |
| a phase, $2\pi S$ | nothing: a density has no phase |
| additivity over a partition of $\Omega$ | pointwise addition only |
| boundary data on $\partial\Omega$ | no boundary at all |

The density at $r$ knows the fields at $r$; the action knows the configuration everywhere in $\Omega$, and every statement that quantifies over configurations — stationarity, convexity, the Legendre transform, the effective action — belongs to the integral. Varying $\tilde\Xi\mapsto\tilde\Xi+\delta\tilde\Xi$ and integrating by parts once gives $\delta S$ as a volume term plus a surface term with outward normal $n_{\imath}$ and surface element $d^{3}\sigma_{\imath}$; for variations vanishing on $\partial\Omega$ the surface term is zero, and $\delta S=0$ gives $\partial\mathcal{L}/\partial\tilde\Xi-\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\frac{\partial\mathcal{L}}{\partial(\partial\tilde\Xi/\partial r_{\imath})}=0$, the Euler–Lagrange equation — the step at which the density's content becomes an equation, and the only use the integral is put to classically. The quantum weight is $e^{2\pi iS}$ and exists only for the integral, since a density has no phase; the two readings of it are the same statement, $2\pi S$ counting cycles and $iS$ over the reduced constant $\frac{1}{2\pi}$ being an imaginary action divided by a constant of the same dimension, and their equality is $[S]=1$. Additivity is exact because the integral is: $S_{\Omega}=S_{\Omega_{1}}+S_{\Omega_{2}}$ for a partition with overlap of measure zero — the density additive pointwise, the action additive over regions, which is what makes an action a quantity a region can own.

### 5. What the integral does not change

Not the number of terms (it is linear and preserves finite sums), not the number of vertices (a vertex is a piece of a row, and the integral of a row is one integral whatever is expanded inside it), not the number of blocks (a block is a group of rows closed under a symmetry, and the grouping is the density's), not the number of parameters (a parameter is a coefficient and no coefficient is touched), not the dimensions of the rows, not the equation of motion's order (one integration by parts per derivative, and the density's order is unchanged), and not the field content (the integral sums the fields the density names and introduces none). The one thing it changes is the status of each: a count is a count of the integrand before the integral and of the action after it, so "the action has fifty-three vertices" is shorthand for "the density that this action integrates has fifty-three" — harmless once stated, misleading once forgotten, since no vertex is a vertex of an integral. Nor does it decide the model: two densities with their own rows and parameters are integrated by the same formula, which is why this article can be written once and the density article cannot — the operation is generic and the content it operates on is not.

## What the Article Does Not Claim

- It does not choose a model: the four declarations, the filters and the closure count belong to the other articles, and this one begins with one density in hand.
- It does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$.
- It does not quantise: the path integral is named only to say what the dimension is for.
- It does not make the action the same number as the density's count: the counts survive as counts of the integrand, and only their status changes.

## Five-Sentence Summary

1. The action is $\frac1c\int_{\Omega}d^{4}r_{\Phi}\,\mathcal{L}$, with the density an energy per volume, the measure four lengths, the conversion $1/c$ turning a temporal length into a time, and $\Omega$ the region.
2. The dimension is $L^{4}\cdot TL^{-1}\cdot ML^{-1}T^{-2}=ML^{2}T^{-1}$, and every name in it is one, so $[S]=[h]=1$ and $2\pi S$ is a pure number.
3. $c$ is the exchange rate between time and length and $h$ between action and count, each equal to one; neither is a parameter, and $k_{B}$ belongs elsewhere.
4. The integral adds a functional, a variational principle, a phase, additivity over regions and boundary data — none of which a density has.
5. It changes no term, vertex, block, parameter, row dimension, equation order or field content, only their status as counts of the integrand.

## One-Sentence Version

Integrating any model's density over four material lengths with $1/c$ in front yields an action whose dimension is $h$'s, and the integral's contribution is a functional, a variational principle, a phase, additivity and boundary data — never a change in what the density contains.

## What This Simplification Omits

- The fuller conventions (the unit metric, the plain weight $\varepsilon$ as a sign vector, the point and the index conventions, the brackets and the region), the exponent reading of the dimension, the boundary-term and zero discussion in full, the truncation and tower section, the two instances and the five checks table, the companion articles, the summary of notation, the summary, and the further reading.

Kept: the expression with its four pieces, the $d^{4}x$ equivalence and the linearity computation; the full dimension count with the three factors, the four-volume reading of the exponents and the twice-appearing four; the two constants with their exchange-rate readings, the $k_{B}$ exclusion, the $mc$ and $g\sqrt{c/(2\pi)}$ entries and the parameter statement; the five-row "what the integral adds" table with the Euler–Lagrange derivation, the surface term, both phase readings and the additivity identity; the seven unchanged items and the status remark with the fifty-three-vertices shorthand; and the disclaimers.
