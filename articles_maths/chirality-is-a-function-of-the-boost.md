# __Chirality Is a Function of the Boost__

## Introduction

**The claim.** The rotor of the Lorentz group is one element, and it carries two inequivalent representations of the group, the two chiralities. This article proves that the two *agree* on the rotational factor of the rotor and *differ* on the Hermitian factor, and that the difference is the whole of the chirality:

$$
\tilde\Lambda=\tilde U\tilde H
\qquad\Longrightarrow\qquad
\rho(\tilde\Lambda)=\tilde U\tilde H,
\quad
\bar\rho(\tilde\Lambda)=\tilde U\tilde H^{-1},
$$

with $\tilde U^{*}=\tilde U^{-1}$ the rotation and $\tilde H^{*}=\tilde H>0$ the boost. The two chiral actions are the same rotation and opposite stretches. Spin is a function of the compact factor; **chirality is a function of the Hermitian one.** That is the sentence the title abbreviates, and it is the companion of *Representation Is a Function of Spin*: the rotor supplies two labels, and the polar decomposition separates them.

**What the claim is not.** It is not that a boost changes the chirality of a state. The two chiral actions are block diagonal for every rotor, so **the Lorentz group preserves chirality**; what a boost does is make the two blocks *different*, and what mixes them is the mass. The distinction between "different" and "mixed" is the whole content of this article, and running the two together is the error the corpus has made in this place.

**What the article does not claim.** Three sentences are excluded, each repaired in *Corrections*. A left multiplication cannot be made to act differently on the two values — it applies one element to both, and no reading of this article changes that. The two chiralities are not the two sides of the matrix — the defining module is self-dual, so both sides carry the same class. And spin and chirality are not one label seen twice — they are the two factors of one polar decomposition, which is why a rotor has both.

**Roadmap.** The two actions of one rotor and their polar form. The rotation factor, where they coincide, and the character, which is too coarse to see it. The antilinear intertwiner, which is the real structure and not a repair. The factorization of the chiral action into a multiplication and a grading term, which is the wall and the chirality in one formula. Then what the result settles in the corpus, the corrections, the numerical check.

## The Two Actions of One Rotor

**The setting.** The algebra is $\mathbb{B}=\mathbb{C}\otimes\mathbb{H}\cong M_2(\mathbb{C})$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and $\vec e_k^{2}=-e_t$. The rotor is a unit biquaternion of norm one, that is an element of $\mathrm{SL}(2,\mathbb{C})$; the rotation is the subgroup $\mathrm{SU}(2)$ of the $*$-unitary elements. The spinor module is $S=\mathbb{C}^{2}$, the defining module; the two chiralities are two inequivalent structures on it, and the article writes them as two actions of the *same* element.

**Definition (the two chiral actions).** For $\tilde\Lambda\in\mathrm{SL}(2,\mathbb{C})$,

$$
\rho(\tilde\Lambda)=\tilde\Lambda,
\qquad
\bar\rho(\tilde\Lambda)=\bigl(\tilde\Lambda^{*}\bigr)^{-1}=\tilde\Lambda^{-\dagger},
$$

where $*$ is the Hermitian adjoint. The first is the defining representation, of type $(\tfrac12,0)$; the second is the Hermitian dual, of type $(0,\tfrac12)$.

**Proposition (both are representations).** $\rho$ and $\bar\rho$ are homomorphisms $\mathrm{SL}(2,\mathbb{C})\to\mathrm{SL}(2,\mathbb{C})$, and $\bar\rho$ is the composite of the inverse and the adjoint, each of which reverses the order, so the two reversals cancel.

*Proof.* $\bar\rho(\tilde\Lambda_1\tilde\Lambda_2)=(\tilde\Lambda_1\tilde\Lambda_2)^{-\dagger}=\bigl(\tilde\Lambda_2^{*}\tilde\Lambda_1^{*}\bigr)^{-1}=\tilde\Lambda_1^{-\dagger}\tilde\Lambda_2^{-\dagger}=\bar\rho(\tilde\Lambda_1)\bar\rho(\tilde\Lambda_2)$. ∎

**Proposition (the polar form, and the whole of the article in one line).** Let $\tilde\Lambda=\tilde U\tilde H$ be the polar decomposition, with $\tilde U^{*}=\tilde U^{-1}$ and $\tilde H^{*}=\tilde H$ positive. Then

