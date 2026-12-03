# __The Promotion of the Case With No Force: Fifteen Free Ghosts and the Free Fock Space__

----> <a href="../articles_physics_simplified/the-promotion-of-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The case has a classical action and a field equation. What happens when the bracket becomes a commutator and the field becomes an operator?

**The answer.**

$$
\boxed{\;\text{three free sectors, fifteen ghosts with a field-independent determinant, and a Fock space that is an exact tensor product.}\;}
$$

**Two statements.** The promotion adds no parameter and no physical field: the fifteen ghosts are counted, and their determinant is a constant, so they contribute a measure and not an interaction. And the Fock space is the tensor product of the three carriers' free Fock spaces *exactly*, not to leading order, because the vertices that would couple them are zero — the exactness is the interaction's absence and not an approximation.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$, in the Faddeev–Popov gauge with the parameter $\zeta$. The measure's construction is [the Yang–Mills path integral article](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html)'s; this article states the case's instance and the one place where the instance differs from the parent.

**Position.** The promotion stage of *Biquaternion Universe Particle Primordial Model Force-Free*, between the trajectory shelf and the chain. It is a stage: it produces the objects the chain's functional is built from.

## Canonical Quantisation, Carrier by Carrier

**The connections.** Fifteen independent abelian fields, each with the free Maxwell-type action. The conjugate momentum to $A_{a,\imath}$ is the electric field $E_{a,\imath}=F_{a,\imath t}$, the bracket is the canonical one, and the commutator is that of fifteen free vector fields. Because the labels do not mix, the quantisation is one free vector field repeated fifteen times.

**The ghosts.** Fifteen anticommuting scalars $c_{a}$, $\bar c_{a}$ with the free action $\sum_{a}\bar c_{a}\Box c_{a}$. Their commutator is the anticommutator of free scalar ghosts, and the sign is the one the measure requires.

**The Weyl fields.** Eight two-component fields with the free kinetic term $\bar\xi\,\partial\!\!\!/\xi$. Their commutator is the free fermionic one, and the sixteen states are the components of $\mathbf4\oplus\bar{\mathbf4}$.

**The scalar.** One Hermitian $4\times4$ matrix with its kinetic term and the potential $V(\Xi)$. Its commutator is the free bosonic one, and its sixteen real components split $15+1$ — fifteen traceless modes and one trace — which is the content's split and not the value's.

**What the promotion does not add.** No new field, no new parameter, and no mixing matrix. The case's canonical structure is four free structures, and the only number carried by a field is the scalar's mass parameters, which were already in the action.

## The Faddeev–Popov Measure

The gauge-fixing term carries the parameter $\zeta$ and the ghost term is the determinant's exponent.

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\Bigl(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Bigr)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=\sum_{a}\bar c_{a}\,\Box\,c_{a} .
$$

**The ghost operator contains no connection.** That is the whole of the case's simplification: in the parent the ghost operator is $\sum_{a}\bar c_{a}\Box c_{a}-g_{4}f_{abc}\bar c_{a}A_{b,\imath}\partial_{\imath}c_{c}$, and the second term is what makes the ghost interact. At the value $f_{abc}=0$ and the coupling is zero, so the operator is fifteen copies of the d'Alembertian.

**The determinant is therefore field-independent.** $\det(\Box)$ does not depend on $A$ or $\Xi$, so it multiplies every correlator by the same constant. A constant normalisation is not an interaction: it cancels in every normalised amplitude and contributes nothing to any $S$-matrix element.

**Why the ghosts are still counted.** The measure is part of the map from action to diagrams, and a reader who deletes the ghosts because they do not interact loses the bookkeeping that keeps the longitudinal modes out. They are present, free, massless and decoupled — the apparatus article's table lists them for that reason.

**The $\zeta$ dependence cancels.** The fifteen connections are massless and the fixing's parameter drops out of every physical quantity, which is a check on the measure rather than a dynamical statement. No $R_\xi$ condition arises, because there is no massive vector to give the fixing a preferred weight.

## The Free Fock Space

The Fock space is the tensor product of four free sectors.

$$
\mathcal H=\mathcal H_{\mathrm{conn}}^{\otimes 15}\otimes\mathcal H_{\mathrm{ghost}}^{\otimes 15}\otimes\mathcal H_{\mathrm{Weyl}}\otimes\mathcal H_{\Xi} .
$$

**The tensor product is exact.** In an interacting theory the Fock space is a free construction that the interaction deforms: the physical states are not the free ones, and the $S$-matrix is the intertwiner. Here no vertex couples two sectors — the five gauge vertices are zero and the surviving quartic and Yukawa act *inside* the scalar and scalar–fermion sectors — so the free tensor product is the physical space, with one qualification: the quartic and the Yukawa couple the scalar sector to itself and to the fermions, so the exact tensor product is over the *gauge* sectors and the matter sector is one block with its own interaction.

