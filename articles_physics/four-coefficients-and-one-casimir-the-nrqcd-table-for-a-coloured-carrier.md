# __Four Coefficients and One Casimir: The NRQCD Table for a Coloured Carrier__

----> <a href="../articles_physics_simplified/four-coefficients-and-one-casimir-the-nrqcd-table-for-a-coloured-carrier_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The corner.** Corner 2, coordinate $v\to0$. The corner's field content is a two-component coloured spinor, and
this article lists what may be built from it at the first non-trivial order and what each term costs.

**The term it deletes.** The lower components of the Dirac spinor and, with them, every operator that needs an
antiquark field separately. What survives is a non-relativistic density in the upper components, and its admissible
terms are the ones this article tabulates.

**The number it prints.** Four coefficients and one Casimir. At order $1/m^2$ there are four operators – the magnetic
moment $c_F$, the Darwin $c_D$, and two four-fermion annihilation coefficients $f_1$ and $f_2$ – and all four carry the
same colour factor $C_F=\tfrac43$ at leading order. Each coefficient is $1$ plus a correction of order $\alpha_s/\pi$.

**What it refuses.** It refuses a fifth coefficient at this order, because the algebra has no other invariant. It
refuses to predict the four from one: one Casimir fixes their colour dependence and says nothing about their sizes. And
it refuses to extend the table to order $1/m^3$ without admitting $d_{ab}$, which is where the colour content stops
being a single Casimir.

**The answer.**

$$
\boxed{\;\mathcal L_{\mathrm{NR}}=\tilde{Ξ}_{\mathrm{sp}}^\dagger\Big(iD_0+\frac{\vec D^{\,2}}{2m}\Big)\tilde{Ξ}_{\mathrm{sp}}
+\frac{c_F}{2m}\tilde{Ξ}_{\mathrm{sp}}^\dagger\,\vec\sigma\cdot g_s\vec B\,\tilde{Ξ}_{\mathrm{sp}}
+\frac{c_D}{8m^2}\tilde{Ξ}_{\mathrm{sp}}^\dagger\,g_s\vec\nabla\cdot\vec E\,\tilde{Ξ}_{\mathrm{sp}}
+\frac{f_1}{m^2}\,(\tilde{Ξ}_{\mathrm{sp}}^\dagger\tilde{Ξ}_{\mathrm{sp}})^2+\frac{f_2}{m^2}\,(\tilde{Ξ}_{\mathrm{sp}}^\dagger\vec\sigma\tilde{Ξ}_{\mathrm{sp}})^2\;}
$$

**Standing.** $\tilde{Ξ}_{\mathrm{sp}}$ is the two-component coloured spinor; $\vec B$ and $\vec E$ are the chromomagnetic and
chromoelectric fields, $B_{\imath}=\tfrac12\epsilon_{\imath jk}G_{jk}$; every colour index is imported. The four
coefficients are $c_F$, $c_D$, $f_1$, $f_2$; at tree level $c_F=c_D=1$ and the $f$'s are zero.

## Fields, Representations and Admissible Terms

**The field.** One two-component spinor in the triplet: two spin states times three colours, six components, against
the Dirac field's four. The reduction from four to two is the corner's content: the antiparticle's field is not an
independent degree of freedom, so no operator may contain it.

**The admissible bilinears.** Gauge invariance requires the bilinears to be colour singlets, and Lorentz invariance in
the non-relativistic limit requires them to be built from $\tilde{Ξ}_{\mathrm{sp}}^\dagger$, $\tilde{Ξ}_{\mathrm{sp}}$ and the fields with the correct
rotation properties. The list at dimension six (order $1/m^2$ relative to the kinetic term) is short and closed: two
bilinears with a field strength and two with four spinors.

**Why the octet bilinear is absent.** A colour-octet bilinear $\tilde{Ξ}_{\mathrm{sp}}^\dagger T_{a}\tilde{Ξ}_{\mathrm{sp}}$ is not gauge invariant, and the
corner has no operator that carries it. So the effective theory's fields are colour singlets, and the coloured
carrier's colour appears only through the Casimir in the coefficients and through the potential that the matching
supplies.

