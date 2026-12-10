# __The Chirality of a Rotor in Biquaternionic Form__

## Introduction

**The question.** A fermion is chiral when its two halves transform in inequivalent representations of the Lorentz group. The rotor $\tilde U_{\mathrm{lor}}\in\mathrm{SL}(2,\mathbb{C})$ is one element, and it carries both halves. Which part of the rotor makes the two halves inequivalent, and which part leaves them alike?

**The answer, in one display.** Write the rotor in polar form, $\tilde U_{\mathrm{lor}}=\tilde U\tilde H$, with $\tilde U^{*}=\tilde U^{-1}$ the rotation and $\tilde H^{*}=\tilde H>0$ the boost. Then the two chiral actions are

$$
\rho(\tilde U_{\mathrm{lor}})=\tilde U\tilde H,
\qquad
\bar\rho(\tilde U_{\mathrm{lor}})=\bigl(\tilde U_{\mathrm{lor}}^{*}\bigr)^{-1}=\tilde U\tilde H^{-1}.
$$

**The same rotation and opposite stretches.** The two halves see the same $\tilde U$ exactly, and opposite $\tilde H$. So chirality is a function of the boost, spin is a function of the rotation, and the polar decomposition is the line along which the two separate. For a boost of rapidity $\eta$ about $\vec e_z$ the two actions are $\mathrm{diag}(e^{\eta/2},e^{-\eta/2})$ and $\mathrm{diag}(e^{-\eta/2},e^{\eta/2})$: one is the inverse of the other, and no rotation can produce that.

**What this corrects.** Two sentences in this corpus were wrong in opposite directions. The audit's "the rotor cannot carry chirality" is withdrawn: its argument — left multiplication is transitive on $\mathrm{SL}(2,\mathbb{C})$, so no function of the rotor is invariant — proves that the rotor is a *frame* and says nothing about the two halves, which transform differently. The opposite sentence, that chirality is nothing but the side on which an operator multiplies, is too weak: the grading operator is a right multiplier, but the two halves are not the two sides, and a rotor's chirality is a property of the rotor and not of an operator's slot.

**What the article does not claim.** Not that a boost changes the chirality of a state: the two chiral actions are block diagonal, so the Lorentz group preserves chirality, and the mass is the only term that mixes the halves. Not that a one-sided action can be made chiral. And not that chirality is a new quantum number in the algebra: it is the Hermitian factor of the rotor, which is one of the two factors the rotor already has.

**Roadmap.** The two actions and their polar form. The measurements that separate rotation from boost, and the invariants that fail to. The antilinear structure, which is the real structure and the mass. The factorization of the chiral action, which is the wall and the chirality at once. Then what changes in the corpus, and the verification.

## The Two Chiral Actions of One Rotor

**Definition.** On the spinor module $S=\mathbb{C}^2$ the left-handed action is the defining representation and the right-handed action is its Hermitian dual,

$$
\rho(\tilde U_{\mathrm{lor}})=\mathsf M_2(\tilde U_{\mathrm{lor}}),
\qquad
\bar\rho(\tilde U_{\mathrm{lor}})=\bigl(\mathsf M_2(\tilde U_{\mathrm{lor}})^{\dagger}\bigr)^{-1}.
$$

Both are representations: the inverse and the adjoint each reverse the order, so their composite preserves it.

**Proposition (the polar form).** With $\tilde U_{\mathrm{lor}}=\tilde U\tilde H$,

$$
\rho=\mathsf M_2(\tilde U)\mathsf M_2(\tilde H),
\qquad
\bar\rho=\mathsf M_2(\tilde U)\mathsf M_2(\tilde H)^{-1}.
$$

*Proof.* $\bigl(\tilde U\tilde H\bigr)^{-\dagger}=\bigl(\tilde H\tilde U^{-1}\bigr)^{-1}=\tilde U\tilde H^{-1}$. ∎

**Corollary (where the two agree).** $\rho=\bar\rho$ if and only if $\tilde H=e_t$, that is if and only if the rotor is a rotation. The equality is exact and matrix-level, not an equivalence: for unitary $\tilde U$ one has $\tilde U^{-\dagger}=\tilde U$.

**Corollary (the relative action).** $\bar\rho^{-1}\rho=\mathsf M_2(\tilde U\tilde U^{*})=\mathsf M_2(\tilde U)\mathsf M_2(\tilde H)^{2}\mathsf M_2(\tilde U)^{-1}$. **The operator that carries one chirality into the other is the Hermitian square of the rotor, twice its boost in its own frame.** The rotation cancels out of it exactly.

