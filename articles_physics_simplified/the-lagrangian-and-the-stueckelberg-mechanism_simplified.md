# __The Lagrangian and the Stueckelberg Mechanism (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-stueckelberg-mechanism.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Stueckelberg mechanism makes a mass term invariant under a local abelian transformation by promoting the gauge parameter to a field, and it does so at the price of one field and no parameter: the mass term depends only on the invariant combination $\tilde{C}_\Phi=\tilde{A}_\Phi-\frac{1}{\mu}\tilde{\nabla}_\Phi\xi$, so the count of three physical modes is representative-independent even though which modes are called physical is not.

**Symbols:** $\tilde{A}_\Phi\in\mathbb{B}_\Phi$ the real abelian potential, $\tilde{F}=\mathrm{Vect}((\tilde{\nabla}_\Phi)^{\natural}\tilde{A}_\Phi)$ its field strength (the vector part of the conjugate gradient), $\xi$ a real central scalar, dimensionless in this normalisation, $\mu$ the mass, $\langle\cdot\rangle_\natural$ the Minkowski square, and $\mathrm{Sc}$ the scalar part.

The action is

$$
S[\tilde{A}_\Phi,\xi]=\int d^4r\Bigl[\tfrac12\,\mathrm{Re}\,\mathrm{Sc}(\tilde{F}\tilde{F})-\tfrac12\mu^2\langle\tilde{C}_\Phi\rangle_\natural\Bigr],
$$

which in components is the familiar $-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^2\sum_{\imath}(A_{\imath}-\frac{1}{\mu}\partial_{\imath}\xi)^2$, invariant under $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Lambda$, $\xi\mapsto\xi+\mu\Lambda$.

Two qualifications are stated at the outset: this vector is abelian, so the functional is *not* a term of the electroweak Lagrangian — that sector masses its bosons with a Higgs doublet and not with a shift field — and the construction is filed beside the electroweak articles only because that is where a massive vector is discussed.

## The Load-Bearing Ideas

### 1. The mass term becomes invariant, and the field becomes a coordinate

The field strength is that of $\tilde{A}_\Phi$ alone, because $\mathrm{Vect}(\tilde{\nabla}_\Phi\tilde{\nabla}_\Phi^{\natural}\xi)=0$ for a central scalar: the gradient of a gradient has no vector part, so the shift $\tilde{A}_\Phi\mapsto\tilde{A}_\Phi+\tilde{\nabla}_\Phi\xi/\mu$ leaves $\tilde{F}$ unchanged.

The mass term is not invariant under the shift, but the shift of $\tilde{A}_\Phi$ is compensated by the shift of $\xi$, and the compensation works because $\xi$ enters only through its gradient, which the field strength cannot see — checked term by term, $A_{\imath}-\frac{1}{\mu}\partial_{\imath}\xi\mapsto A_{\imath}+\partial_{\imath}\Lambda-\frac{1}{\mu}\partial_{\imath}\xi-\partial_{\imath}\Lambda$, unchanged. The invariance is exact and not up to a total derivative, which is what distinguishes this mass term from a hand-written one, which is not invariant at all.

Both limits are exact and they are the two ends of the family: for $\xi=0$ the action is the Proca action, and for $\mu\to0$ the scalar decouples and the action is Maxwell's.

The invariant is a single real square and not a modulus, because the shift is real; a complex scalar would require a modulus and would give a non-polynomial action.

### 2. One mass and no new coupling: a rewriting, not a new theory

The action has $\mu$ and the connection coupling $e$, and the scalar's coupling is not independent — it is fixed to $\mu$ by the requirement that the combination be invariant, so the scalar's normalisation is not a parameter. The theory had two numbers before the scalar was introduced and has two after: the mechanism adds a field and no parameter.

The selection rule is the shift symmetry, and it fixes the scalar's coupling exactly: the action is the most general one of dimension four built from $F_{\imath\jmath}$ and the invariant combination, and any term with $\xi$ alone would break the shift and give the scalar a potential. Reality buys neither renormalizability as a Proca theory, nor a physical scalar — the scalar is not an asymptotic state but the longitudinal polarisation in another variable — nor ghost freedom by itself, which follows from the abelian determinant being field independent, a property of the symmetry group.

### 3. The variation gives two equations, one of them a constraint

Varying $\tilde{A}_\Phi$ gives $\tilde{\nabla}_\Phi\tilde{F}=\mu^2\tilde{C}_\Phi$, which in components is $\partial_{\jmath} F_{\imath\jmath}-\mu^2(A_{\imath}-\frac{1}{\mu}\partial_{\imath}\xi)=0$; varying $\xi$ gives $\partial_{\imath}(A_{\imath}-\frac{1}{\mu}\partial_{\imath}\xi)=0$, the deformed Lorenz condition $\partial_{\imath} A_{\imath}=\frac{1}{\mu}\Box\xi$.

The two are consistent, and that is not automatic: taking the divergence of the vector equation gives $\mu^2\partial_{\imath}(A_{\imath}-\partial_{\imath}\xi/\mu)=0$, which is the scalar equation exactly — the system over-determines nothing.

