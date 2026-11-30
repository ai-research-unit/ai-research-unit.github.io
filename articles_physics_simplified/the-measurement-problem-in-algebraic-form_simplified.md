# __The Measurement Problem in Algebraic Form (simplified)__

----> <a href="../articles_physics/the-measurement-problem-in-algebraic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In biquaternion form the reversible evolution and the measurement update are one operation, the conjugation $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_\Psi)=\tilde Q_3\tilde{Ϛ}_\Psi\tilde Q_3^{*}$, differing only in whether the acting element is $*$-unitary or an idempotent — so the measurement problem becomes the algebraically exact statement that no element and no operation selects the idempotent branch, that the unique element carrying the Born statistics and no coherence is the mixture rather than either outcome, and that decoherence supplies the mixture while it cannot supply the outcome.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra; $\mathbb{B}_\Psi$ the Hermitian sector of states and observables, $\mathbb{B}_\Phi$ the anti-Hermitian sector; $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi$, $|\vec s_\Psi|\le1$, $e_t$ the unit, $i$ the central imaginary; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ an observable with measurement direction $\vec u_\Psi=\vec h_\Psi/|\vec h_\Psi|$; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$ idempotents; $\langle\cdot,\cdot\rangle_{*}=\operatorname{Sc}(\cdot\,\cdot^{*})$ the Hermitian form; $p_\pm$ the Born probabilities; $\Gamma_{\tilde Q_3}$ the conjugation by an acting element $\tilde Q_3$; $\tilde H_{\Psi,\mathrm{pos}}$, $\tilde Q_p$ the polar factors; $\Xi_{\mathrm{deph},p}$ the dephasing channel at strength $p\in[0,1]$; $\Lambda_\pm$ the selection (reset) channels; $\tilde{Ϛ}_{\Psi,d}$ the dephased state; $\theta_{\mathrm{evo}}$ the evolution angle; $h$ the action quantum, $c$ the speed of light.

## The Load-Bearing Ideas

### 1. One operation form, two kinds of element

For any $\tilde Q_3\in\mathbb{B}$ define $\Gamma_{\tilde Q_3}:\tilde Q\mapsto\tilde Q_3\tilde Q\tilde Q_3^{*}$; the framework's two fundamental operations are its two cases. If $\tilde Q_3\tilde Q_3^{*}=e_t$, the conjugation is the reversible evolution of the state, with the generator anti-Hermitian and the angle $\theta_{\mathrm{evo}}$ real. If $\tilde Q_3=\tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi)$, then since the idempotent is Hermitian the conjugation is the two-sided operator $\Gamma_{\tilde\Pi_{\mathrm{id},1,2}}(\tilde{Ϛ}_\Psi)=\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},1,2}=p_\pm\tilde\Pi_{\mathrm{id},1,2}$, whose normalised version $\frac{\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},1,2}}{2\langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_\Psi\rangle_{*}}=\tilde\Pi_{\mathrm{id},1,2}$ is the measurement update. So the reversible/irreversible dichotomy, which the standard formalism states as two postulated dynamics, is here a distinction between two classes of element — an exact restatement, and only a restatement: membership in a class is a property of an element, and an element does not act unless something selects it.

### 2. The two classes are the endpoints of one polar family

The acting element is the Kraus operator of the outcome, and its generalised polar form is $\tilde Q_3=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_p$ with $\tilde H_{\Psi,\mathrm{pos}}=\sqrt{\tilde Q_3\tilde Q_3^{*}}$ Hermitian positive semidefinite and $\tilde Q_p$ a partial isometry, so that $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_\Psi)=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_p\tilde{Ϛ}_\Psi\tilde Q_p^{*}\tilde H_{\Psi,\mathrm{pos}}$: the $*$-unitary factor acts first, then the positive filter. The $*$-unitary case is $\tilde H_{\Psi,\mathrm{pos}}=e_t$ with no filter; the idempotent case is the extreme filter. Hence the two classes are not an exhaustive partition but the endpoints of one family: the dichotomy of the maps remains, but the element that acts is a general Kraus operator between them.

### 3. The problem's algebraic form: the unfillable demand

Fix a state and an observable with idempotents $\tilde\Pi_{\mathrm{id},1,2}$ and probabilities $p_\pm$; the algebra contains the reversible evolution, the two conditional outcomes $\Gamma_{\tilde\Pi_{\mathrm{id},1,2}}(\tilde{Ϛ}_\Psi)=p_\pm\tilde\Pi_{\mathrm{id},1,2}$ (normalised to $\tilde\Pi_{\mathrm{id},1,2}$ on the branch), and their statistical average, the element $\tilde{Ϛ}_{\Psi,d}=p_+\tilde\Pi_{\mathrm{id},1}+p_-\tilde\Pi_{\mathrm{id},2}=\frac12(e_t+i(\vec u_\Psi\cdot\vec s_\Psi)\vec u_\Psi)$. The demand is then that the algebra select the $*$-unitary case over the idempotent case and $\tilde\Pi_{\mathrm{id},1}$ over $\tilde\Pi_{\mathrm{id},2}$; the answer is that it contains no element and no operation that does. The precise form: the outcome-indexed candidates are the two idempotents with weights $p_\pm$, and the unique element with those weights and no coherence — $\frac12(1+\vec u_\Psi\cdot\vec s_\Psi)\tilde\Pi_{\mathrm{id},1}+\frac12(1-\vec u_\Psi\cdot\vec s_\Psi)\tilde\Pi_{\mathrm{id},2}$ — is the mixture $\tilde{Ϛ}_{\Psi,d}$ itself, not either outcome; a single outcome is an element outside the algebra's state space at that statistics.

