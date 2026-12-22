# __The Gauge Identity, the Anomaly and the Axioms of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent's BRST system, its Ward identities, its anomaly cancellation and its axioms are the architecture's invariants. Which of them does the deletion touch?

**The answer.**

$$
\boxed{\;\text{none of the identities, and one parameter: the Yukawa block's three numbers become one, and with the relative phase goes the matter sector's only }CP\text{-violating parameter.}\;}
$$

**Why the identities survive.** They are statements about the gauge sector: the nilpotency of the BRST operator, the Slavnov–Taylor identities of the fifteen connections and ghosts, the triangle's cancellation. The case changes no representation and no gauge coupling, so every one of them stands. What the case changes is a coefficient inside the matter sector, and the matter sector's identities are the ones that must be *checked*, not assumed.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The parent's BRST system and the anomaly's content argument are the parent's, and [the density article](the-density-and-the-action-of-the-traceless-yukawa-case.html) states the singlet structure.

**Position.** The gauge-identity stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector, with one statement about $CP$.

## BRST

**The operator.** $s$ acts on the connection, the ghosts, the scalar and the fermions with the parent's rules. Its nilpotency, $s^{2}=0$, follows from the algebra's Jacobi identity and from the assignment of the ghosts to the adjoint. None of that involves a Yukawa coefficient.

**The gauge-fixing sector.** $s$ acting on the gauge-fixing condition produces the ghost kinetic term; the Faddeev–Popov determinant is the parent's. The case keeps fifteen connections and one gauge parameter, so the sector is the parent's word for word.

**The matter sector's invariance.** The Yukawa term is a singlet:

$$
s\bigl(y\,\bar\xi\,\Xi_{0}\,\xi\bigr)=0,
$$

because the fermion pair and the traceless scalar are contracted into a gauge singlet and the BRST variation of a singlet vanishes. The trace-Yukawa term, had it been kept, would have been a singlet too — this is why the deletion cannot break BRST even in principle: both rows were invariant, and removing one leaves the other invariant.

**The consequence.** The physical state space is the parent's cohomology, and the case's physical states are the parent's. No state is removed by the deletion, because no state was created by a Yukawa row.

## The Ward Identities

**The fermion two-point identity.** For the gauge current,

$$
k_{\imath}\Gamma_{\imath}(p+k,p)=S_{F}^{-1}(p+k)-S_{F}^{-1}(p),
$$

with $S_{F}^{-1}(p)=y\Xi_{0}-\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ in the case. The right-hand side is the difference of two inverse propagators, so the mass term cancels in the difference: $y\Xi_{0}-y\Xi_{0}=0$. The identity is satisfied with the case's propagator for the same reason it is satisfied with the parent's — the mass term is momentum-independent and cancels.

**The scalar's identity.** The gauge variation of the Yukawa term produces the commutator structure that the $A\Xi\Xi$ vertex supplies. In the case the vertex is $[t_{a},\Xi_{0}]$, and since $[t_{a},\mathbb 1]=0$ this is $[t_{a},\Xi]$. So the identity's two sides are the parent's, with the trace direction simply absent from both.

**What a reader should check.** That the projector does not spoil the identity's tensor structure. It does not: $\Xi_{0}$ is a fixed matrix in the quartet index, and the identity's structure is in the Lorentz and gauge indices.

## The Anomaly

**The triangle.** The cubic anomaly is proportional to $\operatorname{tr}\bigl(\{T_{a},T_{b}\}T_{c}\bigr)$ summed over the fermion content. The content is the parent's — eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$ — so the sum is the parent's and it cancels.

**Why a Yukawa cannot enter.** The anomaly is a property of the gauge currents' triangle. A Yukawa vertex attaches a scalar to two fermions; it is not a gauge current. Deleting a Yukawa row therefore cannot create or remove an anomaly.

**The axial current.** Its divergence has the standard form

$$
\partial_{\imath}j_{\imath,5}=2i\,\bar\xi\,M\,\mathsf{V}_{\mathrm{vol}}\,\xi+\frac{g_{4}^{2}}{16\pi^{2}}\epsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},
$$

with $M=y\Xi_{0}$. The mass term is traceless, so the trace direction contributes nothing to the axial divergence. In the parent the trace piece $y'(\operatorname{tr}\Xi)\left(-i\bar\xi\,\xi\,\vec e_z\right)$ was present; the case removes it.

