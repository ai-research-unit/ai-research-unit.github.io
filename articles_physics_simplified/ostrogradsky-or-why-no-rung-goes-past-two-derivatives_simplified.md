# __Ostrogradsky, or Why No Rung Goes Past Two Derivatives (simplified)__

----> <a href="../articles_physics/ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A nondegenerate Lagrangian that depends on a field's second derivative — or any higher one — has a Hamiltonian linear in one of its momenta, and a linear Hamiltonian is unbounded below; that is Ostrogradsky's theorem, and it is why no density in this corpus contains a second derivative of a field.

## The Load-Bearing Ideas

### 1. The construction in three lines

Take $\mathcal{L}(q,\dot q,\ddot q)$ nondegenerate in $\ddot q$ and define the two momenta

$$
p_{2}:=\frac{\partial\mathcal{L}}{\partial\ddot q},\qquad p_{1}:=\frac{\partial\mathcal{L}}{\partial\dot q}-\frac{d}{dt}p_{2} .
$$

Two momenta for one coordinate means $\dot q$ has become an independent canonical variable, so the phase space is $(q,\dot q,p_{1},p_{2})$ — four pieces of data where a second-order density would have two. Inverting $p_{2}$ for $\ddot q$ and Legendre-transforming,

$$
H=p_{1}\dot q+p_{2}\ddot q-\mathcal{L}=p_{1}\dot q+\bigl[p_{2}\ddot q-\mathcal{L}\bigr]_{\ddot q=\ddot q(q,\dot q,p_{2})},
$$

whose first term is linear in $p_{1}$ with coefficient $\dot q$, and nothing else in $H$ depends on $p_{1}$: send $p_{1}\to-\infty$ at fixed $\dot q>0$ and the energy falls without limit. That is the instability, and it is not a technicality of the Legendre transform but the statement that the extra canonical pair contributes a state whose energy can be made arbitrarily negative. The count in general: a density with derivatives up to order $N$ has $2N$ pieces of canonical data, the second-order theory's ground state has two, and each added pair is a ghost — a state with the wrong sign of energy that can be excited together with positive-energy states while conserving total energy.

### 2. The hypothesis is nondegeneracy

If $\mathcal{L}$ is degenerate in the highest derivative — if $\partial^{2}\mathcal{L}/\partial\ddot q^{2}=0$, or the highest derivative appears only linearly — the inversion fails, the extra momentum is a constraint rather than a coordinate, and the extra state can be removed. That is the escape the corpus's first-order densities use and the one the Dirac–Bergmann algorithm performs: a degenerate higher-derivative theory is a lower-order theory in disguise. So the ladder is not "higher order bad" but "nondegenerate higher order bad, degenerate higher order fine" — the Dirac density, linear in $\dot q$ with a vanishing Hessian, is the control.

### 3. In this corpus stability and unitarity fail as one display

Energies here are read as the scalar part of a Hermitian element, $T_{00}=\mathrm{Sc}(\tilde\Sigma_{\Psi})=\mathcal{H}$, and norms are read through the indefinite Hermitian form, so a state with negative energy and a state with negative norm are read in the same display: a ghost's scalar part is negative and its norm is negative together, and stability and unitarity fail as one failure rather than two — where a positive-definite formalism must argue them separately, the algebra exhibits them at once. The qualification: not every negative-norm direction is a ghost — the indefinite form's spacelike directions are negative-norm and perfectly healthy, because their scalar part is not the energy; the identification is between the scalar part of the energy element and the norm, and only a state whose energy is that scalar part can be called a ghost by this route.

### 4. Why the corpus's rungs are all second order

Every density in the chain is built from the field and its first derivative, because the algebra supplies one gradient operator $\nabla_{\Phi}$ and a rung's density is a bilinear in it; a second derivative would be a bilinear in a composition of gradients, a different object that appears only as a correction — which is why the prohibition is invisible: no one ever wrote the forbidden term.

| highest derivative in the density | canonical data | bounded below? | the corpus's instance |
|---|---|---|---|
| none | the field only | no dynamics at all | a potential term alone |
| one, linear in $\dot q$ | the field, with a constraint | yes, after the constraint | the Dirac density |
| one, quadratic in $\dot q$ | the field and its momentum | yes, if the kinetic coefficient is positive | every scalar, vector and matrix rung |
| two | the field, its first derivative, two momenta | no | none |

The corpus's rungs occupy the third row and its first-order density the second; the fourth row is empty, and the theorem is why.

### 5. A second-order equation is not a second-order action

The polar reading of the wave equation produces $p_{\mathrm{qnt}}\propto\frac{h^{2}}{4\pi^{2}}\frac{\nabla^{2}\varrho}{\varrho}$, a second derivative of the amplitude, which a reader may take as evidence of a higher-derivative origin — and it is not, because the quantum pressure comes from a gradient energy in the density, $\mathcal{E}_{\mathrm{grad}}\propto|\vec\nabla_{\Phi}\varrho|^{2}$, which is first order in each factor, a bilinear in one gradient, exactly the third row above. The $\nabla^{2}\varrho$ appears when the first-order energy is varied, and a variation raises the order of the equation without raising the order of the action: the Madelung transformation converts a second-order equation into a second-order equation written differently and adds no canonical pair. The same reading applies to the Korteweg stress, whose gradient term is a gradient energy first order in the field's gradient and second order only after the divergence of the stress is taken — a gradient energy is not an Ostrogradsky term, and the corpus's remark that the Korteweg stress is constitutive rather than bookkeeping is the same distinction read thermodynamically. The test in one line: count the derivatives in the *density*, not in the equation — second-order equations from first-order densities are the normal case, second-order densities the pathological one.

