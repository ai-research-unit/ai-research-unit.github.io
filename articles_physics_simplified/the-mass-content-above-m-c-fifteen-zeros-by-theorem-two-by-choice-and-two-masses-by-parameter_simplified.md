# __The Mass Content Above $M_{\mathrm{VR}}$: Fifteen Zeros by Theorem, Two by Choice, and Two Masses by Parameter (simplified)__

----> <a href="../articles_physics/the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Of the phase's three sectors the fifteen connections are massless by theorem, the eight Weyl fields are massless by choice, and the sixteen-component scalar carries two masses by parameter — three verdicts of three different kinds, and the difference of kinds matters more than the numbers.

| sector | count | spin | mass | why |
|---|---|---|---|---|
| connection $A_{\imath}$ | $15$ | $1$ | $0$ | gauge invariance forbids it |
| Weyl fields $\xi$ | $16$ | $\tfrac12$ | $0$ | chosen, not protected |
| scalar $\Xi$ | $16$ | $0$ | $\ne0$ | nothing forbids it |

## The Load-Bearing Ideas

### 1. Seventy-eight degrees of freedom, three different objects

$$
\underbrace{15\times2}_{\text{connections}}+\underbrace{8\times2}_{\text{Weyl fields, two states each}}+\underbrace{16}_{\text{scalars}}=62 .
$$

The three rows are three different objects and not three copies of one: the connection is one field in the adjoint, so its fifteen is fifteen components of one object with one coupling; the eight Weyl fields are four copies of $\mathbf{4}\oplus\bar{\mathbf{4}}$ as Weyl multiplets — four in the $\mathbf{4}$ and four in the $\bar{\mathbf{4}}$; the scalar is one Hermitian matrix whose sixteen is the algebra's count, $\mathbf{15}\oplus\mathbf{1}$. A mass is a quadratic term in one of the three kinetic structures, and the three candidates are

$$
\tfrac12m^2A_{a,\imath}A_{a,\imath},\qquad \sum_{\alpha,\beta}m_{\alpha\beta}\,\bar\xi_\alpha\xi_\beta,\qquad \mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2 .
$$

The first is written and destroyed, the second written and set to zero, the third written and kept.

### 2. The vector's zero is forbidden, and it is the one protected zero

$\tfrac12m^2A_{a,\imath}A_{a,\imath}$ is untouched by the adjoint action $A\mapsto UAU^{\dagger}$, so it is a singlet and the group raises no objection; it is destroyed by the shifted action

$$
A_{\imath}\mapsto UA_{\imath}U^{\dagger}+\frac{i}{g_4}U\partial_{\imath}U^{\dagger},
$$

because the shift contributes a piece linear in $A_{\imath}$ that no quadratic term can cancel. So the obstruction is locality and not invariance, and it is not repairable: a quadratic term cannot be made gauge invariant, and a term of higher order is not a mass. The fifteen are therefore massless exactly and not approximately — an unbroken local symmetry forbids the mass at every order in the loop expansion, and no correction restores what the classical action cannot write. And it is one statement about all fifteen: one coupling, one factor, one prohibition, since the fifteen differ by what they act on and not by what they cost — they are degenerate at zero exactly, because the symmetry that protects one protects all.

### 3. The fermion's zero is declined: invariant, unwritten, and doubly zero

Because $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$ contains a singlet, the contraction $\sum_{\alpha,\beta}m_{\alpha\beta}\bar\xi_\alpha\xi_\beta$ exists at every scale and the local symmetry permits it — nothing in $\mathrm{SU}(4)$ forbids it. What is written has two numbers in it and not eight: $m$ is $2\times2$ in the copy index, hence four complex entries, but the copy index is not made local and rotates freely, so a rotation of the two $\mathbf{4}$ copies against the two $\bar{\mathbf{4}}$ copies brings $m$ to a diagonal with two positive entries — the physical content of $m=0$ is two masses set to zero, and no symmetry protects either.

