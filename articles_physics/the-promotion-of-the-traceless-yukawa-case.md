# __The Promotion of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-promotion-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Promotion turns the classical density into a quantum theory: mode expansions, the gauge-fixed action, the ghost, the Fock space. What does the deletion of the trace-Yukawa row change in that passage?

**The answer.**

$$
\boxed{\;\text{nothing in the promotion, and one thing in the two-point sector: the fermion propagator carries one mass insertion, }y\Xi_{0},\text{ instead of two.}\;}
$$

**Why so little.** The promotion is built from the kinetic rows, the gauge fixing and the Faddeev–Popov determinant. None of those is a Yukawa row. The ghosts come from the gauge slice, which exists because fifteen connections need one; the Fock space comes from the kinetic terms; the mode expansions come from the free parts. The Yukawa block enters the promotion only in the two-point function, and the case's block has one structure.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The promotion is the parent's and is not re-derived.

**Position.** The promotion stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector: it states the section's content in the case's terms.

## What the Promotion Is Built From

**The mode expansions.** Fifteen connections, eight Weyl fields, one Hermitian scalar. Each carrier is expanded in the flat-space modes of its kinetic term, with the polarizations of its little group. The case keeps every kinetic term, so every expansion is the parent's.

**The gauge-fixed action.** Fifteen connections need a gauge slice, so the fixing with $\zeta$ stays. The Faddeev–Popov determinant is built from the gauge variation of the slice, which depends on the connection and not on the scalar, so it is the parent's.

**The ghosts.** Fifteen Grassmann fields, one per generator, with the parent's ghost action. The count is fifteen because the adjoint is fifteen, and no Yukawa coefficient is involved.

**The Fock space.** Built from the free parts: the gauge oscillators, the fermion oscillators, the scalar oscillators. The free parts are rows $1$, $2$ and $3$, unchanged.

**What is not in the list.** The Yukawa block. It is an interaction, and an interaction does not enter the promotion except through the two-point sector it corrects.

## The Two-Point Sector

**The parent's inverse propagator.** For the fermion pair,

$$
S_{F}^{-1}(p)=-\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+y\,\Xi+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
$$

with the two structures in the mass slot.

**The case's.** Setting $y'=0$ and keeping the projector,

$$
S_{F}^{-1}(p)=-\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+y\,\Xi_{0}
=\bigl(\mathbf{D}\big|_{\text{free}}\bigr)+y\,\Xi_{0}.
$$

One structure, traceless.

**What the number of insertions means.** A two-point function with two structures can mix them: the trace piece and the traceless piece enter with independent coefficients, and the propagator's mass eigenvalues depend on both. With one structure there is nothing to mix, and the eigenvalues are those of $y\Xi_{0}$ alone — on the reference direction, $-3yv$ and $+yv$ three times.

**What it does not mean.** It does not mean the propagator is simpler in momentum space; the momentum dependence is the parent's. It means the mass matrix is a projector times one number, and the projector's properties — tracelessness, invariance under the trace shift — pass to the propagator unchanged.

**Above the symmetric point.** At $\Xi=0$ both the parent's and the case's inverse propagators are $\mathbf{D}$ and the eight Weyl fields are massless. The difference appears only at $\Xi\neq0$, where the case's mass term is the traceless part.

## Carrier by Carrier

**The promotion is four canonical quantisations, and none of them sees the Yukawa block.**

**The connections.** The conjugate momentum to $A_{a,\imath}$ is $E_{a,\imath}=F_{a,t\imath}$, and the bracket is the canonical one. The commutator is non-abelian: $[A_{a,\imath}(x),E_{b,\jmath}(y)]=i\delta_{ab}\delta_{\imath\jmath}\delta^{3}(x-y)$ with the labels not mixing at the level of the bracket, but the Hamiltonian carries $f_{abc}$ through the curvature, so the algebra of the fields is the parent's.

**The ghosts.** Fifteen Grassmann fields with the parent's ghost action, which carries $f_{abc}\bar c_{a}A_{b}c_{c}$. The ghost's anticommutator is free; its dynamics are not. This is the stage's sharpest difference from the force-free sibling, where the ghosts are free and the determinant is a constant.

**The Weyl fields.** Eight two-component fields with the kinetic term $\bar\xi\bigl(-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\bigr)\xi$, quantised with the free fermionic anticommutator. The covariant derivative keeps $g_{4}$, so the fermion–connection vertex is present and the fermion's dispersion in a background is the parent's.