**What that means for $CP$.** A complex Yukawa coefficient can carry a phase, and a relative phase between two coefficients is invariant under the axial rotation that removes a single coefficient's phase. The parent has two coefficients and therefore one invariant phase, $\arg(y'/y)$. The case has one, whose phase the axial rotation removes. So the matter sector has no $CP$-violating parameter, and the only $CP$-odd parameter left in the theory is the topological angle $\theta_{4}$.

**The honest qualification.** "No matter $CP$ violation" is a statement about the *classical* Yukawa block and its one-loop renormalization. It is not a theorem that no $CP$-odd observable exists: $\theta_{4}$'s effects and the scalar potential's real coefficients can combine into $CP$-odd observables, and the case does not compute them.

## The Axioms

**What the axioms are about.** The algebra, the trace form, the reality conditions and the grading. None of them is a Yukawa coefficient: they are properties of $M_{4}(\mathbb{C})$, its biquaternion structure and the real form the model uses.

**Unitarity.** The case's mass matrix is Hermitian at every point of field space, so the fermion propagator's poles are on the real axis and the Fock space's norm is positive. Deleting a Hermitian mass structure cannot produce a ghost.

**Causality and the spectral condition.** The kinetic terms are the parent's and the mass insertion is a constant matrix, so the propagator's analytic structure is the parent's. No new pole is created, because no new field is created.

**The one axiom-adjacent statement the case makes.** The theory's parameter set is the parent's minus one modulus, and the deleted modulus was the only source of a matter $CP$ phase. That is a statement about the axioms' *content*, not about their truth.

## The Slavnov–Taylor Identity, Written

**The identity is one equation, and the case writes it with one term fewer.** With $\Gamma$ the effective action and $S$ the classical action, the Slavnov–Taylor identity reads $\mathcal S(\Gamma)=0$, where $\mathcal S$ is the antibracket with the BRST charge. Splitting it by the number of external matter fields,

$$
\mathcal S(\Gamma)=\underbrace{\mathcal S_{AA}(\Gamma)}_{\text{gauge and ghosts}}+\underbrace{\mathcal S_{A\Xi}(\Gamma)}_{\text{scalar}}+\underbrace{\mathcal S_{A\xi}(\Gamma)}_{\text{fermion}}=0,
$$

and in the case each piece is the parent's: the first because the gauge sector is; the second because the $A\Xi\Xi$ vertex's commutator does not see the trace; the third because the mass insertion is momentum-independent and drops out of the identity's difference.

**What the identity constrains.** It relates the gauge–fermion vertex's longitudinal part to the difference of inverse propagators, and the gauge–scalar vertex's to the scalar's two-point function. Neither relation contains a Yukawa *coupling* in the sense of a vertex structure: they contain the mass matrix, which the case's substitution changes, and they are satisfied for every substitution that is momentum-independent.

**The honest limit.** The identity holds order by order in perturbation theory, and the case's proof is the parent's proof with the substituted propagator. A reader who wants the identity's two-loop verification will find it in the parent and will find no place where the deletion changes the diagram set — the deleted vertex is zero, and a zero vertex contributes to no identity.

## The Axial Rotation, Worked

**One coefficient's phase is unphysical.** The rotation $\xi\to e^{i\alpha\mathsf{V}_{\mathrm{vol}}}\xi$, with $\mathsf{V}_{\mathrm{vol}}\equiv-iR_{\vec e_z}$ the chirality operator, multiplies every Yukawa insertion by $e^{-2i\alpha}$. So a single complex coefficient's phase can be removed by choosing $\alpha=\tfrac12\arg y$, and the physical Yukawa data is $|y|$ alone.

