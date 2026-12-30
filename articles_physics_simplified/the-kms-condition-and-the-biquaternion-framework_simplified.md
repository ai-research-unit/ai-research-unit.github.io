# __The KMS Condition and the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-kms-condition-and-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The KMS condition (named after Kubo, Martin and Schwinger) — that the correlation functions of a thermal state extend analytically into a strip of width $\beta=\frac{1}{2\pi T}$ in the complex time plane and satisfy a boundary relation that exchanges the two operators and reverses the time argument — has imaginary time built into it, and the material sector $\mathbb{B}_{\Phi}$ of the biquaternion algebra has imaginary time intrinsically, its time coordinate being $i t'$ by construction, so the condition acquires a natural algebraic home there: the shift $t'\to t'+i\beta$ is a shift along a direction the algebra already supplies, and the modular Hamiltonian that generates it is a Hermitian element, hence lies in the informational sector $\mathbb{B}_{\Psi}$.

## The Load-Bearing Ideas

### 1. Statement of the condition

For a quantum system at inverse temperature $\beta=\frac{1}{2\pi T}$ ($T$ the temperature), a state $\omega_\beta$ (a positive linear functional, $\omega_\beta(e_t)=1$, with $e_t$ the algebra's unit) and time translations $\alpha_{t'}$ (the Heisenberg evolution, with $t'=r'_t$), the thermal correlation function is

$$
F_{AB}(t')=\omega_\beta\bigl(A\,\alpha_{t'}(B)\bigr),
$$

complex-valued even when the operators $A,B$ lie in the algebra, because $\omega_\beta$ is a complex-valued functional. The condition has two clauses:

1. $F_{AB}(t')$ extends analytically from the real axis to the strip $0<\mathrm{Im}(t')<\beta$ and is continuous on its closure.
2. On the boundary of the strip,

$$
F_{AB}(t'+i\beta)=F_{BA}(-t'),
$$

the value at imaginary time $t'+i\beta$ equalling the reversed pair's correlation function at the reversed time. $\beta$ is the width of the strip, and the relation is periodicity in imaginary time accompanied by operator exchange and time reversal.

It characterizes, not merely describes: under suitable technical conditions, a state satisfying it at inverse temperature $\beta$ *is* the thermal state at that temperature — the Haag–Hugenholtz–Winnink theorem (1967), which makes the condition the correct abstract formulation of the zeroth law, playing the role for thermal physics that the vacuum state plays in zero-temperature QFT.

### 2. Bosons and fermions: the same boundary relation, different time-ordered functions

The boundary relation is identical in both cases, $F_{AB}(t'+i\beta)=F_{BA}(-t')$. What differs is the time-ordered correlation function: the fermionic exchange carries an additional minus sign, making the time-ordered fermionic function antiperiodic in imaginary time with period $\beta$ (equivalent periodic with period $2\beta$ without operator exchange). That is the origin of the two Matsubara families: bosonic Fourier modes $2\pi n/\beta$, fermionic $(2n+1)\pi/\beta$. It follows from the spin–statistics theorem — integer-spin fields periodic, half-integer-spin antiperiodic — the sign being the reflection of the field's spin structure.

The imaginary-time (Matsubara) formalism follows from the condition: analyticity in the strip makes the imaginary-time Fourier transform discrete, and the partition function becomes a functional integral over fields on a Euclidean spacetime whose imaginary time is compactified on a circle of circumference $\beta$. The shift is not a coordinate change or a Wick rotation; it is the boundary condition at the edge of the strip — without imaginary time there is no KMS condition.

### 3. The material sector's intrinsic imaginary time

The material sector is the four-dimensional real subspace

$$
\tilde R_{\Phi}=i t'\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z,\qquad t',r_x,r_y,r_z\in\mathbb{R},
$$

the first coefficient imaginary, the three others real — and in the physical identification $t'$ is the material time and $r'_t=t'$ its length. The imaginary character is intrinsic: not introduced by analytic continuation, not the result of a Wick rotation, but the algebraic structure of the subspace, the time coordinate multiplying the algebra's fundamental scalar $i$. The d'Alembertian

$$
\Box_{\Phi}=-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}+\Delta_{\Phi}
$$

