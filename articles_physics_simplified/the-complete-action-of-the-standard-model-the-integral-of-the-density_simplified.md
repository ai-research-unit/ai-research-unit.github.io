# __The Complete Action of the Standard Model: The Integral of the Density (simplified)__

----> <a href="../articles_physics/the-complete-action-of-the-standard-model-the-integral-of-the-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The action is the density integrated over the four coordinates of the material four-position, divided once by the speed of light,

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal{L},\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h],
$$

and integrating it adds no row, no vertex, no block and no parameter — because the integral is linear, every count of the density survives it, and the only thing that changes is the dimension.

The scope is the same as the density article's: this is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation, the leading term of the SMEFT action and not the whole of it — the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone.

## The Load-Bearing Ideas

### 1. The measure, the conversion, and the dimension

The measure is four lengths: $d^{4}r_\Phi=dr'_t\,dr_x\,dr_y\,dr_z$, the product of the four coordinates of the material four-position, each in metres, with the temporal coefficient $r'_t$ a length and $r'_{t}$ never written $x^0$. In the older writing $d^{4}x=dt\,d^{3}x=(dr'_t/c)\,d^{3}r=d^{4}r_\Phi/c$, so the two displays are the same number: one counts a time and three lengths, the other four lengths and a division by $c$.

The dimension is fixed twice over. The measure contributes

$$
[d^{4}r_\Phi]=[dr'_t][dr_x][dr_y][dr_z]=L^{4},\qquad [1/c]=TL^{-1},
$$

and the density is an energy per volume, $[\mathcal{L}]=ML^{2}T^{-2}/L^{3}=ML^{-1}T^{-2}$, so

$$
[S]=[1/c][\mathcal{L}][d^{4}r_\Phi]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1},
$$

a joule-second — an energy times a time, a momentum times a length. The conversion and measure together are $L^{3}T$, a volume times a time, and they meet the density as the four-volume did; read without the $1/c$ the integral would be $ML^{3}T^{-2}$, an action times a velocity, which is wrong.

Units are kept honest: time, length and mass remain three dimensions $T$, $L$, $M$, with neither $c$ nor $h$ set to one, and the constant of action is written $\frac{h}{2\pi}$ and never given a private name — a dimension check made with $h$ at $2\pi$ beside $c$ at one would be checking the shortcut rather than the density.

### 2. What the integral adds, and what it does not

A functional rather than a function: $\mathcal{L}(r)$ depends on the fields and their first derivatives at one point, while $S$ depends on the field configuration over the whole region, so two configurations agreeing at a point and differing elsewhere have the same density there and different actions — every statement about a functional, stationarity, convexity, the Legendre transform, belongs to the integral.

A variational principle: the equations of motion are the stationarity conditions of $S$ under variations vanishing on the boundary,

$$
\frac{\delta S}{\delta\tilde{\Xi}(r)}=\frac{\partial\mathcal{L}}{\partial\tilde{\Xi}}-\sum_\mu\varepsilon_\mu\frac{\partial}{\partial r_\mu}\frac{\partial\mathcal{L}}{\partial\bigl(\partial\tilde{\Xi}/\partial r_\mu\bigr)}=0,
$$

with $\tilde{\Xi}$ the generic algebra-valued field and $\varepsilon=(1,-1,-1,-1)$ the metric weight — the right-hand side is local and the left-hand side an integral, and only the action states what is held fixed at the boundary and why the boundary term may be dropped.

A coupling to the phase: the action is what the path integral exponentiates, no local density is exponentiated, and this is the one place where the dimension becomes a physical statement rather than bookkeeping, since $2\pi S/h$ must be an angle. A global object with boundary data: the value of $S$ depends on the region and the boundary conditions, and two Lagrangians differing by a total derivative give the same equations of motion and different actions on a region with a boundary.

What the integral does not add: no parameter, because it is linear and carries no coefficient; no vertex, because the vertices sit inside the curvatures; no field, because the measure integrates the fields the density is built from; and no row, because the only local term integrating to something with no density counterpart is a total derivative.

### 3. Boundary terms and the parameter with no row

A total derivative integrates to a surface term,

$$
\frac{1}{c}\int_\Omega d^{4}r_\Phi\sum_\mu\varepsilon_\mu\frac{\partial V_\mu}{\partial r_\mu}=\oint_{\partial\Omega}\sum_\mu\varepsilon_\mu\,d\Sigma_\mu V_\mu,
$$

so such a term contributes nothing to the equations of motion in the interior and a boundary term to the action — which is why the density's census excludes it before the row count begins, and the action is where that exclusion becomes visible as a boundary condition rather than a deletion.