**Two coefficients leave one invariant.** With $y$ and $y'$ both present, the rotation multiplies both by the same factor, so the ratio $y'/y$ is invariant and its phase $\arg(y'/y)$ is a physical parameter. The parent has one such invariant; the case, having one coefficient, has none.

**Why this is not a symmetry of the case.** The rotation is a field redefinition and not a symmetry of the action: it changes the fermion measure only if the current is anomalous, and here the axial current's anomaly is the triangle's, which the content fixes. The rotation's effect on the *parameters* is what matters: it removes a phase from the parameter list, and with it the only matter-sector $CP$ phase.

**What survives.** $\theta_{4}$, the topological angle, and the scalar potential's real coefficients. The case's $CP$ structure is therefore the gauge sector's alone — a statement that is easy to state and easy to mis-state: the case does not "conserve $CP$", it has no *matter* $CP$ phase.

## The Parameter Count, Written Down

**The eight numbers, with their origins.**

| parameter | count | what it is |
| --- | --- | --- |
| $g_{4}$ | $1$ | the gauge coupling |
| $\mu_{\Xi}$, $\mu_{s}$ | $2$ | the traceless and trace mass terms |
| $\lambda_{1}$, $\lambda_{2}$, $\lambda_{3}$, $\lambda_{4}$ | $4$ | the four quartics |
| $\lvert y\rvert$ | $1$ | the surviving Yukawa modulus |

**Against the parent's ten.** The parent's extra two are $|y'|$ and $\arg(y'/y)$ — a modulus and a phase, exactly the two the deletion removes. The arithmetic $10\to8$ is the parent's; the table's purpose is to show that the two removed numbers are the two that a second Yukawa row brings, and not, say, a quartic or a mass.

**What the count does not include.** $\zeta$, which is a gauge parameter and not a physical one; $\theta_{4}$, which is an angle and not a coupling; and the scale $\mu$, which is a scheme label. A reader who adds these and reports eleven or twelve is counting different kinds of thing on one line.

**The check that matters.** Remove one more row — set $y=0$ — and the count is seven, the no-Yukawa leaf's. Add the trace row back — set $y'\neq0$ — and the count is ten, the parent's. The table is the case tree's arithmetic at this node.

## What the Article Does Not Do

**It does not re-derive BRST.** The nilpotency and the Slavnov–Taylor identities are the parent's.

**It does not compute the anomaly coefficient.** The content argument is enough, and the number is the parent's.

**It does not claim $CP$ conservation.** It claims the absence of a matter phase, and it names $\theta_{4}$ as the remaining $CP$-odd parameter.

## Checks

1. $s^{2}=0$ follows from the algebra and the ghost assignment, neither of which involves $y$ or $y'$.
2. The gauge-fixing and ghost sectors are the parent's, because the connection sector is.
3. The Yukawa term is a gauge singlet, so its BRST variation vanishes; so did the deleted row's.
4. The fermion Ward identity holds because the mass term cancels in the difference of inverse propagators.
5. The scalar's Ward identity holds because $[t_{a},\Xi_{0}]=[t_{a},\Xi]$.
6. The cubic anomaly cancels because the fermion content is the parent's.
7. The axial divergence's mass term is traceless, so the trace direction contributes nothing.
8. The Yukawa block has one modulus and no invariant relative phase; the only $CP$-odd parameter left is $\theta_{4}$.
9. The mass matrix is Hermitian everywhere, so no ghost is produced.
10. No state is removed from the physical space by the deletion.

## Summary

The parent's BRST system, Ward identities, anomaly cancellation and axioms all survive, because they are statements about the gauge sector and the algebra, and the case changes neither. The matter sector's identities hold with the traceless mass matrix: the mass term cancels in the Ward identity's difference and the commutator identity is unaffected because the trace commutes. The one substantive change is in the parameter count: the Yukawa block's three numbers become one, and with the relative phase goes the matter sector's only $CP$-violating parameter, leaving $\theta_{4}$ as the theory's only $CP$-odd angle.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $s$ | the BRST operator, $s^{2}=0$ |
| $\Gamma_{\imath}$ | the amputated fermion–gauge vertex |
| $j_{\imath,5}$ | the axial current |
| $\arg(y'/y)$ | the parent's invariant matter phase, absent |
| $\theta_{4}$ | the topological angle, the remaining $CP$-odd parameter |

## Further Reading

- [The Density and the Action of the Traceless-Yukawa Case](the-density-and-the-action-of-the-traceless-yukawa-case.html). The singlet structure of the surviving row.
- [The Regulator and the Subtraction of the Traceless-Yukawa Case](the-regulator-and-the-subtraction-of-the-traceless-yukawa-case.html). The three-to-one count of the Yukawa numbers.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.