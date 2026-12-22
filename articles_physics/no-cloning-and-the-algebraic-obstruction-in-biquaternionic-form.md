# __No-Cloning and the Algebraic Obstruction in Biquaternionic Form__

----> <a href="../articles_physics_simplified/no-cloning-and-the-algebraic-obstruction-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The no-cloning theorem states that an unknown quantum state cannot be copied: there is no physical process that takes one copy of an arbitrary state and produces two, each identical to the original. The theorem is the reason quantum information is not merely classical information carried by quantum systems, and it is the origin of quantum key distribution, of the security of quantum money, and of the impossibility of amplifying a quantum signal by copying it.

The theorem is usually proved by an inner-product argument: a cloning transformation that worked for all states would have to be $*$-unitary, unitarity preserves inner products, but the inner product of two cloned outputs is the square of the input inner product, and a number equals its own square only when it is zero or one. This article presents the theorem in the biquaternion framework and isolates the operational meaning of "inner product" there. In the algebra the inner product of two rays is carried by the **normalised Hermitian form of their idempotents**, read in the scalar part: an overlap of the two, a real number in $[0,1]$ whose endpoints are the orthogonal and coincident cases. A cloning transformation must preserve this pairing, because it is an overlap and overlaps are preserved by the $*$-unitary evolution of the algebra; and it must simultaneously replace the pairing by its square, because two independent copies have an overlap that is the product of the two single-copy overlaps. The two requirements together force the pairing to be $0$ or $1$: **cloning is possible exactly for sets of mutually orthogonal states, and for no others.** The two states are then perfectly distinguishable, and copying them is a classical operation. §*Overlaps are squared* writes both requirements as one equation and solves it.

A second, equivalent interpretation is that the cloning map on states is quadratic, $\tilde{Ϛ}_{\Psi}\mapsto\tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi}$, while every physical evolution is affine on the state space. This is the algebraic statement that the obstruction is the linearity of quantum dynamics, and it is the version that extends to mixed states and to channels.

The article develops both interpretations, then treats approximate cloning, where the obstruction is quantified: the optimal universal qubit cloner achieves a fidelity of $5/6$, and the measurement-based alternative achieves only $2/3$. The universal cloner is constructed in explicit tensor-product form and its fidelity verified on a family of superposition states. The related no-go theorems — no-deleting, no-broadcasting, and the failure of cloning for mixed states — are stated in the framework's terms. The article closes by separating what is algebraic from what is standard.

## The Cloning Requirement

### Cloning as a map on states

A **cloning machine** for a family of states $\{\tilde{Ϛ}_{\Psi,x}\}$ is a physical process, described in the framework by a completely positive map that preserves the scalar part

$$
Ξ : \mathbb{B}_{\Psi} \otimes \mathbb{B}_{\Psi} \longrightarrow \mathbb{B}_{\Psi} \otimes \mathbb{B}_{\Psi} ,
\qquad
Ξ\bigl(\tilde{Ϛ}_{\Psi,x} \otimes \tilde{Ϛ}_{\Psi,0}\bigr) = \tilde{Ϛ}_{\Psi,x} \otimes \tilde{Ϛ}_{\Psi,x}
\ \text{ for all } x,
$$

where $\tilde{Ϛ}_{\Psi,0}$ is a fixed blank state. The process is required to be **universal** if it works for every state of the defining module, and **state-independent** in the sense that the same $Ξ$ and the same blank serve every input.

Two features of $Ξ$ are immediate from the framework. It is **affine on the state space**: a convex combination of inputs maps to the corresponding convex combination of outputs, because a channel is linear on the cone and preserves the scalar part,

$$
Ξ\bigl((t\tilde{Ϛ}_{\Psi,1}+(1-t)\tilde{Ϛ}_{\Psi,2})\otimes\tilde{Ϛ}_{\Psi,0}\bigr)
= t\,Ξ(\tilde{Ϛ}_{\Psi,1}\otimes\tilde{Ϛ}_{\Psi,0}) + (1-t)\,Ξ(\tilde{Ϛ}_{\Psi,2}\otimes\tilde{Ϛ}_{\Psi,0}).
$$

And the target map $\tilde{Ϛ}_{\Psi,x}\mapsto\tilde{Ϛ}_{\Psi,x}\otimes\tilde{Ϛ}_{\Psi,x}$ is **quadratic**: doubling the deviation of $\tilde{Ϛ}_{\Psi,x}$ from the maximally mixed state quadruples it in the tensor product, since the Bloch vector of the product is $\vec s_{\Psi}\otimes\vec s_{\Psi}$. The two requirements cannot both hold for a set of states that includes a non-orthogonal pair.