The one parameter with no row is a property of the integral: the vacuum angle multiplies the topological density, which integrates to a surface term, so it is a number in the action's accounting and not a row of its pieces.

### 4. The truncation and the tower

$S_{\mathrm{SM}}$ is the leading term of an effective action,

$$
S_{\mathrm{SMEFT}}=\frac{1}{c}\int d^{4}r_\Phi\Bigl[\mathcal{L}_{\mathrm{SM}}^{(4)}+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal{O}_i^{(d)}\Bigr],
$$

with $\Lambda$ the scale of the tower: an operator $\mathcal{O}_i^{(d)}$ has mass dimension $d$ and its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$, so the product carries four powers like every row of the truncation — the tower changes the value of $S$, not its dimension, and the truncation's error is the integral of the tower, whose first neglected term is dimension five.

The loop expansion is an expansion in the constant of action, $\Gamma=S+\frac{h}{2\pi}\Gamma_1+\left(\frac{h}{2\pi}\right)^2\Gamma_2+\cdots$ with $\Gamma_1$ dimensionless, so every term carries the dimension of $h$ — which is why the dimension of the action is not decoration but the expansion parameter of the quantum theory, the classical action being its zeroth term.

### 5. What the integral does not change

| Quantity | In the density | In the action | Why the number is the same |
|---|---|---|---|
| terms | $47$ | $47$ | the integral of a sum of $47$ terms is a sum of $47$ integrals |
| Proca rows | $2$ | $2$ | rows $48$ and $49$ are integrated with line 3 |
| rows, total | $49$ | $49$ | the two counts above add to the same total |
| vertices | $53$ | $53$ | $53=47+6$: the rows at their own order plus the six gauge structures |
| blocks | $20$ | $20$ | the integral preserves a grouping closed under the gauge symmetry |
| parameters | $19$ | $19$ | the integral carries no coefficient, so no number is introduced or removed |
| dimension of each row | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure and the conversion contribute $L^{3}T$, the dimension of $h$ |

The one entry that changes is a dimension, and it changes by the measure: everything that counts pieces is untouched, and the only consequence is that a density becomes an action, which is the density times $L^{3}T$. The row count is closed under integration: a closed list of forty-nine rows whose pieces all carry the density's dimension integrates to a closed list of forty-nine integrals, with no term of the action that is not the integral of a row or of a total derivative — so a reader who wants to enumerate the action enumerates the density and writes an integral sign in front.

The invariance remark: the density before a gauge is fixed is a gauge scalar, since a gauge transformation is a field redefinition at each point and the measure over a region with fixed metric is invariant; the display is written after the gauge is fixed, in unitary gauge, so its gauge invariance is not manifest — it is one representative of the scalar and not the scalar itself.

## Five-Sentence Summary

1. The action is the density integrated over four lengths and divided once by $c$, with the integrand unchanged from the density article.
2. Its dimension is fixed by the measure $L^{4}$, the conversion $TL^{-1}$ and the density $ML^{-1}T^{-2}$, giving $ML^{2}T^{-1}$, the dimension of $h$.
3. The integral adds a functional, a variational principle, a phase coupling with $2\pi S/h$ an angle, and boundary data, and adds no parameter, vertex, field or row.
4. Total derivatives integrate to surface terms, which is why they are excluded from the row count and why the vacuum angle is a parameter of the action rather than a piece.
5. The tower above dimension four changes the value of $S$ and not its dimension, and the loop expansion in $h/(2\pi)$ makes that dimension the expansion parameter of the quantum theory.

## One-Sentence Version

Integrating the density over four lengths and dividing by $c$ leaves every count — forty-seven, forty-nine, fifty-three, twenty, nineteen — intact and changes only the dimension, from an energy per volume to a joule-second.

## What This Simplification Omits

- The notation table, further reading, the printed eight-line integrand reproduced in full, the five checks section, the discussion of the point $r$ and the index letters, the field-dimension table, and the cross-references to the density, gravitational-action, SMEFT and $\mathrm{SU}(4)$ articles.

Kept: the claim with the boxed action and dimension; the scope statement with the SMEFT caveat; the measure's four lengths with the older-writing equivalence; the full dimension derivation with both counter-checks; the unit discipline about $c$, $h$ and $\frac{h}{2\pi}$; all four things the integral adds; all four things it does not; the surface-term identity; the vacuum angle's status; the SMEFT action with the $d$ and $4-d$ dimension count and the error being an integral; the loop expansion; the seven-row unchanged-counts table with every number; the dimension-changes-by-the-measure conclusion; the closure under integration; and the unitary-gauge invariance remark.
