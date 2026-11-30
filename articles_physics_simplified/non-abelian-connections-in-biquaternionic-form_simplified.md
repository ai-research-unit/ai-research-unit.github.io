# __Non-Abelian Connections in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/non-abelian-connections-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** When the connection takes values in the compact factor inside the material sector — the vector part spanned by $\vec e_{x},\vec e_{y},\vec e_{z}$, which is $\mathrm{SU}(2)$ under the commutator — the single decisive change from the abelian case is that the field strength is no longer invariant: it carries the adjoint representation and transforms by conjugation, $F_{\mathrm{g},\imath\jmath}=\tilde QF_{\imath\jmath}\tilde Q^{-1}$, so a component of $F$ is not a number but an algebra element rotated by the symmetry group, and every other non-abelian feature is downstream of that one fact.

## The Load-Bearing Ideas

### 1. The compact algebra is already inside the material sector

Under the commutator, $\mathbb{B}\cong M_{2}(\mathbb{C})$ is a real Lie algebra, and its compact factor is available without any enlargement: the three quaternion units span the real-vector, scalar-free part of $\mathbb{B}_{\Phi}$ and close as

$$
[e_{a},e_{b}]=2\,\varepsilon_{abc}\,e_{c},\qquad a,b,c=1,2,3,
$$

with every generator scalar-free and anti-Hermitian, $e_{a}^{\dagger}=-e_{a}$, $e_{a}\in\mathbb{B}_{\Phi}$ — this is $\mathrm{SU}(2)$ in a non-standard normalisation, the conventionally normalised generators being $T_{a}=\tfrac12e_{a}$ with $[T_{a},T_{b}]=\varepsilon_{abc}T_{c}$ and $2\,\mathrm{Sc}(T_{a}T_{b})=-\tfrac12\delta_{ab}$, the sign fixed by $\vec e_{\imath}^{2}=-e_{t}$, and $h_{ab}=-4\,\mathrm{Sc}(T_{a}T_{b})=\delta_{ab}$ the Killing form of this copy. The centre contributes the abelian factor, the line $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_{t},ie_{t}\}$ with $[ie_{t},e_{a}]=0$, and the material sector splits as a direct sum of Lie algebras, $\mathbb{B}_{\Phi}=\mathbb{R}(ie_{t})\oplus\mathrm{SU}(2)$. The naming is not a relabelling: it fixes what the field is — a connection in the adjoint of the rotation group is the spatial part of a tetrad spin connection — but it does *not* give an internal symmetry, because the rotations do not commute with the boosts, $[\vec e_{x},i\vec e_{y}]=2i\vec e_{z}\neq0$, so the factor is not an internal group commuting with the Lorentz action, and the identification with weak isospin is not made here. And the parent's remark that the commutator algebra of $\mathbb{B}$ is $\mathrm{GL}(2,\mathbb{C})$, hence not compact, understates what is available: the compact piece is a subspace, not the whole algebra.

### 2. The field strength transforms by conjugation, not trivially

The curvature is the commutator of covariant derivatives, $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$, and in components

$$
F_{\imath\jmath}=\frac{\partial\mathcal{A}_{\jmath}}{\partial R_{\imath}}-\frac{\partial\mathcal{A}_{\imath}}{\partial R_{\jmath}}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]\in\mathrm{SU}(2)\oplus i\,\mathrm{SU}(2)=\mathrm{SL}(2,\mathbb{C}),
$$