is the ordinary Lorentzian wave operator: the same form as standard relativistic physics, with imaginary time now an algebraic feature rather than a computational device.

### 4. The structural fit, in three parts

First, the imaginary time is intrinsic: the shift $t'\to t'+i\beta$ moves the real parameter off the real axis, and the imaginary direction it moves along is spanned by $i t'$ of $\mathbb{B}_{\Phi}$, while the real part of the complexified time is spanned by the coefficient $h_t$ of $\mathbb{B}_{\Psi}$ — so the complexified time direction of KMS analyticity is the sum of the two sectors' time directions.

Second, that direction has a natural algebraic realization:

$$
\mathbb{B}_{\Phi}\oplus i\,\mathbb{B}_{\Phi}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}=\mathbb{B},
$$

a specific two-dimensional complex subspace of the full algebra spanned by $i t'$ and $h_t$ — the KMS condition, requiring analyticity in this direction, has a natural home.

Third, the modular Hamiltonian lives in $\mathbb{B}_{\Psi}$: $H_{\mathrm{modular}}=-\log\mathcal{M}_{\mathrm{mod}}$ ($\mathcal{M}_{\mathrm{mod}}$ the modular operator), which in finite dimension is $\rho$ the density matrix and $H_{\mathrm{modular}}=-\log\rho$ — a positive Hermitian element, so a Hermitian element of the algebra, lying in $\mathbb{B}_{\Psi}$. This is an algebraic fact, not an interpretation; the interpretive content is that temperature, modular evolution and the imaginary-time shift are all encoded in $\mathbb{B}_{\Psi}$-valued operators acting on $\mathbb{B}_{\Phi}$-valued fields.

### 5. Two thermal routes: with the rotation and without it

The standard route continues the real time, $\tau=i t'$ with $t'=-i\tau$: the coefficient $i t'$ becomes real $\tau$, the metric becomes Euclidean, and the wave biquaternion is read on the real scalar axis where its biquaternion norm is definite — correct, and what the literature does. The alternative route needs no rotation, because the imaginary direction is already in the material sector: the wave biquaternion stays as the material element

$$
\tilde P_{\Phi,E}=i\omega_n e_t+\vec p\in\mathbb{B}_{\Phi},
$$

and its positivity is carried by the Hermitian form, $\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}=\omega_n^{2}+\vec p^{2}=k_{\mathrm{eu}}^{2}\ge0$ (a real scalar by construction), whereas the biquaternion norm $\langle\tilde P_{\Phi,E}\rangle_{\natural}=-\omega_n^{2}+\vec p^{2}$ is indefinite and cannot serve. The two routes agree by the identity

$$
\langle i\omega_n e_t+\vec p,\,i\omega_n e_t+\vec p\rangle_{*}=\langle -\omega_n e_t+\vec p\rangle_{\natural},
$$

so they give the same propagator and the same frequencies. The positivity is not an extra assumption: it is the central-root case of the Bochner theorem for the biquaternion transform — the kernel $\exp(i\theta_{\mathrm{mat}})$ is the exponential of the central root $\rho=i$, which is anti-self-adjoint ($\rho^{*}=-\rho$) and degenerate, anti-self-adjointness being exactly the criterion under which the theorem holds; the angle $\theta_{\mathrm{mat}}=\omega_n\tau$ is real because $\omega_n=2\pi n/\mathcal{B}$ (the Matsubara frequency) and $\tau$ are real.

### 6. The fermionic case needs a grading the algebra does not have

In the standard treatment the antiperiodicity of the time-ordered fermionic functions follows from the spin–statistics theorem and is tied to the field's spin structure. In the framework, fermions are spinors lying in the fundamental module (a two-dimensional complex representation), and the operator $(-1)^F$ (fermion number mod 2) lives on a Fock space, which the algebra does not provide. Reading the fermionic KMS condition would need an additional $\mathbb{Z}/2$ grading — a split into even and odd parts with anticommuting fermionic operators — which is not automatically present and would have to be specified; whether the antiperiodicity then reads as a statement about the spinor module is a direction for future work, not a result of this article.

## What Is Established and What Is Interpretation