### The $*$-unitary form of the requirement

The original statement of the theorem concerns a $*$-unitary evolution of a composite. A cloning $*$-unitary on the tensor-product algebra $\mathbb{B}\otimes\mathbb{B}$ would satisfy

$$
\tilde{U}\bigl(v_\Xi\otimes e_0\bigr) = v_\Xi\otimes v_\Xi
\qquad \text{for every normalized } v_\Xi\in S ,
\qquad\text{equivalently}\qquad
\tilde{U}\bigl(\tilde Q_{\mathrm{id}}(\tilde\Xi)\otimes\tilde Q_{\mathrm{id},0}\bigr)\tilde{U}^{*}
= \tilde Q_{\mathrm{id}}(\tilde\Xi)\otimes\tilde Q_{\mathrm{id}}(\tilde\Xi),
$$

with $\tilde Q\tilde Q^{*} = \tilde Q^{*}\tilde Q = e_t\otimes e_t$. The blank $e_0$ is a fixed unit vector of the second factor, with idempotent $\tilde Q_{\mathrm{id},0}=e_0e_0^{*}$, and $v_\Xi\in S$ is the auxiliary module vector representing the input ray, and the requirement is that the same $\tilde Q$ clones every input. This is the form in which the obstruction is transparent.

## The Algebraic Obstruction

### Overlaps are preserved

$*$-Unitary evolution preserves inner products. For two inputs $v_\Xi,v_{\mathrm{alt}}\in S$ and the blank $e_0$,

$$
\bigl\langle v_\Xi\otimes e_0,\,v_{\mathrm{alt}}\otimes e_0\bigr\rangle
= \langle v_\Xi,v_{\mathrm{alt}}\rangle\,\langle e_0,e_0\rangle
= \langle v_\Xi,v_{\mathrm{alt}}\rangle ,
$$

and since $\tilde Q$ is $*$-unitary this equals $\langle v_\Xi\otimes v_\Xi,\,v_{\mathrm{alt}}\otimes v_{\mathrm{alt}}\rangle$, the overlap of the two outputs.

### Overlaps are squared

Two independent copies have an overlap that factorizes:

$$
\bigl\langle v_\Xi\otimes v_\Xi,\,v_{\mathrm{alt}}\otimes v_{\mathrm{alt}}\bigr\rangle
= \langle v_\Xi,v_{\mathrm{alt}}\rangle\,\langle v_\Xi,v_{\mathrm{alt}}\rangle = \langle v_\Xi,v_{\mathrm{alt}}\rangle^2 .
$$

Equating the two evaluations gives $\langle v_\Xi,v_{\mathrm{alt}}\rangle=\langle v_\Xi,v_{\mathrm{alt}}\rangle^2$, so $\langle v_\Xi,v_{\mathrm{alt}}\rangle\in\{0,1\}$. In terms of the **normalised Hermitian form of the idempotents**, read in the scalar part — the modulus squared of the inner product —

$$
\boxed{\;2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)
= \Bigl(2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)\Bigr)^{2}
\qquad\Longrightarrow\qquad
2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)\in\{0,1\}\;}.
$$

The pairing is $1$ only for $\tilde{Ξ}=\xi_{\mathrm{alt}}$ up to phase, and $0$ only for orthogonal states.

### The obstruction

The conclusion is the no-cloning theorem in the framework's terms:

> A deterministic, universal cloning process exists for a set of pure states if and only if the states are pairwise orthogonal. For any two non-orthogonal rays of the defining module, no $*$-unitary $\tilde Q$ on $\mathbb{B}\otimes\mathbb{B}$ maps $v_\Xi\otimes e_0$ to $v_\Xi\otimes v_\Xi$ for both.

The normalised Hermitian form, read through the scalar part, is the algebra's measure of distinguishability: it is $1$ for coincident rays, $0$ for orthogonal rays, and strictly between for all others. Cloning would require it to be idempotent under squaring, and on the interval $[0,1]$ only the endpoints satisfy $x=x^2$. The obstruction is thus a statement about the range of the normalised Hermitian form: **a state space whose distinguishability takes intermediate values cannot be cloned.** The maximally mixed state and the pure states are the endpoints of the pairing's range; it is precisely the interior of the range that forbids cloning.

### A concrete pair