**The worked case.** With $\theta$ the angle and $\eta$ the rapidity about $\vec e_z$,

$$
\rho=\mathrm{diag}\Bigl(e^{\frac{\eta}{2}-\frac{i\theta}{2}},e^{-\frac{\eta}{2}+\frac{i\theta}{2}}\Bigr),
\qquad
\bar\rho=\mathrm{diag}\Bigl(e^{-\frac{\eta}{2}-\frac{i\theta}{2}},e^{\frac{\eta}{2}+\frac{i\theta}{2}}\Bigr).
$$

The phases are equal and the moduli are reciprocal. A rotation $\theta$ alone can be absorbed into a relabelling of the two components; a boost cannot.

**Table (one rotor, the two chiral actions, the same axis).**

| rotor | $\lVert\rho-\bar\rho\rVert$ | $\operatorname{Im}\operatorname{tr}$ | reading |
| --- | --- | --- | --- |
| $\theta=1$, $\eta=0$ | $1.8\times10^{-16}$ | $0$ | rotation: the halves are alike |
| $\theta=0$, $\eta=0.9$ | $1.316$ | $0$ | boost: the halves differ, the trace does not see it |
| $\theta=1$, $\eta=0.9$ | $1.316$ | $-0.446$ | mixed: they differ and the trace sees it |

The middle row is the article. The chirality of a boost is large, exact and invisible to every scalar invariant of the rotor.

## What a Rotation Cannot See

**The kernel.** The map $\tilde U_{\mathrm{lor}}\mapsto\bar\rho^{-1}\rho$ is the identity exactly on $\mathrm{SU}(2)$. So **no invariant of the compact group distinguishes the two chiralities**, and a rotation cannot see them. That is the precise sense in which chirality is not spin: spin is the compact label and chirality is the non-compact one, and the rotor carries both because it has two factors.

**The character is the wrong instrument.** $\operatorname{tr}\rho=\operatorname{tr}\mathsf M_2(\tilde U_{\mathrm{lor}})$ and $\operatorname{tr}\bar\rho=\overline{\operatorname{tr}\mathsf M_2(\tilde U_{\mathrm{lor}})}$. For a rotor of angle $\theta$ and rapidity $\eta$ about one axis,

$$
\operatorname{Im}\operatorname{tr}\mathsf M_2(\tilde U_{\mathrm{lor}})=-2\sinh\frac{\eta}{2}\sin\frac{\theta}{2},
$$

which vanishes for a pure rotation *and for a pure boost*. A test by the trace concludes that a pure boost has no chirality, which is false: the two characters of a boost are both real, and a real character cannot separate a representation from its conjugate. **The invariant is the pair of matrices, not its trace.**

**One element is not a group.** For a single boost the equation $\tilde M\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm{lor}}^{-\dagger}\tilde M$ has a four-real-dimensional solution space, because $\tilde U_{\mathrm{lor}}$ and $\tilde U_{\mathrm{lor}}^{-\dagger}$ have the same spectrum and the Sylvester equation degenerates. A test on one rotor therefore reports a spurious equivalence. The inequivalence is a property of the group: the solution space is zero for six generic rotors and is the scalars for $\mathrm{SU}(2)$.

## The Antilinear Map, and the Two Pairings

**Proposition.** Let $\varepsilon=-\vec e_y$, a real unit vector, whose matrix is $i\sigma_2$. Then for every rotor

$$
\varepsilon\,\overline{\mathsf M_2(\tilde U_{\mathrm{lor}})}\,\varepsilon^{-1}=\bigl(\mathsf M_2(\tilde U_{\mathrm{lor}})^{\dagger}\bigr)^{-1}.
$$

So the only map between the two chiral actions is **antilinear**. With $j(\tilde X)=\varepsilon\overline{\tilde X}$ one has

$$
j^{2}=-\mathrm{id},
\qquad
j\,\rho\,j^{-1}=\bar\rho,
\qquad
j\,\Gamma\,j^{-1}=\Gamma ,
$$

with $\Gamma=-iR_{\vec e_z}$ the chirality grading. The map $j$ preserves each chiral ideal, so it is an endomorphism of each half and not an exchange of the halves.

*Proof.* $\varepsilon$ is real and $\varepsilon^{2}=-e_t$, so $j^{2}=-1$; and $\varepsilon\overline{A}\varepsilon^{-1}=A^{-\dagger}$ for $\det A=1$, which gives the second identity; $j(\tilde\Pi_{\mathrm{id},+})=-i\vec e_x\tilde\Pi_{\mathrm{id},+}$ gives the third. ∎

