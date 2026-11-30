# __The Centre of the Biquaternion Algebra as the Classical Sector (simplified)__

----> <a href="../articles_physics/the-centre-of-the-biquaternion-algebra-as-the-classical-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The centre of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is exactly the complex multiples of the unit, $Z(\mathbb{B})=\mathbb{C}e_t\cong\mathbb{C}$, of real dimension two — and its Hermitian part is the single line $\mathbb{R}e_t$ — so the framework's canonical classical sector is one-dimensional in the operator sense, which makes it a sector of parameters and not of superselection sectors.

**Symbols:** $\mathbb{B}$ the biquaternion algebra, $\mathbb{H}$ the quaternions; $\tilde Q=x_0e_t+x_1\vec e_x+x_2\vec e_y+x_3\vec e_z$ a general element, $e_t$ the unit; $\mathbb{B}_{\Psi}$ the Hermitian sector and $\mathbb{B}_{\Phi}$ the anti-Hermitian one; $Z(\mathbb{B})$ the centre; $\mathrm{Ad}_{\tilde Q}$ the adjoint action, $\mathrm{ad}_{\tilde Q}$ the inner derivation $[\tilde Q,\cdot]$; $\operatorname{Sc}$ the scalar part, so $2\operatorname{Sc}$ is the reduced trace; $\mathsf M_2$ the isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$; $\tilde{Ϛ}_\Psi$ a state, $\tilde\Pi_{\mathrm{id}}(\vec u)$ an idempotent along the unit vector $\vec u$; $\mathbb{A}_{\vec u}$ a maximal commutative subalgebra (MASA); $r_t^{\prime}$ the time coordinate, $h$ the action quantum, $c$ the speed of light; $\mathbb{RP}^2$ the real projective plane.

## The Load-Bearing Ideas

### 1. The centre is small, and five descriptions agree

Writing a general element as $\tilde Q=Q_te_t+\vec Q$, the requirement of commuting with everything forces the vector part to vanish, so $Z(\mathbb{B})=\{Q_te_t:Q_t\in\mathbb{C}\}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}\cong\mathbb{C}$, with Hermitian part $Z(\mathbb{B})\cap\mathbb{B}_{\Psi}=\mathbb{R}e_t$ of real dimension one. That agreement of five independent descriptions is what makes the centre canonical rather than conventional: it is the commuting part; the fixed-point set of the adjoint action, $\{\tilde Q:\mathrm{Ad}_{\tilde Q}\tilde Q=\tilde Q\ \forall\tilde Q\in\mathrm{U}(2)\}=Z(\mathbb{B})$; the common kernel of the inner derivations, $Z(\mathbb{B})=\bigcap_{\tilde Q}\ker(\mathrm{ad}_{\tilde Q})$, which is the infinitesimal form of the previous one; the set whose Hilbert–Schmidt correlations factorise, $2\operatorname{Sc}(\tilde Q\tilde Q_1)=2\operatorname{Sc}(\tilde Q)\operatorname{Sc}(\tilde Q_1)$ for all $\tilde Q_1$, which follows because the pairing is non-degenerate; and, under $\mathsf M_2$, the scalar matrices $\mathbb{C}I_2$. Operationally the second is the sharpest: the centre is the set of algebraic objects that no symmetry of the framework can move, since the adjoint action descends to rotations of the Bloch sphere.

### 2. A factor has no superselection structure

Because $\mathsf M_2$ is an isomorphism of complex algebras, $\mathbb{B}$ is central simple over its centre: it has no non-trivial two-sided ideals, and $\mathbb{B}\tilde Q\mathbb{B}=\mathbb{B}$ for every $\tilde Q\neq0$. Hence the only central idempotents are $0$ and $e_t$ — writing $\tilde Q_3=ce_t$ and solving $c^2=c$ gives only $c=0,1$, a check confirmed numerically — and since a superselection sector is a central projection of the observable algebra, the framework has no intrinsic superselection structure and no decomposition into superselection sectors. The Hermitian/anti-Hermitian split must not be mistaken for one: it is the eigenspace decomposition of ${}^{*}$, and since $(\tilde Q_1\tilde Q_2)^{*}=\tilde Q_2\tilde Q_1$ for $\tilde Q_1,\tilde Q_2\in\mathbb{B}_{\Psi}$, the product stays in the sector only when they commute — the sectors are a grading of the vector space, mixed by multiplication, not a splitting of the algebra. This absence is a genuine algebraic limitation and the structural reason the classical sector is minimal.

### 3. Four exact classical properties

| property | statement |
| --- | --- |
| no dispersion, no state dependence | for Hermitian $\tilde Q_3=Q_te_t$ with $Q_t\in\mathbb{R}$: $\langle\tilde Q_3\rangle_{\tilde{Ϛ}_\Psi}=2\operatorname{Sc}(\tilde{Ϛ}_\Psi)Q_t=Q_t$ in every state, and the variance $2\operatorname{Sc}(\tilde{Ϛ}_\Psi(\tilde Q_3-Q_te_t)^2)=0$ |
| frozen under every dynamics | $\frac{d}{dr_t^{\prime}}\tilde Q_3=\frac{1}{i\frac{h}{2\pi}}[\tilde H_\Psi,\tilde Q_3]=0$ for any Hermitian generator $\tilde H_\Psi$ |
| where the parameters live | $\frac{h}{2\pi}$, $c$, masses and couplings enter as real multiples of the unit |
| the simplest commutative algebra | $Z(\mathbb{B})\cong\mathbb{C}\cong C(\{\ast\})$ under Gelfand duality, so its character space is a single point |