Established (physics): the KMS condition as the correct abstract characterization of thermal equilibrium; its analytic strip structure of width $\beta$; its equivalence to the Gibbs formula (Haag–Hugenholtz–Winnink); its satisfaction by both statistics with the same boundary relation; its role as the origin of the imaginary-time formalism.

Established (algebra): the material sector and its intrinsic $i t'$; the complexification $\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}=\mathbb{B}$; $H_{\mathrm{modular}}=-\log\rho$ as a Hermitian element hence in $\mathbb{B}_{\Psi}$; the identity between the Hermitian form at a material element and the biquaternion norm at the rotated one, whence the two routes agree.

Interpretation: that the KMS condition acquires a natural algebraic interpretation in the material sector because imaginary time is intrinsic and the modular Hamiltonian lies in $\mathbb{B}_{\Psi}$; that this structurally connects the two sectors through the thermal structure; that the fermionic antiperiodicity would relate to a $\mathbb{Z}/2$ grading, if introduced.

Open: whether the reformulation leads to new results; how the fermionic twist and the grading should be defined; whether the connection to the informational sector goes beyond the algebraic fact of the modular Hamiltonian's location.

## What the Article Does Not Claim

- It does not claim new physics: the KMS condition, its analytic structure, its equivalence to the Gibbs formula and its role for Matsubara frequencies are recalled as established, not derived.
- It does not claim the fermionic twist is achieved: a $\mathbb{Z}/2$ grading is not automatically present in the algebra and would need to be specified.
- It does not claim the two sectors are unified by the thermal structure: it claims the complexified time direction is their sum and that the modular Hamiltonian lies in $\mathbb{B}_{\Psi}$, and labels the wider reading interpretation.
- It does not claim the material route replaces the rotation: the two agree by an identity, and the open question is the material route's *reach* where the rotation fails — real-time and transport cases, where the Euclidean weight that makes the rotated integral converge is unavailable.

## Five-Sentence Summary

1. The KMS condition states that thermal correlation functions extend analytically into a strip of width $\beta$ in complex time and obey $F_{AB}(t'+i\beta)=F_{BA}(-t')$, characterizing thermal equilibrium by the Haag–Hugenholtz–Winnink theorem.
2. Both statistics share that boundary relation, differing only in the time-ordered functions — fermionic antiperiodicity and thence the two Matsubara families.
3. The material sector's time coordinate $i t'$ is imaginary by construction, so the KMS shift runs along a direction the algebra already supplies, and $\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}=\mathbb{B}$ realizes the complexified time direction.
4. The modular Hamiltonian $-\log\rho$ is Hermitian and hence lies in $\mathbb{B}_{\Psi}$, an algebraic fact; the interpretive reading connects temperature, modular evolution and the shift to that sector.
5. The imaginary-time bookkeeping of the downstream thermal formalism can stay in $\mathbb{B}_{\Phi}$ using the Hermitian form, agreeing with the Wick-rotated route by an identity; the state itself is an informational-sector object, since $\mathbb{B}_{\Phi}$ has no positive cone, while the fermionic case awaits a $\mathbb{Z}/2$ grading.

## One-Sentence Version

The KMS condition is intrinsically an imaginary-time statement, and the biquaternion algebra supplies imaginary time intrinsically in its material sector — with the modular Hamiltonian sitting in the informational sector — so the condition's analytic strip and its shift by $\beta$ are realized structurally rather than by a Wick rotation.

## What This Simplification Omits

- The introduction's organization and conventions, the derivation of Matsubara frequencies in detail, the future-work list, and the summary, notation table and further reading.

Kept: the two-clause statement with its characterizing theorem; the boson/fermion distinction; the origin of the imaginary-time formalism; the material sector's $i t'$ and d'Alembertian; all three parts of the structural fit including the two boxed identities; both thermal routes with the positivity argument; the fermionic grading caveat; and the established/interpretation/open ledger.

**Boundary.** $\mathbb{B}_{\Phi}$ has no positive cone: its norm is indefinite of signature $(3,1)$, so there is no density matrix, no Gibbs state and no entropy on the material sector. The state $\omega_\beta$ is a positive functional on the algebra, i.e. an informational-sector object; the material sector supplies the imaginary-time direction and the d'Alembertian, not the state.
