# __The Mass Content Above $M_{\mathrm{VR}}$: Fifteen Zeros by Theorem, Two by Choice, and Two Masses by Parameter__

----> <a href="../articles_physics_simplified/the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase has three sectors: fifteen connections, sixteen Weyl fields, and one Hermitian $4\times4$ scalar carrying sixteen real components. **Which of them carries a mass, and on whose authority?**

**The answer.**

| sector | count | spin | mass | why |
| --- | --- | --- | --- | --- |
| connection $A_{\imath}$ | $15$ | $1$ | $0$ | gauge invariance forbids it |
| Weyl fields $\xi$ | $16$ | $\tfrac12$ | $0$ | chosen, not protected |
| scalar $\Xi$ | $16$ | $0$ | $\neq0$ | nothing forbids it |

**Three verdicts of three different kinds, and the difference of kinds matters more than the numbers.** A vector's zero is **forced**: no coefficient makes the mass term admissible. A fermion's zero is **chosen**: every coefficient would turn it into one. A scalar's mass is **permitted**, twice, and forbidden nowhere. **So the phase has one sector that cannot be massive, one that could be and is not, and one that is.**

**Status.** The three verdicts are statements about what the algebra admits, and they are theorems. The two scalar masses are parameters, with no value anywhere in the corpus. The one estimate this article prints is arithmetic read at the bound on $M_{\mathrm{VR}}$, and it is labelled as an estimate where it stands.

**What this article does not do.** It says nothing about the phase below $M_{\mathrm{VR}}$. There is no vacuum here, no condensate, no eaten component and no mass made at a lower scale. **Every statement in this article holds at $E>M_{\mathrm{VR}}$, where the group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$.** What a vacuum would do to these numbers is the restructuring's subject and not this article's.

## The Content, in Three Sectors

**Seventy-eight real degrees of freedom, and the split is a count of propagating modes.**

$$
\underbrace{15\times2}_{\text{connections}}+\underbrace{16\times2}_{\text{Weyl fields}}+\underbrace{16}_{\text{scalars}}=78 .
$$

**The three rows of the table in the introduction are three different objects and not three copies of one.** The connection is one field in the adjoint, so its fifteen is fifteen components of one object with one coupling. The sixteen Weyl fields are two copies of $\mathbf4\oplus\bar{\mathbf4}$. The scalar is one Hermitian matrix, and its sixteen is the algebra's count, $\mathbf{15}\oplus\mathbf1$.

**A mass is a quadratic term in one of the three kinetic structures, and each sector answers the same question differently.** Write the three candidate terms:

$$
\tfrac12m^{2}A_{a,\imath}A_{a,\imath},
\qquad
\sum_{\alpha,\beta}m_{\alpha\beta}\,\bar\xi_{\alpha}\xi_{\beta},
\qquad
\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}.
$$

**The first is written and destroyed, the second is written and set to zero, the third is written and kept.** That is the whole content of the table, and the three following sections give the warrant for each verdict.

## Three Verdicts, Three Kinds of Verdict

| sector | verdict | what decides it |
| --- | --- | --- |
| connection | **forbidden** | the mass term is not invariant under the local shift |
| Weyl fields | **declined** | the mass term is invariant and its coefficient is set to zero |
| scalar | **permitted**, twice | two quadratic invariants exist and neither is excluded |

**A forbidden term and a declined term are not the same kind of absence, and a reader who treats them alike will mis-state the model in both directions.** The forbidden one cannot be restored by any choice: no value of a coefficient produces a row. The declined one is restored by changing one number: every value except zero produces a row. **The first is a property of the group, the second of the ledger the phase declares.**

### Why the Vector Mass Is Forbidden

**A mass term for a connection is invariant under the group and not under the gauge.** The term $\tfrac12m^{2}A_{a,\imath}A_{a,\imath}$ is untouched by the adjoint action $A\mapsto UAU^{\dagger}$, so it is a singlet and the group raises no objection. It is destroyed by the shifted action

$$
A_{\imath}\mapsto UA_{\imath}U^{\dagger}+\frac{i}{g_{4}}U\partial_{\imath}U^{\dagger},
$$