The smallest illustration uses the computational ray and the diagonal ray,

$$
v_\Xi = e_0, \qquad v_{\mathrm{alt}} = \tfrac{1}{\sqrt2}\bigl(e_0 + e_1\bigr),
\qquad
\langle v_\Xi,v_{\mathrm{alt}}\rangle = \tfrac{1}{\sqrt2}, \qquad
\bigl|\langle v_\Xi,v_{\mathrm{alt}}\rangle\bigr|^2 = \tfrac12 .
$$

The normalised Hermitian form, read through the scalar part, is $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})^{*}) = \tfrac12$, strictly inside $(0,1)$. A cloning $*$-unitary would have to send both $v_\Xi\otimes e_0\mapsto v_\Xi\otimes v_\Xi$ and $v_{\mathrm{alt}}\otimes e_0\mapsto v_{\mathrm{alt}}\otimes v_{\mathrm{alt}}$, preserving the overlap $\tfrac{1}{\sqrt2}$ while the two-copy overlap would be $\tfrac12$; the unitarity would demand $\tfrac{1}{\sqrt2} = \tfrac12$, which is false. In the idempotent form, it would demand $\tfrac12 = \tfrac14$. Hence no $*$-unitary clones even this elementary pair. This computation was verified directly: the two-copy overlap was computed as $1/2$ against the one-copy overlap $1/\sqrt2\approx 0.7071$, and they differ.

### Cloning versus copying

For an orthogonal family — for instance the two states of any idempotent basis $\{\tilde\Pi_{\mathrm{id},++}(\vec u),\tilde\Pi_{\mathrm{id},--}(\vec u)\}$ — cloning is possible: the $*$-unitary that copies in that basis, $\tilde Q(e_0\otimes e_0)=e_0\otimes e_0$, $\tilde Q(e_1\otimes e_0)=e_1\otimes e_1$, does the job. This is not quantum cloning but classical copying in a known basis, and it uses no information about the state beyond the bit that distinguishes the two orthogonal alternatives. The theorem's content is that the ability to copy in one basis confers no ability to copy in any other.

## The Obstruction is Linearity

The $*$-unitary argument applies to pure states and to a single input. There is a second form of the obstruction, which applies directly to channels and to mixed states, and which is the reason the theorem survives when the machine is allowed to be noisy.

A channel is affine on the state space. If a channel $Ξ$ cloned all pure states,

$$
Ξ\bigl(\tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi,0}\bigr) = \tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi}
\qquad \text{for all pure } \tilde{Ϛ}_{\Psi},
$$

then by affinity it would clone every state, pure or mixed, with the same formula; but the map $\tilde{Ϛ}_{\Psi}\mapsto\tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi}$ is not affine. For two states and $0<t<1$,

$$
\bigl(t\tilde{Ϛ}_{\Psi,1}+(1-t)\tilde{Ϛ}_{\Psi,2}\bigr)\otimes\bigl(t\tilde{Ϛ}_{\Psi,1}+(1-t)\tilde{Ϛ}_{\Psi,2}\bigr)
\neq t\,\tilde{Ϛ}_{\Psi,1}\otimes\tilde{Ϛ}_{\Psi,1} + (1-t)\,\tilde{Ϛ}_{\Psi,2}\otimes\tilde{Ϛ}_{\Psi,2}
$$

whenever the cross terms do not cancel, i.e. whenever the states are not orthogonal. The two sides agree only if $t(1-t)(\tilde{Ϛ}_{\Psi,1}\otimes\tilde{Ϛ}_{\Psi,2}+\tilde{Ϛ}_{\Psi,2}\otimes\tilde{Ϛ}_{\Psi,1} - \tilde{Ϛ}_{\Psi,1}\otimes\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\otimes\tilde{Ϛ}_{\Psi,2}) = 0$, which for non-commuting or non-orthogonal states fails. Hence no affine map clones a non-orthogonal family.

**Linearity is the algebraic content of no-cloning.** The state space of the framework is a convex set, the cone slice of $\mathbb{B}_{\Psi}$; physical evolution is affine on it; and the cloning target is quadratic. The obstruction is the mismatch of degrees: an affine map is determined by its values on the extreme points with a linearity constraint, while the cloning target imposes a quadratic relation among those values.

## Approximate Cloning

The obstruction is absolute for perfect cloning, so the useful question is how well one can do. For the qubit the optimal universal cloner is known: it takes one copy of an arbitrary state and produces two, each with fidelity