Because the action is invariant, the equations cannot determine $\xi$ and the longitudinal part of $A_{\imath}$ separately, only the combination $\tilde{C}_\Phi$; the unitary fixing condition $\xi=0$ picks a representative, and that is a choice of section in the orbit, not an extra equation.

The check that would catch a missing factor: in the unitary fixing condition the vector equation reads $\partial_{\jmath} F_{\imath\jmath}=\mu^2A_{\imath}$ and its divergence gives $\mu^2\partial_{\imath} A_{\imath}=0$, the Lorenz condition with the right sign.

### 4. One scalar, three modes, no ghost

In the unitary fixing condition: four components of $A_{\imath}$, one constraint from the deformed Gauss law, three physical modes — the scalar having been set to zero by a choice of representative and become the longitudinal polarisation, not disappeared but relabelled.

In the covariant family $G=\partial_{\imath} A_{\imath}-\zeta\mu^2\xi=0$ with $\zeta\in\mathbb{R}$: the same four plus one, the fixing removing one and the scalar carrying a $\zeta$-dependent mass $\zeta\mu^2$; at $\zeta\to\infty$ that mass diverges and the scalar decouples, leaving the Proca propagator.

There is no ghost because the Faddeev–Popov determinant for an abelian condition is $\det(\Box-\zeta\mu^2)$, which is field independent and contributes a constant to the path integral and no propagating ghost — whereas in the non-abelian case the determinant is field dependent and the ghosts propagate.

And the mass-shell constraint must survive: without $\partial_{\imath} A_{\imath}=\Box\xi/\mu$ (the Lorenz condition $\partial_{\imath} A_{\imath}=0$ when $\xi=0$) the time component of $A_{\imath}$ would propagate and the energy would be unbounded.

### 5. The equivalence, stated carefully, and its limits

The Stueckelberg theory and the Proca theory have the same physical spectrum and the same amplitudes; they differ in what is manifest — the Stueckelberg action is manifestly invariant and manifestly renormalizable by power counting, the Proca action manifestly unitary and manifestly three-mode.

What the structure does not give: it does not give the scalar a mass, a potential or an interaction, and it does not explain why a mass exists — it gives a consistent description of a mass already there.

The shift current is $j_{\imath}=\mu(A_{\imath}-\frac{1}{\mu}\partial_{\imath}\xi)=\mu\tilde{C}_{\Phi,\imath}$, and its conservation $\partial_{\imath} j_{\imath}=0$ is exactly the scalar's equation: the current is not an independent object but the mass term's argument, and its conservation is the constraint. There is no other current — no charged matter in the action, no central phase, no topological charge; translation invariance gives $T_{\imath\jmath}$ with a nonzero trace because of the mass term, the classical part of the anomaly.

What the principle adds: the invariance in one line, since the action shows the mass term depends on the invariant combination and nothing else; the parameter count, which is visible only when the action is written; and the reason for no ghost. What it relabels: the "mechanism" is not a dynamical process but a rewriting of the same theory in variables where invariance is manifest; the scalar is not a particle but the parameter promoted to a field; and the two fixing conditions are not two theories but two readings of one action.

## Five-Sentence Summary

1. The mass term is made invariant by replacing $A_{\imath} A_{\imath}$ with $(A_{\imath}-\partial_{\imath}\xi/\mu)^2$, and the invariance is exact term by term because the gradient of a central scalar has no vector part.
2. The mechanism adds a field and no parameter, since the scalar's coupling is fixed to $\mu$ and any $\xi$-only term would break the shift symmetry.
3. The two stationarity equations — the vector equation and the deformed Lorenz condition — are consistent because the scalar's equation is the divergence of the vector's, and the action determines only the invariant combination.
4. There are three physical modes in every representative, with no ghost because the abelian Faddeev–Popov determinant is field independent, and the mass-shell constraint is retained or the energy would be unbounded.
5. The Stueckelberg and Proca theories have the same spectrum and amplitudes but differ in what is manifest, so the mechanism is a rewriting that describes a mass already there and not an explanation of why one exists.

## One-Sentence Version

The Stueckelberg action rewrites a massive abelian vector in variables where the mass term is exactly invariant under the local shift — one scalar, one invariant combination, three modes, no ghost, and no new parameter — which is a change of variables and not a dynamical mechanism.

## What This Simplification Omits

- The introduction's placing of the article beside the electroweak sector, the conventions section on the reality of the pairing in full, the open question on whether the algebra fixes the form of the invariant, the summary, the notation table and the further reading.

Kept: the claim with the invariant combination and the representative-independence statement; the symbol list; the action in both notations and its transformation; the two qualifications about the abelian vector and the electroweak sector; the vanishing vector part of the gradient; the term-by-term check and the exactness-versus-total-derivative distinction; both exact limits; the single-square reason; the parameter count with $e$ and $\mu$; the shift-symmetry selection rule; the three things reality does not buy; both variations with the deformed Lorenz condition; the consistency argument; the redundancy and the section choice; the missing-factor check; the mode counts in both fixings with $\zeta\mu^2$ and the $\zeta\to\infty$ decoupling; the determinant and ghost argument; the mass-shell necessity; the equivalence with its manifestness contrast; the limits of the structure; the shift current and its conservation; the absence of other currents and the trace remark; and the adds-and-relabels ledger.