$$
\rho(\tilde\Lambda)=\tilde U\tilde H,
\qquad
\bar\rho(\tilde\Lambda)=\tilde U\tilde H^{-1}.
$$

*Proof.* $\tilde\Lambda^{-\dagger}=\bigl((\tilde U\tilde H)^{*}\bigr)^{-1}=\bigl(\tilde H\tilde U^{-1}\bigr)^{-1}=\tilde U\tilde H^{-1}$. ∎

**Corollary (equality).** $\rho(\tilde\Lambda)=\bar\rho(\tilde\Lambda)$ if and only if $\tilde H=e_t$, that is if and only if $\tilde\Lambda$ is $*$-unitary, that is if and only if the rotor is a rotation.

**Corollary (the relative operator).** $\bar\rho(\tilde\Lambda)^{-1}\rho(\tilde\Lambda)=\tilde\Lambda\tilde\Lambda^{*}=\tilde U\tilde H^{2}\tilde U^{-1}$. **The relative chiral action is the Hermitian square of the rotor, conjugated into its own frame.** Its logarithm is twice the boost generator of $\tilde\Lambda$; the rotation cancels exactly.

**Remark (why this is the answer to a question about carriers).** The question "which object carries chirality" has no answer among the subspaces: the plane, the module and the vector part carry the labels $0,\tfrac12,1$ and nothing chiral. The rotor carries it, and the polar decomposition says in what sense — one factor of the rotor is the spin and the other is the chirality. *Representation Is a Function of Spin* reads the compact factor; this article reads the Hermitian one.

## Rotations Are Chirality-Blind

**Proposition (the two actions coincide on $\mathrm{SU}(2)$, and not merely up to equivalence).** For $\tilde U^{*}=\tilde U^{-1}$ the two actions are the *same matrix*: $\tilde U^{-\dagger}=\bigl(\tilde U^{-1}\bigr)^{*}=\tilde U$.

*Proof.* $\tilde U^{-1}=\tilde U^{*}$, so $\bigl(\tilde U^{-1}\bigr)^{*}=\tilde U$. ∎

So the comparison map $\tilde\Lambda\mapsto\bar\rho(\tilde\Lambda)^{-1}\rho(\tilde\Lambda)$ has kernel exactly $\mathrm{SU}(2)$, and its value is the Hermitian square. A rotation cannot tell the two chiralities apart, and the reason is not a weakness of the notation: the two representations are *equal* on the maximal compact subgroup, so no invariant of the compact group can distinguish them. Chirality is invisible to spin.

**The character, and why it is the wrong instrument.** The characters are $\operatorname{tr}\rho(\tilde\Lambda)=\operatorname{tr}\tilde\Lambda$ and $\operatorname{tr}\bar\rho(\tilde\Lambda)=\overline{\operatorname{tr}\tilde\Lambda}$. For a rotor whose rotation and boost are about the same axis, with angle $\theta$ and rapidity $\eta$,

$$
\operatorname{tr}\tilde\Lambda=2\cosh\!\Bigl(\frac{\eta}{2}-\frac{i\theta}{2}\Bigr),
\qquad
\operatorname{Im}\operatorname{tr}\tilde\Lambda=-2\sinh\frac{\eta}{2}\,\sin\frac{\theta}{2}.
$$

The imaginary part vanishes for a pure rotation **and for a pure boost**. A reader who tests inequivalence by the trace will therefore conclude that a pure boost carries no chirality, which is false; the correct statement is that the two characters of a pure boost are both real, and a real character cannot separate a representation from its conjugate. **The invariant is the pair of matrices, not its trace.**

**What one element cannot prove.** For a single boost the equation $\tilde M\tilde\Lambda=\tilde\Lambda^{-\dagger}\tilde M$ has a four-real-dimensional solution space, because the spectra of $\tilde\Lambda$ and of $\tilde\Lambda^{-\dagger}$ coincide and the Sylvester equation is degenerate. An argument from one element would conclude that the two representations are equivalent for a boost. They are not: for the *group* the solution space is zero, as §*Verification* records. **Inequivalence is a statement about a group and is tested on a generating set, never on one element.**

**Table (the two actions, one rotor, $\theta$ the angle, $\eta$ the rapidity, the same axis).**

