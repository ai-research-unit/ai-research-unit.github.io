# __Worked Case: The State, Purity and the Null Pure-State Four-Vector__

## Introduction

This is the first worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects rather than as a change of notation. The pair is the state of the Bloch ball and its material counterpart:

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr)\in\mathbb{B}_\Psi,
\qquad
-i\tilde{Ϛ}_\Psi=\tfrac12\bigl(-ie_t+\vec s_\Psi\bigr)\in\mathbb{B}_\Phi,
\qquad
r=\lvert\vec s_\Psi\rvert\le1 .
$$

The informational side is the density matrix, its spectrum, its Born weights and its purity. The material side is a four-vector, its interval and its causal type. The case shows that the two are not two calculations of the same datum with different names: the **Hermitian form** performs the normalisation and the **quaternionic norm** performs the mixedness and causality; the zero set of the latter is the pure-state boundary and the light cone at once.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The material counterpart of an informational element is $-i\tilde{Ϛ}_\Psi$. That representative is past-pointing for the state, and its opposite $+i\tilde{Ϛ}_\Psi$ is the future-pointing representative; we use both signs below and name which one is in use. The state, the Born weight, the purity and the velocity state are those of *States, Observables and the Born Weight*; the four-vector notation is that of *Norm and Pairing Conventions*.

## The Pair and Its Two Forms

**The state.** A state of the sector is

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),
\qquad
\vec s_\Psi=s_x\vec e_x+s_y\vec e_y+s_z\vec e_z,
\qquad
2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\bigr)=1 .
$$

The positivity of the state is the inequality $r\le1$. Its spectrum is

$$
\tilde{Ϛ}_\Psi=\frac{1+r}{2}\,\tilde\Pi_{\mathrm{id},++}(\vec u_s)
+\frac{1-r}{2}\,\tilde\Pi_{\mathrm{id},--}(\vec u_s),
\qquad
\eta_\pm=\frac12(1\pm r),
\qquad
r=\lvert\vec s_\Psi\rvert,
$$

with $\vec u_s=\vec s_\Psi/r$ when $r\ne0$, and the two eigenvalues sum to one. Positivity is $\eta_-\ge0$, which is $r\le1$.

**The material counterpart.** Multiplication by $-i$ gives the material four-vector

$$
-i\tilde{Ϛ}_\Psi=\tfrac12\bigl(-ie_t+\vec s_\Psi\bigr)
=i q'_t e_t+\vec Q_\Phi,
\qquad
q'_t=-\frac12,
\qquad
\vec Q_\Phi=\frac12\vec s_\Psi .
$$

It is in $\mathbb{B}_\Phi$ because multiplication by $i$ carries the Hermitian sector to the anti-Hermitian one. Its opposite $+i\tilde{Ϛ}_\Psi=\tfrac12(ie_t-\vec s_\Psi)$ has $q'_t=+\frac12$; the sign is the orientation, not a second definition of the switch. Reading the counterpart returns the state:

$$
i\bigl(-i\tilde{Ϛ}_\Psi\bigr)=\tilde{Ϛ}_\Psi .
$$

**The two forms do two different jobs.** For a Hermitian element $\tilde Q_\Psi=h_t e_t+i\vec h_\Psi$, the two invariants are

$$
H(\tilde Q_\Psi)=\mathrm{Sc}\bigl(\tilde Q_\Psi^{2}\bigr)=h_t^{2}+\lvert\vec h_\Psi\rvert^{2},
\qquad
N(\tilde Q_\Psi)=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}.
$$

On the state, $h_t=\tfrac12$ and $\vec h_\Psi=\tfrac12\vec s_\Psi$, so

$$
H(\tilde{Ϛ}_\Psi)=\tfrac14\bigl(1+r^{2}\bigr),
\qquad
N(\tilde{Ϛ}_\Psi)=\tfrac14\bigl(1-r^{2}\bigr).
$$

The definite Hermitian form supplies the trace half of positivity and the purity; the indefinite quaternionic norm supplies the determinant half of positivity, the mixedness and the zero-divisor locus. Positivity is the pair $2\,\mathrm{Sc}(\tilde Q_\Psi)\ge0$ and $N(\tilde Q_\Psi)\ge0$ — Sylvester's criterion in the matrix image — and on the state slice $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi)=1$ the first condition holds identically and the second is $N(\tilde{Ϛ}_\Psi)\ge0$, that is $r\le1$. The material counterpart reverses the quaternionic norm:

