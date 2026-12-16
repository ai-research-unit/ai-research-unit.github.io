# __Connection Curvature and the Bianchi Identity in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The curvature is the failure of covariant derivatives to commute and that commutator reduces to a single algebra element, $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ — an infinite-dimensional operator commutator localising on the finite-dimensional algebra — and the Bianchi identity $D_{k}F_{\imath\jmath}+D_{\imath}F_{\jmath k}+D_{\jmath}F_{k\imath}=0$ is not an analogy to the Jacobi identity but the Jacobi identity of the operator algebra with the curvature identity substituted into it.

## The Load-Bearing Ideas

### 1. The commutator closes on the algebra

With the connection valued in the compact factor of the material sector, $\mathcal{A}_{\imath}=\sum_{a}\mathcal{A}_{\imath a}\vec e_{a}\in\mathfrak{su}(2)$, and $D_{\imath}=\partial/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}$ acting by left multiplication,

$$
[D_{\imath},D_{\jmath}]=i\kappa\Bigl(\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}\Bigr)+(i\kappa)^{2}[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]=i\kappa\,F_{\imath\jmath},
$$

the second-order terms cancelling because partial derivatives commute, with

$$
F_{\imath\jmath}=\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]\in\mathfrak{su}(2)\oplus i\,\mathfrak{su}(2)=\mathfrak{sl}(2,\mathbb{C}).
$$

What is reduced: a commutator of two differential operators — or, in a matrix representation, a commutator of differential-operator-valued matrices — closes back into $\mathbb{B}$ as left multiplication by one element, so the non-commutativity the curvature measures is the non-commutativity of $\mathbb{B}$ under its own product and no structure external to the algebra is needed to express it. What is *not* reduced: $F_{\imath\jmath}$ itself is a sum of an abelian curl and an algebra commutator, so it is not in general a single commutator of the connection components — it is one only when the curl vanishes, in particular for a connection constant in $\tilde Q$. The honest statement is the operator-level one: the operator commutator is multiplication by the single element $i\kappa F_{\imath\jmath}$, while the element is a curl plus a commutator. And the curvature is not invariant: under the local $\mathrm{SU}(2)$ transformation it obeys the adjoint law $F_{\mathrm{g},\imath\jmath}=\tilde U F_{\imath\jmath}\tilde U^{-1}$ — verified for an infinitesimal local $\tilde U=e_{t}+\varepsilon g$ with $g\in\mathfrak{su}(2)$ and for a finite constant $\tilde U$, residual vanishing exactly — so the component is rotated by the group and only invariant polynomials in $F$ are observables; the trace vanishes identically because the curvature is valued in the derived algebra.

### 2. The derivative on the curvature is two-sided

The curvature carries two indices and the group acts on them by conjugation, so its covariant derivative is not the left multiplication used for matter:

$$
\underbrace{D_{\imath}\tilde\Xi=\frac{\partial\tilde\Xi}{\partial R_{\imath}}+i\kappa\mathcal{A}_{\imath}\tilde\Xi}_{\text{matter: one-sided}}\qquad\text{against}\qquad
\underbrace{D_{\imath}\tilde Q=\frac{\partial\tilde Q}{\partial R_{\imath}}+i\kappa[\mathcal{A}_{\imath},\tilde Q]}_{\text{adjoint-valued: two-sided}},
$$

the bracket being $\mathcal{A}_{\imath}\tilde Q-\tilde Q\mathcal{A}_{\imath}$, which cannot be collapsed to a one-sided multiplication. The distinction is not cosmetic: replacing the two-sided derivative of the curvature by the one-sided $\partial F_{\imath\jmath}/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}F_{\imath\jmath}$ destroys the Bianchi identity — on a generic non-commuting connection the resulting cyclic sum is nonzero and of order unity while the correct two-sided sum vanishes — checked as a negative control, not assumed. This connection must also not be confused with the gravitational one: the gravitational connection acts as $\partial\tilde Q/\partial R_{\imath}+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*}$, because the infinitesimal Lorentz action on $\mathbb{B}_{\Phi}$ is $G\tilde Q+\tilde QG^{*}$ rather than a commutator; the two differ precisely for the boosts, and they share a name and nothing else.

### 3. The Bianchi identity and its index pattern

$$
D_{k}F_{\imath\jmath}+D_{\imath}F_{\jmath k}+D_{\jmath}F_{k\imath}=0\qquad\text{for all }(k,\imath,\jmath),
$$