**Stated precisely.** The gauge sector (connections and ghosts) factorises exactly from the matter sector (Weyl fields and scalar), because no vertex contains both a connection and a matter field. Within the matter sector the quartic and Yukawa are interactions, so its Fock space is the free one only at zeroth order in $\lambda$ and $y$ — and that is the correct statement, not the stronger one a careless reading would give.

**The physical mode count.** Thirty transverse connections, sixteen fermion states, sixteen scalars — sixty-two degrees of freedom, before the constraints inside the matter sector are accounted for. The ghosts are not among them: they are the measure's record, not particles.

## What the Promotion Changes and What It Does Not

**It changes the grammar.** Brackets become commutators, fields become operators, the action becomes an exponent in a path integral.

**It does not change the physics of the value.** The algebra is still $[\mathrm{U}(1)]^{15}$ locally and $\mathrm{SU}(4)$ globally, the types are still two, the constants still nine. Quantisation does not move a coefficient.

**It does not repair the gauge sector.** A reader might expect that quantising the connections produces something the classical theory lacked — a plasmon, a Debye mass, a screening length. None appears: each of those requires the coupling or a charge, and the case has neither. The gauge sector's quantum theory is as empty as its classical one, and the emptiness is exact.

**What the promotion is for.** It supplies the objects the chain integrates over: the measures, the determinants, the mode expansions. The chain's functional is written with them, and the article after this one states that functional.

## The Mode Expansions and the Count

The promotion's output is four mode expansions, and the counts are the case's simplest check.

| carrier | expansion | polarisations or components | states |
| --- | --- | --- | --- |
| fifteen connections | $A_{a,\imath}(x)=\sum_{s}\int\tilde{dk}\,\bigl(a_{a,s}(k)\varepsilon^{s}_{\imath}e^{-ikx}+a^{\dagger}_{a,s}(k)\varepsilon^{s*}_{\imath}e^{ikx}\bigr)$ | two transverse, per label | $2\times15=30$ |
| fifteen ghosts | $c_{a}(x)=\int\tilde{dk}\,\bigl(c_{a}(k)e^{-ikx}+c^{\dagger}_{a}(k)e^{ikx}\bigr)$ | one scalar, anticommuting | $15$ (a measure) |
| eight Weyl fields | $\xi_{i}(x)=\sum_{s}\int\tilde{dk}\,\bigl(b_{i,s}(k)u^{s}e^{-ikx}+d^{\dagger}_{i,s}(k)v^{s}e^{ikx}\bigr)$ | two helicities, per field | $8\times2=16$ |
| scalar matrix | $\Xi(x)=\int\tilde{dk}\,\bigl(\alpha(k)e^{-ikx}+\alpha^{\dagger}(k)e^{ikx}\bigr)$ | sixteen real | $16$ |

**Sixty-two physical states.** Thirty transverse connections, sixteen fermions, sixteen scalars. The longitudinal and timelike connections are removed by the fixing, and the ghosts are the record of their removal rather than particles in the space.

**The count is the parent's.** Nothing here is different from the parent's mode content, and the reason is worth stating: quantisation does not touch the content. The case's contribution to the count is the *absence* of mixing, which is what makes the four rows independent rather than one coupled expansion.

**The transverse condition is the only constraint that survives.** In the parent the Gauss law is $D_{\imath}F^{\imath\imath_{0}}=g_{4}J^{0}$, and the constraint relates the connection to a charge. At the value the right side is zero and the constraint is $\partial_{\imath}F^{\imath\imath_{0}}=0$ — the free transversality condition, which removes two polarisations per label and nothing else. So the constraint's *form* survives and its *content* empties, exactly as the Ward identities do.

## Ghost Number and Nilpotency

**The charge.** The abelian BRST charge is

$$
Q=\sum_{a}\int d^{3}x\;\Bigl(\dot A_{a,\imath}\,\partial_{\imath}c_{a}-\partial_{\imath}\dot c_{a}\,A_{a,\imath}\Bigr),
$$

with the fifteen labels summed and no structure constants anywhere.

**Nilpotency is immediate, and the reason is the labels.** For a non-abelian theory $Q^{2}=0$ requires a cancellation between the gauge transformation's inhomogeneous term and the ghost's own transformation, and that cancellation is the Jacobi identity. At the value the ghost transforms to nothing, $sc_{a}=0$, so $Q^{2}=0$ by the anticommutativity of the fifteen ghosts alone: the operator is a sum of fifteen commuting pieces, each of which squares to zero, and their cross terms cancel because they are independent.

**The ghost numbers.** $c_{a}$ carries $+1$, $\bar c_{a}$ carries $-1$, $A_{a,\imath}$ carries $0$, and the physical states are the cohomology at ghost number zero. The state count in that cohomology is thirty, which is the transverse count — the same number the constraint gives, obtained by algebra rather than by gauge-fixing.

**Why this matters for the case.** In the parent the ghost sector is where the theory's difficulty is concentrated: the ghost-gluon vertex, the ghost's anomalous dimension, the Gribov ambiguity. At the value all three are absent, and they are absent for one reason — the ghosts do not interact with anything. A reader who expects the case's quantum theory to be as hard as the parent's should see this section as the reason it is not.