$$
N\bigl(-i\tilde{Ϛ}_\Psi\bigr)=-N\bigl(\tilde{Ϛ}_\Psi\bigr)
=-\tfrac14\bigl(1-r^{2}\bigr)=\tfrac14\bigl(r^{2}-1\bigr).
$$

Its quaternionic norm — the determinant in the matrix image — is therefore negative in the interior, zero on the boundary, and positive outside the ball where no state exists.

**The matrix image.** With $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2\bigl(\tilde{Ϛ}_\Psi\bigr)
=\frac12\bigl(I_2+\vec s_\Psi\cdot\boldsymbol\sigma\bigr)
=\begin{pmatrix}
\tfrac12(1+s_z) & \tfrac12(s_x-is_y)\\[2pt]
\tfrac12(s_x+is_y) & \tfrac12(1-s_z)
\end{pmatrix},
$$

which is a positive density matrix. Its trace is $1$, its determinant is

$$
\det\mathsf M_2\bigl(\tilde{Ϛ}_\Psi\bigr)=N\bigl(\tilde{Ϛ}_\Psi\bigr)=\tfrac14\bigl(1-r^{2}\bigr),
$$

and its eigenvalues are $\eta_\pm=\tfrac12(1\pm r)$. The matrix image of the material counterpart is anti-Hermitian,

$$
\mathsf M_2\bigl(-i\tilde{Ϛ}_\Psi\bigr)=-i\,\mathsf M_2\bigl(\tilde{Ϛ}_\Psi\bigr)
=-\frac{i}{2}\bigl(I_2+\vec s_\Psi\cdot\boldsymbol\sigma\bigr),
$$

with trace $-i$ and determinant $-N(\tilde{Ϛ}_\Psi)=\tfrac14(r^{2}-1)$.

## The Material Side: Four-Vector, Interval and Causal Type

The material element $\tilde Q_\Phi=i q'_t e_t+\vec Q_\Phi$ has quaternionic norm

$$
N(\tilde Q_\Phi)=(i q'_t)^{2}+\lvert\vec Q_\Phi\rvert^{2}
=-(q'_t)^{2}+\lvert\vec Q_\Phi\rvert^{2}.
$$

For the state's counterpart, $q'_t=-\tfrac12$ and $\vec Q_\Phi=\tfrac12\vec s_\Psi$, so

$$
N\bigl(-i\tilde{Ϛ}_\Psi\bigr)
=\tfrac14\bigl(r^{2}-1\bigr).
$$

The sign classifies the four-vector and the value is its interval:

- for $r<1$, $N<0$: the counterpart is timelike;
- for $r=1$, $N=0$: the counterpart is null;
- for $r>1$, $N>0$: the counterpart is spacelike, but the corresponding $\tilde{Ϛ}_\Psi$ is not a positive state.

Because $q'_t=-\tfrac12<0$, the counterpart $-i\tilde{Ϛ}_\Psi$ is past-pointing in the interior and on the boundary. Its opposite $+i\tilde{Ϛ}_\Psi$ has $q'_t=+\tfrac12$ and is future-pointing. This is the sign convention of the correspondence: the material counterpart of an informational element is $-i\tilde{Ϛ}_\Psi$, and the future representative is its negative.

**The Lorentz invariant.** The quaternionic norm is multiplicative. For a norm-one Lorentz rotor $\tilde U$ (with $\tilde U\tilde U^{\natural}=e_t$), the congruence $\tilde Q_\Phi\mapsto\tilde U\tilde Q_\Phi\tilde U^{*}$ preserves $N$:

$$
N\bigl(\tilde U\tilde Q_\Phi\tilde U^{*}\bigr)
=N(\tilde U)\,N(\tilde Q_\Phi)\,N(\tilde U^{*})
=N(\tilde Q_\Phi),
\qquad
N(\tilde U)=1 .
$$

The causal type of the material counterpart is therefore Lorentz invariant: a timelike four-vector remains timelike, a null four-vector remains null. This is a genuine material calculation, and it uses the norm as the interval and not as a probability.

**The pure boundary is a null ray.** At $r=1$ write $\vec u=\vec s_\Psi$. The material counterpart is

$$
-i\tilde{Ϛ}_\Psi
=\tfrac12\bigl(-ie_t+\vec u\bigr)
=-\tilde{\mathcal L}_\Phi(\vec u),
\qquad
\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12\bigl(ie_t-\vec u\bigr),
\qquad
\lvert\vec u\rvert=1 .
$$

The element $\tilde{\mathcal L}_\Phi(\vec u)$ is future-pointing and null:

$$
N\bigl(\tilde{\mathcal L}_\Phi(\vec u)\bigr)
=\tfrac14\bigl(-1+\lvert\vec u\rvert^{2}\bigr)=0 .
$$

The two null elements $\pm\tilde{\mathcal L}_\Phi(\vec u)$ are the two orientations of the same null direction. The pure state selects the past-pointing one as its material counterpart and the future-pointing one as its opposite; both lie on the same N-null cone. This is the exact sense in which the boundary of the Bloch ball is the light cone.

## The Informational Side: Born Weights, Purity and Linear Entropy

**The Born weights.** For a measurement of spin along a unit direction $\vec u$, the two projectors are

$$
\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\tfrac12\bigl(e_t\pm i\vec u\bigr),
\qquad
\tilde\Pi_{\mathrm{id},\pm}^{2}=\tilde\Pi_{\mathrm{id},\pm},
\qquad
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},\pm}\bigr)=1 .
$$