$$
\boxed{\;F = 2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde{Ϛ}_{\Psi,\text{out},1}\bigr) = \frac{5}{6} = 0.8333\ldots\;} ,
$$

uniformly in $v_\Xi$, and no cloner does better. This is the **Bužek–Hillery bound**, and the machine that attains it is the Bužek–Hillery cloner.

### The cloner in the framework's notation

Let the composite consist of the input qubit $A$, an output qubit $B$ initially in the blank $e_{0,B}$, and an ancilla $C$ initially in $e_{0,C}$. The standard form of the cloner is defined on two basis inputs by

$$
\begin{aligned}
\tilde{U}\bigl(e_{0,A}\otimes e_{0,B}\otimes e_{0,C}\bigr)
&= \sqrt{\tfrac23}\,e_{0,A}\otimes e_{0,B}\otimes e_{0,C}
+ \sqrt{\tfrac16}\bigl(e_{0,A}\otimes e_{1,B}+e_{1,A}\otimes e_{0,B}\bigr)\otimes e_{1,C},\\[4pt]
\tilde{U}\bigl(e_{1,A}\otimes e_{0,B}\otimes e_{0,C}\bigr)
&= \sqrt{\tfrac23}\,e_{1,A}\otimes e_{1,B}\otimes e_{1,C}
+ \sqrt{\tfrac16}\bigl(e_{0,A}\otimes e_{1,B}+e_{1,A}\otimes e_{0,B}\bigr)\otimes e_{0,C} .
\end{aligned}
$$

The two images are orthonormal, so $\tilde Q$ extends to a $*$-unitary on the three-qubit space. For a general input $v_\Xi = ae_0+be_1$ the linear extension gives the output state; tracing out the ancilla $C$ yields the two-qubit state of the clones, and the two single-clone states are equal by the symmetry of the construction. Direct computation of the fidelity over a family of superposition inputs, with $\theta$ and $\theta_{\mathrm{azm}}$ the polar and azimuthal angles of the Bloch sphere,

$$
v_\Xi(\theta,\theta_{\mathrm{azm}}) = \cos\tfrac{\theta}{2}\,e_0 + \exp(i\theta_{\mathrm{azm}})\sin\tfrac{\theta}{2}\,e_1 ,
$$

gives $2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde{Ϛ}_{\Psi,\text{out},1}\bigr) = 5/6$ for every $\theta$ and $\theta_{\mathrm{azm}}$, to machine precision. This was verified numerically on a sample of twenty superpositions; the fidelity was constant at $0.833333$.

### Comparison with measurement and preparation

A classical strategy is to measure the input and prepare two copies of the best guess of the state. For a qubit the optimal single-shot estimate of a uniformly random pure state has fidelity $2/3$, so this strategy achieves $F = 2/3 = 0.6667$, strictly below $5/6$. The quantum cloner's advantage is real and comes from producing clones that are correlated with the input more strongly than any measurement allows. The numbers $5/6$ and $2/3$ are standard; the framework transcribes the cloner into its tensor-product notation, and the reduction of the fidelity to the normalised Hermitian form, read through the scalar part, is the only translation involved.

### The fidelity as the normalised Hermitian form, read through the scalar part

The fidelity is the normalised Hermitian form, read through the scalar part: for a pure target state $\tilde Q_{\mathrm{id}}(\tilde{Ξ})$ and an output state $\tilde{Ϛ}_{\Psi,\text{out}}$,

$$
F = 2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde\Xi)\,\tilde{Ϛ}_{\Psi,\text{out}}\bigr),
$$

the same pairing that gives the Born rule. The no-cloning obstruction and its approximate version are therefore both statements about this pairing: perfect cloning would require the pairing of input and clone to attain its maximum $1$ for every input, while the optimal cloner attains $5/6$ uniformly.

## No-Cloning and No-Signalling

There is a physical argument for the obstruction that complements the algebraic one and explains why the theorem must hold if relativity does. Suppose a universal cloner existed. Given one copy of a state drawn from a set of non-orthogonal alternatives, one could produce many copies and then measure a different observable on each copy; with enough copies the state could be identified with arbitrarily small error. Cloning would thus convert a single copy into a statistical sample, making non-orthogonal states distinguishable. But distinguishability of non-orthogonal states, combined with shared entanglement, would give faster-than-light signalling: Alice, sharing an entangled pair with Bob, could choose which of two non-orthogonal ensembles to prepare on her half, and Bob could then determine her choice from his half alone. The algebraic obstruction of this article is therefore not an accident of the framework; it is a necessary feature of any theory whose joint distributions on spacelike-separated systems are consistent, which is exactly the content of the companion articles on the correlation function and the CHSH inequality. In the framework's terms: the plain form of the algebra, read in the scalar part, is a **relational** quantity between two subsystems, and no local operation on one subsystem alone may convert it into information about which state the other holds.