**because the shift contributes a piece linear in $A_{\imath}$ that no quadratic term can cancel.** So the obstruction is locality and not invariance, and it is not repairable: a quadratic term cannot be made gauge invariant, and a term of higher order is not a mass.

**So the fifteen are massless exactly, and not approximately.** An unbroken local symmetry forbids the mass at every order in the loop expansion, and no correction restores what the classical action cannot write. **This is the one protected zero of the three.**

**And the masslessness is one statement about all fifteen.** One coupling, one factor, one prohibition: the fifteen directions differ by what they act on and not by what they cost. **Above $M_{\mathrm{VR}}$ they are degenerate at zero, and the degeneracy is exact because the symmetry that protects one protects all.**

### Why the Fermion Mass Is Declined

**A fermion mass term is invariant and is not written.** The content is $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$, and the product

$$
\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1
$$

**contains a singlet**, so the contraction $\sum_{\alpha,\beta}m_{\alpha\beta}\bar\xi_{\alpha}\xi_{\beta}$ exists at every scale and the local symmetry permits it. **Nothing in $\mathrm{SU}(4)$ forbids it.**

**What is written has two numbers in it and not eight.** The matrix $m$ is $2\times2$ in the copy index, so it carries four complex entries; the copy index is not made local and rotates freely, so a rotation of the two $\mathbf4$ copies against the two $\bar{\mathbf4}$ copies brings $m$ to a diagonal with two positive entries. **The physical content of $m=0$ is therefore two masses set to zero**, and no symmetry of the phase protects either.

**The zero is exact and it is a choice.** There is no theorem behind it, and the corpus states the trade instead of hiding it: a nonzero $m$ would make the sixteen massive at every scale and at a size the group does not fix, while the observed fermion masses sit many orders below the only scale the phase has. **Setting two masses to zero is a statement the author can state; tuning them to a tiny fraction of the primordial scale is a coincidence he cannot.**

**There is a second reason, and the corpus prints it first.** The Yukawa coupling $\bar\xi\,\Xi\,\xi$ is the only other channel through which a fermion could acquire a mass, and at $\langle\Xi\rangle=0$ it contributes nothing. **So the sixteen are massless twice over: the bare matrix is set to zero, and the vacuum that would have turned the Yukawa into a mass is zero as well.** The two zeros are of different kinds — one a coefficient, one a property of the phase — and they are independent.

**The one thing that does not protect the zero is the vector-like content.** A chiral theory would have forbidden the mass term outright; a vector-like one permits it. **Being vector-like is exactly why the fermion zero is a choice, and the corpus says so in the same paragraph where it says the vectors are protected.**

### Why the Scalar Mass Is Permitted Twice

**A scalar mass term is a quadratic invariant, and the invariant ring of a Hermitian $4\times4$ has exactly two of them.** They are

$$
\operatorname{tr}\Xi^{2}
\qquad\text{and}\qquad
\bigl(\operatorname{tr}\Xi\bigr)^{2},
$$

**so the phase admits two masses and not one and not sixteen.** A third would have to be built from the same two, and no third monomial of degree two exists.

**Neither is excluded by anything.** No symmetry destroys them, no gauge shift touches them, and no locality obstruction arises: a Lorentz scalar has a legitimate quadratic term at every order. **This is the one sector of the three where the mass is neither forbidden nor declined but simply there.**

**And the two masses are not arbitrary in their shape.** With $\mu_{\Xi}>0$ and $\mu_{s}>0$ the minimum of the potential sits at $\Xi=0$, the group is exact there, and every component is massive. **That is the definition of the phase: the scalar is massive and its vacuum is zero.** A symmetry that would protect the scalar mass would have to be a shift symmetry, and the phase declares none.

## The Sixteen, Listed

**There is no list of sixteen numbers. There are two numbers and two blocks, and the blocks are orthogonal.**

| entries | field | mass squared |
| --- | --- | --- |
| $1$–$15$ | $\chi_{a}$, the traceless part $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ | $\mu_{\Xi}$ |
| $16$ | $\tau=\operatorname{tr}\Xi/\sqrt2$, the trace | $\mu_{\Xi}+4\mu_{s}$ |

