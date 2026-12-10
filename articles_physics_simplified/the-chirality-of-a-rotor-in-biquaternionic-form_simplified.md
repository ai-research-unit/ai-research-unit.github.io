# __The Chirality of a Rotor in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-chirality-of-a-rotor-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A rotor is one element $\tilde U_{\mathrm{lor}}=\tilde U\tilde H$ and it carries both chiralities, as the two actions $\rho=\tilde U\tilde H$ and $\bar\rho=\tilde U\tilde H^{-1}$. The two agree on the rotation $\tilde U$ and differ on the boost $\tilde H$, so **chirality is a function of the boost** and spin is a function of the rotation; the two halves are inequivalent because the boost is, and the map between them is antilinear.

## The Load-Bearing Ideas

### 1. One rotor, two actions, one polar decomposition

The two chiral actions on the spinor module are $\rho(\tilde U_{\mathrm{lor}})=\mathsf M_2(\tilde U_{\mathrm{lor}})$ and $\bar\rho(\tilde U_{\mathrm{lor}})=\mathsf M_2(\tilde U_{\mathrm{lor}})^{-\dagger}$, the defining representation and its Hermitian dual. Both are representations, because inverse and adjoint each reverse the order and the two reversals cancel. In polar form they are $\tilde U\tilde H$ and $\tilde U\tilde H^{-1}$: the same rotation and reciprocal stretches. That is one line of algebra and it decides the whole question, since a rotation cannot be told from a boost by any scalar invariant of the rotor.

### 2. The two agree exactly on the rotations

For unitary $\tilde U$ one has $\tilde U^{-\dagger}=\tilde U$, so the two actions are the *same matrix*, not merely equivalent. The kernel of the comparison map $\bar\rho^{-1}\rho=\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}^{*}$ is exactly $\mathrm{SU}(2)$, and the relative operator is the Hermitian square of the rotor, twice its boost in its own frame, with the rotation cancelled. So: no invariant of the compact group can distinguish the two chiralities, and chirality is invisible to spin.

### 3. The character is the wrong instrument

$\operatorname{tr}\rho=\operatorname{tr}\mathsf M_2(\tilde U_{\mathrm{lor}})$ and $\operatorname{tr}\bar\rho$ is its conjugate, and for a rotor of angle $\theta$ and rapidity $\eta$ about one axis the imaginary part is $-2\sinh\frac{\eta}{2}\sin\frac{\theta}{2}$ — zero for a pure rotation *and for a pure boost*. A test by the trace concludes that a boost has no chirality, which is false; it only shows that a real character cannot separate a representation from its conjugate. The invariant is the pair of matrices, and at $\eta=0.9$ it differs by $1.316$ in Frobenius norm while the trace says nothing.

### 4. One element is not a group

For a single boost the equation $\tilde M\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm{lor}}^{-\dagger}\tilde M$ has a four-real-dimensional solution space, because the two have the same spectrum and the Sylvester equation degenerates. A test on one rotor therefore reports a spurious equivalence; the inequivalence is a property of the group, with zero solutions for six generic rotors and the scalars for $\mathrm{SU}(2)$.

### 5. The map between the halves is antilinear

$\varepsilon=-\vec e_y$, a real unit vector with matrix $i\sigma_2$, satisfies $\varepsilon\overline{\mathsf M_2(\tilde U_{\mathrm{lor}})}\varepsilon^{-1}=\mathsf M_2(\tilde U_{\mathrm{lor}})^{-\dagger}$, so $j(\tilde X)=\varepsilon\overline{\tilde X}$ is a quaternionic structure: $j^{2}=-1$, $j\rho j^{-1}=\bar\rho$, and $j$ commutes with the chirality grading and preserves each ideal. The two chiralities are therefore **conjugate, not contragredient**: the dual of the spinor module is itself, which is why the second chirality is not the second slot.

### 6. Two pairings, and the mass