the three terms the cyclic rotations of the triple: the derivative carries the first index of the rotation and the form pair the remaining two, in order — equivalently $D_{[k}F_{\imath\jmath]}=0$, the standard $D_{[\lambda}F_{\imath\jmath]}=0$ antisymmetrised over all three. The order is part of the statement: the sum $D_{k}F_{\imath\jmath}+D_{\imath}F_{k\jmath}+D_{\jmath}F_{\imath k}$, whose second and third pairs are not the cyclic rotations, is generically nonzero and was checked as a negative control. Because the cyclic sum is totally antisymmetric, contraction with the Levi-Civita symbol gives one equation for each $\rho$, $\sum_{k,\imath,\jmath,\rho}\varepsilon_{k}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\rho}\varepsilon_{k\imath\jmath\rho}D_{k}F_{\imath\jmath}=0$ with $\varepsilon_{0123}=+1$; the identity was recomputed for all $64$ ordered triples on generic non-commuting, position-dependent connections, with residual identically zero.

### 4. The Bianchi identity is the Jacobi identity

For any three operators in an associative algebra, $[X,[Y,Z]]+[Y,[Z,X]]+[Z,[X,Y]]=0$, a consequence of associativity of composition; take $X=D_{k}$, $Y=D_{\imath}$, $Z=D_{\jmath}$ with three *distinct* indices. The distinctness is not decoration: with a repeated index the identity collapses to $0=0$ — the third term vanishes and the first two are negatives — and substituting the curvature identity then returns $i\kappa(D_{\imath}F_{\imath\jmath}-D_{\imath}F_{\jmath\imath})=0$, which is the antisymmetry of $F$ over again and not the Bianchi identity; a repeated index produces a tautology. Substituting $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ and $[D_{k},F_{\imath\jmath}]=D_{k}F_{\imath\jmath}$ — the second being the definition of the adjoint derivative — turns each inner commutator into multiplication by $i\kappa F$ and gives $i\kappa(D_{k}F_{\imath\jmath}+D_{\imath}F_{\jmath k}+D_{\jmath}F_{k\imath})=0$: the Bianchi identity, by substitution and not by analogy. The substitution was verified exactly on generic non-commuting connections for all independent triples: the operator Jacobi sum is $i\kappa$ times the Bianchi cyclic sum, term by term.

### 5. Two Jacobi identities, at two levels

The operator-level identity uses only associativity of composition — not compactness, not reality, not even the Lie-algebra character of the connection — and given the curvature identity it produces the Bianchi identity with no further input. The coordinate route differentiates $F$ directly and applies $D_{\imath}$; its terms group into three classes, each killed by a different mechanism:

| class of term in the cyclic sum | why it vanishes |
|---|---|
| the second-derivative terms $\partial^{2}\mathcal{A}_{\jmath}/\partial R_{k}\partial R_{\imath}-\partial^{2}\mathcal{A}_{\imath}/\partial R_{k}\partial R_{\jmath}+\text{cyclic}$ | partial derivatives commute |
| the derivative-of-commutator terms $\partial[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]/\partial R_{k}+\text{cyclic}$ together with $[\mathcal{A}_{k},\partial\mathcal{A}_{\jmath}/\partial R_{\imath}-\partial\mathcal{A}_{\imath}/\partial R_{\jmath}]+\text{cyclic}$ | they cancel in pairs by the Leibniz rule for the bracket — the derivative of a bracket is the sum of the brackets of the derivatives |
| the nested commutators $[\mathcal{A}_{k},[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]]+\text{cyclic}$ | the algebra Jacobi identity, equivalently that $\mathrm{ad}_{q_{x}}=[q_{x},\cdot]$ is a derivation of the bracket — the genuinely non-abelian ingredient, absent in the abelian case because the bracket is absent |

The two identities are not the same statement: the operator identity is associativity of composition and suffices on its own, while the algebra identity is the Lie-algebra axiom controlling the coordinate proof; both are exact and both are used, at their own level. And the two proofs are independent routes to one equation — the substitution proof and the coordinate proof — which is what makes the identity established rather than merely verified; either alone would be a check.

### 6. The abelian case is not evidence, and no one-line equation carries it