**The fifteen are degenerate and the degeneracy is the group's.** Fifteen directions at one number is what a single invariant of degree two means; a split of the fifteen would need a second quadratic invariant, and there is none. **So the entry "$\chi_{1}$ to $\chi_{15}$" is one number repeated, not fifteen numbers.**

**The sixteen is a block and a field.** The trace is one real component, and its mass is split away by $4\mu_{s}$, where the four is $\operatorname{tr}\mathbb 1$. **The canonical trace field is $\tau=\operatorname{tr}\Xi/\sqrt2$ and not $\operatorname{tr}\Xi$**, because the kinetic term is $\operatorname{tr}(\partial\Xi)^{2}=\tfrac14(\partial\operatorname{tr}\Xi)^{2}$; in the unnormalised coordinate the Hessian is half the physical mass.

**Two masses are the whole of the scalar sector's dimensionful content.** Along with the one coupling they are the phase's only constants with a dimension, and every other number in the block is a ratio of these or a count.

## The Two Numbers and the One Ratio

**Both are parameters and neither has a value.** What the corpus fixes about them is their number, their independence and their physical content.

$$
[\mu_{\Xi}]=[\mu_{s}]=2,
\qquad
m_{1}^{2}=\mu_{\Xi},
\qquad
m_{2}^{2}=\mu_{\Xi}+4\mu_{s}.
$$

**Two numbers reduce to one scale and one ratio.** Writing $\rho=\mu_{s}/\mu_{\Xi}$,

$$
m_{2}=m_{1}\sqrt{1+4\rho},
$$

**so the second mass is fixed by the first and one dimensionless number.** No field redefinition removes $\rho$: a canonical rescaling moves both masses together and leaves the ratio alone.

**And the ordering is a theorem.** Since $\mu_{s}>0$ in the phase, $\rho>0$ and

$$
m_{2}>m_{1},
$$

**so the singlet is strictly heavier than the multiplet.** The inequality is not an accident of a fit; it is the sign of one coefficient in the region that defines the phase.

**What the two numbers are not.** They are not $m_{h}$, which is a symbol of a different phase, and they are not vacuum expectations: $\mu_{\Xi}$ is a coefficient and not $v$. **A phase with $\mu_{\Xi}>0$ has no condensate at all**, which is why the number is a mass of a field whose expectation value is zero.

## An Order of Magnitude, Read at the Bound

**No article of the corpus computes the two masses, and this section does not compute them either.** What can be done is arithmetic: the phase has one scale in it, the corpus bounds that scale from below, and assuming the scalar sits at the bound gives an order of magnitude. **The assumption is stated so that a reader can reject it.**

**The bound.** The flavour-changing decay $K_{L}\to\mu e$ requires the restructuring scale to satisfy

$$
M_{\mathrm{VR}}\gtrsim4.0\times10^{-5}\ \mathrm{J},
$$

**one-sided: a lower bound and never an upper one.** Nothing in the corpus forbids the scale from being larger, and nothing forbids the scalar from being lighter than the scale.

**The assumption.** Take the mass $m_{1}$ of the order of the only scale the phase has, $m_{1}\simeq M_{\mathrm{VR}}/c^{2}$. **A scalar much lighter than that scale would itself be a tuning the corpus does not make** — a second, unexplained hierarchy inside a phase that has one scale. The assumption is therefore an Occam reading and not a result.

**The arithmetic.** With $m_{1}\simeq M_{\mathrm{VR}}/c^{2}$ and $M_{\mathrm{VR}}$ at its bound,

$$
m_{1}\simeq\frac{4.0\times10^{-5}\ \mathrm{J}}{c^{2}}=4.5\times10^{-22}\ \mathrm{kg}.
$$

**The same number in the ratios the corpus uses**, all dimensionless:

| ratio | value |
| --- | --- |
| $m_{1}/m_{p}$ | $2.7\times10^{5}$ |
| $m_{1}/m_{e}$ | $4.9\times10^{8}$ |
| $m_{1}/m_{t}$ | $1.4\times10^{3}$ |

**So the scalar of the phase weighs about two hundred and seventy thousand proton masses, five hundred million electron masses, and fourteen hundred times the heaviest quark.** The third ratio is the one that decides whether any experiment can see it.

