# __Chirality Is a Function of the Boost in $M_2(\mathbb{C})$__

## Introduction

**The question.** A rotor of the Lorentz group is a matrix $A\in\mathrm{SL}(2,\mathbb{C})$. It carries two inequivalent two-dimensional representations, the two chiralities. Which part of $A$ do the two representations disagree about, and which part do they agree on?

**The answer.** With the polar decomposition $A=UH$,

$$
\rho(A)=UH,
\qquad
\bar\rho(A)=(A^{\dagger})^{-1}=UH^{-1}.
$$

**The same rotation, opposite stretches.** The two chiral actions coincide exactly on the unitary $U$, that is on the rotations, and differ exactly by the Hermitian factor $H$, that is by the boost. So chirality is a function of the boost, and spin is a function of the rotation; the polar decomposition is the line along which the two chiralities separate.

**Why it is the same statement.** This is the matrix reading of [Chirality Is a Function of the Boost](chirality-is-a-function-of-the-boost.html). The statements are the same statements and only the writing is new: the rotor, the two actions, the antilinear intertwiner, and the factorization of the chiral action into a multiplication plus a grading.

**What the article does not claim.** It does not claim that a boost changes the chirality of a state: the two actions are block diagonal, so the Lorentz group preserves chirality, and what mixes the two blocks is the mass. It does not claim that a left multiplication can be chiral: it acts by one matrix on both ideals. And it does not claim that the two chiralities are the two columns of the matrix: the defining module is self-dual, so the two columns carry the same representation.

**Conventions.** $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$, so $\vec e_k\mapsto-i\sigma_k$; the axis is $\vec e_z$, the projectors are $P=\tfrac12(\mathrm I_2+\sigma_3)=\mathrm{diag}(1,0)$ and $P_\perp=\mathrm I_2-P$; $A\in\mathrm{SL}(2,\mathbb{C})$ has $\det A=1$; $A^{\dagger}=\overline{A}^{\,T}$; and $E=i\sigma_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ is real, unitary, antisymmetric and squares to $-\mathrm I_2$.

**Boundaries.** The two chiralities as the two fundamental representations are [The Spinor Representation of the Lorentz Group in Biquaternionic Form](../articles_physics/the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.html); the ideals and the exchange are [The Three Levels of the Spin-Half Carrier in $M_2(\mathbb{C})$](the-three-levels-of-the-spin-half-carrier-in-m2c.html); the decomposition itself is [The Polar Decomposition from the Two Halves at $n=2$](the-polar-decomposition-from-the-two-halves-at-n-2.html).

## The Two Actions

**Definition.** For $A\in\mathrm{SL}(2,\mathbb{C})$ the two chiral actions on $\mathbb{C}^2$ are

$$
\rho(A)=A,
\qquad
\bar\rho(A)=A^{-\dagger}:=(A^{\dagger})^{-1}.
$$

Both are homomorphisms, because inverse and adjoint each reverse the order and the two reversals cancel: $(A_1A_2)^{-\dagger}=A_1^{-\dagger}A_2^{-\dagger}$.

**Proposition (the polar form).** Let $A=UH$ with $U^{\dagger}=U^{-1}$ and $H=H^{\dagger}>0$. Then

$$
\rho(A)=UH,
\qquad
\bar\rho(A)=UH^{-1}.
$$

*Proof.* $A^{-\dagger}=((UH)^{\dagger})^{-1}=(HU^{-1})^{-1}=UH^{-1}$. ∎

**Corollary (equality).** $\rho(A)=\bar\rho(A)$ if and only if $H=\mathrm I_2$, that is if and only if $A$ is unitary, that is if and only if $A$ is a rotation.

**Corollary (the relative operator).** $\bar\rho(A)^{-1}\rho(A)=AA^{\dagger}=UH^{2}U^{\dagger}$. The relative chiral action is the Hermitian square of the rotor in its own frame; its logarithm is twice the boost generator, and the rotation cancels.

**The two numbers.** For a rotation of angle $\theta$ and a boost of rapidity $\eta$ about the same axis,