**Corollary (conjugate, not contragredient).** The dual of $S$ is $S$ itself, because $\varepsilon$ is an invariant form; that is why the right slot of an element carries the same representation as the left, and why the second chirality is not the second slot. The second chirality is the **conjugate**, and the conjugating map is antilinear. This is the exact content of the earlier sentence "the chirality distinction is invisible to the complex algebra and requires the real structure".

**The two pairings.** There are two invariant pairings, and they belong to the two readings of the same four-dimensional space:

- $\tilde X^{T}\varepsilon\tilde Y$, complex bilinear, invariant under the vector-like action $(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}})$, since $\mathsf M^{T}\varepsilon\mathsf M=\varepsilon$;
- $\tilde X^{\dagger}\tilde Y$, Hermitian, invariant under the chiral action $(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}}^{-\dagger})$ identically, since $\mathsf M^{\dagger}\mathsf M^{-\dagger}=e_t$.

The first is the pairing the $N$ norm supplies and the one the two-sided conjugation reads. **The second is the mass.** The passage from the vector-like bispinor to the chiral one is the passage from $\varepsilon$ to the star, and what the star measures is the Hermitian factor, that is the boost. Chirality is the boost, again, in the language of forms.

## The Wall, Restated as a Factorization

**A left multiplication acts alike on the two ideals.** The chiral ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ are isomorphic left modules: the right multiplication by a real unit vector perpendicular to the axis exchanges them and commutes with every left multiplication. So $L_{\tilde a}$ acts on both by the *same* element $\tilde a$.

**Proposition (the chiral action is a multiplication exactly on the rotations).** Let

$$
T(\tilde U_{\mathrm{lor}})\bigl(\tilde X_++\tilde X_-\bigr)=\tilde U_{\mathrm{lor}}\tilde X_++\tilde U_{\mathrm{lor}}^{-\dagger}\tilde X_- .
$$

Then $T(\tilde U_{\mathrm{lor}})=L_{\tilde a}$ for some $\tilde a$ if and only if $\tilde U_{\mathrm{lor}}$ is a rotation.

*Proof.* $L_{\tilde a}$ acts by $\tilde a$ on both ideals and $T$ acts by $\tilde U_{\mathrm{lor}}$ and $\tilde U_{\mathrm{lor}}^{-\dagger}$, so $\tilde a$ would have to equal both. ∎

**Proposition (the factorization).**

$$
T(\tilde U_{\mathrm{lor}})=L_{\frac12(\tilde U_{\mathrm{lor}}+\tilde U_{\mathrm{lor}}^{-\dagger})}+\tfrac12\bigl(\tilde U_{\mathrm{lor}}-\tilde U_{\mathrm{lor}}^{-\dagger}\bigr)\Gamma
=L_{\tilde U\cosh\tilde h}+\bigl(\tilde U\sinh\tilde h\bigr)\Gamma ,
\qquad \tilde H=e^{\tilde h}.
$$

*Proof.* On $S_+$ the sum of the two terms is $\tilde U_{\mathrm{lor}}$ and on $S_-$ it is $\tilde U_{\mathrm{lor}}^{-\dagger}$. ∎

**The wall and the chirality in one equation.** The multiplication carries the **cosh** of the boost, the grading term carries the **sinh**. A rotation has $\tilde h=0$ and the chiral action *is* a left multiplication; a boost has $\tilde h\neq0$ and the part of the rotor that multiplication cannot reach is exactly the part that carries the chirality. The distance from $T$ to the nearest left multiplication is zero on $\mathrm{SU}(2)$ and grows with the rapidity — $1.010$, $1.861$, $3.289$ at $\eta=0.5,0.9,1.5$, that is $4\sinh(\eta/2)$ in the normalization of §*Verification*.

**The gauge conclusion is unchanged and is now sharp.** A gauge field enters by left multiplication, so it applies one element to both ideals: the gauged action is $T$ with $\tilde U_{\mathrm{lor}}^{-\dagger}$ replaced by $\tilde U_{\mathrm{lor}}$, which is the vector-like reading. **No left-acting group can be chiral**, because the twist that distinguishes the halves is not an element of the algebra acting on one side; it is the Hermitian factor of a rotor. To gauge it, the conjugation would have to become local, which is an enlargement of the arena and not a relabelling of the notation. That is D5 of the audit, and it is now a factorization rather than a prohibition.