Their Born weights in the state $\tilde{Ϛ}_\Psi$ are

$$
p_\pm(\vec u)
=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},\pm}(\vec u)\bigr)
=\frac12\bigl(1\pm\vec u\cdot\vec s_\Psi\bigr).
$$

They satisfy $p_+ + p_- =1$ and $p_\pm\ge0$ exactly when $r\le1$. When $\vec u=\vec u_s=\vec s_\Psi/r$, they are the two eigenvalues $\tfrac12(1\pm r)$; for an axis orthogonal to $\vec s_\Psi$, they are both $\tfrac12$.

**Purity.** The purity is twice the Hermitian norm of the state:

$$
P(\tilde{Ϛ}_\Psi)
=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi^{2}\bigr)
=2H(\tilde{Ϛ}_\Psi)
=\frac12\bigl(1+r^{2}\bigr)
=\operatorname{tr}\bigl(\mathsf M_2(\tilde{Ϛ}_\Psi)^{2}\bigr).
$$

It ranges from $\tfrac12$ at the maximally mixed state $r=0$ to $1$ on the pure-state sphere $r=1$.

**Linear entropy.** The mixedness is twice the quaternionic norm:

$$
S_{\mathrm{lin}}(\tilde{Ϛ}_\Psi)
=2N(\tilde{Ϛ}_\Psi)
=\frac12\bigl(1-r^{2}\bigr)
=1-P(\tilde{Ϛ}_\Psi).
$$

The two quantities are complementary because they are the two coefficients of the same quadratic, and both depend on the radius and on nothing else. The centre has $N=\tfrac14$, $S_{\mathrm{lin}}=\tfrac12$; the boundary has $N=0$, $S_{\mathrm{lin}}=0$.

**Pure states are zero divisors.** A pure state is an N-null element: $N(\tilde{Ϛ}_\Psi)=0$, so it has no inverse in the algebra. It is a rank-one idempotent, $\tilde{Ϛ}_\Psi=\tilde\Pi_{\mathrm{id},++}(\vec u)$, and it is a ray rather than a vector: the rank-one image forgets the central phase. A mixed state has $N>0$, is invertible, and is an interior point of the Bloch ball. This is the algebraic reason the pure-state boundary and the null cone are one locus: both are the zero set of the same quaternionic norm, read on opposite slices.

## Two Explicit States

**A mixed state.** Take $\vec s_\Psi=(0.3,0.4,0)$, so $r=\tfrac12$. The state and its material counterpart are

$$
\tilde{Ϛ}_\Psi=\tfrac12 e_t+0.15\,i\vec e_x+0.2\,i\vec e_y,
\qquad
-i\tilde{Ϛ}_\Psi=-\tfrac{i}{2}e_t+0.15\,\vec e_x+0.2\,\vec e_y .
$$

