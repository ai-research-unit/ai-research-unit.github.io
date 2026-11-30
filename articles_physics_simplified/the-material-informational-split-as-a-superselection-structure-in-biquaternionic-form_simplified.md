# __The Material-Informational Split as a Superselection Structure in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-material-informational-split-as-a-superselection-structure-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The split $\mathbb B=\mathbb B_\Phi\oplus\mathbb B_\Psi$ into anti-Hermitian material and Hermitian informational sectors is a superselection structure of a restricted kind: the operations preserve the sectors and the relative phase is unobservable, but there is no central projection and the defining module is irreducible, so the grading is carried by the real structure $\flat=-{}^{*}$ and not by the centre — and on the Lie algebra it becomes the Cartan decomposition of $\mathrm{SL}(2,\mathbb C)$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $^{*}$ Hermitian conjugation, $\natural$ quaternion conjugation; $\mathbb B_\Psi=\{\tilde Q:\tilde Q^{*}=+\tilde Q\}$ the informational sector, $\mathbb B_\Phi=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}$ the material sector; $e_t=1$, $\vec e_x,\vec e_y,\vec e_z$ the quaternion units with $\vec e_\imath^{2}=-e_t$; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ a Hermitian element, $\tilde R_\Phi=ir_t^{\prime}e_t+\vec r$ an anti-Hermitian one; $\flat=-{}^{*}$ the real structure; $P_\pm=\frac12(\mathrm{id}\pm{}^{*})$ the real-linear projections; $Z(\mathbb B)$ the centre; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ the pure-state idempotents; $\tilde U$ an invertible element, $\tilde Q_4$ a test element; $\theta_{\mathrm{cen}}$ the central phase; $\tilde\varpi_\Psi\in\mathbb B_\Psi$ a state; $\operatorname{Sc}$ the scalar part; $\mathbb B^{0}$ the scalar-free part; $\epsilon_{\imath\jmath k}$ the alternating symbol.

## The Load-Bearing Ideas

### 1. The sectors are the eigenspaces of an antilinear involution

Hermitian conjugation is an antilinear involution, and its two eigenspaces are exactly the sectors, four-real-dimensional each: $\mathbb B_\Psi$ is spanned by $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ and $\mathbb B_\Phi$ by $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, with $\mathbb B_\Psi\cap\mathbb B_\Phi=\{0\}$. The real structure $\flat=-{}^{*}$ is the involution whose fixed space is $\mathbb B_\Phi$ and whose $(-1)$-eigenspace is $\mathbb B_\Psi$. Multiplication by the central scalar exchanges the sectors, $i\mathbb B_\Psi=\mathbb B_\Phi$ and $i\mathbb B_\Phi=\mathbb B_\Psi$, so $\mathbb B_\Psi$ is a maximally real subspace of $(\mathbb B,i)$, and every element has a unique decomposition effected by the real-linear projections $P_\pm$. These projections are not elements of $\mathbb B$: if $\tilde Q_4\mathbb B_\Psi\subseteq\mathbb B_\Psi$ then $\tilde Q_4\in\mathbb Re_t$, so no element implements a sector projection by left multiplication.

### 2. The sectors are a grading of the vector space, not a splitting of the algebra

The product of two Hermitian elements is Hermitian only when they commute, and the idempotents give the counterexample: $[\tilde\Pi_{\mathrm{id}}(\vec u),\tilde\Pi_{\mathrm{id}}(\vec u_\jmath)]=-\frac12\vec u\times\vec u_\jmath$, a non-zero element of the anti-Hermitian sector when $\vec u\cdot\vec u_\jmath=0$. So $\mathbb B_\Psi\mathbb B_\Psi\not\subseteq\mathbb B_\Psi$ and multiplication mixes the sectors — the first genuine obstruction, and the reason the standard central-projection route cannot be taken for granted.

### 3. There is no central-projection superselection

The centre is $Z(\mathbb B)=\mathbb Ce_t$, two-real-dimensional, splitting as $\mathbb Re_t\oplus\mathbb R(ie_t)$: the real scalar is informational and the imaginary scalar material, the only place where a central element of each sector occurs. A central idempotent is $ce_t$ with $c^{2}=c$, so the only ones are $0$ and $e_t$; hence every non-zero element generates the whole algebra as a two-sided ideal, $\mathbb B\tilde Q\mathbb B=\mathbb B$, and $\mathbb B$ is central simple — a factor — with the defining module $S=\mathbb C^{2}$ the unique simple left module. The conclusion is not a defect of the split but a property of the algebra: any superselection structure here cannot come from the centre.