**The scalar.** One Hermitian matrix with $\tfrac12\operatorname{tr}(D\Xi)^{2}-V(\Xi)$, quantised with the free bosonic commutator. Its sixteen real components split $15+1$ in the *free* spectrum, at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$; the split is the content's and not the value's.

**What is absent from all four.** Any $y$ or $y'$. The quantisation of a carrier uses its quadratic part, and the Yukawa block is cubic in the fields.

## The Ghost Is Not Free Here

**The statement, and why it is worth a section.** In the force-free category the ghost operator is fifteen copies of the d'Alembertian, its determinant is a field-independent constant, and the ghost is bookkeeping. In this case the ghost operator is

$$
\mathcal O_{\mathrm{gh}}=\Box-g_{4}f_{abc}A_{b,\imath}\partial_{\imath},
$$

which depends on the connection, so the determinant is a functional of $A$ and the ghost propagates in the background. The case inherits the parent's ghost sector in full: the ghost–connection vertex, the ghost's wave-function renormalisation, and the Gribov-type ambiguity that comes with a non-abelian slice.

**Why the deletion does not reach it.** The ghost is generated by the gauge slice, and the slice is a condition on fifteen connections. The matter sector contributes to the ghost only through the gauge variation of the matter fields, and that variation is a covariant derivative with $g_{4}$ and no Yukawa.

**The consequence for the reader.** A reader who arrives from the force-free category will expect the case's quantum theory to be as easy as the sibling's. It is not: the case is the parent's gauge sector with a shortened matter sector, so every difficulty located in the gauge sector — the ghost, the Gribov copy, the constrained measure — remains.

**The one place the matter sector enters.** Through the fermion determinant, which is the chain article's subject.

## The Mode Expansions and the Count

**The four expansions, with the counts.**

| carrier | expansion | polarisations or components | states |
| --- | --- | --- | --- |
| fifteen connections | $A_{a,\imath}=\sum_{s}\int\widetilde{dk}\,\bigl(a_{a,s}\varepsilon^{s}_{\imath}e^{-ikx}+a^{\dagger}_{a,s}\varepsilon^{s*}_{\imath}e^{ikx}\bigr)$ | two transverse per label | $30$ |
| fifteen ghosts | $c_{a}=\int\widetilde{dk}\,\bigl(c_{a}e^{-ikx}+c^{\dagger}_{a}e^{ikx}\bigr)$ | one anticommuting scalar | $15$, a measure |
| eight Weyl fields | $\xi_{i}=\sum_{s}\int\widetilde{dk}\,\bigl(b_{i,s}u^{s}e^{-ikx}+d^{\dagger}_{i,s}v^{s}e^{ikx}\bigr)$ | two helicities per field | $16$ |
| scalar matrix | $\Xi=\int\widetilde{dk}\,\bigl(\alpha e^{-ikx}+\alpha^{\dagger}e^{ikx}\bigr)$ | sixteen real | $16$ |

**Sixty-two states.** Thirty transverse connections, sixteen fermions, sixteen scalars. The longitudinal and timelike connections are removed by the fixing and the ghosts are the record of the removal.

**Which of the sixty-two carry a mass.** None of the connections, the fermions only at $\Xi\neq0$ and then with the eigenvalues of $y\Xi_{0}$, the scalars at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$. The promotion's output is a mass spectrum that is the parent's except for the fermion rows, and the fermion rows are the case's one number.

**Why the count is unchanged.** The mode content is set by the representations and the kinetics, and the deletion removes neither. A shortened *row list* is not a shortened *field list*: that is the whole point of the case being a value and not a truncation.

## Ghost Number and Nilpotency

**The BRST charge is the parent's.** It contains $f_{abc}$ and the fifteen ghosts, and it closes on the fields through the algebra. Nothing in it contains a Yukawa coefficient.

**Nilpotency still uses Jacobi.** In the force-free sibling nilpotency follows from the anticommutativity of independent ghosts alone, because the ghost transforms to nothing. Here the ghost transforms to $-\tfrac12 g_{4}f_{abc}c_{b}c_{c}$, and $Q^{2}=0$ requires the Jacobi identity. So the case's nilpotency is a non-trivial check and not a triviality — inherited from the parent, and inherited because the algebra is inherited.

**The ghost numbers.** $+1$ for $c$, $-1$ for $\bar c$, $0$ for $A$ and for the matter fields. The physical states are the cohomology at ghost number zero; its count is thirty for the gauge sector, obtained by algebra, which is the same thirty the constraint gives.