| rotor | $\lVert\rho-\bar\rho\rVert$ | $\operatorname{Im}\operatorname{tr}$ | what it is |
| --- | --- | --- | --- |
| $\theta=1$, $\eta=0$ | $1.8\times10^{-16}$ | $0$ | rotation: the actions coincide |
| $\theta=0$, $\eta=0.9$ | $1.316$ | $0$ | boost: they differ, and the trace does not see it |
| $\theta=1$, $\eta=0.9$ | $1.316$ | $-0.446$ | mixed: differ, and the trace does see it |

The middle row is the reason this article exists. The difference between the two chiral actions of a boost is large, exact and frame-independent in size, and it is invisible to every scalar invariant of the rotor.

## The Intertwiner Is Antilinear

**Proposition ($\varepsilon$, the only map between the two).** Let $\varepsilon=-\vec e_y$, a real unit vector, whose matrix is $i\sigma_y$. Then for every rotor

$$
\varepsilon\,\overline{\tilde\Lambda}\,\varepsilon^{-1}=\tilde\Lambda^{-\dagger}.
$$

*Proof.* For $\det\tilde\Lambda=1$ one has $\tilde\Lambda^{T}\varepsilon\tilde\Lambda=\varepsilon$, that is $\bigl(\tilde\Lambda^{-1}\bigr)^{T}=\varepsilon\tilde\Lambda\varepsilon^{-1}$; and $\overline{\tilde\Lambda}^{\,T}=\tilde\Lambda^{\dagger}$. Conjugating the first identity gives the second. ∎

**Proposition (the quaternionic structure).** Put $j(\tilde X)=\varepsilon\overline{\tilde X}$, coefficient conjugation followed by left multiplication by the real unit vector $-\vec e_y$. Then

$$
j^{2}=-\mathrm{id},
\qquad
j\,\rho(\tilde\Lambda)\,j^{-1}=\bar\rho(\tilde\Lambda),
\qquad
j\,\Gamma\,j^{-1}=\Gamma,
$$

where $\Gamma=-iR_{\vec u}$ is the chirality grading of the pair.

*Proof.* $j^{2}(\tilde X)=\varepsilon\overline{\varepsilon\overline{\tilde X}}=\varepsilon\overline{\varepsilon}\tilde X=-\tilde X$, because $\varepsilon$ is real and $\varepsilon^{2}=-e_t$. The second identity is the proposition above: $j\rho(\tilde\Lambda)j^{-1}(\tilde X)=\varepsilon\overline{\tilde\Lambda\,\overline{\varepsilon\tilde X}}=\varepsilon\overline{\tilde\Lambda}\varepsilon\tilde X=\tilde\Lambda^{-\dagger}\tilde X$. The third is the observation that $j$ maps each chiral ideal into itself: $j(\tilde\Pi_+)=-i\vec e_x\tilde\Pi_+$. ∎

**Corollary (the two chiralities are conjugate, not contragredient).** The dual $S^{*}$ of the defining module is equivalent to it, because $\varepsilon$ is an invariant form; that is why the right slot of a matrix carries the same class as the left. The second chirality is not the dual. It is the **conjugate**, and the conjugation that realizes it is antilinear. This is the precise sense in which "the chirality is invisible to the complex algebra and requires the real structure": the algebra has one complex simple module, and the second chirality is a second *action* on it, related to the first by $j$.

**Remark (the two pairings, and where the star enters).** Two invariant pairings exist, and they belong to two different readings of the same four-dimensional space:

- the **complex-bilinear** pairing $\varepsilon$, invariant under the vector-like action $(\tilde\Lambda,\tilde\Lambda)$: $\tilde\Lambda^{T}\varepsilon\tilde\Lambda=\varepsilon$;
- the **Hermitian** pairing, invariant under the chiral action $(\tilde\Lambda,\tilde\Lambda^{-\dagger})$ identically, because $\tilde\Lambda^{\dagger}\tilde\Lambda^{-\dagger}=e_t$.

The first is the pairing the $N$ norm supplies and the one the two-sided conjugation reads. The second is the mass. **The passage from the vector-like reading of the bispinor to the chiral reading is exactly the passage from $\varepsilon$ to the star**, and the part of the rotor that the star measures is its Hermitian factor. That is one more way of saying that chirality is the boost.

## What a Left Multiplication Can Do