## Related No-Go Theorems

The obstruction has companions, all of which are statements about the affine structure of the state space and the plain form.

**No-deleting.** Given two copies of an unknown state there is no process that deletes one and leaves the other, unless the two are orthogonal. The proof is the mirror of the cloning proof: a deleting $*$-unitary would satisfy $\tilde Q(v_\Xi\otimes v_\Xi)=v_\Xi\otimes e_0$ for all $v_\Xi$, and the overlap of two outputs is $\langle v_\Xi,v_{\mathrm{alt}}\rangle$ while the overlap of two inputs is $\langle v_\Xi,v_{\mathrm{alt}}\rangle^2$.

**No-broadcasting.** A mixed state cannot be broadcast: there is no process that takes one copy of a state to two copies for a set of states that do not commute. This is the mixed-state generalization, and it shows that the obstruction is not about purity but about the affine structure of the state space; the framework's state space is the cone slice, and the argument is the same affinity argument as above.

**No-cloning of non-orthogonal states in a known basis.** Even if the family is finite and known, non-orthogonality prevents perfect cloning; the optimal fidelity for cloning a pair of states with overlap $c$ is less than one and depends on $c$. Perfect cloning is recovered only in the orthogonal limit.

In the framework's terms, all three are the statement that the normalised Hermitian form cannot be rescaled to its endpoints by an affine map of the cone: physical processes move states within the cone along affine images, and the pairing's interior values are precisely those that cannot be mapped to $0$ or $1$ for an unknown state.

## What the Framework Adds and What It Does Not

**What it does.**

- It expresses the distinguishability of two rays as the normalised Hermitian form of their idempotents, read in the scalar part, and shows that it lies in $[0,1]$, with the endpoints corresponding to orthogonal and coincident states.
- It gives the algebraic obstruction as the requirement $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sp}}\tilde\Pi_{\mathrm{id},\xi_{\mathrm{alt}}}^{*}) = (2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sp}}\tilde\Pi_{\mathrm{id},\xi_{\mathrm{alt}}}^{*}))^2$, whose only solutions on the pairing's range are $0$ and $1$; that is, universal cloning is possible exactly for orthogonal families.
- It identifies the deeper obstruction as linearity: physical evolution is affine on the cone slice of $\mathbb{B}_{\Psi}$, while the cloning target is quadratic.
- It expresses the fidelity of approximate cloning as the normalised Hermitian form, read through the scalar part, and transcribes the optimal cloner into the tensor-product algebra, verifying the value $5/6$.

**What it does not.**

- It does not prove the Bužek–Hillery optimality bound; the value $5/6$ is cited as standard, and the construction's fidelity is what was verified here.
- It does not construct all optimal cloners, nor the phase-covariant and state-dependent variants; those are standard and cited.
- It does not extend the analysis to continuous-variable systems or to the tensor-product questions of many qubits beyond the two-clone case.
- It does not predict anything new; the theorem and the optimal fidelity are standard quantum information theory.

## Open Questions

**1. The obstruction and the biquaternion norm.** No-cloning is an obstruction about the normalised Hermitian form. Is there a formulation in terms of the biquaternion norm of the tensor product, and does the biquaternion norm's multiplicativity, $\langle\tilde{Q}_3\tilde{Q}_1\rangle_{\natural} = \langle\tilde{Q}_3\rangle_{\natural}\langle\tilde{Q}_1\rangle_{\natural}$, play the role that the squared inner product plays in the $*$-unitary argument?

**2. Cloning and the two sectors.** The algebra splits into $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$; the obstruction is stated entirely in $\mathbb{B}_{\Psi}$. Does the material sector constrain the class of admissible cloning machines, or is it inert here?

**3. Correlated inputs.** The theorem forbids cloning an unknown state. What is the algebraic characterization of the correlations that a cloning machine can exploit, and does the entanglement of the blank with the input modify the bound?

**4. Many copies.** The asymptotic cloning of $n$ copies to $m>n$ copies approaches perfect cloning as $n\to\infty$, with a rate given by the entropy. Does the biquaternion-norm interpretation of the single-qubit entropy extend to the asymptotic cloning rate?