If all coefficients are central, $[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]=0$, the curvature reduces to $F_{\imath\jmath}=\partial a_{\jmath}/\partial R_{\imath}-\partial a_{\imath}/\partial R_{\jmath}$, the adjoint derivative to the ordinary one, and the Bianchi identity becomes $\partial_{k}F_{\imath\jmath}+\partial_{\imath}F_{\jmath k}+\partial_{\jmath}F_{k\imath}=0$ — automatic as $dF=d^{2}a=0$, holding because $F$ is a curl, with no commutator term present at all; the abelian check passes for a reason unrelated to the non-abelian statement, and passing it is *not* evidence. Nor does a single biquaternion equation carry the identity: with $\tilde F=\sum_{\imath\in\{x,y,z\}}F_{\imath}\vec e_{\imath}$ the exact identities are $(\tilde\nabla_{\Phi})^{\natural}\tilde F=\mathrm{div}(\vec F)e_{t}+\partial\vec F/\partial R_{t}-\mathrm{curl}\,\vec F$ and $\tilde\nabla_{\Phi}\tilde F=-\mathrm{div}(\vec F)e_{t}+\partial\vec F/\partial R_{t}+\mathrm{curl}\,\vec F$, with no residual, and the zero set of either is eight real equations — a scalar constraint plus six vector components — against the Bianchi identity's four real equations $\mathrm{div}\,\vec B=0$ and $\partial\vec B/\partial r'_{t}+\mathrm{curl}\,\vec E=0$. Eight equations are not four, and the scalar constraint has no counterpart in a three-index antisymmetric identity; the structural reason is that the Bianchi identity is a 3-form statement while a biquaternion product of gradient (one index) with curvature (a two-index algebra element) contracts its indices through the algebra. Contracting with the totally antisymmetric symbol does convert it into a four-component vector equation, but the symbol is extra structure not contained in the algebra product — a rewriting, not an algebra-intrinsic one-line Bianchi; this is a recorded gap.

## What the Article Does Not Claim

- It does not claim $F_{\imath\jmath}$ is a single commutator of the connection components in general: it is a curl plus a commutator, a single commutator only when the curl vanishes.
- It does not claim the abelian verification is evidence for the non-abelian identity; it is reported to mark the boundary of what is shown.
- It does not claim a single biquaternion equation carries the Bianchi identity: the antisymmetric symbol is required, and the gap is recorded.
- It does not settle the reality class of the connection in the $ir'_{t}$ direction, or which compact algebra the framework selects, both taken unchanged from the companion.
- It does not relate this one-sided connection to the gravitational two-sided one.

## Five-Sentence Summary

1. The commutator of two covariant derivatives is first order with no derivative at all — multiplication by a single element $i\kappa F_{\imath\jmath}$ whose non-abelian part is the algebra commutator.
2. $F_{\imath\jmath}$ itself is a curl plus a commutator, transforms by the adjoint law, and its only invariants are invariant polynomials, the trace vanishing identically.
3. The derivative acting on the curvature is two-sided, and replacing it with a one-sided one destroys the Bianchi identity.
4. The Bianchi identity $D_{k}F_{\imath\jmath}+D_{\imath}F_{\jmath k}+D_{\jmath}F_{k\imath}=0$ is the operator Jacobi identity with the curvature identity substituted, verified on all $64$ ordered triples.
5. The abelian case vanishes by $d^{2}=0$ and is not evidence, and no single biquaternion equation carries the three-index identity without the extra antisymmetric symbol.

## One-Sentence Version

The curvature of a non-abelian biquaternionic connection is an algebra element whose covariant derivative must act two-sidedly, and the Bianchi identity it obeys is exactly the operator Jacobi identity — a substitution, not an analogy — though no single biquaternion equation packages the three-index sum without extra structure.

## What This Simplification Omits

- The operator-conventions preamble with the transformation law of the connection, the verification section's per-item list, the constant-connection numerical display at $\kappa=1$ with the $4\sqrt2$ entries and the three explicit $F$ components, the open questions beyond the first, the summary of notation, the summary, and the further reading.

Kept: the commutator computation with the $\mathfrak{sl}(2,\mathbb{C})$ range and the reduced/not-reduced split with the constant-connection case; the adjoint law with both verification cases and the trace remark; the one-sided/two-sided contrast with the negative control and the gravitational-connection distinction; the Bianchi statement, index pattern, wrong-order control and $64$-triple verification; the Jacobi substitution with the repeated-index tautology and the term-by-term identification; the two-level table with the Leibniz and derivation-property mechanisms and the independence of the two proofs; and the abelian non-evidence with the eight-versus-four count and the 3-form obstruction.
