# __The Yukawa Block Above $M_{\mathrm{VR}}$: Two Structures, Three Numbers and No Phase__

----> <a href="../articles_physics_simplified/the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Rows $10$ and $11$ are the two Yukawa structures. How many coefficients does the group require, how many numbers do they carry, and does the sector violate $CP$?

**The answer.**

$$
\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1,
\qquad
\text{two contractions},\qquad
4-1=3\ \text{numbers},\qquad
\text{no phase}.
$$

Two structures because the product has two singlets; three numbers because the matter is one quartet and its conjugate, so each structure carries one complex coefficient and one rephasing removes its common phase; no phase because one generation has no rephasing invariant to carry one.

The eight numbers often quoted for this block are **not** this phase's: they are the count after the restructuring doubles the index, and they belong to the broken phase. The next-to-last section says where they come from.

## Two Structures and Not One

The product $\bar{\mathbf4}\otimes\mathbf4$ reduces to the adjoint plus the singlet.

$$
\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1,
\qquad
\Xi=\Xi_{0}+\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb1 .
$$

Each singlet contracts with one piece of $\Xi$, so there are two invariant Yukawa structures.

$$
\mathcal{L}_{Y}=y\,\bar\xi\,\Xi_{0}\,\xi+y'\,\bar\xi\,\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\xi+\text{h.c.}
$$

No sum over a copy label appears, and none can: the matter is $\mathbf4\oplus\bar{\mathbf4}$ and nothing else, so the two coefficients carry no indices at all. Each is one complex number.

The traceless contraction uses the $\mathbf{15}$; the trace contraction uses the singlet. A model that wrote only $y\,\bar\xi\Xi\xi$ would have **tied** $y'=\tfrac14y$, and the tie is a choice and not a group-theoretic fact; [the census](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html) prices it at a row and two parameters.

## Three Numbers, Not Four

Two complex coefficients are four real numbers, and one of them is a phase of the fields and not of the theory. A Dirac pair rephased by the same phase — the axial rotation, $\xi\to e^{i\alpha}\xi$ and $\bar\xi\to e^{i\alpha}\bar\xi$ — multiplies both structures by $e^{2i\alpha}$. One rotation, one removal.

| step | real numbers | removal |
|---|---|---|
| $y$, $y'$ as written | $4$ | — |
| the axial rotation of the Dirac pair | $-1$ | $y\to e^{2i\alpha}y$, $y'\to e^{2i\alpha}y'$ |
| physical | $\mathbf3$ | $\lvert y\rvert$, $\lvert y'\rvert$, $\arg(y'/y)$ |

**Three and not two.** A count that assumed both structures could be made real would report two, and would be wrong: one rotation moves both together, so it can fix one phase and not the ratio. The third number is the relative phase of the two structures, and it is a parameter of the action.

**Three and not four.** The vector rotation — $\xi\to e^{i\alpha}\xi$ with $\bar\xi\to e^{-i\alpha}\bar\xi$ — leaves both contractions alone and so removes nothing. Only the axial rotation acts on the block, and it acts once.

## No Phase, and Why

$CP$ conservation here is a count of invariants and not an assumption.

Rephasing removes one of the two phases and leaves the ratio $\arg(y'/y)$. That ratio is odd under complex conjugation and cannot be rotated away, so it looks like a candidate. It is not one, for a reason that belongs to the fermion content and not to the block: a $CP$-odd observable needs an invariant built from at least two mass terms whose relative phase no rotation can reach, and one Dirac pair supplies one mass term. Write it out, with $\langle\Xi\rangle=vD$ and $D$ traceless,

$$
m=y\,vD+\tfrac14 y'\,v\operatorname{tr}D=y\,vD,
$$

one complex number times a fixed real matrix, and the axial rotation that makes that number real is the same one already spent. There is nothing left over to be odd under conjugation.

**Correction: $y'$ is inert only at $t=0$.** The step $\tfrac14y'v\operatorname{tr}D=0$ uses $\operatorname{tr}D=0$, which holds for the traceless direction and not for the vacuum. With the corpus's own $\lambda_{5}=0$ the condensate carries a trace, $\Xi=t\mathbb 1+vD$, and then

$$
m_{\ell}=y(t-3v)+y't,\qquad m_{q}=y(t+v)+y't,
$$

so the second structure enters both lines by the same *additive* amount. It is not inert, and it does not scale the ratio either: it shifts numerator and denominator together, so $m_{\ell}/m_{q}$ departs from $-3$ in a direction fixed by the sign of $y't$. The $CP$ count below is unaffected — one Dirac pair still supplies one mass term — but the statement that row $11$ drops out of the mass matrix is a statement about the traceless point and not about the vacuum. [The Trace Direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) fixes $t$.

Two statements follow, and they are the same statement in two vocabularies. With one generation there is no mixing matrix, so there is no home for a phase of the CKM kind. And with one index there is no second mass term, so a relative phase between two Yukawa structures has nothing to interfere with.

This is a prediction and a limitation. The model's $CP$ conservation is falsifiable in the same way its mass ratio is — by being exact where the world is not.

## Where the Eight Went: the Doubling at $M_{\mathrm{VR}}$

The number eight is not wrong; it is a rung. It is the count for a Yukawa that carries a **two-valued index**, and above $M_{\mathrm{VR}}$ the matter carries one index and no other. The two-valued index is not in the phase, and this is not a loss, because the restructuring supplies it: the condensate must be a $(\mathbf4,\mathbf1,\mathbf2)$ to do its job, and a scalar that must be a doublet is a scalar whose condensation announces a two-dimensional internal space. [The rank-five article](rank-five-from-three-the-weak-factors-as-a-condensate-index.html) states the birth, and this section states its price in the Yukawa block.

At that point each structure is a $2\times2$ matrix over the new index, and the familiar count returns:

$$
y\in\mathbb{C}^{2\times2}:\quad 8-8+2=2\ \text{per matrix},
\qquad
\text{a pair}:\quad 16-8=8 .
$$

With one flavour group serving both structures and a generic pair having no stabiliser, the eight are two singular values each plus the four numbers of the relative unitary — two magnitudes, one angle, three phases. Those three phases are what makes $CP$ a live question in the broken phase, and their absence above $M_{\mathrm{VR}}$ is why the question is not live here.

So the ledger moves by five numbers and not by eight: three above, eight below, and the difference is the doubling's. Fifteen constants in all, ten of them written in this phase.

## The One Quantitative Statement

The condensate is $\langle\Xi\rangle=v\operatorname{diag}(-3,1,1,1)$, and it makes the masses unequal across the quartet.

$$
m_{\ell}=3m_{q}\quad\text{at equal } y,
$$

a factor of three from the lepton line against the spatial lines. With one coefficient multiplying all four lines the ratio needs **no identification** — the lepton and the spatial components are entries of one quartet, so one $y$ and one diagonal give $3:1$ and there is no second copy in which the two could differ. That ratio is the sector's whole quantitative content, and [the Yukawa sector's article](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html) shows it to be wrong by a factor of twenty-seven against the electron and the down quark.