or, as an algebra-valued two-form, $F=d\mathcal{A}+i\kappa\mathcal{A}\wedge\mathcal{A}$ with $(\mathcal{A}\wedge\mathcal{A})_{\imath\jmath}=[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$; the commutator term is not optional — it is what the transformation law requires. Applying $\mathcal{A}_{\mathrm{g},\imath}=\tilde Q\mathcal{A}_{\imath}\tilde Q^{-1}+(i/\kappa)(\partial\tilde Q/\partial R_{\imath})\tilde Q^{-1}$ to the definition, with $B_{\imath}=(\partial\tilde Q/\partial R_{\imath})\tilde Q^{-1}$ satisfying the Maurer–Cartan flatness identity $\partial B_{\jmath}/\partial R_{\imath}-\partial B_{\imath}/\partial R_{\jmath}=[B_{\imath},B_{\jmath}]$, the pure-gradient contributions cancel in pairs and leave the adjoint law

$$
F_{\mathrm{g},\imath\jmath}=\tilde Q\,F_{\imath\jmath}\,\tilde Q^{-1}.
$$

Taking the trace, $\mathrm{Tr}(F_{\mathrm{g},\imath\jmath})=\mathrm{Tr}(F_{\imath\jmath})$, so the trace of each component is invariant — but the component itself is rotated and changes. This was verified on all six independent components $(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)$ on a generic non-commuting connection: the residual of the adjoint law was of order $10^{-11}$, while the change $F_{\mathrm{g},\imath\jmath}-F_{\imath\jmath}$ was of order unity for every component, including the spatial pair $(1,3)$ and the mixed pair $(0,1)$ — quoted because the abelian habit is strongest on the spatial pairs, where the commutator term vanishes and one might expect invariance by analogy with the curl. The invariance of the abelian field strength is therefore not a general property of curvature but the consequence of centrality, and centrality is exactly what fails here.

| feature | abelian (central coefficients) | non-abelian ($\mathrm{SU}(2)$-valued) |
|---|---|---|
| field strength $F_{\imath\jmath}$ | invariant | transforms as $\tilde QF\tilde Q^{-1}$; only its trace is invariant |
| the object $F$ | a number | an algebra element rotated by the group |
| commutator term | absent | present, and required by the transformation law |
| packaging $\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\mathcal{A})$ | equals the field strength (up to normalisation) | not the field strength, not adjoint-covariant, not in the right reality class |

### 3. The connection is an adjoint-valued orbit

The parent's reading of the connection as an orbit survives with the abelian group replaced by the adjoint action: the point $\mathcal{A}_{\imath}(\tilde Q_{0})=0$ can still be reached at any one point, by taking $\tilde Q(\tilde Q_{0})$ arbitrary in $\mathrm{SU}(2)$ and setting $(\partial\tilde Q/\partial R_{\imath})(\tilde Q_{0})=i\kappa\tilde Q(\tilde Q_{0})\mathcal{A}_{\imath}(\tilde Q_{0})$, as the vanishing of the transformation law requires — the first derivatives of a matrix-valued function at a point can be set freely subject to the conjugation condition unitarity imposes, and the prescribed derivative meets that condition under the mixed reality assignment below; for a uniform anti-Hermitian connection the spatial components cannot be brought to zero by a $*$-unitary $\tilde Q$. For that mixed assignment the connection has no invariant local value, and the curvature is again the obstruction to doing this on a neighbourhood — the difference being that the orbit is now that of a vector under conjugation rather than a translate of a scalar, so the statement "$\mathcal{A}$ can be set to zero at a point" is a statement about a matrix, not a number. The identity $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ makes $F$ an algebra element but does not say which one, and in particular does not say how it behaves under a change of representative: an identity is equally compatible with $F$ being invariant, which is what happens abelianly — the identity gives the object, the adjoint law gives its type.

### 4. The Yang–Mills action uses the cyclic trace, not the informational reduction