**The counting, and its reason.** Four operators because the rotation group's representations at this order give
four invariant contractions: $\vec\sigma\cdot\vec B$, $\vec\nabla\cdot\vec E$, $(\tilde{Ξ}_{\mathrm{sp}}^\dagger\tilde{Ξ}_{\mathrm{sp}})^2$ and
$(\tilde{Ξ}_{\mathrm{sp}}^\dagger\vec\sigma\tilde{Ξ}_{\mathrm{sp}})^2$. There is no fifth, and the absence is a statement about the rotation group and the
gauge group together.

**One Casimir, four coefficients.** Each of the four carries $C_F$ from its colour contraction, so the colour
dependence is one number. The four coefficients' sizes are separate: $c_F$ and $c_D$ are $1$ plus a loop correction
proportional to $\alpha_s/\pi$, and $f_1$, $f_2$ start at order $\alpha_s^2$ because they need two gluon exchanges.

**What the table is for.** It is the list of what a corner-2 calculation may keep. A calculation that keeps the
Coulomb potential and the four operators has the leading and next-to-leading orders; a calculation that keeps only the
potential has the leading order and a known error of order $v^2$.

## The Effective Theory

**The matching.** The four coefficients are fixed by matching the effective theory to the density at a scale of order
$m$. The matching is a loop calculation, and its result is $c_F=1+\tfrac{\alpha_s}{\pi}\times(\text{number})$: the loop
weight appears in the coefficients, which is the corner-1 price paid inside a corner-2 calculation.

**Why four and not one.** A single coefficient would mean the four operators are one operator in disguise, and they
are not: the magnetic moment couples to spin, the Darwin term to the charge density at the origin, and the
four-fermion terms to annihilation. Each measures a different thing, so each needs its own number.

**The truncation's error.** Dropping the $1/m^3$ terms costs $v^3$, and the first of them carries $d_{ab}$, so the
truncation's error is also the point at which the colour content changes character. The table is closed at $1/m^2$ and
open above it.

**What the effective theory refuses.** It refuses to be a theory of a coloured asymptotic state, because colour
singlets only are in the table. The coloured carrier is confined by dynamics outside the corner, and the table's
singlet-only content is the corner's way of respecting that.

## The Solutions

**The table's entries.** $c_F$, the magnetic moment; $c_D$, the Darwin term; $f_1$ and $f_2$, the two four-fermion
annihilation coefficients. At leading order all four are $1$, and their colour dependence is the same $C_F=\tfrac43$.
The one-loop corrections differ: $c_F=1+C_F\alpha_s/\pi$, $c_D=1+C_F\alpha_s/\pi$ with a different finite part, and the
$f$'s carry $C_A$ pieces as well because the annihilation is not a single-gluon exchange.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The size of the corrections.** With $C_F\alpha_s/\pi=0.050$ at $6.54\times10^{-20}$, the one-loop correction to a coefficient is
five per cent, and the spread between the four is a few per cent on top of that. So the table is four numbers of order
one, each known to five per cent, and no one of them can be predicted from another.

**What the solutions establish.** Four coefficients, one Casimir, five per cent corrections, and no reduction of the
four to one. The corner's table is a measurement programme and not a prediction, which is why the article's number is
a count.

## The Regulator and the Subtraction

**The matching condition.** Each coefficient is fixed by matching a full-theory amplitude onto the effective one at the
scale $\mu=m$, and the matching is a subtraction: the effective theory's own loops are removed from the full result. The
subtraction's finite part is scheme-dependent, so each coefficient is scheme-dependent, and the table is quoted in
$\overline{\mathrm{MS}}$ with $\mu=m$.

**Why four and not five.** The algebra at order $1/m^2$ admits exactly four independent invariants for a coloured
carrier, so a fifth coefficient would be a linear combination of the four. A fit with five free parameters is
degenerate, and the degeneracy is the algebra's, not the data's.

**What the subtraction refuses.** A regulator-free table and a scheme-free prediction. Each entry is a number in a
scheme at a scale, and the corpus prints it that way; the alternative, a scheme-independent statement, is available
only for the combination that the observables use.

## The One-Loop Coefficient