So the sector's one quantitative statement misses the world, and says so. That is not a defect of the counting; **it is the counting's consequence**. The statement is the ratio at a traceless condensate, and relaxing the trace does not repair it: the ratio is $\kappa=(\tau-3)/(\tau+1)$, the data need $\tau>2.2$, and the potential's vacuum has $\tau<0$, so $\lvert m_{\ell}/m_{q}\rvert\ge2.1$ and the lepton entry carries the opposite sign. The census is worth writing because it says which single coefficient the data would have to fix, and how far off that coefficient is.

## What the Block Does Not Contain

**No generation mixing.** There is no generation index, and above $M_{\mathrm{VR}}$ there is no second index of any kind; the copy index arrives with the doubling, and with it the possibility of mixing. So there is no CKM matrix and no PMNS matrix above $M_{\mathrm{VR}}$.

**No right-handed neutrino mass.** A Majorana mass would need a symmetric contract of $\bar\xi\bar\xi$, **which the corpus declines**, and there is no singlet fermion to carry it.

No $CP$-violating phase, for the reason above.

**No second Higgs.** A second scalar would bring its own Yukawa coefficients, **and the census has exactly two**, both on the same $\Xi$.

## Checks

1. The product. $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$, two singlets.
2. The structures. Two, one per singlet, each one complex number.
3. The numbers. $4-1=3$: two magnitudes and one relative phase.
4. The tie. $y'=\tfrac14y$ costs a row and two parameters.
5. The phase. None, because one Dirac pair supplies one mass term and the axial rotation is spent on it.
6. The doubling. $2\times2$ structures give $16-8=8$, five more than the phase carries.
7. The ratio. $m_{\ell}=3m_{q}$ from $\operatorname{diag}(-3,1,1,1)$ with one $y$.
8. The falsification. The ratio is wrong by $27$ against $m_{e}/m_{d}$.

## Summary

Two Yukawa structures, because $\bar{\mathbf4}\otimes\mathbf4$ has two singlets, and each carries one complex coefficient — four real numbers, one axial rotation, three physical.

No phase survives, and that is a count: one Dirac pair gives one mass term, one rotation makes it real, and a $CP$-odd invariant needs a second.

The eight numbers belong to the broken phase, where the condensation doubles the index and the structures become $2\times2$; the doubling adds five, and fifteen in all is ten here and eight there.

The sector's one quantitative statement is $m_{\ell}=3m_{q}$, forced by one coefficient on one quartet at a traceless vacuum, and it is wrong by twenty-seven there. The traceless point costs $\lambda_{5}=-\lambda_{1}$, but freeing that coefficient does not make the ratio a free input: boundedness confines $\lambda_{5}$ to $[0,0.775]$ and the best attainable $\kappa$ inside that window is $-2.1$, so the ratio stays of the wrong sign at every admissible coupling.

## Summary of Notation

| symbol | meaning |
|---|---|
| $y$, $y'$ | the two Yukawa coefficients, one per singlet structure |
| $\alpha$ | the axial rotation's angle, the block's only rephasing |
| $\Xi_{0}$, $\operatorname{tr}\Xi$ | the two singlets' partners in $\Xi$ |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the condensate's direction |

## Further Reading

- [The Yukawa Sector of the Primordial Model](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html). The diagonalisation and the falsification.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). Rows $10$ and $11$ and the tie.
- [The Coefficients Above $M_{\mathrm{VR}}$](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). The three numbers in the ledger.
- [Rank Five From Three](rank-five-from-three-the-weak-factors-as-a-condensate-index.html). The doubling, and why the two-valued index is the weak factor.
- [The Canonical Basis Above $M_{\mathrm{VR}}$](the-canonical-basis-above-m-c-one-rescaling-three-costs-and-the-numbers-that-are-not-invariants.html). How $y'$ moves under the trace shift.
