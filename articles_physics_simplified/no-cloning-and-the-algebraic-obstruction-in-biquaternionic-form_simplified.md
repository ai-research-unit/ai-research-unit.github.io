# __No-Cloning and the Algebraic Obstruction in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/no-cloning-and-the-algebraic-obstruction-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A deterministic universal cloning process exists for a set of pure states if and only if the states are pairwise orthogonal — because a $*$-unitary $\tilde Q$ preserves the normalised Hermitian form $2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}}))$ while cloning squares it, forcing the pairing into $\{0,1\}$ — and the deeper reason is that physical evolution is affine on the state space while the cloning target $\tilde Ϛ_\Psi\mapsto\tilde Ϛ_\Psi\otimes\tilde Ϛ_\Psi$ is quadratic.

**Symbols:** $\lvert\tilde\Xi\rangle,\lvert\xi_{\mathrm{alt}}\rangle$ rays of the defining module with blank $\lvert0\rangle$; $\tilde Q_{\mathrm{id}}(\tilde\Xi)$ the rank-one idempotent of a ray; $\Xi$ a completely positive map on $\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$; $\tilde Ϛ_{\Psi,x}$ a state; $\tilde Ϛ_{\Psi,0}$ the blank state; $t$ a mixing weight; $\tilde Q$ a $*$-unitary; $F$ the fidelity; $\theta,\theta_{\mathrm{azm}}$ the polar and azimuthal angles of a qubit state; $c$ an overlap.

## The Load-Bearing Ideas

### 1. The cloning requirement

A cloning machine is a completely positive map $\Xi:\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi\to\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$ with $\Xi(\tilde Ϛ_{\Psi,x}\otimes\tilde Ϛ_{\Psi,0})=\tilde Ϛ_{\Psi,x}\otimes\tilde Ϛ_{\Psi,x}$ for all $x$ in the family, universal if it works for every state of the defining module and state-independent if the same $\Xi$ and blank serve every input. It is affine on the state space, since a channel is linear on the cone and preserves the scalar part; but the target map doubles the deviation from the maximally mixed state in a way that quadruples in the tensor product, so the target is quadratic.

### 2. The $*$-unitary obstruction: preserved versus squared

$*$-Unitary evolution preserves inner products, so $\langle\tilde\Xi\otimes0\mid\xi_{\mathrm{alt}}\otimes0\rangle=\langle\tilde\Xi\mid\xi_{\mathrm{alt}}\rangle=\langle\tilde\Xi\otimes\tilde\Xi\mid\xi_{\mathrm{alt}}\otimes\xi_{\mathrm{alt}}\rangle$; but two independent copies factor, $\langle\tilde\Xi\otimes\tilde\Xi\mid\xi_{\mathrm{alt}}\otimes\xi_{\mathrm{alt}}\rangle=\langle\tilde\Xi\mid\xi_{\mathrm{alt}}\rangle^{2}$. Equating them gives $\langle\tilde\Xi\mid\xi_{\mathrm{alt}}\rangle=\langle\tilde\Xi\mid\xi_{\mathrm{alt}}\rangle^{2}$, so in the algebra the boxed requirement is $2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}}))=(2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})))^{2}$, whose only solutions on the pairing's range $[0,1]$ are $0$ and $1$ — the pairing being $1$ only for coincident rays up to phase and $0$ only for orthogonal ones. Hence a deterministic universal cloning process exists for a set of pure states if and only if they are pairwise orthogonal; for any two non-orthogonal rays no such $\tilde Q$ exists. Concrete pair: $\lvert\tilde\Xi\rangle=\lvert0\rangle$ and $\lvert\xi_{\mathrm{alt}}\rangle=\frac{1}{\sqrt2}(\lvert0\rangle+\lvert1\rangle)$ have $\lvert\langle\tilde\Xi\mid\xi_{\mathrm{alt}}\rangle\rvert^{2}=\frac12$, so the pairing is $\frac12$, strictly inside $(0,1)$. Cloning versus copying: for an orthogonal family, such as the two states of any idempotent basis, cloning is possible — the $*$-unitary that copies in that basis exists — and that is classical copying.

### 3. The obstruction is linearity

If a channel cloned all pure states then by affinity it would clone every state, but $\tilde Ϛ_\Psi\mapsto\tilde Ϛ_\Psi\otimes\tilde Ϛ_\Psi$ is not affine: for $0<t<1$, $(t\tilde Ϛ_{\Psi,1}+(1-t)\tilde Ϛ_{\Psi,2})\otimes(t\tilde Ϛ_{\Psi,1}+(1-t)\tilde Ϛ_{\Psi,2})$ differs from $t\tilde Ϛ_{\Psi,1}\otimes\tilde Ϛ_{\Psi,1}+(1-t)\tilde Ϛ_{\Psi,2}\otimes\tilde Ϛ_{\Psi,2}$ unless the cross terms cancel, i.e. unless the states are orthogonal. Linearity is the algebraic content of no-cloning: the state space is a convex set, the cone slice of $\mathbb{B}_\Psi$, evolution is affine on it, and the cloning target is quadratic.