The zero is exact and it is a choice: a nonzero $m$ would make the sixteen massive at every scale, at a size the group does not fix, while the observed fermion masses sit many orders below the only scale the phase has — setting two masses to zero is a statement the author can state, tuning them to a tiny fraction of the primordial scale is a coincidence he cannot. There is a second, independent zero: the Yukawa $\bar\xi\Xi\xi$ is the only other channel, and at $\langle\Xi\rangle=0$ it contributes nothing — so the sixteen are massless twice over, one zero a coefficient and one a property of the phase. And the vector-like content is exactly why the zero is a choice: a chiral theory would have forbidden the mass term outright.

### 4. The scalar's mass is permitted twice, and the ordering is a theorem

A scalar mass term is a quadratic invariant, and the invariant ring of a Hermitian $4\times4$ has exactly two of them, $\operatorname{tr}\Xi^2$ and $(\operatorname{tr}\Xi)^2$ — so the phase admits two masses and not one and not sixteen, and a third would have to be built from the same two, since no third monomial of degree two exists. Neither is excluded by anything: no symmetry destroys them, no gauge shift touches them, and no locality obstruction arises, a Lorentz scalar having a legitimate quadratic term at every order — the one sector where the mass is neither forbidden nor declined but simply there. With $\mu_\Xi>0$ and $\mu_s>0$ the minimum sits at $\Xi=0$, the group is exact there and every component is massive: that is the definition of the phase, the scalar massive with a zero vacuum; a symmetry protecting the scalar mass would have to be a shift symmetry, and the phase declares none.

There is no list of sixteen numbers, only two numbers and two blocks, and the blocks are orthogonal:

| entries | field | mass squared |
|---|---|---|
| $1$–$15$ | $\chi_a$, the traceless part $\Xi_0=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$ | $\mu_\Xi$ |
| $16$ | $\tau=\operatorname{tr}\Xi/\sqrt2$, the trace | $\mu_\Xi+4\mu_s$ |

The fifteen are degenerate by the group's own logic — fifteen directions at one number is what a single degree-two invariant means, and a split would need a second quadratic invariant, which does not exist. The trace is one real component split away by $4\mu_s$, where the four is $\operatorname{tr}\mathbb{1}$; the canonical field is $\tau=\operatorname{tr}\Xi/\sqrt2$ and not $\operatorname{tr}\Xi$, because the kinetic term is $\operatorname{tr}(\partial\Xi)^2=\tfrac14(\partial\operatorname{tr}\Xi)^2$, and in the unnormalised coordinate the Hessian is half the physical mass.

$$
[\mu_\Xi]=[\mu_s]=2,\qquad m_1^2=\mu_\Xi,\qquad m_2^2=\mu_\Xi+4\mu_s,\qquad m_2=m_1\sqrt{1+4\rho}\ \text{ with }\ \rho=\mu_s/\mu_\Xi .
$$

Two numbers reduce to one scale and one ratio, no field redefinition removes $\rho$ (a canonical rescaling moves both masses together), and the ordering is a theorem: since $\mu_s>0$, $\rho>0$ and $m_2>m_1$ — the singlet is strictly heavier than the multiplet, not by a fit but by the sign of one coefficient in the region that defines the phase. Neither constant is $m_h$, a symbol of a different phase, and neither is a vacuum expectation: a phase with $\mu_\Xi>0$ has no condensate at all.

### 5. An order of magnitude, read at the bound and labelled as an estimate

No article of the corpus computes the two masses and this one does not either; what can be done is arithmetic on the one scale the phase has, bounded from below. The bound: $K_L\to\mu e$ requires

$$
M_{\mathrm{VR}}\gtrsim8.17\times10^{-15},
$$

one-sided — a lower bound and never an upper one. The assumption: take $m_1\simeq M_{\mathrm{VR}}$, since a scalar much lighter would itself be a tuning the corpus does not make — an Occam reading and not a result. The arithmetic:

$$
m_1\simeq8.17\times10^{-15},
$$