$\tilde X^{T}\varepsilon\tilde Y$ is complex bilinear and invariant under the vector-like action $(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}})$; $\tilde X^{\dagger}\tilde Y$ is Hermitian and invariant under the chiral action $(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}}^{-\dagger})$ identically. The first is the pairing the $N$ norm supplies, the second **is the mass**, and the passage between them is the star, that is the boost. The Lorentz group preserves chirality; only the mass mixes the halves.

### 7. The wall, restated as a factorization

A left multiplication acts by one element on both chiral ideals, since the ideals are isomorphic left modules (a right multiplication by a perpendicular unit vector exchanges them and commutes with every left multiplication). So the chiral action $T$ is a left multiplication exactly when the rotor is a rotation, and in general

$$
T(\tilde U_{\mathrm{lor}})=L_{\tilde U\cosh\tilde h}+\bigl(\tilde U\sinh\tilde h\bigr)\Gamma ,
\qquad \tilde H=e^{\tilde h},
$$

a multiplication carrying the **cosh** of the boost plus a grading term carrying the **sinh**. A rotation has $\tilde h=0$ and the chiral action is a multiplication; a boost has $\tilde h\neq0$ and the part of the rotor no multiplication reaches is exactly the part that carries chirality. The distance to the nearest left multiplication is zero on $\mathrm{SU}(2)$ and $4\sinh(\eta/2)$ for a boost.

### 8. What is unchanged

The chirality operator is still $-iR_{\vec e_z}$, a pure right multiplier commuting with every left multiplication; the two halves are still its eigenspaces; the mass is still the coupling of the two; and **no left-acting group can be chiral**, because a left multiplication applies one element to both halves. The wall is now a factorization rather than a prohibition, and the obstacle is identified: the twist lives in the Hermitian factor, which is a property of the rotor and not an algebra element acting on one side.

## Five-Sentence Summary

1. A rotor acts on the spinor module in two ways, $\rho=\tilde U\tilde H$ and $\bar\rho=\tilde U\tilde H^{-1}$, and these are the two chiralities: the same rotation and reciprocal stretches.
2. The two agree exactly on $\mathrm{SU}(2)$, so chirality is invisible to spin, and they differ exactly by the Hermitian factor, so chirality is a function of the boost.
3. The map between them is antilinear, $j^{2}=-1$ with $j\rho j^{-1}=\bar\rho$, so the two halves are conjugate rather than contragredient, and the two invariant pairings — $\varepsilon$ and the Hermitian one — belong to the two readings, the second being the mass.
4. A left multiplication acts alike on both chiral ideals, so the chiral action is a multiplication only for rotations and in general factorizes into a multiplication carrying the cosh of the boost plus a grading term carrying the sinh.
5. The wall survives unchanged and is now sharper — no left-acting group can be chiral, because the twist that distinguishes the halves is the Hermitian factor of the rotor and not an element of the algebra acting on one side.

## One-Sentence Version

The rotor carries the chirality in its Hermitian factor and the spin in its unitary factor, the two chiral actions being $UH$ and $UH^{-1}$ on the same rotation, which is why the chiral action is a left multiplication exactly for rotations and why a one-sided action can never be chiral.

## What This Simplification Omits

- The proofs of the polar form, of the intertwining identity and of the factorization, the full verification table with its seventeen rows, the summary of notation and the further reading.

Kept: both chiral actions and the proof that they are representations; the polar form with its two corollaries; the exact equality on $\mathrm{SU}(2)$; the relative operator as the Hermitian square; the character and its failure on a pure boost; the Sylvester degeneracy of a single element and the group nullities; the antilinear intertwiner with its three properties; the distinction between conjugate and contragredient; the two pairings and the mass; the isomorphism of the chiral ideals with the exchange by a perpendicular unit vector; the proposition that the chiral action is a multiplication exactly on the rotations; the cosh/sinh factorization with the distance $4\sinh(\eta/2)$; and the statement of the wall with its gauge consequence.