| quantity | value | check |
|---|---|---|
| $\tilde{Ϛ}_\Psi$ | $\tfrac12 e_t+0.15i\vec e_x+0.2i\vec e_y$ | $2\,\mathrm{Sc}=1$ |
| eigenvalues | $\tfrac34,\ \tfrac14$ | $\tfrac12(1\pm r)$ |
| $N(\tilde{Ϛ}_\Psi)$ | $\tfrac{3}{16}=0.1875$ | $\tfrac14(1-r^{2})$ |
| $P(\tilde{Ϛ}_\Psi)$ | $\tfrac{5}{8}=0.625$ | $\tfrac12(1+r^{2})$ |
| $S_{\mathrm{lin}}(\tilde{Ϛ}_\Psi)$ | $\tfrac{3}{8}=0.375$ | $2N=1-P$ |
| $N(-i\tilde{Ϛ}_\Psi)$ | $-\tfrac{3}{16}=-0.1875$ | $-N(\tilde{Ϛ}_\Psi)$, timelike past |
| $\mathsf M_2(\tilde{Ϛ}_\Psi)$ | $\begin{pmatrix}0.5&0.15-0.2i\\0.15+0.2i&0.5\end{pmatrix}$ | Hermitian, $\operatorname{tr}=1$, $\det=0.1875$ |
| $p_\pm(\vec u_s)$, $\vec u_s=(0.6,0.8,0)$ | $\tfrac34,\ \tfrac14$ | $\tfrac12(1\pm r)$ |
| $p_\pm(\vec e_z)$ | $\tfrac12,\ \tfrac12$ | orthogonal axis |

**A pure state.** Take $\vec s_\Psi=0.6\vec e_x+0.8\vec e_y$, so $r=1$ and $\vec u_s=0.6\vec e_x+0.8\vec e_y$:

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i(0.6\vec e_x+0.8\vec e_y)\bigr)
=\tilde\Pi_{\mathrm{id},++}(\vec u_s),
\qquad
-i\tilde{Ϛ}_\Psi=\tfrac12\bigl(-ie_t+0.6\vec e_x+0.8\vec e_y\bigr).
$$

Here $N(\tilde{Ϛ}_\Psi)=0$, $P=1$, $S_{\mathrm{lin}}=0$, and $\tilde{Ϛ}_\Psi^{2}=\tilde{Ϛ}_\Psi$. The material counterpart has norm

$$
N\bigl(-i\tilde{Ϛ}_\Psi\bigr)
=\tfrac14\bigl(-1+0.6^{2}+0.8^{2}\bigr)=0,
$$

so it is the past-pointing null element $-\tilde{\mathcal L}_\Phi(\vec u_s)$. Its matrix image is rank one, while the matrix image of the pure state is the rank-one projector $\mathsf M_2(\tilde{Ϛ}_\Psi)=\rho$ with $\rho^{2}=\rho$ and $\operatorname{tr}\rho=1$. The material counterpart's matrix image is $-i\rho$; it is not nilpotent,

$$
(-i\rho)^{2}=-\rho=-i(-i\rho),
$$

so the null element is a zero divisor and not a nilpotent element.

## The Definite-Velocity State

For a particle of mass $m$ and dimensionless velocity $\vec v$ (speed $|\vec v|=\beta<1$), the state is

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),
\qquad
\vec s_\Psi=-\vec v,
\qquad
r=\beta,
$$

with $\gamma=(1-\beta^{2})^{-1/2}=E/m$. The material counterpart and the future representative are

$$
-i\tilde{Ϛ}_\Psi=-\frac{1}{2\gamma}\,\tilde V_\Phi,
\qquad
+i\tilde{Ϛ}_\Psi=+\frac{1}{2\gamma}\,\tilde V_\Phi,
\qquad
\tilde V_\Phi=i\gamma e_t+\gamma\vec v,
\qquad
N(\tilde V_\Phi)=-1 .
$$

Thus the state's material counterpart is past-pointing and proportional to the future four-velocity with the negative sign; the opposite representative is future-pointing. The proportionality is by $1/(2\gamma)$, not by $\tfrac12$, because the four-velocity is normalised to $N=-1$ while the state's material counterpart has norm

$$
N\bigl(-i\tilde{Ϛ}_\Psi\bigr)
=-\tfrac14(1-\beta^{2})
=-\tfrac14\gamma^{-2}
=-\tfrac14\Bigl(\frac{m}{E}\Bigr)^{2}.
$$

On the informational side,

$$
N(\tilde{Ϛ}_\Psi)=\tfrac14(1-\beta^{2})=\tfrac14\gamma^{-2},
\qquad
S_{\mathrm{lin}}(\tilde{Ϛ}_\Psi)=\tfrac12\gamma^{-2}.
$$