which is $2.7\times10^5$ proton masses, $4.9\times10^8$ electron masses and $1.4\times10^3$ times the heaviest quark; the third ratio is the one that decides whether any experiment can see it. Its wave number is $\nu_{m_1}=m_1=8.17\times10^{-15}$, so its Compton wavelength is $\lambda_{m_1}=1.224\times10^{14}$ — four orders below a proton radius, so a particle whose own wavelength is smaller than any hadron is not a constituent of anything the colliders have built, and no resonance at that scale has been seen.

Three caveats, each the reason the estimate is not a prediction: the scale is a bound, and a larger $M_{\mathrm{VR}}$ scales $m_1$ up in proportion, so the numbers above are the smallest the reading allows; the scalar may be lighter, since nothing forbids $m_1\ll M_{\mathrm{VR}}/c^2$ and the corpus simply does not make the tuning; and the second mass is the first times $\sqrt{1+4\rho}$, so if $\rho$ is of order one the table describes both, while if $\rho\gg1$ the singlet is heavier by the square root of $\rho$.

### 6. What the article does not say

- It does not say the model predicts a mass: the two constants are free and every number above is arithmetic on a lower bound; a reader who quotes $8.17\times10^{-15}$ as the model's scalar mass has quoted the bound, and the bound is one-sided.
- It does not say the scalar is observable: the phase exists above a scale no collider reaches, the content has no hadronic structure, and no collider built or planned carries the energy to pair-produce a $8.17\times10^{-15}$ state.
- It does not say the sixteen decay: the corpus declares the potential even under $\Xi\to-\Xi$, which removes the three cubic monomials and the fifth quartic, so no vertex carries an odd number of scalars — the scalars of this phase do not decay into one another, a statement about the declared potential and not a computed lifetime.
- And it does not say the masses are natural: nothing protects $\mu_\Xi$ from corrections at the scale of the theory, the corpus claims no solution, and this article invents none.

Every statement holds at $E>M_{\mathrm{VR}}$, where the group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$; the phase below is the restructuring's subject, with no vacuum, no condensate, no eaten component and no mass made at a lower scale here.

## Five-Sentence Summary

1. The phase has sixty-two real degrees of freedom — thirty from the fifteen connections, sixteen from the eight Weyl fields, sixteen from the scalar — and the three sectors answer the mass question in three different kinds of way.
2. The fifteen are massless by theorem, since the shift in the gauge transformation contributes a term linear in $A_{\imath}$ that no quadratic can cancel, and the degeneracy at zero is exact because the symmetry protects all fifteen at once.
3. The sixteen are massless by choice: $\mathbf{4}\otimes\bar{\mathbf{4}}$ contains a singlet, so an invariant mass with two physical values exists, and it is set to zero — as is the Yukawa contribution, the vacuum being zero — with vector-like content the reason no symmetry forbids it.
4. The scalar has exactly two quadratic invariants, giving the traceless fifteen a mass squared $\mu_\Xi$ and the trace field $\tau$ a mass squared $\mu_\Xi+4\mu_s$, with $m_2=m_1\sqrt{1+4\rho}$ and $m_2>m_1$ a theorem because $\mu_s>0$.
5. Reading $m_1$ at the bound $M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$ gives $8.17\times10^{-15}$ and a Compton wavelength $1.224\times10^{14}$, an estimate of a bound and not a prediction, with the scalars neither observable at any collider nor able to decay into one another.

## One-Sentence Version

Fifteen zeros by gauge theorem, two zeros by explicit choice and two masses by free parameter sum the phase's mass content, with the only printed number, $8.17\times10^{-15}$, being arithmetic on a one-sided bound and not a prediction.

## What This Simplification Omits

- The introduction's status paragraph, the enumeration of the sixteen components beyond the two blocks, the checks table, and the summary, notation table and further reading.

Kept: the three-row verdict table and the three candidate terms; the 62 count; the vector prohibition with its shift; the fermion singlet, the two singular values and both zeros; the two scalar invariants with the phase definition; the block table with the canonical $\tau$; $\rho$ and the ordering theorem; the full estimate with all ratios, the wave number and wavelength; the three caveats and all four disclaimers.