## The Gaussian, Evaluated

The path integral's connection sector is a Gaussian, and evaluating it once fixes what the case's measure is.

$$
Z_{\mathrm{conn}}=\int\mathcal DA\;e^{\,i\!\int\bigl(\frac14\sum_{a}F_{a}^{2}-\frac{1}{2\zeta}\sum_{a}(\partial\!\cdot\!A_{a})^{2}\bigr)}
=\Bigl[\det{}^{-1/2}\bigl(-\Box\bigr)\Bigr]^{2\times15}_{\text{transverse}}\times\bigl(\text{the gauge volume}\bigr).
$$

**The exponent's two powers.** The $1/2$ is the Gaussian's, and the $2$ counts the transverse polarisations. The product is the free vector field's determinant, raised to fifteen because the labels do not mix.

**What the determinant depends on.** The d'Alembertian and the cutoff, and no field of the case. It is therefore a constant of the theory's normalisation and not a functional that any later article integrates over. That is the chain article's starting point, and it is worth stating here because it is the promotion's own result: the gauge sector's quantum theory is a number.

**$\zeta$'s fate.** The gauge-fixing parameter appears in the exponent and cancels between the longitudinal determinant and the ghost determinant. At the value the cancellation is exact and uninteresting, because both determinants are field-independent; in the parent the same cancellation is a check on the measure's consistency. The case inherits the check and passes it trivially.

## What the Promotion Cannot Do

**It cannot generate a mass.** A quantum correction to a mass needs a loop with a coupling at both ends; the case's gauge loops have no coupling at either. So no connection mass is generated at any order, and the no-Proca result is not merely classical.

**It cannot generate a screening length.** A plasma screen needs a charge density to screen; the case's charges are zero. The free connection gas has no Debye length, and its finite-temperature behaviour is a blackbody's.

**It cannot generate a bound state.** Binding needs an attractive channel, and the case's two interactions are a self-coupling of the scalar and a fermion bilinear coupled to it. Neither is a confining channel: the quartic's sign is the boundedness cone's business and not a two-body potential's, and the Yukawa's one-exchange is the only force-like object in the case, treated by the applications article and by nothing here.

**It cannot change the content.** A reader who expects quantisation to reveal a new degree of freedom — a Goldstone, a ghost condensate, a composite — will not find one, and the reason is that quantisation is a change of grammar and not of inventory.

**What it can do, and does.** It supplies the measures, the determinants, the mode expansions and the state space, and every subsequent article uses those objects and none of them recomputes them.

## Checks

1. Four free canonical structures, one per carrier; no mixing.
2. The ghost operator is $\sum_{a}\bar c_{a}\Box c_{a}$, containing no connection.
3. The ghost determinant is field-independent, so it multiplies correlators by a constant.
4. The fifteen ghosts are present, free, massless and decoupled.
5. $\zeta$ cancels from every physical quantity; no $R_\xi$ condition arises.
6. The gauge sector factorises exactly from the matter sector.
7. The matter sector's Fock space is free only at zeroth order in $\lambda$ and $y$.
8. The physical mode count is $30+16+16$.
9. Quantisation adds no parameter and no physical field.
10. No plasmon, Debye mass or screening length appears.
11. The four mode expansions give $30+16+16$ states, and the fifteen ghosts are a measure rather than particles.
12. The Gauss law survives in form and empties in content: $\partial_{\imath}F^{\imath\imath_{0}}=0$ removes two polarisations per label.
13. The abelian BRST charge is nilpotent by anticommutativity alone, with no Jacobi identity needed.
14. The connection Gaussian is a field-independent determinant times the gauge volume, and $\zeta$ cancels inside it.

## Summary

The promotion of the case is four free canonical structures, a Faddeev–Popov measure whose ghost operator contains no connection, and a Fock space that factorises exactly into a gauge part and a matter part. The fifteen ghosts are counted and free; their determinant is a constant and contributes nothing to any amplitude; $\zeta$ cancels. The exactness of the factorisation is the interaction's absence in the gauge sector and not an approximation, and the matter sector's own interactions — the quartic and the Yukawa — are stated as what they are: present, and confined to one block.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\zeta$ | the gauge-fixing parameter |
| $c_{a},\bar c_{a}$ | the fifteen free ghosts |
| $\mathcal H$ | the Fock space of the case |
| $\lambda,y$ | the quartic and Yukawa couplings, the matter sector's interactions |

## Further Reading

- [The Yang–Mills Path Integral and the Faddeev–Popov Procedure](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html). The measure this article instantiates.
- [The Feynman Rules at $g_{4}=0$](the-feynman-rules-at-g-four-zero-two-vertex-types-fifteen-free-ghosts-and-no-ward-identity.html). The propagators and vertices the promotion produces.
- [The Chain of the Case With No Force](the-chain-of-the-case-with-no-force.html). The functional built from these objects.
- [Biquaternion Universe Particle Primordial Model Force-Free](../physics.html). The category.