**The four corrections.** $c_F$ and $c_D$ are corrected by $C_F\alpha_s/\pi=0.050$ at $6.54\times10^{-20}$; $f_1$ and $f_2$ carry
$C_A\alpha_s/\pi=0.113$ as well, because their diagrams include a gluon exchanged between the annihilating pair. So the
table's corrections are not one number but a pattern: two at five per cent and two at eleven.

**Why the pattern is the content.** The pattern is the colour structure: $C_F$ for the operators that act on a single
line, $C_A$ for the ones that act on the pair. A reader who quotes "the one-loop correction to the four-fermion
coefficients" as one number has erased the distinction the table exists to record.

**What the coefficient buys.** A five per cent correction to two entries and an eleven per cent correction to two
others, with the difference fixed by the algebra. The article's claim is that the table's four numbers are four
measurements with two error sizes, and the loop is what separates them.

## The Particular Cases

**The spin-independent case.** Setting the spin couplings to zero leaves the Darwin term and the kinetic term; the case
isolates the charge-density contact interaction.

**The annihilation-free case.** Setting $f_1=f_2=0$ leaves the two single-fermion operators; the case is the one in
which the table reduces to the magnetic and Darwin corrections.

**The pure-gauge case.** No spinor, no table. The case is the boundary at which the corner's field content vanishes.

**The QED case.** The same table without colour: three operators, no annihilation at leading order (the abelian
four-fermion terms need a box), and $\alpha$ in place of $C_F\alpha_s$. The counting difference is the colour.

## Checks

1. **The field's components.** Two spin states times three colours is six, against the Dirac field's four; the corner
   keeps the six and deletes the other two.
2. **The operator count.** Four at order $1/m^2$: $c_F$, $c_D$, $f_1$, $f_2$.
3. **The Casimir's value.** $C_F=\tfrac43$, so each operator's colour weight is $\tfrac43$ at leading order.
4. **The coefficients' leading values.** $c_F=c_D=1$ at tree level; the loop correction is of order
   $\alpha_s/\pi=3.75\times10^{-2}$, a four per cent effect.
5. **The annihilation's order.** $f_1$ and $f_2$ start at $\alpha_s^2=0.0714$ at $6.54\times10^{-20}$, so they are a seven per cent
   effect there.
6. **The truncation's cost.** Dropping $1/m^3$ costs $v^3$: $0.125$ in charm and $0.032$ in bottom.

## Summary

The corner's field is a two-component coloured spinor, and its admissible terms at order $1/m^2$ are four: the magnetic
moment, the Darwin term and two annihilation operators. All four carry one Casimir, $C_F=\tfrac43$, and each
coefficient is $1$ plus a loop correction of order $\alpha_s/\pi$.

The table is closed at this order and open above it, where $d_{ab}$ enters and the colour content stops being one
number. That closure is what makes a corner-2 calculation definable: four coefficients, one Casimir, and a truncation
error of order $v^3$.

The corner refuses a fifth operator, refuses to predict the four from one, and refuses the coloured asymptotic state.
The first two are algebra, the third is confinement arriving as a boundary condition on the table.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde{Ξ}_{\mathrm{sp}}$ | the two-component coloured spinor |
| $c_F$ | the magnetic moment coefficient, $1$ at tree level |
| $c_D$ | the Darwin coefficient, $1$ at tree level |
| $f_1$, $f_2$ | the annihilation coefficients, $\mathcal O(\alpha_s^2)$ |
| $C_F$ | $\tfrac43$ |
| $\vec B$, $\vec E$ | the chromomagnetic and chromoelectric fields |

## Further Reading

- [Colour–Coulomb](../articles_physics/colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower.html). The potential the table's operators correct.
- [The Fields and Admissible Terms of QCD](../articles_physics/the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list.html). The relativistic list this one descends from.
- [The Hyperfine Splitting as a Corner-Only Number: $3.692\times10^{-21}$ and the Scaling That Fails](../articles_physics/the-hyperfine-splitting-as-a-corner-only-number-three-point-six-nine-two-times-ten-to-the-minus-twenty-one-and-the-scaling-that-fails.html). $c_F$'s first measured consequence.
- [The Effective Theory of QCD](../articles_physics/the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale.html). Matching, done at a different cut.