**The length that belongs to it.** The wave number of that mass is $\nu_{m_{1}}=m_{1}c/h=2.0\times10^{20}\ \mathrm{m^{-1}}$, so its Compton wavelength is

$$
\lambda_{m_{1}}=\frac{1}{\nu_{m_{1}}}=5.0\times10^{-21}\ \mathrm{m},
$$

**four orders below a proton radius.** A particle whose own wavelength is smaller than any hadron is not a constituent of anything the colliders have built, and no resonance at that scale has been seen.

**Three caveats, and each of them is the reason the estimate is not a prediction.**

- **The scale is a bound.** A larger $M_{\mathrm{VR}}$ scales $m_{1}$ up in proportion; the numbers above are the smallest the reading allows.
- **The scalar may be lighter.** Nothing forbids $m_{1}\ll M_{\mathrm{VR}}/c^{2}$; the corpus simply does not make the tuning, and a lighter scalar is a choice available to the model and not a prediction of it.
- **The second mass is the first times $\sqrt{1+4\rho}$.** If $\rho$ is of order one, $m_{2}$ is within a factor of a few of $m_{1}$ and the table above describes both; if $\rho\gg1$, the singlet is the heavier of the two by the square root of $\rho$.

## What This Does Not Say

**It does not say the model predicts a mass.** The two constants are free, and every number in the previous section is arithmetic on a lower bound. **A reader who quotes $4.5\times10^{-22}\ \mathrm{kg}$ as the model's scalar mass has quoted the bound, and the bound is one-sided.**

**It does not say the scalar is observable.** The phase exists above a scale that no collider reaches; the content has no hadronic structure; and no collider built or planned carries the centre-of-mass energy at which a state of $4.5\times10^{-22}\ \mathrm{kg}$ could be pair-produced.

**It does not say the sixteen decay.** The corpus declares the potential even under $\Xi\to-\Xi$, which removes the three cubic monomials and the fifth quartic, so no vertex carries an odd number of scalars in the truncation the corpus writes. **The scalars of this phase therefore do not decay into one another**, and that is a statement about the declared potential and not about a computed lifetime.

**And it does not say the masses are natural.** The hierarchy question of this phase is the same as in any theory with a fundamental scalar: nothing protects $\mu_{\Xi}$ from corrections at the scale of the theory. **The corpus does not claim a solution, and this article does not invent one.**

## Checks

1. The content. $15$ connections, $16$ Weyl fields, $16$ real scalars.
2. The degrees of freedom. $15\times2+16\times2+16=78$.
3. The states. Sixteen Weyl fields carry $32$ states, each with two helicities.
4. The same $32$ as Dirac fields. Eight massive Dirac fields carry $4$ states each, so $8\times4=32$; the count is invariant and the physics is not.
5. The scalar count. $16=15+1$, the traceless part plus the trace.
6. The scalar dimension. $\dim\mathrm{SU}(4)=4^{2}-1=15$, and the traceless Hermitian matrices have that many real entries.
7. The invariant ring. Exactly two quadratic monomials, $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$.
8. The mass splitting. On $\Xi=c\mathbb 1$, $(\operatorname{tr}\Xi)^{2}/\operatorname{tr}\Xi^{2}=(4c)^{2}/(4c^{2})=4=\operatorname{tr}\mathbb 1$.
9. The canonical trace field. $\operatorname{tr}(\partial\Xi)^{2}=\tfrac14(\partial\operatorname{tr}\Xi)^{2}$, so $\tau=\operatorname{tr}\Xi/\sqrt2$.
10. The ratio form. $m_{2}^{2}=\mu_{\Xi}+4\mu_{s}=m_{1}^{2}(1+4\rho)$ with $\rho=\mu_{s}/\mu_{\Xi}$; $\rho>0$ gives $m_{2}>m_{1}$.
11. The bound. $4.0\times10^{-5}\ \mathrm{J}$, one-sided.
12. The mass at the bound. $4.0\times10^{-5}\ \mathrm{J}$ divided by $c^{2}$ gives $4.5\times10^{-22}\ \mathrm{kg}$.
13. The ratios. $4.5\times10^{-22}\ \mathrm{kg}$ over the proton mass $1.67\times10^{-27}\ \mathrm{kg}$ is $2.7\times10^{5}$; over the electron mass $9.11\times10^{-31}\ \mathrm{kg}$ is $4.9\times10^{8}$; over $3.08\times10^{-25}\ \mathrm{kg}$ is $1.4\times10^{3}$.
14. The Compton wavelength. $\nu_{m_{1}}=m_{1}c/h=(4.5\times10^{-22}\times3.00\times10^{8})/6.63\times10^{-34}=2.0\times10^{20}\ \mathrm{m^{-1}}$, and $\lambda_{m_{1}}=1/\nu_{m_{1}}=5.0\times10^{-21}\ \mathrm{m}$.
15. The verdicts. Vector forbidden, fermion declined, scalar permitted twice; one theorem, one choice, one parameter.