The action is the integral of the simplest invariant density built from the field strength, $\mathcal{L}=-\tfrac12\mathrm{Tr}(\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath})$ with $S_{\mathrm{YM}}=\int d^{4}r\,\mathcal{L}$, invariant because $F_{\mathrm{g},\imath\jmath}=\tilde QF_{\imath\jmath}\tilde Q^{-1}$ and the trace is cyclic. The trace is the matrix trace on $\mathbb{B}\cong M_{2}(\mathbb{C})$ restricted to the $\mathrm{SU}(2)$ factor; it is *not* the informational reduction $2\,\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2})$, which pairs an informational element with a Hermitian one on a different subspace — conflating the two would cost the invariance, since the reduction is not cyclic and the density built from it is not an invariant. Varying $\mathcal{A}_{\imath}$ gives the source-free non-abelian equation $\sum_{\imath}D_{\imath}F_{\imath\jmath}=0$ in place of the abelian $\sum_{\imath}\partial F_{\imath\jmath}/\partial R_{\imath}=0$; the covariant derivative is necessary, not decorative, because the source term of a non-abelian connection is itself charged, so the field equation cannot be linear in $F$.

### 5. The parent's curvature packaging does not survive — and the repair is a redefinition

The parent writes $\tilde F=\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})$ and $\tilde F=\frac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$, and asserts the curvature is invariant; all three are theorems abelianly and all three fail when the connection is $\mathrm{SU}(2)$-valued. Taking the natural generalisation $\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\mathcal{A})=\mathrm{Vect}(\sum_{\imath\jmath}\bar e_{\imath}(\partial\mathcal{A}_{\jmath}/\partial R_{\imath})e_{\jmath})$ with $\mathrm{Vect}(\tilde Q)=\tilde Q-\mathrm{Sc}(\tilde Q)e_{t}$, three failures are of order unity: the object is not in the reality class of the field strength — on a Hermitian-traceless connection it acquires a nonzero anti-Hermitian part; it is not adjoint-covariant, because differentiating brings down a term $(\partial\tilde Q/\partial R_{\imath})$ not accompanied by a compensating connection term, the object being bilinear in $\mathcal{A}$ rather than built from the covariant derivative; and the two parent formulas are not equal to each other. The abelian case is immune only because the inhomogeneous term there is central and cancels. The repair is not a small correction but a redefinition of what is packaged:

$$
\mathcal{F}:=\frac12\sum_{\imath,\jmath\in\{t,x,y,z\}}F_{\imath\jmath}\bar e_{\imath}e_{\jmath},
$$

a *definition* of the biquaternion representative of the curvature, not an identity expressing it as $\mathrm{Vect}$ of a derivative; its content is the component identity for $F_{\imath\jmath}$, and $\mathcal{F}$ is a convenient carrier of the six independent components and their local transformation. The parent's clause "purely algebraic in the derivatives" applies to the antisymmetrised derivative part alone; the commutator part is not a derivative of anything and is where the non-abelian content lives. In the parent's defence its formulas are correct in its own domain: the identity holds when the coefficients commute, so what the extension shows is that the identity is a consequence of centrality, not a general property of curvature — the same lesson as the invariance of $F$.

### 6. The reality condition is obstructed in the time direction

For a $*$-unitary $\tilde Q$, differentiating $\tilde Q\tilde Q^{\dagger}=e_{t}$ gives $(\partial\tilde Q/\partial R_{\imath})\tilde Q^{\dagger}=-\tilde Q(\partial\tilde Q/\partial R_{\imath})^{\dagger}$, which says the Maurer–Cartan form is anti-Hermitian when the derivative is an ordinary real derivative; checked numerically on a general $*$-unitary $\tilde Q$, not merely the exponential parametrisation, the sharp split is

$$
(\partial\tilde Q/\partial R_{\imath})\tilde Q^{-1}\ \text{anti-Hermitian for }k=1,2,3,\qquad
(\partial\tilde Q/\partial R_{t})\tilde Q^{-1}\ \text{Hermitian}.
$$