For $\beta=0.6$, $\gamma=1.25$, $r=0.6$, $N(\tilde{Ϛ}_\Psi)=0.16$, and $S_{\mathrm{lin}}=0.32$; the material counterpart has norm $-0.16$ and is timelike past-pointing. At rest $\beta=0$, the state is the maximally mixed $\tfrac12 e_t$ and the material counterpart is $-\tfrac{i}{2}e_t$. At the speed limit $\beta=1$, the state is pure and the material counterpart is null. The ball is the velocity space and its boundary is the speed of light.

This is a reading of the geometry of the ball and not a claim that a laboratory particle carries a thermal or reduced density matrix: the radius is $\beta$, and the corpus's caution about that interpretation is part of the result, not an aside.

## Checks

1. **Spectrum.** $\eta_+ + \eta_- = \tfrac12(1+r)+\tfrac12(1-r)=1$, and $\eta_+\eta_-=\tfrac14(1-r^{2})=N(\tilde{Ϛ}_\Psi)$.
2. **Positivity.** $\eta_-\ge0\iff r\le1$; the boundary $r=1$ is exactly $N(\tilde{Ϛ}_\Psi)=0$.
3. **Matrix image.** $\operatorname{tr}\mathsf M_2(\tilde{Ϛ}_\Psi)=1$, $\det\mathsf M_2(\tilde{Ϛ}_\Psi)=N(\tilde{Ϛ}_\Psi)$, and $\det\mathsf M_2(-i\tilde{Ϛ}_\Psi)=-N(\tilde{Ϛ}_\Psi)$.
4. **Purity and mixedness.** $P=2H(\tilde{Ϛ}_\Psi)=\tfrac12(1+r^{2})$, $S_{\mathrm{lin}}=2N(\tilde{Ϛ}_\Psi)=\tfrac12(1-r^{2})$, and $P+S_{\mathrm{lin}}=1$.
5. **Born weights.** $p_+(\vec u)+p_-(\vec u)=1$; $p_\pm\ge0$ for all unit $\vec u$ iff $r\le1$; for $\vec u=\vec u_s$, $p_\pm=\eta_\pm$.
6. **Sign of the reading.** $i(-i\tilde{Ϛ}_\Psi)=\tilde{Ϛ}_\Psi$; $N(-i\tilde{Ϛ}_\Psi)=-N(\tilde{Ϛ}_\Psi)$; the norm sign is reversed by the switch and the zero set is shared.
7. **Lorentz action.** For a norm-one Lorentz rotor $\tilde U$, $N(\tilde U\tilde Q_\Phi\tilde U^{*})=N(\tilde Q_\Phi)$; the material causal type and the null boundary are Lorentz invariant.
8. **The asymmetry of the slice.** A boost does not preserve the informational slice. For a boost of rapidity $\theta_{\mathrm{rap}}$ with axis projection $s_\parallel$ on a state, the doubled scalar part is
   $$
   2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\Psi,\mathrm b}}\tilde{Ϛ}_\Psi\bigr)
   =\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}},
   $$
   which is not identically one on the state space; at the centre $s_\parallel=0$ it is $\cosh\theta_{\mathrm{rap}}>1$ for every nonzero rapidity. A boost is therefore not a channel on the state space, while the Lorentz group preserves the material norm $N$. The informational purity is not a Lorentz invariant; the material interval is. The two statements are the two readings of one cone, not a contradiction.

## What the Case Does Not Say

The material counterpart is a four-vector and not a second state. The state is the informational element $\tilde{Ϛ}_\Psi$; $-i\tilde{Ϛ}_\Psi$ is its reading in $\mathbb{B}_\Phi$, with the interval and the causal classification, and it is not a density matrix. The switch reverses the quaternionic norm and does not carry a probability functional across the map.

The case does not derive quantum mechanics from relativity. It does not claim that a particle's state is thermal, and it does not identify the moving-particle mixedness with a reduced density matrix of a laboratory preparation. It uses only the positive cone of $\mathbb{B}_\Psi$, the Born weight and the norm $N$; no dynamics, no composition of maps and no new common-element row is introduced.

The sign is the corpus's sign: $-i\tilde{Ϛ}_\Psi$ is the material counterpart, past-pointing in the interior; $+i\tilde{Ϛ}_\Psi$ is the future-pointing representative; and $r=1$ is the shared null boundary.