**5. Empirical content.** The no-cloning theorem in biquaternion form is the standard theorem transcribed; it predicts nothing new.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the would-be cloner would have to fix, and the projection read is the value it cannot copy.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The no-cloning theorem states that no physical process copies an unknown quantum state. In the biquaternion framework the distinguishability of two rays is the normalised Hermitian form of their idempotents, read in the scalar part,

$$
\bigl|\langle v_\Xi,v_{\mathrm{alt}}\rangle\bigr|^2 = 2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr) \in [0,1],
$$

and a cloning $*$-unitary would have to preserve this pairing, because it is an overlap, while the pairing of two independent copies is its square. Equating the two requires

$$
2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr) = \Bigl(2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)\Bigr)^{2},
\qquad\text{hence}\qquad
2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)\in\{0,1\}.
$$

Perfect universal cloning is therefore possible exactly for pairwise orthogonal families, where the states are classical alternatives; for any two non-orthogonal rays of the defining module it is impossible. Equivalently, the cloning target $\tilde{Ϛ}_{\Psi}\mapsto\tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi}$ is quadratic while every physical evolution is affine on the cone slice of $\mathbb{B}_{\Psi}$, and the mismatch is the obstruction.

Approximate cloning quantifies the failure. The optimal universal qubit cloner — the Bužek–Hillery machine, transcribed into the tensor-product algebra and verified here — clones every state with fidelity $5/6$, above the best measurement-and-preparation fidelity $2/3$; the fidelity is the normalised Hermitian form, read through the scalar part $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde{Ϛ}_{\Psi,\text{out}}^{*})$ of input and output. The companion no-go theorems (no-deleting, no-broadcasting) are the same obstruction in the mirror or in the mixed-state setting.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ | Two-qubit algebra (input and blank) |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states) |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$; $i$ | Quaternion units; central imaginary |
| $\tilde Q_{\mathrm{id}}(\tilde{Ξ})$ | Rank-one idempotent of a pure state |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})^{*}) = \lvert\langle v_\Xi,v_{\mathrm{alt}}\rangle\rvert^2$ | The Hermitian form, read in the scalar part (distinguishability) |
| $\tilde Q$ | Cloning $*$-unitary, $\tilde Q\tilde Q^{*} = e_t\otimes e_t$ |
| $Ξ$ | Cloning channel, completely positive and scalar-part preserving |
| $Ξ(\tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi,0}) = \tilde{Ϛ}_{\Psi}\otimes\tilde{Ϛ}_{\Psi}$ | Cloning requirement |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})^{*}) = (2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})^{*}))^2$ | Algebraic obstruction |
| $F = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde{Ϛ}_{\Psi,\text{out}}^{*})$ | Cloning fidelity |
| $F = 5/6$ | Bužek–Hillery optimal universal fidelity |
| $F = 2/3$ | Measurement-and-preparation fidelity |
| $v_\Xi(\theta,\theta_{\mathrm{azm}})$ | Test superposition family |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- W. K. Wootters and W. H. Zurek, "A single quantum cannot be cloned," *Nature* **299** (1982) 802–803, for the no-cloning theorem.
- D. Dieks, "Communication by EPR devices," *Physics Letters A* **92** (1982) 271–272, for the independent statement of the theorem.
- V. Bužek and M. Hillery, "Quantum copying: beyond the no-cloning theorem," *Physical Review A* **54** (1996) 1844–1852, for the optimal universal cloner and the fidelity $5/6$.
- V. Scarani, S. Iblisdir, N. Gisin, and A. Acín, "Quantum cloning," *Reviews of Modern Physics* **77** (2005) 1225–1256, for the comprehensive review of approximate cloning.
- A. K. Pati and S. L. Braunstein, "Impossibility of deleting an unknown quantum state," *Nature* **404** (2000) 164–165, for no-deleting.
- H. Barnum, C. M. Caves, C. A. Fuchs, R. Jozsa, and B. Schumacher, "Noncommuting mixed states cannot be broadcast," *Physical Review Letters* **76** (1996) 2818–2821, for no-broadcasting.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the inner-product proof and the operational setting.
- The companion articles of this series: [Quantum Physics in Biquaternionic Form](states-observables-and-the-born-weight.html), [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), [Quantum Channels and the Reversible/Irreversible Dichotomy](quantum-channels-and-the-reversible-irreversible-dichotomy.html), and Entangled Subsystems in the Biquaternion Framework.
- [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](../articles_maths/biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