## Summary

**Three sectors, three kinds of answer.** The fifteen connections are massless because a mass term for a connection is not gauge invariant: a theorem. The sixteen Weyl fields are massless because two masses are set to zero: a choice the group permits and does not protect. The sixteen scalars are massive because two quadratic invariants exist and nothing excludes them: a parameter.

**The scalar's two masses are one number repeated fifteen times and one number of its own.** The fifteen traceless directions sit at $\mu_{\Xi}$ by the group's degeneracy; the trace sits at $\mu_{\Xi}+4\mu_{s}$, with the four equal to $\operatorname{tr}\mathbb 1$. Two numbers, one ratio $\rho=\mu_{s}/\mu_{\Xi}$, and $m_{2}>m_{1}$ by $\rho>0$.

**No number in this article is predicted.** The two constants are free, the scale is bounded below and not fixed, and the one mass printed is arithmetic read at that bound: $4.5\times10^{-22}\ \mathrm{kg}$ if the scalar sits at $4.0\times10^{-5}\ \mathrm{J}$, with a Compton wavelength of $5.0\times10^{-21}\ \mathrm{m}$ and a ratio to the proton of $2.7\times10^{5}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A_{a,\imath}$, $a=1,\dots,15$ | the connection, in the adjoint of $\mathrm{SU}(4)$, fifteen components, one coupling |
| $\xi_{\alpha}$, $\bar\xi_{\alpha}$ | the Weyl fields, two copies of $\mathbf4\oplus\bar{\mathbf4}$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian scalar; $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, the traceless part |
| $s$, $\tau$ | $s=\operatorname{tr}\Xi$; $\tau=s/\sqrt2$, the canonical trace field |
| $\chi_{a}$ | the fifteen components of $\Xi_{0}=\chi_{a}t_{a}$ |
| $\mu_{\Xi}$, $\mu_{s}$ | the two mass-squared coefficients, both positive in the phase |
| $\rho$ | $\mu_{s}/\mu_{\Xi}$, the phase's one dimensionless scalar number |
| $m_{1}$, $m_{2}$ | the masses with $m_{1}^{2}c^{4}=\mu_{\Xi}$ and $m_{2}^{2}c^{4}=\mu_{\Xi}+4\mu_{s}$ |
| $m_{\alpha\beta}$ | the fermion mass matrix in the copy index, set to zero; two singular values |
| $M_{\mathrm{VR}}$ | the restructuring scale, bounded below, not fixed |

## Further Reading

- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-sixteen-weyl-fields-and-one-hermitian-scalar.html). The three sectors, their counts and the $78$ degrees of freedom.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). The quadratic form, the two blocks and the origin of the four.
- [The Sixteen Weyl Fields Above $M_{\mathrm{VR}}$](the-sixteen-weyl-fields-above-m-c.html). Why the fermion zero is a choice and the vector zero is a theorem.
- [The Scalar's Two Indices](the-scalars-two-indices-and-the-count-sixteen.html). Why the scalar is a matrix, and why the count is sixteen.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The minimum at the origin and the region that defines the phase.
- [The Coefficients Above $M_{\mathrm{VR}}$](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). $\mu_{\Xi}$ and $\mu_{s}$ as rows $4$ and $5$ of the fifteen.
- [Six Leptoquarks Above $M_{\mathrm{VR}}$](six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html). The flavour bound on the restructuring scale that the estimate uses.