### 4. Approximate cloning: fidelity $5/6$ versus $2/3$

The optimal universal qubit cloner gives each output fidelity $F=\langle\tilde\Xi\rvert\tilde Ϛ_{\Psi,\text{out},1}\lvert\tilde\Xi\rangle=\frac56=0.8333\ldots$, uniformly in $\lvert\tilde\Xi\rangle$, and no cloner does better (the Bužek–Hillery bound). In framework notation the cloner acts on input $A$, blank $B$ and ancilla $C$ by $\tilde U(\lvert0\rangle_A\lvert0\rangle_B\lvert0\rangle_C)=\sqrt{\frac23}\lvert0\rangle_A\lvert0\rangle_B\lvert0\rangle_C+\sqrt{\frac16}(\lvert0\rangle_A\lvert1\rangle_B+\lvert1\rangle_A\lvert0\rangle_B)\lvert1\rangle_C$ and $\tilde U(\lvert1\rangle_A\lvert0\rangle_B\lvert0\rangle_C)=\sqrt{\frac23}\lvert1\rangle_A\lvert1\rangle_B\lvert1\rangle_C+\sqrt{\frac16}(\lvert0\rangle_A\lvert1\rangle_B+\lvert1\rangle_A\lvert0\rangle_B)\lvert0\rangle_C$; the images are orthonormal, so the map extends to a $*$-unitary, and tracing out the ancilla gives the output. On $\lvert\tilde\Xi(\theta,\theta_{\mathrm{azm}})\rangle=\cos\frac{\theta}{2}\lvert0\rangle+\exp(i\theta_{\mathrm{azm}})\sin\frac{\theta}{2}\lvert1\rangle$ the fidelity is $5/6$ for every $\theta$ and $\theta_{\mathrm{azm}}$ to machine precision, verified numerically on twenty superpositions. A measure-and-prepare strategy does worse: the optimal single-shot estimate of a uniformly random pure state has fidelity $2/3$, so that strategy achieves $F=\frac23$. The fidelity is the same normalised Hermitian form that gives the Born rule, $F=2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Ϛ_{\Psi,\text{out}})$, so both the exact and the approximate statements are statements about this pairing.

### 5. Companions: no-deleting, no-broadcasting

The obstruction has companions, all statements about the affine structure of the state space and the plain form. No-deleting: given two copies of an unknown state there is no process that deletes one and leaves the other, unless the two are orthogonal, the proof being the mirror of the cloning proof. No-broadcasting: a mixed state cannot be broadcast — no process takes one copy to two for a set of states that do not commute — the mixed-state generalisation, showing the obstruction is not about purity alone. Also, even for a finite known family, non-orthogonality prevents perfect cloning; the optimal fidelity for a pair with overlap $c$ is less than one and depends on $c$.

## What the Article Does Not Claim

It does not prove the Bužek–Hillery optimality bound; the value $5/6$ is cited as standard, and what was verified here is the construction's fidelity. It does not construct all optimal cloners, nor the phase-covariant and state-dependent variants. It does not extend the analysis to continuous-variable systems or to many-qubit tensor products beyond the two-clone case. And it predicts nothing new: the theorem and the optimal fidelity are standard quantum information theory.

## Five-Sentence Summary

1. Cloning is a completely positive map sending a state and a blank to two copies, affine on the state space while the target is quadratic.
2. A $*$-unitary preserves the overlap while cloning squares it, forcing the pairing to $0$ or $1$, so only orthogonal families can be cloned.
3. The deeper statement is that linearity forbids the quadratic target, and the obstruction holds for channels and mixed states.
4. Approximate cloning reaches fidelity $5/6$ with the Bužek–Hillery cloner, verified numerically, while measure-and-prepare reaches only $2/3$.
5. No-deleting and no-broadcasting are companion obstructions about the same affine structure and plain form.

## One-Sentence Version

Perfect universal cloning is impossible because a $*$-unitary preserves the overlap while cloning squares it, and the best qubit cloner attains only the fidelity $5/6$ that the algebra's pairing also measures.

## What This Simplification Omits

- The no-signalling argument; the algebraic derivation of the cross-term condition in full; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the cloning requirement; the preserved-versus-squared obstruction with the boxed condition and the concrete pair; the linearity form; the approximate-cloning section with the full two-branch cloner, the $5/6$ verification and the $2/3$ comparison; the companion no-go theorems; all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the would-be cloner would have to fix, and the projection read is the value it cannot copy.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