The reason is the $ir'_{t}$ convention: $\partial/\partial R_{t}=-i\partial/\partial r'_{t}$ puts a factor $-i$ on the time component, and multiplication by $-i$ converts anti-Hermitian into Hermitian. Hence in the inhomogeneous term of the transformation law the space part $i\cdot(\text{anti-Hermitian})$ is Hermitian while the time part $i\cdot(\text{Hermitian})$ is anti-Hermitian, so a reality condition "all four components lie in the same Hermitian-conjugation eigenspace" *cannot* be invariant; confirmed directly — with all four components Hermitian-traceless, the transformed spatial ones remain so to $10^{-11}$ while the time one acquires an anti-Hermitian part of order unity. One consistent assignment is verified: $\mathcal{A}_{0}$ anti-Hermitian scalar-free (in $\mathrm{SU}(2)\subset\mathbb{B}_{\Phi}$) and $\mathcal{A}_{\imath}$ Hermitian scalar-free (in $i\,\mathrm{SU}(2)\subset\mathbb{B}_{\Psi}$), under which the transformed components close to $10^{-9}$ under a generic $*$-unitary $\tilde Q$ and the adjoint law continues to hold for the mixed pairs — the time component in the material sector, the spatial ones in the informational sector, mirroring the abelian connection $i\,a'_{t}e_{t}+\vec A$. What is open is whether that mixed assignment is the intended one, or whether the factors of $i$ should be placed differently in $D_{\imath}$; the obstruction is a property of the $ir'_{t}$ derivative and not of the algebra, and moving $i$ relabels which components carry which reality without removing the mismatch.

## What the Article Does Not Claim

- It does not claim the rotation factor is an internal symmetry: the rotations do not commute with the boosts, and no identification with weak isospin is made.
- It does not claim $F$ is invariant, only its trace; the abelian invariance is a consequence of centrality.
- It does not claim the parent's $\mathrm{Vect}$ packaging survives, nor that "purely algebraic in the derivatives" covers the commutator term.
- It does not claim the trace in the Yang–Mills density is the informational reduction $2\,\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2})$.
- It does not settle the reality class of the connection or the placement of $i$ in $D_{\imath}$.

## Five-Sentence Summary

1. The compact factor is already inside the material sector: $\mathbb{B}_{\Phi}=\mathbb{R}(ie_{t})\oplus\mathrm{SU}(2)$, with the vector part closing as $[e_{a},e_{b}]=2\varepsilon_{abc}e_{c}$ and the centre supplying the abelian piece.
2. The field strength gains the commutator term and transforms in the adjoint representation, so its components are rotated while only the trace is invariant.
3. The connection remains an adjoint-valued orbit with no invariant local value at a point, its curvature the obstruction to extending the erasure.
4. The Yang–Mills density uses the cyclic matrix trace, not the informational reduction, and its field equation is the covariant $\sum_{\imath}D_{\imath}F_{\imath\jmath}=0$.
5. The parent's $\mathrm{Vect}$ packaging fails order-unity in three ways and is replaced by a definition, and the reality condition is obstructed in the time direction by the $ir'_{t}$ derivative.

## One-Sentence Version

Inside the material sector, an $\mathrm{SU}(2)$-valued connection gives a field strength that transforms by conjugation rather than being invariant, forcing the commutator term, a cyclic-trace action, a redefinition of the biquaternion curvature carrier, and a mixed reality assignment the framework has not yet settled.

## What This Simplification Omits

- The introduction's framing of the gap, the reality-condition derivation in full, the open questions, the summary of notation, the summary, and the further reading.

Kept: the algebra-inside-the-sector section with the commutator rule, normalisation, Killing form, direct-sum split, naming versus internal-symmetry distinction and the boost non-commutation; the adjoint law derivation with the Maurer–Cartan identity, the trace remark and the six-component verification with its $10^{-11}$ and order-unity figures including the $(1,3)$ and $(0,1)$ pairs; the abelian-versus-non-abelian table; the orbit section with the point-wise erasure and the object-versus-type division; the Yang–Mills density with the cyclic-trace versus informational-reduction distinction and the covariant field equation; the three order-unity failures with the structural reason and the redefinition of $\mathcal{F}$; and the reality obstruction with the sharp split, the $-i$ mechanism, the $10^{-11}$ and $10^{-9}$ checks and the open question.
