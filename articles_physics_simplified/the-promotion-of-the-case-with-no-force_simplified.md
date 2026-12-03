# __The Promotion of the Case With No Force: Fifteen Free Ghosts and the Free Fock Space (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-case-with-no-force.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The promotion of the case is four free canonical structures, a Faddeev–Popov measure whose ghost operator contains no connection, and a Fock space that factorises exactly into a gauge part and a matter part. The fifteen ghosts are counted, free and massless; their determinant is a constant and contributes nothing to any amplitude; $\zeta$ cancels.

## The Load-Bearing Ideas

### 1. Four free structures

| carrier | canonical content |
|---|---|
| fifteen connections | free vector field repeated fifteen times |
| fifteen ghosts | free anticommuting scalars |
| eight Weyl fields | free fermionic sixteen-state multiplet |
| one scalar matrix | free bosonic field, $15+1$ split |

No mixing, no new parameter, no new field.

### 2. The measure, and why the ghosts do not interact

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\Bigl(\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{a,\imath}\Bigr)^{2},
\qquad
\mathcal L_{\mathrm{gh}}=\sum_{a}\bar c_{a}\,\Box\,c_{a} .
$$

In the parent the ghost operator carries $-g_{4}f_{abc}\bar c_{a}A_{b,\imath}\partial_{\imath}c_{c}$, which is what makes a ghost interact. At the value both $f_{abc}$ and $g_{4}$ are zero, so the operator is fifteen copies of the d'Alembertian and the determinant $\det\Box$ is field-independent. A constant normalisation cancels in every normalised amplitude.

The ghosts are still counted because the measure is part of the map from action to diagrams: deleting them loses the bookkeeping that keeps the longitudinal modes out.

$\zeta$ drops out of every physical quantity, and no $R_\xi$ condition arises, because there is no massive vector to give the fixing a preferred weight.

### 3. The Fock space

$$
\mathcal H=\mathcal H_{\mathrm{conn}}^{\otimes 15}\otimes\mathcal H_{\mathrm{ghost}}^{\otimes 15}\otimes\mathcal H_{\mathrm{Weyl}}\otimes\mathcal H_{\Xi} .
$$

The factorisation is **exact between the gauge sector and the matter sector**, because no vertex contains both a connection and a matter field — the five gauge vertices are zero. It is *not* claimed for the matter sector's interior: the quartic and the Yukawa act there, so that block is free only at zeroth order in $\lambda$ and $y$. Stating the weaker, correct version matters; a careless reading would claim the whole space is free.

The physical content is $30$ transverse connections, $16$ fermion states and $16$ scalars. The ghosts are not among them: they are the measure's record, not particles.

### 4. What quantisation does not do

It does not repair the gauge sector. No plasmon, no Debye mass, no screening length appears — each needs the coupling or a charge. The gauge sector's quantum theory is as empty as its classical one, and the emptiness is exact.