## What Changes in the Corpus

**Replaced.** "The rotor carries no chirality" — withdrawn. "Chirality is the side on which an operator acts" — kept for the *grading operator*, which is a pure right multiplier, and rejected for the *two halvings*, which are not the two sides. "The two chiralities are the two minimal left ideals" — false, since the ideals are isomorphic left modules. "A boost turns a left-handed state into a right-handed one" — false: the Lorentz group preserves the chiral decomposition, the boost rescales the two halves, and the mass mixes them.

**Kept.** The chirality operator is $-iR_{\vec e_z}$, a pure right multiplier that commutes with every left multiplication; the two halves are its eigenspaces; the mass is the central coefficient and the coupling of the two halves; the free equation does not need an ideal, an idempotent or a gamma; the gauge obstruction is $[L,R]=0$.

**Added, and it is the only new content.** The two chiralities are the two actions $\rho$ and $\bar\rho$ of one rotor; they agree on the rotation and differ by the boost; the relative operator is the Hermitian square; the map between them is antilinear and is the quaternionic structure; and the chiral action factorizes into a multiplication carrying the cosh of the boost plus a grading term carrying the sinh. Chirality is a function of the boost, and spin is a function of the rotation: the polar decomposition is the split.

## Verification

The display is $\mathsf M_2(\vec e_k)=-i\sigma_k$, the axis is $\vec e_z$, $\tilde\Pi_{\mathrm{id},+}=\mathrm{diag}(1,0)$, $\varepsilon=-\vec e_y=i\sigma_2$, and $\Gamma=-iR_{\vec e_z}$. Residuals are Frobenius norms; the distance is the Hilbert–Schmidt distance on $\mathbb{B}$ normalized by $\lVert e_t\rVert=1$.

| check | quantity | value |
| --- | --- | --- |
| the polar form | $\lVert\tilde U_{\mathrm{lor}}-\tilde U\tilde H\rVert$ | $0$ |
| the second action | $\lVert\tilde U_{\mathrm{lor}}^{-\dagger}-\tilde U\tilde H^{-1}\rVert$ | $2.5\times10^{-16}$ |
| the relative action | $\lVert\bar\rho^{-1}\rho-\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}^{*}\rVert$ | $0$ |
| equality on a rotation | $\lVert\rho-\bar\rho\rVert$ at $\theta=1$ | $1.8\times10^{-16}$ |
| difference on a boost | $\lVert\rho-\bar\rho\rVert$ at $\eta=0.9$ | $1.316$ |
| the antilinear map | $\lVert\varepsilon\overline{\mathsf M}\varepsilon^{-1}-\mathsf M^{-\dagger}\rVert$, $200$ rotors | $1.3\times10^{-14}$ |
| the quaternionic structure | $\lVert j^{2}+\mathrm{id}\rVert$ | $0$ |
| $j$ preserves the ideals | $j(\tilde\Pi_{\mathrm{id},+})+i\vec e_x\tilde\Pi_{\mathrm{id},+}$ | $0$ |
| $j$ commutes with the grading | $\lVert j\Gamma j^{-1}-\Gamma\rVert$ | $0$ |
| $j$ intertwines the halves | $\lVert j\rho j^{-1}-\bar\rho\rVert$, $300$ rotors | $9\times10^{-15}$ |
| complex intertwiners, the group | real nullity, six rotors | $0$ |
| complex intertwiners, $\mathrm{SU}(2)$ | real nullity, four rotations, random axes | $2$ (the scalars) |
| the factorization | $\lVert T-L_{\frac12(\Lambda+\Lambda^{-\dagger})}-\tfrac12(\Lambda-\Lambda^{-\dagger})\Gamma\rVert$ | $3.5\times10^{-16}$ |
| distance to a left multiplication | $\theta=1$; $\eta=0.5$; $0.9$; $1.5$ | $0$; $1.010$; $1.861$; $3.289$ |
| the Hermitian pairing | $\lVert\mathsf M^{\dagger}\mathsf M^{-\dagger}-e_t\rVert$ | $1.8\times10^{-15}$ |
| the bilinear pairing | $\lVert\mathsf M^{T}\varepsilon\mathsf M-\varepsilon\rVert$ | $3.5\times10^{-15}$ |
| the imaginary trace | $\operatorname{Im}\operatorname{tr}\mathsf M$ at $\theta=1,\eta=0.9$ | $-0.446$ |