**Proposition (a left multiplication acts alike on the two ideals).** Let $S_\pm=\mathbb{B}\tilde\Pi_\pm$ be the two chiral ideals. The right multiplication $R_{\vec v}$ by a real unit vector $\vec v\perp\vec u$ maps $S_+$ onto $S_-$ and commutes with every left multiplication. Hence $S_+$ and $S_-$ are isomorphic left modules, and $L_{\tilde a}$ acts on both by the *same* element $\tilde a$.

*Proof.* $R_{\vec v}L_{\tilde a}=L_{\tilde a}R_{\vec v}$ because left and right multiplications commute, and $\tilde\Pi_+\vec v=\vec v\tilde\Pi_-$ for $\vec v\perp\vec u$, which is the exchange of the two idempotents. ∎

**Proposition (the chiral action is a multiplication exactly on the rotations).** Define the chiral action of the rotor on $\mathbb{B}=S_+\oplus S_-$ by

$$
T(\tilde\Lambda)\bigl(\tilde X_++\tilde X_-\bigr)=\tilde\Lambda\tilde X_++\tilde\Lambda^{-\dagger}\tilde X_- .
$$

Then $T(\tilde\Lambda)=L_{\tilde a}$ for some $\tilde a$ if and only if $\tilde\Lambda^{-\dagger}=\tilde\Lambda$, that is if and only if $\tilde\Lambda$ is a rotation.

*Proof.* A left multiplication acts on $S_+$ by $\tilde a$ and on $S_-$ by $\tilde a$. The two sides of $T$ act by $\tilde\Lambda$ and $\tilde\Lambda^{-\dagger}$. So $T=L_{\tilde a}$ forces $\tilde a=\tilde\Lambda=\tilde\Lambda^{-\dagger}$. ∎

**Proposition (the factorization: a multiplication plus a grading).** For every rotor,

$$
T(\tilde\Lambda)=L_{\frac12(\tilde\Lambda+\tilde\Lambda^{-\dagger})}+\tfrac12\bigl(\tilde\Lambda-\tilde\Lambda^{-\dagger}\bigr)\Gamma ,
$$

and with $\tilde\Lambda=\tilde U\tilde H$,

$$
T(\tilde\Lambda)=L_{\tilde U\cosh\tilde h}+\bigl(\tilde U\sinh\tilde h\bigr)\Gamma,
\qquad \tilde H=e^{\tilde h}.
$$

*Proof.* On $S_+$ the right-hand side is $\tfrac12(\tilde\Lambda+\tilde\Lambda^{-\dagger})+\tfrac12(\tilde\Lambda-\tilde\Lambda^{-\dagger})=\tilde\Lambda$; on $S_-$ it is $\tfrac12(\tilde\Lambda+\tilde\Lambda^{-\dagger})-\tfrac12(\tilde\Lambda-\tilde\Lambda^{-\dagger})=\tilde\Lambda^{-\dagger}$. ∎

**Corollary (the wall and the chirality are one statement).** The chiral action splits into a left multiplication and a grading term. The multiplication carries the **cosh** of the boost and the grading term carries the **sinh**. A rotation has $\tilde h=0$, the sinh term vanishes, and the chiral action *is* a left multiplication. A boost has $\tilde h\neq0$, and the part of the rotor that a multiplication cannot reach is exactly the part that carries chirality.

Read in one direction this is the wall: a one-sided action applies one element to both values, so it cannot be chiral, and the obstruction is $\sinh\tilde h$. Read in the other it is the theorem: the chirality of the rotor is $\sinh\tilde h$, and a boost is precisely the factor that multiplication cannot flatten. **The two statements have the same content, and the corpus has been keeping them apart as if they were in tension.**

## What This Settles

**The retracted sentence.** "The rotor cannot carry chirality" is false, and the argument that produced it was a non sequitur: left multiplication is transitive on $\mathrm{SL}(2,\mathbb{C})$, therefore no function of $\tilde\Lambda$ is invariant, therefore the rotor has no chirality. The first two steps are true and are the reason the rotor is a *frame* — any Lorentz frame is carried to any other — and having no invariant function is the opposite of being chirality-free. Transitivity says the rotor is a change of frame; it says nothing about whether the two chiral blocks transform alike under it, and they do not.

**The two labels.** The polar decomposition separates the rotor into a rotation and a boost, and the two chiral actions separate along exactly that line: equal on the rotation, opposite on the boost. So a rotor carries spin and chirality as its two factors, and neither is a function of the other. A particle with spin $\tfrac12$ and a definite chirality is a rotor of definite polar data; a boost changes the data and preserves the chirality.