$$
A=\exp\Bigl(-\frac{i\theta}{2}\sigma_3\Bigr)\exp\Bigl(\frac{\eta}{2}\sigma_3\Bigr),
\qquad
\rho(A)=\mathrm{diag}\bigl(e^{\frac{\eta}{2}-\frac{i\theta}{2}},e^{-\frac{\eta}{2}+\frac{i\theta}{2}}\bigr),
\qquad
\bar\rho(A)=\mathrm{diag}\bigl(e^{-\frac{\eta}{2}-\frac{i\theta}{2}},e^{\frac{\eta}{2}+\frac{i\theta}{2}}\bigr).
$$

The two diagonal matrices carry the same phases and opposite moduli. That is the whole of the article in one display.

## Rotations Are Chirality-Blind

**Proposition.** For $U^{\dagger}=U^{-1}$ the two actions are the same matrix, because $(U^{-1})^{\dagger}=U$.

**The kernel.** The comparison map $A\mapsto\bar\rho(A)^{-1}\rho(A)=AA^{\dagger}$ is the identity exactly on $\mathrm{SU}(2)$. So no invariant of the compact group distinguishes the two chiralities, and a rotation cannot see them. Chirality is invisible to spin.

**The character is the wrong instrument.** $\operatorname{tr}\rho(A)=\operatorname{tr}A$ and $\operatorname{tr}\bar\rho(A)=\overline{\operatorname{tr}A}$. For the rotor above,

$$
\operatorname{tr}A=2\cosh\Bigl(\frac{\eta-i\theta}{2}\Bigr),
\qquad
\operatorname{Im}\operatorname{tr}A=-2\sinh\frac{\eta}{2}\sin\frac{\theta}{2},
$$

which vanishes for a pure rotation *and for a pure boost*. A test by the trace therefore misses the chirality of a pure boost, although the two matrices differ by $1.316$ in Frobenius norm at $\eta=0.9$. The invariant is the pair of matrices, not its trace.

**One matrix is not a group.** For a single boost the equation $MA=MA^{-\dagger}$ has a four-real-dimensional solution space, since the spectra of $A$ and $A^{-\dagger}$ coincide and the Sylvester equation degenerates. The inequivalence is a property of the group and is tested on a generating set: the solution space is zero for six generic rotors and two-dimensional (the scalars) for $\mathrm{SU}(2)$.

## The Antilinear Intertwiner

**Proposition.** For every $A\in\mathrm{SL}(2,\mathbb{C})$,

$$
E\,\overline{A}\,E^{-1}=A^{-\dagger}.
$$

*Proof.* $\det A=1$ gives $A^{T}EA=E$, and $\overline{A}^{\,T}=A^{\dagger}$; conjugating the first identity gives the second. ∎

**Proposition (the quaternionic structure).** Put $J(X)=E\overline{X}$. Then

$$
J^{2}=-\mathrm I_2,
\qquad
J\rho(A)J^{-1}=\bar\rho(A),
\qquad
J\Gamma J^{-1}=\Gamma ,
$$

where $\Gamma=\mathrm{diag}(1,-1)$ is the chirality grading of the pair.

*Proof.* $J^{2}(X)=E\overline{E\overline{X}}=E\overline{E}X=-X$, because $E$ is real and $E^{2}=-\mathrm I_2$. For the second, $J\rho(A)J^{-1}(X)=E\overline{A\,\overline{E X}}=E\overline{A}EX=A^{-\dagger}X$. The third: $E$ is diagonal up to the exchange, and $J$ maps each ideal into itself: $J(P)=-i\sigma_1P$. ∎

**Corollary (conjugate, not contragredient).** The dual of $\mathbb{C}^2$ is $\mathbb{C}^2$ itself, because $E$ is an invariant form; that is why the two columns of a matrix carry the same representation. The second chirality is not the second column. It is the complex conjugate, and the map is antilinear.