### 4. What decoherence supplies, and what it does not

The dephasing channel along a pointer axis $\vec u$ at strength $p$ is $\Xi_{\mathrm{deph},p}(\tilde{Ϛ}_\Psi)=(1-p)\tilde{Ϛ}_\Psi+p(\tilde\Pi_{\mathrm{id},1}(\vec u)\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},1}(\vec u)+\tilde\Pi_{\mathrm{id},2}(\vec u)\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},2}(\vec u))$, with Kraus operators $\sqrt{1-p}\,e_t$ and $\sqrt p\,\tilde\Pi_{\mathrm{id},1,2}(\vec u)$, acting on the Bloch vector as $\vec s_\Psi\mapsto(1-p)\vec s_\Psi+p(\vec u\cdot\vec s_\Psi)\vec u$.

| operation | what it does | statistics |
| --- | --- | --- |
| $\Xi_{\mathrm{deph},1}$ | diagonal part in the pointer basis, $p_+\tilde\Pi_{\mathrm{id},1}+p_-\tilde\Pi_{\mathrm{id},2}$; a conditional expectation onto the commutative pointer algebra | preserves the scalar part and the Born statistics |
| $\Lambda_\pm(\tilde Q)=2\operatorname{Sc}(\tilde Q)\tilde\Pi_{\mathrm{id},1,2}$ | the reset channel onto one outcome, i.e. what "select the outcome $\pm$" means as an operation; completely positive and idempotent as a channel | does not: $\Lambda_+$ assigns probability $1$ to $+$ for every state |

The two properties that matter: at $p=1$ the dephased element is unique given the statistics and the absence of coherence, since no other element of $\mathbb{B}_\Psi$ carries the Born statistics and is coherence-free in that basis; and it is the outcome-weighted average of the selection operations, $\Xi_{\mathrm{deph},1}(\tilde{Ϛ}_\Psi)=p_+\Lambda_+(\tilde{Ϛ}_\Psi)+p_-\Lambda_-(\tilde{Ϛ}_\Psi)$. Geometrically the Bloch vector moves along a straight line toward the pointer axis and lands at the interior point $(\vec u\cdot\vec s_\Psi)\vec u$ — on the pointer diameter, inside the ball. So decoherence supplies a statistics-preserving average and not a selection.

### 5. The selection step, and why enlarging the algebra does not help

The selection step is the choice of one Kraus branch: the measurement channel is the sum of the two unnormalised branches, and the physical outcome is obtained by retaining one and renormalising. Three observations keep this honest: the statistics are a function of the state while the outcome is not, since $\tilde{Ϛ}_\Psi$ determines the pair $(p_+,p_-)$ but not the realised index $\pm$; enlarging the algebra does not remove the demand but relocates it, since a record is another element of the algebra and the same question returns one level up; and the framework's treatment is single-qubit, the apparatus and environment being many-body objects beyond a finite tensor product. Likewise the preferred basis is an input — the pointer direction belongs to the dephasing channel and to the measured observable, and the framework represents einselection's structure but not its dynamics — and the cut is the choice of acting element, which is not derived.

### 6. What the restatement changes, and what it does not

It changes statements only: "two incompatible dynamics" becomes "one operation form, two element types"; the mixedness of the decohered state is one scalar, $\tilde{Ϛ}_\Psi^2-\tilde{Ϛ}_\Psi=\frac14(|\vec s_\Psi|^2-1)e_t$, so the residual gap is geometric; the statistics-preserving and selection operations are separated exactly; states and observables sharing one space makes the state's provenance-blindness explicit; and the Born rule's form is algebraic. It does not select an outcome, derive the preferred basis, fix the cut, explain probability, terminate the regress, distinguish the standard interpretations, predict anything new, or host a collapse model — a GRW or Diósi–Penrose model would supply the selection rule the algebra does not, and would be an addition to the framework rather than a consequence of it. The honest summary is a division of labour: the algebraic form makes the structure of the problem unusually explicit while leaving the physics exactly where it was.

## Five-Sentence Summary

1. Reversible evolution and measurement are the same conjugation $\Gamma_{\tilde Q_3}$ with a $*$-unitary or an idempotent acting element, and the polar form places them as endpoints of one Kraus family.
2. The problem becomes the demand that the algebra select a branch, which it cannot do: the unique coherence-free element with the right statistics is the mixture $\tilde{Ϛ}_{\Psi,d}$.
3. The dephasing channel at full strength is the statistics-preserving conditional expectation, and it equals the $p_\pm$-weighted average of the two selection channels, which do not preserve statistics.
4. The selection step is the choice of one Kraus branch, and enlarging the algebra with a record only relocates the same demand.
5. The restatement clarifies the structure — one operation form, geometric mixedness, exact separation of averaging from selecting — and leaves outcome, basis, cut, probability, regress and empirical content untouched.

## One-Sentence Version

Stated algebraically, the measurement problem is that the biquaternion algebra offers a single conjugation operation with two kinds of acting element, and no element or operation selects the idempotent branch, so decoherence can deliver the statistics-preserving mixture but never the outcome.

## What This Simplification Omits

- The normal-operator precondition discussion, the full derivation of the two-sided map's linear action, the detailed channel properties, the complete list of what does not change in eight items, and the notation table.

Kept: the claim; the symbol list; the single operation form with both element cases and the restatement's status; the polar family; the three algebraic objects with the boxed dephased state and the uniqueness argument; the dephasing channel with its Kraus operators and Bloch action, the table against the selection channels, the average identity and the geometric landing point; the selection step with its three caveats; and the changes-versus-limits division including the collapse-model boundary.