**The mass.** The two chiral blocks are inequivalent and dual, so by Schur's lemma there is exactly one invariant pairing between them, up to scale. That pairing is the mass term, and its uniqueness is a representation-theoretic fact rather than a dynamical input. It is also the only term in the Dirac structure that couples the two blocks, which is why the mass, and nothing else, turns one chirality into the other.

**The gauge slot, untouched.** A gauge field enters by left multiplication. By the first proposition of the preceding section, a left multiplication acts by the same element on both ideals, so the gauged action is $T$ with $\bar\rho$ replaced by $\rho$ — the vector-like reading. The chiral action $T$ is not a multiplication unless the rotor is a rotation, so **no left-acting gauge group can be chiral**, and no reading of this article changes that. What this article adds is the reason: the twist that makes the two blocks differ is the Hermitian factor, which is not an algebra element acting on one side but a property of the rotor. To gauge it, the conjugation would have to become local, which is an enlargement of the arena and not a relabelling. That is the decision the corpus calls D5, and it is now stated as a factorization rather than as a prohibition.

**The four sentences in the corpus that this replaces.** "The rotor carries no chirality" — withdrawn. "Chirality is the side on which an operator acts" — true of the *grading operator*, false of the two *representations*; both sides carry the same class. "The two chiralities are the two minimal left ideals" — false; the ideals are isomorphic left modules, and the chirality is the conjugate module. "A boost flips the chirality" — false; the Lorentz group preserves chirality and the mass mixes it.

## Corrections

**Correction 1 (the withdrawn claim).** The sentence "the rotor cannot carry chirality, because left multiplication is transitive on $\mathrm{SL}(2,\mathbb{C})$ and no function of the rotor is invariant" appeared in the audit of this migration and is withdrawn. The premise is correct and the conclusion does not follow; the invariance of a *function* is a different question from the equivalence of two *representations*. The rotor carries chirality, and the carrier of the chirality is its Hermitian factor.

**Correction 2 (a boost does not flip a chirality).** The two chiral actions are block diagonal, so the Lorentz group preserves the chiral decomposition of a field, with or without a mass. A boost rescales the two blocks by $\tilde H$ and $\tilde H^{-1}$ and does not mix them. What mixes them is the mass, which is the invariant pairing of the two blocks. A sentence that says a boost turns a left-handed state into a right-handed one is wrong; a sentence that says a boost makes the two chiralities transform differently is right.

**Correction 3 (the sides are not the chiralities).** A matrix has two slots and the algebra has one complex simple module, so the two slots carry the same class: $S^{*}\cong S$ through $\varepsilon$. The two chiralities are not the two slots, not the two ideals, and not the left and right regular modules. They are the two actions $\rho$ and $\bar\rho$ on the one module, and the map between them is the antilinear $j$.

**Correction 4 (one element is not a group).** The Sylvester equation for a single boost has a four-real-dimensional solution space, so a test on one rotor, or on a pencil of rotors about one axis, returns a spurious equivalence. The inequivalence is a property of the group and is verified on a generating set: zero solutions for six generic rotors, two for $\mathrm{SU}(2)$ (the scalars), which is the statement that the two chiralities are equivalent exactly on the compact subgroup.

## Verification

The display is the $2\times2$ one, $\mathsf M(\tilde Q)=Q_t\mathrm I-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$, so $\vec e_k\mapsto-i\sigma_k$; the axis is $\vec u=\vec e_z$, $\tilde\Pi_+=\mathrm{diag}(1,0)$, and $\varepsilon=-\vec e_y=i\sigma_2$. Residuals are Frobenius norms; the distance is the Hilbert–Schmidt distance on $\mathbb{B}$ normalized by $\lVert e_t\rVert=1$.