**Remark (two pairings).** $X^{T}EY$ is invariant under $(A,A)$; $X^{\dagger}Y$ is invariant under $(A,A^{-\dagger})$ identically. The first is the bilinear reading of the bispinor and the second is the mass. The passage between them is the dagger, that is the Hermitian factor, that is the boost.

## What a Left Multiplication Can Do

**Proposition.** A left multiplication $X\mapsto aX$ acts on the ideal $M_2P$ and on the ideal $M_2P_\perp$ by the *same* matrix $a$. The right multiplication by $E$ exchanges the two ideals and commutes with every left multiplication, so the two ideals are isomorphic left modules.

**Proposition (the chiral action is a multiplication exactly on the rotations).** Define

$$
T(A)(X_++X_-)=AX_++A^{-\dagger}X_- .
$$

Then $T(A)$ is a left multiplication if and only if $A=A^{-\dagger}$, that is if and only if $A$ is unitary.

*Proof.* A left multiplication acts by $a$ on both ideals, while $T(A)$ acts by $A$ and by $A^{-\dagger}$. ∎

**Proposition (the factorization).**

$$
T(A)=L_{\frac12(A+A^{-\dagger})}+\tfrac12(A-A^{-\dagger})\Gamma
=L_{U\cosh h}+(U\sinh h)\Gamma ,
\qquad H=e^{h}.
$$

*Proof.* On $M_2P$ the sum is $\tfrac12(A+A^{-\dagger})+\tfrac12(A-A^{-\dagger})=A$; on $M_2P_\perp$ it is $\tfrac12(A+A^{-\dagger})-\tfrac12(A-A^{-\dagger})=A^{-\dagger}$. ∎

**Corollary.** The multiplication carries the $\cosh$ of the boost and the grading term the $\sinh$. A rotation has $h=0$, the sinh term vanishes, and the chiral action *is* a multiplication. A boost has $h\neq0$, and the part of the rotor that no multiplication reaches is exactly the part that carries chirality. The wall and the theorem are this one factorization read in two directions, and the distance from $T(A)$ to the nearest left multiplication is $4\sinh(\eta/2)$ for a boost of rapidity $\eta$ in the Hilbert–Schmidt normalization of §*Verification*.

## Verification

| check | quantity | value |
| --- | --- | --- |
| the projectors | $P^{2}-P$, $P_\perp^{2}-P_\perp$ | $0$ |
| the grading | $\Gamma P-P$, $\Gamma P_\perp+P_\perp$ | $0$ |
| the polar form | $\lVert A-UH\rVert$ | $0$ |
| the second action | $\lVert A^{-\dagger}-UH^{-1}\rVert$ | $2.5\times10^{-16}$ |
| the relative operator | $\lVert\bar\rho^{-1}\rho-AA^{\dagger}\rVert$ | $0$ |
| equality on a rotation | $\lVert\rho-\bar\rho\rVert$ at $\theta=1$ | $1.8\times10^{-16}$ |
| difference on a boost | $\lVert\rho-\bar\rho\rVert$ at $\eta=0.9$ | $1.316$ |
| the intertwiner | $\lVert E\overline{A}E^{-1}-A^{-\dagger}\rVert$, $200$ rotors | $1.3\times10^{-14}$ |
| the quaternionic structure | $\lVert J^{2}+\mathrm I\rVert$ | $0$ |
| $J$ preserves each ideal | $J(P)+i\sigma_1P$ | $0$ |
| $J$ and the grading | $\lVert J\Gamma J^{-1}-\Gamma\rVert$ | $0$ |
| $J$ intertwines the pair | $\lVert J\rho J^{-1}-\bar\rho\rVert$, $300$ rotors | $9\times10^{-15}$ |
| complex intertwiners, the group | real nullity of $MA=MA^{-\dagger}$, six rotors | $0$ |
| complex intertwiners, $\mathrm{SU}(2)$ | the same, four rotations, random axes | $2$ (the scalars) |
| the factorization | $\lVert T-L_{\frac12(A+A^{-\dagger})}-\tfrac12(A-A^{-\dagger})\Gamma\rVert$ | $3.5\times10^{-16}$ |
| distance to a left multiplication | $\theta=1$; $\eta=0.5$; $\eta=0.9$; $\eta=1.5$ | $0$; $1.010$; $1.861$; $3.289$ |
| the Hermitian pairing | $\lVert A^{\dagger}A^{-\dagger}-\mathrm I\rVert$ | $1.8\times10^{-15}$ |
| the bilinear pairing | $\lVert A^{T}EA-E\rVert$ | $3.5\times10^{-15}$ |
| the imaginary trace | $\operatorname{Im}\operatorname{tr}A$ against $-2\sinh\frac{\eta}{2}\sin\frac{\theta}{2}$ | $-0.446$ against $-0.446$ |