**What the deletion would have to touch to matter here.** It would have to change a field's transformation. It cannot: the BRST operator acts on the matter fields through their gauge transformations, $\delta\xi\propto g_{4}A_{a}t_{a}\xi$ and $\delta\Xi\propto g_{4}[A_{a}t_{a},\Xi]$, and the Yukawa block is a gauge singlet that appears in no transformation at all. A coefficient of a singlet operator is invisible to an operator that is built from transformations — which is why the ghost sector cannot see $y$ or $y'$, and why this section's checks are the parent's checks rather than the case's.

## The Fermion Propagator, Written

**The inversion, done once.** With $D$ replaced by $\partial$ in the free theory,

$$
S_{F}(p)=\bigl(i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+y\Xi_{0}\bigr)^{-1}=\frac{-i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+y\Xi_{0}}{p^{2}+\mathbb M^{2}},
\qquad \mathbb M=y\Xi_{0},
$$

because $\mathbb M$ commutes with $i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ — the mass matrix acts on flavour and the momentum on spin. The denominator is a matrix in flavour, and the propagator is its inverse there.

**The spectral form.** In the flavour basis where $\Xi_{0}$ is diagonal, the propagator is diagonal too:

$$
S_{F}(p)=\sum_{\imath=1}^{4}\frac{-i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_{i}}{p^{2}+m_{i}^{2}}\;P_{i},
\qquad P_{i}=v_i v_i^{\dagger},
$$

with $m_{i}$ the eigenvalues. So the case's propagator is a sum of four free propagators with four masses and four projectors, and the projectors are the flavour lines'. On $D$: one at $m=-3yv$, three at $m=+yv$.

**Why the residues are positive.** The denominator's pole is at $p^{2}=-m_{i}^{2}$, and the residue is $-i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_{i}$ projected; the norms are positive because $\mathbb M$ is Hermitian. A reader who worries that a negative eigenvalue could produce a ghost should see that the sign of $m_{i}$ is not the sign of the residue's norm — the norm depends on $m_{i}^{2}$ and on the projector, both of which are positive.

**What the trace does here.** Nothing: $t$ does not appear in the denominator or in the projectors, because $\mathbb M$ does not. The propagator is the promotion's one changed object, and its change is one rule — $\Xi\to\Xi_{0}$ in the mass slot — with no kinematic consequence.

**The compare with the parent.** The parent's propagator has a denominator $p^{2}+(y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1)^{2}$, whose square mixes the trace and the traceless structures. In the case there is nothing to mix, and the four projectors are the eigenvalues' alone.

## What the Promotion Does Not Do

**It does not change the ghost count.** The count is the adjoint's fifteen, and the adjoint is unchanged.

**It does not change the Fock space's grading.** The fermion oscillators carry the quartet index; the gauge oscillators carry the adjoint; the scalar oscillators carry the fifteen plus the trace. All three are the parent's, and the case's only statement is that the fermion oscillators couple to fifteen of the sixteen scalar oscillators.

**It does not need $y'$ for anything.** No step of the promotion contains $y'$. A reader who expects the deletion to simplify the ghost sector will not find it simplified: it was never involved.

## Checks

1. The gauge fixing remains, because fifteen connections need a slice.
2. The Faddeev–Popov determinant depends on the connection and not on the scalar, so it is unchanged.
3. The ghost count is fifteen, the adjoint's dimension.
4. The free parts are rows $1$, $2$ and $3$, all kept.
5. The fermion inverse propagator carries $y\Xi_{0}$ and not $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$.
6. At $\Xi=0$ both the parent's and the case's fermions are massless.
7. The mass eigenvalues on $D$ are $-3yv$ and $+yv$ three times, because there is one structure to diagonalize.
8. No step of the promotion contains $y'$.

## Summary

The promotion is the parent's in every step: the mode expansions, the gauge-fixed action, the fifteen ghosts, the Fock space. The deletion touches only the fermion two-point sector, where one mass structure replaces two, so the propagator's mass matrix is $y\Xi_{0}$ and its properties are the projector's. Nothing in the promotion depends on $y'$, and the ghost count and the Fock-space grading are unchanged.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\zeta$ | the gauge parameter of the fixing |
| $c_{a}$, $\bar c_{a}$ | the fifteen ghosts and antighosts |
| $S_{F}^{-1}(p)$ | the inverse fermion propagator |
| $\Xi_{0}$ | the traceless projector in the mass slot |

## Further Reading

- [The Chain of the Traceless-Yukawa Case](the-chain-of-the-traceless-yukawa-case.html). What the promoted theory's fermion determinant does.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