**The two rows that carry the article.** The difference of the two actions on a boost and the distance from the chiral action to the nearest left multiplication are the same number in two costumes, and both vanish on the rotations. The factorization row is the identity behind the coincidence.

## Summary

A rotor acts on the spinor module in two ways, $\rho(\tilde U_{\mathrm{lor}})=\mathsf M_2(\tilde U_{\mathrm{lor}})$ and $\bar\rho(\tilde U_{\mathrm{lor}})=\mathsf M_2(\tilde U_{\mathrm{lor}})^{-\dagger}$, and these are the two chiralities. Polar decomposition gives $\rho=\tilde U\tilde H$ and $\bar\rho=\tilde U\tilde H^{-1}$: the same rotation and opposite stretches. The two coincide exactly on $\mathrm{SU}(2)$ and differ exactly by the Hermitian factor, and the relative operator is the Hermitian square $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}^{*}$, whose logarithm is twice the boost.

The map between the two actions is antilinear, $\varepsilon\circ\overline{\cdot}$ with $\varepsilon=-\vec e_y$, and it squares to $-1$ and commutes with the chirality grading. The two chiralities are therefore conjugate rather than contragredient, and the two invariant pairings make the same distinction: the complex-bilinear $\varepsilon$ belongs to the vector-like reading and the Hermitian pairing to the chiral one, and the passage between them is the star, that is the boost, and the mass is the Hermitian pairing.

On the algebra a left multiplication acts by one element on both chiral ideals, so the chiral action is a multiplication exactly when the rotor is a rotation; in general it factorizes as a multiplication carrying the cosh of the boost plus a grading term carrying the sinh. That is at once the wall, since a one-sided action cannot be chiral, and the theorem, since chirality is the part of the rotor that no multiplication reaches. The gauge conclusion is unchanged: no left-acting group can be chiral, and making it chiral requires the conjugation to be gauged, which is an enlargement of the arena.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$, $e_t$, $\vec e_k$ | biquaternions, identity and imaginary units, $\vec e_k^{2}=-e_t$ |
| $\tilde U_{\mathrm{lor}}$ | the rotor, an element of $\mathrm{SL}(2,\mathbb{C})$ |
| $\tilde U_{\mathrm{lor}}=\tilde U\tilde H$ | polar form: $\tilde U$ a rotation, $\tilde H$ a positive Hermitian boost |
| $\tilde U_{\mathrm{lor}}^{-\dagger}$ | $(\tilde U_{\mathrm{lor}}^{*})^{-1}$ |
| $\rho$, $\bar\rho$ | the two chiral actions, defining and Hermitian dual |
| $S$, $\bar S$ | the spinor module and its conjugate, the two chiralities |
| $\tilde\Pi_{\mathrm{id},\pm}$, $S_\pm$ | the chiral idempotents and the two left ideals |
| $\Gamma$ | the chirality grading $-iR_{\vec e_z}$, $+1$ on $S_-$ and $-1$ on $S_+$ |
| $\varepsilon$ | the real unit vector $-\vec e_y$, matrix $i\sigma_2$ |
| $j$ | the quaternionic structure $\varepsilon\circ\overline{\cdot}$ |
| $T(\tilde U_{\mathrm{lor}})$ | the chiral action on $S_+\oplus S_-$ |
| $\tilde h$ | the boost generator, $\tilde H=e^{\tilde h}$ |

## Further Reading

- [Chirality Is a Function of the Boost](../articles_maths/chirality-is-a-function-of-the-boost.html), the theorem with its proofs and the two pairings.
- [The Spinor Representation of the Lorentz Group in Biquaternionic Form](the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.html), for the two chiralities as the two fundamental representations and for where the algebra stops.
- [Chiral Fermions in the Biquaternion Framework](chiral-fermions-in-the-biquaternion-framework.html), for the wall as the letter law and for what a chiral gauge coupling would require.
- [Biquaternion Physical Interpretation of Operator Chirality](biquaternion-physical-interpretation-of-operator-chirality.html), for the grading as a pure right multiplier and the four labels of an operator.
- [Helicity in Biquaternionic Form](helicity-in-biquaternionic-form.html), for the helicity weights and the massless limit.
- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the two values of the field and the mass as their coupling.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), §2.5 and §5.5, for the chiral projections and the mass as the pairing of the two Weyl spinors.
- I. M. Gel'fand, R. A. Minlos and Z. Ya. Shapiro, *Representations of the Rotation and Lorentz Groups and Their Applications* (Pergamon, 1963), for the two inequivalent two-dimensional representations and their conjugation.