## Summary

The rotor $A\in\mathrm{SL}(2,\mathbb{C})$ acts on $\mathbb{C}^2$ in two ways, $\rho(A)=A$ and $\bar\rho(A)=A^{-\dagger}$, and these are the two chiralities. With $A=UH$ the two are $UH$ and $UH^{-1}$: the same rotation and opposite stretches. They coincide exactly on $\mathrm{SU}(2)$ and differ exactly by the Hermitian factor, and the relative operator is $AA^{\dagger}$, the Hermitian square.

The map between them is antilinear, $J(X)=E\overline{X}$ with $E=i\sigma_2$, and it satisfies $J^{2}=-1$ and $J\rho J^{-1}=\bar\rho$. The two chiralities are conjugate rather than contragredient, since the dual of $\mathbb{C}^2$ is itself. The two invariant pairings make the same distinction: $X^{T}EY$ is invariant under the vector-like action and $X^{\dagger}Y$ under the chiral one, and the passage between them is the dagger, that is the boost.

A left multiplication acts by one matrix on both ideals, so the chiral action is a multiplication exactly when the rotor is a rotation; in general it factorizes as a multiplication carrying the cosh of the boost plus a grading term carrying the sinh. That factorization is at once the wall — no one-sided action can be chiral — and the theorem — chirality is the part of the rotor that no multiplication reaches. The gauge conclusion is untouched: a left-acting group cannot be chiral.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A$, $U$, $H$ | the rotor, its unitary factor and its Hermitian factor, $A=UH$ |
| $A^{-\dagger}$ | $(A^{\dagger})^{-1}$ |
| $\rho$, $\bar\rho$ | the two chiral actions, $A$ and $A^{-\dagger}$ |
| $P$, $P_\perp$ | $\mathrm{diag}(1,0)$ and $\mathrm{diag}(0,1)$, the two chiral ideals $M_2P$ and $M_2P_\perp$ |
| $\Gamma$ | $\mathrm{diag}(1,-1)$, the chirality grading |
| $E$ | $i\sigma_2$, real, unitary, antisymmetric, $E^{2}=-\mathrm I_2$ |
| $J$ | the quaternionic structure $X\mapsto E\overline{X}$ |
| $T(A)$ | the chiral action $X_+\mapsto AX_+$, $X_-\mapsto A^{-\dagger}X_-$ |
| $h$ | the boost generator, $H=e^{h}$ |

## Further Reading

- [Chirality Is a Function of the Boost](chirality-is-a-function-of-the-boost.html), the same theorem in the algebra without a display.
- [The Spinor Representation of the Lorentz Group in Biquaternionic Form](../articles_physics/the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.html), for the two chiralities and their inequivalence.
- [The Three Levels of the Spin-Half Carrier in $M_2(\mathbb{C})$](the-three-levels-of-the-spin-half-carrier-in-m2c.html), for the plane, the ideal, the bispinor space and the exchange by a perpendicular axis.
- [The Polar Decomposition from the Two Halves at $n=2$](the-polar-decomposition-from-the-two-halves-at-n-2.html), for the decomposition and its two factors.
- [The Spin-Half Biquaternion Space and N Norm Regularity in $M_2(\mathbb{C})$](the-spin-half-biquaternion-space-and-n-norm-regularity-in-m2c.html), for the pairing of the two ideals and the determinant.