### 4. What survives is the real-structure grading

The grading is measured by $\flat$, which is not an element of the algebra, so it is not an observable and cannot be added to the algebra's list of quantities: it is a conjugation, and $\flat(i\tilde Q)=-i\flat(\tilde Q)$ is exactly what the sector exchange by $i$ requires. The congruence action $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves the sectors, $(\tilde U\tilde Q\tilde U^{*})^{*}=\pm\tilde U\tilde Q\tilde U^{*}$, so Lorentz transformations and $*$-unitary evolution — all congruences — never move an element across. The module action does not: $\vec e_xe_t=\vec e_x$ takes an informational element to a material one, so the congruence action is sector-preserving while left multiplication mixes. In the centre, $ie_t$ is central, material, and acts as the scalar $i$ on every irreducible representation — $iI_2$ in the matrix model — so it acts trivially on every ray.

### 5. The relative phase is central, hence unobservable

A relative phase between the summands can only be a central phase, $\tilde Q(\theta_{\mathrm{cen}})=\exp(i\theta_{\mathrm{cen}})(\tilde Q_{\mathrm H}+\tilde Q_{\mathrm A})$, which does mix the sectors — that mixing is what it is — but acts on the defining module as the scalar $\exp(i\theta_{\mathrm{cen}})$, fixing every ray, so no state and no expectation value distinguishes the two. The Born pairing says the same: $2\operatorname{Re}\operatorname{Sc}(\tilde\varpi_\Psi\tilde Q)=2\operatorname{Sc}(\tilde\varpi_\Psi\tilde Q_{\mathrm H})$, the material component contributing only to the imaginary part that no Hermitian observable reads, so the material component is invisible to the untwisted pairing and visible only through the factor $i$. On the Lie algebra the split becomes genuine: with $\mathbb B_\Psi^{0}=\mathrm{span}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ and $\mathbb B_\Phi^{0}=\mathrm{span}\{\vec e_x,\vec e_y,\vec e_z\}$, $\mathrm{SL}(2,\mathbb C)=\mathbb B_\Psi^{0}\oplus\mathbb B_\Phi^{0}$ and $[\mathbb B_\Phi^{0},\mathbb B_\Phi^{0}]\subseteq\mathbb B_\Phi^{0}$, $[\mathbb B_\Phi^{0},\mathbb B_\Psi^{0}]\subseteq\mathbb B_\Psi^{0}$, $[\mathbb B_\Psi^{0},\mathbb B_\Psi^{0}]\subseteq\mathbb B_\Phi^{0}$ — a $\mathbb Z_2$ grading whose involution $\flat$ is the Cartan involution, with compact fixed subalgebra $\mathrm{SU}(2)$. The subalgebra property holds only on the scalar-free part, not on the sectors themselves, because the trace directions are central. Not claimed: no conserved charge counts the sectors and there is no preferred basis in which their contents are separately stored; the state space is irreducible and its single sector is the whole of it; and every statement is about the finite-dimensional algebra and its Bloch-ball states, not about a field theory's algebra of observables.

## Five-Sentence Summary

1. The two sectors are the eigenspaces of the antilinear conjugation, and the central imaginary exchanges them while the real structure grades them.
2. The split is a grading of the vector space and not of the algebra, since products of Hermitian elements are Hermitian only when they commute.
3. The centre is the complex scalars, with central idempotents only $0$ and $e_t$, so no central-projection superselection exists.
4. What survives is the real-structure grading, whose congruence action preserves the sectors while the module action mixes them.
5. The relative phase is central and hence invisible to every ray and to the untwisted pairing, and on the scalar-free Lie algebra the split is the Cartan decomposition of $\mathrm{SL}(2,\mathbb C)$.

## One-Sentence Version

The material-informational split is a real-structure superselection: the sectors are preserved by every operation and their relative phase is unobservable, but because the algebra is central simple and its module irreducible, the grading lives in a conjugation rather than a central charge, and only on the scalar-free Lie algebra does it become a genuine grading.

## What This Simplification Omits

- The conventions restatement; the standard algebraic notion recalled at length; the full proofs of the centre computation and the projection proposition; the physical-reading section in full; the notation table and the further-reading list.

Kept: the claim; the symbol list; the eigenspace decomposition; the product obstruction; the centre and the absence of central idempotents; the real-structure grading with both actions; the central phase and the pairing; the Cartan grading; and the not-claimed scope.