### 6. Two escapes, and the corpus uses both

Degeneracy: if the highest derivative's coefficient is a constraint, the extra pair is removed — the Dirac density is the corpus's case and $f(R)$ gravity the standard one, a fourth-order-looking theory that is a scalar-tensor theory with no extra state. The cutoff: if the higher-derivative term is a correction rather than a fundamental term, the ghost's mass sits at the cutoff and the state is not in the low-energy theory — the corpus's $\frac{h^{2}}{4\pi^{2}}$ corrections are of this kind, being what integrating out a scale produces, and the expansion is truncated where the ghost would appear, at the price that the truncation must come with a power counting saying when the next term matters. Neither is an evasion: the theorem forbids a nondegenerate higher-derivative *fundamental* density and says nothing about a degenerate one or an effective expansion — a reader who invokes it to forbid every gradient correction has misread it, and a reader who keeps a gradient correction without a cutoff has misread the other half. On the lattice the same trade appears as the doublers: a higher-order difference operator produces extra low-energy states whose removal costs a term of the same order, and the Wilson term is the lattice's Ostrogradsky price paid in advance — a structural analogy, not a derivation.

### 7. The same count in fluid variables

When the fluid variables are the field's own, the chart is an algebraic reparametrisation and not an approximation, so a derivative of a field is a derivative of a fluid variable and the operator's derivative count and the fluid's gradient expansion are **one count** — unlike an ordinary fluid, whose gradient expansion is over a mean free path and unrelated to the Lagrangian's operator content. The first excluded operator is then the first term above the perfect fluid: a two-gradient stress on the density, the Korteweg stress a liquid carries at a diffuse interface, so the fluid's surface tension sits exactly at the cut, not apart from it. A two-gradient stress raises the flow equation to fourth order and needs the ghost this theorem counts, at the cut's scale, so "the action is truncated" and "the fluid is well posed" are one statement; the coincidence says where the cut lands in the fluid's variables and does not make the truncation controlled, which still needs a power counting.

## What the Article Does Not Claim

- It does not forbid a higher-derivative rung in principle: it states what such a rung would cost — an extra pair with unbounded energy, removable only by degeneracy or a cutoff — and a future four-derivative rung would be legitimate if degenerate or effective.
- It does not establish that the corpus's truncation is controlled: that needs a power counting for $h/2\pi$ and a statement of which scale is integrated out, and the corpus has the expansion and not the counting.
- It does not address the ghost's own quantisation (indefinite metric, PT-symmetric reading, Lee–Wick contour); the corpus does not need it because it has no ghost.
- It does not explain the depth of the potential: stability against a ghost and stability of a vacuum are different questions, the second belonging to the field's potential and not to the order of its derivatives.
- It does not claim that every negative-norm direction is a ghost.

## Five-Sentence Summary

1. A nondegenerate density depending on $\ddot q$ has two momenta for one coordinate, and its Hamiltonian is linear in $p_{1}$, hence unbounded below.
2. In general an $N$-th order density gives $2N$ pieces of canonical data, and each pair beyond the first is a ghost.
3. The hypothesis is nondegeneracy: a degenerate highest derivative turns the extra momentum into a constraint and removes the state, which is what the corpus's first-order Dirac density does.
4. Because energy is the scalar part of a Hermitian element and norm the indefinite form's, a ghost's negative scalar part and negative norm appear together, so stability and unitarity fail as one.
5. Every density here is a bilinear in one gradient, so the fourth row of the ladder is empty, and the second-order appearances such as $\nabla^{2}\varrho/\varrho$ and the Korteweg stress come from first-order gradient energies that a variation raises to second order in the equation only.

## One-Sentence Version

Ostrogradsky's theorem makes any nondegenerate second-derivative density's energy unbounded through an extra canonical pair, so the corpus builds every rung from one gradient bilinear and reads second-order equations, not second-order densities, as its normal case.

## What This Simplification Omits

- The framing about what the corpus adds being the audit, the boundary discussion of the standard ghost-decay reading, the summary of notation, the summary, and the further reading.

Kept: the construction with both momenta, the four-dimensional phase space, the Legendre transform and the $p_{1}\to-\infty$ argument; the $2N$ count and the ghost definition; the degeneracy hypothesis with the Dirac and $f(R)$ cases and the "degenerate fine" formulation; the scalar-part reading of stability and unitarity with its qualification; the one-gradient structural reason and the full four-row ladder; the quantum-pressure and Korteweg analysis with both formulas and the count-in-the-density test; both escapes with the $\frac{h^{2}}{4\pi^{2}}$ corrections and the doubler/Wilson remark; and all four disclaimers plus the negative-norm qualification.