| check | quantity | value |
| --- | --- | --- |
| the idempotents | $\tilde\Pi_\pm^{2}-\tilde\Pi_\pm$ and $\vec u\tilde\Pi_\pm\mp(-i)\tilde\Pi_\pm$ | $0$ |
| the grading | $\Gamma\tilde\Pi_+ + \tilde\Pi_+$ and $\Gamma\tilde\Pi_- - \tilde\Pi_-$ | $0$ |
| the polar form | $\lVert\tilde\Lambda-\tilde U\tilde H\rVert$ | $0$ |
| the second action | $\lVert\tilde\Lambda^{-\dagger}-\tilde U\tilde H^{-1}\rVert$ | $2.5\times10^{-16}$ |
| the relative operator | $\lVert\bar\rho^{-1}\rho-\tilde\Lambda\tilde\Lambda^{*}\rVert$ | $0$ |
| equality on a rotation | $\lVert\rho-\bar\rho\rVert$ at $\theta=1$ | $1.8\times10^{-16}$ |
| difference on a boost | $\lVert\rho-\bar\rho\rVert$ at $\eta=0.9$ | $1.316$ |
| the intertwiner | $\lVert\varepsilon\overline{\tilde\Lambda}\varepsilon^{-1}-\tilde\Lambda^{-\dagger}\rVert$, $200$ rotors | $1.3\times10^{-14}$ |
| the quaternionic structure | $\lVert j^{2}+\mathrm{id}\rVert$ | $0$ |
| $j$ preserves each ideal | $j(\tilde\Pi_+)+i\vec e_x\tilde\Pi_+$ | $0$ |
| $j$ and the grading | $\lVert j\Gamma j^{-1}-\Gamma\rVert$ | $0$ |
| $j$ intertwines the pair | $\lVert j\rho j^{-1}-\bar\rho\rVert$, $300$ rotors | $9\times10^{-15}$ |
| complex intertwiners, the group | real nullity of $\tilde M\tilde\Lambda=\tilde\Lambda^{-\dagger}\tilde M$, six rotors | $0$ |
| complex intertwiners, $\mathrm{SU}(2)$ | the same, four rotations, random axes | $2$ (the scalars) |
| the factorization | $\lVert T-L_{\frac12(\Lambda+\Lambda^{-\dagger})}-\tfrac12(\Lambda-\Lambda^{-\dagger})\Gamma\rVert$ | $3.5\times10^{-16}$ |
| distance to a left multiplication | $\theta=1$; $\eta=0.5$; $\eta=0.9$; $\eta=1.5$ | $0$; $1.010$; $1.861$; $3.289$ |
| the distance in closed form | $4\sinh(\eta/2)$ | $1.010$, $1.861$, $3.289$ |
| the Hermitian pairing | $\lVert\tilde\Lambda^{\dagger}\tilde\Lambda^{-\dagger}-e_t\rVert$ | $1.8\times10^{-15}$ |
| the bilinear pairing | $\lVert\tilde\Lambda^{T}\varepsilon\tilde\Lambda-\varepsilon\rVert$ | $3.5\times10^{-15}$ |
| the imaginary trace | $\operatorname{Im}\operatorname{tr}\tilde\Lambda$ at $\theta=1,\eta=0.9$, against $-2\sinh\frac{\eta}{2}\sin\frac{\theta}{2}$ | $-0.446$ against $-0.446$ |

**The two rows that carry the article.** The "difference on a boost" row and the "distance to a left multiplication" row are the same number in two costumes: the first is the inequivalence of the two chiral actions, the second is the failure of a left multiplication to reproduce them, and both grow with the rapidity and vanish on the rotations. That coincidence is the article's theorem, and it is exact rather than approximate: the factorization row is the identity behind it.

**One check that is not numerical.** The vanishing of the complex intertwiners for the group is a statement about $\mathrm{SU}(2)$ inside $\mathrm{SL}(2,\mathbb{C})$; the numbers above confirm it on a generating set of six and on the compact subgroup, and the exact statement is the Casimir argument of *The Spinor Representation of the Lorentz Group in Biquaternionic Form*.

## Summary

The rotor acts on the spinor module in two ways, $\rho(\tilde\Lambda)=\tilde\Lambda$ and $\bar\rho(\tilde\Lambda)=\tilde\Lambda^{-\dagger}$, and these are the two chiralities. Polar decomposition gives $\rho=\tilde U\tilde H$ and $\bar\rho=\tilde U\tilde H^{-1}$: the same rotation, opposite stretches. The two actions therefore coincide exactly on $\mathrm{SU}(2)$ and differ exactly by the Hermitian factor, and the relative operator is the Hermitian square $\tilde\Lambda\tilde\Lambda^{*}$, whose logarithm is twice the boost.