A quantity whose expectation is the same in every state and whose uncertainty is zero is not a quantum observable in any operational sense but a parameter; the centre is exactly the set of such quantities, and it is the algebra of what is state-independent, dispersion-free, dynamically frozen and compatible with everything.

### 4. Classical contexts are MASAs, and they are not canonical

If the centre is too small to carry the classical limit, the classical structure lives in the maximal commutative subalgebras, which are not canonical: in $\mathbb{B}\cong M_2(\mathbb{C})$ they are the $\mathbb{A}_{\vec u}=\operatorname{span}_{\mathbb{C}}\{\tilde\Pi_{\mathrm{id}}(\vec u),e_t-\tilde\Pi_{\mathrm{id}}(\vec u)\}$ for unit $\vec u$, the algebra generated by the two orthogonal projections along that axis, with $2\operatorname{Sc}\tilde\Pi_{\mathrm{id}}(\vec u)=2\operatorname{Sc}(e_t-\tilde\Pi_{\mathrm{id}}(\vec u))=1$. Since $\mathbb{A}_{-\vec u}=\mathbb{A}_{\vec u}$, the space of contexts is the sphere modulo antipodes, the real projective plane $\mathbb{RP}^2$: every classical bit requires a point of $\mathbb{RP}^2$ and no point is preferred. The centre is their canonical common part, $\bigcap_{\vec u}\mathbb{A}_{\vec u}=Z(\mathbb{B})$, since an element commuting with every idempotent for every axis commutes with everything; and the classical sector of a chosen context is the centralizer of the observable that defines it, which is a MASA.

### 5. What the centre cannot do, and what actually selects

Four exclusions: it cannot split the theory into superselection sectors, its only central projections being $0$ and $e_t$; it cannot supply a canonical classical bit, since no MASA is singled out; it cannot carry a dynamics, being the fixed-point set of the whole adjoint action; and it cannot distinguish the framework's structures, since the material/informational split, the two spin components and the particle-like structures are all invisible to it. It is the largest subalgebra that is both commutative and invariant under all the algebra's symmetries, and those two requirements force it to be this small one. In the commutant picture it is fixed by the operation itself, $Z(\mathbb{B})=\mathbb{B}_{\mathrm c}$ and $Z(\mathbb{B})_{\mathrm c}=\mathbb{B}$; it acts on the projective state space trivially, since $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_\Psi)=|Q_t|^2\tilde{Ϛ}_\Psi$ is the same state after normalisation and the identity exactly for $|Q_t|=1$; the framework's normalisations $2\operatorname{Sc}(\tilde{Ϛ}_\Psi)=1$ are central conditions; and the centres multiply under tensor product, $Z(\mathbb{R})=\mathbb{R}$, $Z(\mathbb{H})=\mathbb{R}$, $Z(\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H})=\mathbb{C}$, which is the algebraic origin of the framework's scalar field. The framework's two $\mathbb{Z}_2$ decompositions are not superselections either: the half split $\mathbb{B}_H\oplus\mathbb{B}_{iH}$ and the sector split are gradings mixed by multiplication, and the spin $\mathbb{Z}_2$ is a redundancy of description, the double cover $\{\pm e_t\}$ identifying two descriptions of one state — the opposite of a superselection rule. What selects is the real structure, not the algebra: the material sector is its fixed space, a Hermitian observable is real-form-equivariant, so no observable carries a material element into an informational one — a superselection that is weaker than the algebraic one, since it concerns the real form of the observable algebra rather than a central projection; and the only natural crossers are the antilinear operations, which the corpus denies to be observables.

## Five-Sentence Summary

1. The centre is $\mathbb{C}e_t$, two real dimensions, with Hermitian part the line $\mathbb{R}e_t$, and five independent characterisations agree on it.
2. Being a factor, the algebra has only the central idempotents $0$ and $e_t$, so there is no intrinsic superselection structure and the sector split is only a grading.
3. Central Hermitian elements have state-independent expectation, zero variance and no evolution, and they are where the framework's parameters live.
4. Classical contexts are the MASAs indexed by $\mathbb{RP}^2$, non-canonical, with the centre as their common intersection.
5. The centre can neither split, nor supply a bit, nor carry dynamics; the real structure, not a central projection, supplies the framework's weaker superselection, crossed only by antilinear operations.

## One-Sentence Version

The centre of the biquaternion algebra is the complex line of scalar multiples of the unit, and that one-dimensional Hermitian sector is exactly the classical sector — parameters, not observables — because a central simple algebra has no central projections to make superselection sectors with.

## What This Simplification Omits

- The coordinate computation of the centre, the numerical idempotent check, the derivation-by-derivation proofs of the five characterisations, the Casimir remarks, the discussion of the two $\mathbb{Z}_2$ decompositions in detail, the cross-references to the divide and obstruction articles, and the notation table.

Kept: the claim; the symbol list; the centre and its Hermitian part with all five characterisations; central simplicity, the two central idempotents and the grading caution; the table of four classical properties; the MASAs, their $\mathbb{RP}^2$ index and the intersection identity; the four exclusions with the maximality statement; the commutant, projective-action, normalisation and tensor-product-centre remarks; and the real-structure superselection with the antilinear crossers.