## Summary

The state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ has spectrum $\tfrac12(1\pm r)$, Born weights $p_\pm(\vec u)=\tfrac12(1\pm\vec u\cdot\vec s_\Psi)$, purity $\tfrac12(1+r^{2})$ and linear entropy $\tfrac12(1-r^{2})=2N(\tilde{Ϛ}_\Psi)$. Its material counterpart is the four-vector $-i\tilde{Ϛ}_\Psi=\tfrac12(-ie_t+\vec s_\Psi)$, whose norm is $-\tfrac14(1-r^{2})$, so it is past-pointing timelike for $r<1$ and null on $r=1$. The pure-state sphere is the null cone; the mixed interior is the timelike interior; the zero-divisor condition is one equation read on both slices. The Hermitian form normalises the state and measures its purity; the quaternionic norm measures its mixedness and its causal type. A boost preserves the material norm and moves the informational slice, which is why the interval is Lorentz invariant and the state's purity is not.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | state, $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi)=1$, $r=\lvert\vec s_\Psi\rvert\le1$ |
| $\vec s_\Psi$, $r$ | Bloch vector and radius; $\vec s_\Psi=-\vec v$, $r=\beta$ for a definite-velocity particle |
| $-i\tilde{Ϛ}_\Psi=\tfrac12(-ie_t+\vec s_\Psi)$ | material counterpart, past-pointing timelike/null four-vector |
| $+i\tilde{Ϛ}_\Psi=\tfrac12(ie_t-\vec s_\Psi)$ | future-pointing representative |
| $\tilde{\mathcal L}_\Phi(\vec u)=\tfrac12(ie_t-\vec u)$ | future-pointing null four-vector, $\lvert\vec u\rvert=1$ |
| $\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\tfrac12(e_t\pm i\vec u)$ | projectors along unit $\vec u$ |
| $H(\tilde Q_\Psi)=\mathrm{Sc}(\tilde Q_\Psi^{2})$ | Hermitian norm on the sector; normalisation and purity |
| $N(\tilde{Ϛ}_\Psi)=\tfrac14(1-r^{2})$ | quaternionic norm; half the linear entropy |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |
| $P=2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi^{2})=\tfrac12(1+r^{2})$ | purity |
| $S_{\mathrm{lin}}=2N(\tilde{Ϛ}_\Psi)=\tfrac12(1-r^{2})$ | linear entropy |
| $p_\pm(\vec u)=\tfrac12(1\pm\vec u\cdot\vec s_\Psi)$ | Born weights |
| $\tilde V_\Phi=i\gamma e_t+\gamma\vec v$ | normalised four-velocity, $N(\tilde V_\Phi)=-1$ |
| $\gamma=(1-\beta^{2})^{-1/2}=E/m$ | Lorentz factor for a definite-velocity state |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) states the map, the sign of the two orientations and the forms it preserves and reverses. [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the state and the null projector in the two closed lists and fixes their material counterparts.

In *Biquaternion Universe Informational Quantum Physics*. [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) derives the state slice, the spectrum, purity, linear entropy and the definite-velocity state used here. [Norm and Pairing Conventions](norm-and-pairing-conventions.html) fixes $N$, $H$, the Hermitian pairing and the matrix image. [Exercise: The Four Corners of a Two-Qubit State](exercise-the-four-corners-of-a-two-qubit-state.html) is the companion exercise on states and Born weights. [The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction and Frame Dependence](the-informational-sector-in-electrodynamics-the-relativistic-qubit-the-non-copy-reduction-and-frame-dependence.html) reads the pure states as rays and the null-vector map, and [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html) identifies the null direction named by a pure idempotent.

In *Biquaternion Universe Relativity*. [The Sector Map and Its Exact Parts](the-sector-map-and-its-exact-parts.html) gives the coordinate dictionary, the norm reversal and the warning that a four-vector is not a state. [The N-Null Cone Read Twice: The Speed Limit and the Third Law](the-n-null-cone-read-twice-the-speed-limit-and-the-third-law.html) proves that the Bloch ball and the velocity ball are one Klein ball and reads the shared null cone; [The Informational Reading of the Wigner Angle](the-informational-reading-of-the-wigner-angle.html) states why a boost is not a channel and why the gyration is.