The map between the two actions is antilinear, $j=\varepsilon\circ\overline{\cdot}$ with $\varepsilon=-\vec e_y$ a real unit vector, and it satisfies $j^{2}=-1$ and $j\rho j^{-1}=\bar\rho$. The two chiralities are therefore conjugate rather than contragredient, and the complex-linear intertwiners vanish on the group while forming the scalars on the compact subgroup. The two invariant pairings make the same distinction in the currency of forms: the complex-bilinear $\varepsilon$ is invariant under the vector-like action and the Hermitian pairing is invariant under the chiral one, and the passage between them is the star, that is the boost.

On the algebra, a left multiplication acts by the same element on the two chiral ideals, because they are isomorphic left modules; consequently the chiral action $T$ is a left multiplication exactly when the rotor is a rotation, and in general it factorizes as a multiplication carrying the cosh of the boost plus a grading term carrying the sinh. That factorization is at once the wall — a one-sided action cannot be chiral — and the theorem — chirality is the part of the rotor that no multiplication can reach. The gauge conclusion is unchanged and is now sharp: no left-acting group can be chiral, and making it chiral would require the conjugation to be gauged, which is an enlargement of the arena.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$, $e_t$, $\vec e_k$ | the biquaternions, the identity and the three imaginary units, $\vec e_k^{2}=-e_t$ |
| $\tilde\Lambda$ | a rotor: a unit biquaternion, an element of $\mathrm{SL}(2,\mathbb{C})$ |
| $\tilde\Lambda=\tilde U\tilde H$ | the polar decomposition: $\tilde U^{*}=\tilde U^{-1}$, $\tilde H^{*}=\tilde H>0$ |
| $\tilde\Lambda^{-\dagger}$ | $(\tilde\Lambda^{*})^{-1}$, the Hermitian dual |
| $\rho$, $\bar\rho$ | the two chiral actions, $\tilde\Lambda$ and $\tilde\Lambda^{-\dagger}$ |
| $\tilde\Pi_\pm$, $S_\pm$ | the chiral idempotents $\tfrac12(e_t\pm i\vec u)$ and the ideals $\mathbb{B}\tilde\Pi_\pm$ |
| $\Gamma$ | the chirality grading $-iR_{\vec u}$, $+1$ on $S_-$ and $-1$ on $S_+$ |
| $\varepsilon$ | the real unit vector $-\vec e_y$, matrix $i\sigma_2$, the invariant form |
| $j$ | the quaternionic structure $\varepsilon\circ\overline{\cdot}$ |
| $T(\tilde\Lambda)$ | the chiral action $\tilde X_+\mapsto\tilde\Lambda\tilde X_+$, $\tilde X_-\mapsto\tilde\Lambda^{-\dagger}\tilde X_-$ |
| $L_{\tilde a}$, $R_{\tilde a}$ | left and right multiplication by $\tilde a$ |
| $\tilde h$ | the boost generator, $\tilde H=e^{\tilde h}$ |

## Further Reading

- [The Spinor Representation of the Lorentz Group in Biquaternionic Form](../articles_physics/the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.html), for the two chiralities as the two fundamental representations, their inequivalence and the place where the algebra stops.
- [Representation Is a Function of Spin](../articles_physics/representation-is-a-function-of-spin.html), for the compact factor of the same decomposition.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html), for the defining representation, the Weyl spinors and the self-duality of the defining module.
- [The Carriers, the Representation, the Spin and the Closure](the-carriers-the-representation-the-spin-and-the-closure.html), for the labels $0,\tfrac12,1$ and the identity $2s+1=\dim_\mathbb{R}$.
- [The Three Levels of the Spin-Half Carrier](the-three-levels-of-the-spin-half-carrier.html), for the plane, the ideal and the bispinor space, and the exchange by a perpendicular unit vector.
- [The Spin-Half Biquaternion Space and N Norm Regularity](the-spin-half-biquaternion-space-and-n-norm-regularity.html), for the nondegenerate pairing $S_+\times S_-\to\mathbb{C}$ and the duality of the two ideals.
- [The Polar Decomposition of a Biquaternion](the-polar-decomposition-of-a-biquaternion.html), for the decomposition itself and the two halves.
- I. M. Gelfand, R. A. Minlos and Z. Ya. Shapiro, *Representations of the Rotation and Lorentz Groups*, ch. 1, for the two inequivalent two-dimensional representations and their conjugation.
- S. Weinberg, *The Quantum Theory of Fields*, vol. 1, §2.5 and §5.5, for the chiral projections, the Hermitian structure and the mass as the pairing of the two chiralities.
