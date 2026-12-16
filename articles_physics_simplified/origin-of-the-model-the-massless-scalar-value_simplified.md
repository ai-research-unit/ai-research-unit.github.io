# __Origin of the Model: The Massless-Scalar Value (simplified)__

----> <a href="../articles_physics/origin-of-the-model-the-massless-scalar-value.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The massless-scalar case is the primordial density read at $\mu_{\Xi}=\mu_{s}=0$. Each coefficient
owns its row whole — row $4$ and row $5$ — so the move deletes two rows and touches no other: eleven rows become
nine, the seven interaction types stay seven because mass terms are not vertex types, the ten phase parameters
become eight, and the four blocks become three. Every remaining coefficient is dimensionless, so the classical
action is dilatation-invariant, all sixteen scalars are massless at tree level, and the one-loop potential is the
only object that can generate a scale.

## The Load-Bearing Ideas

### 1. Two deletions, not a value

The scalar potential is two quadratics and four quartics:

$$
V=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

$\mu_{\Xi}$ multiplies row $4$ and $\mu_{s}$ row $5$, and neither multiplies anything else, so setting both to
zero removes exactly those rows. This is not the force-free move: $g_{4}$ sits *inside* rows $1$, $2$ and $3$
and owns no row, so there the value empties interiors and the row list stays eleven. Here the coefficients are
ordinary row coefficients. The deletions are exact, not limits, because above $M_{\mathrm{VR}}$ no observable is
held fixed while a coefficient moves.

### 2. The four counts, and the ledger

| count | parent | at $\mu_{\Xi}=\mu_{s}=0$ | why |
|---|---|---|---|
| written rows | $11$ | $9$ | rows $4$, $5$ deleted |
| interaction types | $7$ | $7$ | a mass term is not a vertex type |
| phase parameters | $10=1+2+4+3$ | $8=1+4+3$ | the two masses leave |
| constant blocks | $4$ | $3$ | the scalar-mass block empties |
| model ledger | $15=10+5$ | $13=8+5$ | the five doubling numbers are untouched |

The parameter line and the block line are two counts and not one: the parameters fall by two, the groups by
one. The types stay because the seven types are three- and four-point, and rows $4$–$5$ are two-point.

### 3. Every coefficient left is dimensionless

$g_{4}$, $\lambda_{1},\dots,\lambda_{4}$ and the three Yukawa numbers $\lvert y\rvert$, $\lvert y'\rvert$,
$\arg(y'/y)$ carry no mass dimension. Hence the classical action is invariant under
$\Xi\mapsto e^{\omega}\Xi$, $\xi\mapsto e^{3\omega/2}\xi$, $A_{\imath}\mapsto e^{\omega}A_{\imath}$,
$x\mapsto e^{-\omega}x$. This dilatation is accidental: $\mathrm{SU}(4)$ does not supply it, two coefficient
deletions buy it. The corpus's sentence is exact — the symmetry's breaking is then the whole of the mass story.

### 4. Sixteen at zero, and no massive trace

At $\Xi=0$ the Hessian is zero on all sixteen directions,

$$
m^{2}=0\quad\text{on the fifteen traceless directions and on the trace},
$$

because every surviving term is at least cubic about the origin. There is no $4\mu_{s}$ trace spectator: that
mode belongs to the massless-traceless case and is here at zero with the rest. The zeros are zero curvature at a
point, not Goldstones — a Goldstone needs a nonzero vacuum to break something, and $\Xi=0$ is not one.

### 5. The tree potential chooses no scale and, generically, no direction

On $\Xi=\phi\mathsf U_{\mathrm{dir}}$ the potential is $\phi^{4}f(\mathsf U_{\mathrm{dir}})$ with

$$
f(\mathsf U_{\mathrm{dir}})=\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}
+\lambda_{3}\bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)^{2}+\lambda_{4}\bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)^{4},
$$

homogeneous of degree four. In the interior of the boundedness cone $f>0$ on the sphere and the only stationary
point is $\phi=0$; on the boundary $f$ has zeros and a whole ray is stationary. Either way no scale is chosen,
and the direction is chosen only when $f$ is degenerate.

## The Central Question, in One Paragraph

With no quadratic term to set a scale and no tree curvature to choose a direction, what generates $v$, what
chooses $\mathsf U_{\mathrm{dir}}$, and what produces the masses? The one-loop effective potential must do all three:

$$
V_{\mathrm{eff}}(\phi\mathsf U_{\mathrm{dir}})=\phi^{4}\Bigl[f(\mathsf U_{\mathrm{dir}})+A(\mathsf U_{\mathrm{dir}})\Bigl(\ln\frac{\phi^{2}}{\mu^{2}}+(\mathsf U_{\mathrm{dir}})\Bigr)\Bigr],
$$

with $A$ from the scalar Hessian, the massive connections and the fermion determinant. The logarithm is the
trace anomaly's footprint; it fixes $\phi=v$ by dimensional transmutation, and the $\mathsf U_{\mathrm{dir}}$-dependence of $f$ and
$A$ decides which direction wins among $D$, the even split, the identity and the mixed directions. The identity
is stationary iff $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}=0$. The value of $A$, the winner and
the dilaton mass are the effective-theory article's and are not claimed here.

## What This Simplification Omits

- The refusals table, the checks list, the notation table and further reading; the argument that a traceless
  constraint is a different model; and the discussion of the sign question, which does not arise when both
  coefficients vanish.

Kept: both displays of the potential; the two-deletion statement with its contrast to the force-free move; all
five counts; the dimensionless-coefficient list and the dilatation; the sixteen-zero spectrum with the Goldstone
refusal; $f(\mathsf U_{\mathrm{dir}})$ and the two cases of its positivity; the central question with the one-loop formula, the
identity condition, and the four candidate directions.
