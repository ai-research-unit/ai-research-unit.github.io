# __The Polar Decomposition of a Biquaternion (simplified)__

----> <a href="../articles_physics/the-polar-decomposition-of-a-biquaternion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every element factors as $\tilde Q=\tilde Q_H\tilde Q_0$ with $\tilde Q_H=(\tilde Q\tilde Q^{*})^{1/2}\ge0$ Hermitian in the informational sector and $\tilde Q_0$ a partial isometry, and the Hermitian norm $H$ (the sum of the four squared moduli, the only positive definite form of the four) is the amplitude — it passes through the decomposition unchanged and is invariant under every both-sided $*$-unitary multiplication, while the frame, whose norm is half its rank, carries the phase, the rotation and the two axes.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The pair, its closed form, and the four conditions that make it unique

$$
\tilde Q=\tilde Q_H\tilde Q_0,\qquad \tilde Q_H=\bigl(\tilde Q\tilde Q^{*}\bigr)^{1/2},\qquad \tilde Q_0=\tilde Q_{H,+}\tilde Q,
$$

with ${H,+}$ the Moore–Penrose inverse. The positive factor comes first, opposite to the matrix polar decomposition $A=UP$, and the difference is not cosmetic: the Hermitian square $\tilde Q\tilde Q^{*}$ is a right-multiplication invariant, so the factor a right $*$-unitary multiplication cannot touch is the left one. The amplitude is an element, not a square root to extract:

$$
\tilde Q_H=a\,e_t+\frac{i}{2a}\vec W\quad(a>0),\qquad a^{2}=\tfrac12\bigl(\langle\tilde Q\rangle_{*}+\lvert\langle\tilde Q\rangle_{\natural}\rvert\bigr),\qquad \tilde Q\tilde Q^{*}=\langle\tilde Q\rangle_{*}\,e_t+i\vec W,
$$

with $a$ the scale, $\vec W$ the real vector part of $\tilde Q\tilde Q^{*}$ (so $H$ is the Hermitian norm, $\langle\cdot\rangle_{\natural}$ the quaternionic norm), $\lvert\vec W\rvert^{2}=H(\tilde Q)^{2}-\lvert N(\tilde Q)\rvert^{2}$ and $\lvert\vec W\rvert\le2a^{2}$, with equality exactly on the N-null cone. The amplitude is Hermitian, hence in $\mathbb{B}_{\Psi}$, whatever sector $\tilde Q$ belonged to — the split is into a Hermitian part and a residual part, not into two parts of the same kind.

Uniqueness needs the two ideals: the pair is characterised by $\tilde Q_H$ in the cone, $\tilde Q=\tilde Q_H\tilde Q_0$, $\tilde Q_0\tilde Q_0^{*}=\tilde\Pi_{\mathrm{id},\mathrm{f}}(\tilde Q)$ (the final projection, the right ideal) and $\tilde Q_H\mathbb{B}=\tilde Q\mathbb{B}$ (the left ideal). Drop the last and $\tilde Q_H=e_t,\tilde Q_0=\tilde\Pi_{\mathrm{id},\vec u}$ multiplies correctly but the amplitude generates the whole algebra; drop the third and $\tilde Q_H=\tilde\Pi_{\mathrm{id},\vec u},\tilde Q_0=e_t$ multiplies correctly with the right amplitude but a frame whose projection is not the line.

### 2. What each factor carries

The amplitude carries the whole $H$-norm and the modulus of the whole $N$-norm:

$$
H(\tilde Q_H)=H(\tilde Q),\qquad N(\tilde Q_H)=\bigl\lvert N(\tilde Q)\bigr\rvert,
$$

the first because $\tilde Q_H^{2}=\tilde Q\tilde Q^{*}$, the second by multiplicativity of $N$ plus the sign fixed by the closed form, $N(\tilde Q_H)=a^{2}-\lvert\vec W\rvert^{2}/(4a^{2})\ge0$. So every nonzero element is carried to the cone of positivity at the price of the phase $N$ loses: one measure passes through untouched, the other as a modulus.

The frame is a partial isometry — $\tilde Q_0\tilde Q_0^{*}\tilde Q_0=\tilde Q_0$ — with $\tilde Q_0\tilde Q_0^{*}=\tilde\Pi_{\mathrm{id},\mathrm{f}}$ (right ideal) and $\tilde Q_0^{*}\tilde Q_0=\tilde\Pi_{\mathrm{id},\mathrm{i}}$ (left ideal), and no size survives in either, a projection being an idempotent. Off the cone both projections are the unit and the frame is $*$-unitary, in $U(\mathbb{B})=\{\tilde U:\tilde U\tilde U^{*}=e_t\}\cong U(2)$ of real dimension four; on the cone both are rank one. The frame's $H$-norm takes exactly three values:

| The frame | Rank | $H(\tilde Q_0)$ | Where |
|---|---|---|---|
| $*$-unitary | $2$ | $1$ | every element off the cone |
| rank-one partial isometry | $1$ | $\tfrac12$ | every nonzero element on the cone |
| $0$ | $0$ | $0$ | the origin |

The pattern is $H(\tilde Q_0)=\tfrac12\operatorname{rank}\tilde Q_0$, since in the algebra's trace convention the unit has trace $2$ and a minimal projection trace $1$; the amplitude's norm is any positive real, the frame's is $0$, $\tfrac12$ or $1$. A frame is not a phase: a phase is one complex dimension in the centre, the frame is four real dimensions in $U(2)$ and does not commute with the amplitude — were it a phase, the pair would be a rescaling and a rotation of the scalar and carry no orientation.

### 3. The invariance, and the theorem behind it

$$
H(\tilde U\tilde Q\tilde V)=H(\tilde Q)\quad(\tilde U,\tilde V\ *\text{-unitary}),
$$

and the group of elements leaving $H$ invariant is exactly the $*$-unitary group, nothing larger. This is a theorem and not a convention: the positive definite forms invariant under both-sided $*$-unitary multiplication form a one-dimensional family, and since the bimodule is irreducible, Schur's lemma leaves one form up to scale — $H$ is that form. So the amplitude is not one choice among many but the coordinate of the double coset that the largest compact group cannot move.

The word "frame" is used in two senses and they must be kept apart: a *change of frame* is a left multiplication $\tilde Q\mapsto\tilde U\tilde Q$ by a $*$-unitary element, the observer's passive move, which rotates the amplitude by conjugation; the *frame of an element* is the second polar factor $\tilde Q_0$, the element's own orientation, which the amplitude does not contain.

Why the other three cannot play this role: the plain and quaternionic forms are not positive, so neither can be carried by a positive factor at all; $N$ is multiplicative, so it changes by the norms of the two unitaries instead of staying fixed; the Krein form is indefinite, with the indefinite unitary group as isometry group, not the compact one.

| Measure | On the amplitude | On the frame | Why |
|---|---|---|---|
| $P$ | complex, not positive | complex | not a real measure |
| $\lvert N\rvert$ | $\lvert N(\tilde Q)\rvert$ | $1$ or $0$ | multiplicative, loses the argument |
| $H$ | $H(\tilde Q)$ | $1$, $\tfrac12$ or $0$ | positive definite |
| $\mathrm{Kr}$ | signed | signed | indefinite |

### 4. On the cone: the amplitude is continuous, the frame jumps

$$
\tilde Q_H=2a\,\tilde\Pi_{\mathrm{id},\vec u},\qquad \tilde Q_0=\frac{\tilde Q}{2a},\qquad \vec u=\frac{\vec W}{\lvert\vec W\rvert},\qquad 2a=\sqrt{2H(\tilde Q)},
$$

so on the cone the amplitude is twice the scale times a minimal projection and the frame is a rank-one partial isometry carrying the element's own direction. Along the family $\tilde Q_\epsilon=\sqrt{(1+\epsilon^{2})/2}\,e_t+i\sqrt{(1-\epsilon^{2})/2}\,\vec u$ for $\epsilon>0$ one has $\tilde Q_H=\tilde Q_\epsilon$ and $\tilde Q_0=e_t$, while at $\epsilon=0$ the frame is $\tilde\Pi_{\mathrm{id},\vec u}$: the amplitude has a limit and the frame has a jump of exactly the rank. The jump is not an artefact — the uniqueness conditions force the value on the cone, since the frame's final projection must equal the line the element generates, so no choice of Moore–Penrose inverse removes the discontinuity. At the origin both factors vanish while along $\tilde Q=\epsilon e_t$ the frame is $e_t$: a collapse of the rank from two to zero in one step. The frame's half-norm on the cone is the same half that appears in the purity of a pure state.

### 5. Two singular values, the rapidity, and the state

The Hermitian square has two non-negative spectral values, whose square roots are the singular values $\sigma_1\ge\sigma_2\ge0$, and both algebraic norms are their elementary symmetric functions:

$$
2H(\tilde Q)=\sigma_1^{2}+\sigma_2^{2},\qquad \bigl\lvert N(\tilde Q)\bigr\rvert=\sigma_1\sigma_2,\qquad H(\tilde Q)-\bigl\lvert N(\tilde Q)\bigr\rvert=\frac{(\sigma_1-\sigma_2)^{2}}{2}.
$$

The third identity is why the entry can be written at all: the difference between the amplitude and the mass is the square of the spread of the two singular values — zero for equal values, quadratic in the spread otherwise. The unordered pair $(\sigma_1,\sigma_2)$ is a complete invariant of the orbit $\tilde Q=\tilde U_{\mathrm{s}}\operatorname{diag}(\sigma_1,\sigma_2)\tilde U_{\mathrm{s}}'$ under left and right unitary multiplication, and $H$ and $\lvert N\rvert$ determine it and are determined by it. With $\sigma_1=\varrho e^{\Xi/2}$, $\sigma_2=\varrho e^{-\Xi/2}$, $\varrho=\lvert N(\tilde Q)\rvert^{1/2}$ and $\Xi$ the rapidity of the boost factor, the geometric mean is the square root of the mass, the ratio is $e^{\Xi}$, and the logarithm of the ratio is the rapidity — a Doppler pair.

The amplitude is mass times boost, and not the mass:

$$
H(\tilde Q)=\bigl\lvert N(\tilde Q)\bigr\rvert\cosh\Xi,
$$

verified on a hundred elements built from the four-factor word to ten digits. The amplitude is never smaller than the modulus of the interval; the two are equal exactly when the boost is absent, the case of a central phase times a real quaternion; and the ratio $H/\lvert N\rvert$ is the Lorentz factor.

The operator-to-state map (not the operator–state correspondence of conformal field theory, which needs a conformal boundary and radial time and is invertible; this one has no boundary, no radial time and no inverse):

$$
\tilde{Ϛ}_{\Psi,Q}=\frac{\tilde Q\tilde Q^{*}}{2H(\tilde Q)}=\frac{\tilde Q_H^{2}}{2H(\tilde Q)}=\tfrac12\bigl(e_t+i\tanh\Xi\,\vec u_{\mathrm{b}}\bigr),
$$

Hermitian, positive semidefinite, of unit trace, with Bloch vector of length $\tanh\Xi$. So the state's departure from maximal mixing is the velocity of the boost and the amplitude's excess over the mass is the Lorentz factor of the same velocity, one statement written twice through $\cosh\Xi=1/\sqrt{1-\tanh^{2}\Xi}$.

The $H$-norm sees scale and rapidity and nothing else: $H(\tilde Q)=\varrho^{2}\cosh\Xi$, with $H(e^{i\theta}\tilde Q)=H(\tilde Q)$ and $H(\tilde Q\tilde u_{\mathrm r})=H(\tilde Q)$ — the central phase, the rotor angle and both axes leave it alone. A state is what survives when phase and rotation are discarded; a charge is what survives when the boost is discarded, and that is $\lvert N\rvert$.

### 6. What $H$ cannot do: it is not multiplicative, and the constant is two

$$
\tilde Q=e_t+i\vec e_z=2\tilde\Pi_{\mathrm{id},\vec e_z},\qquad \tilde Q^{2}=2\tilde Q,\qquad H(\tilde Q)=2,\qquad H\bigl(\tilde Q^{2}\bigr)=8,
$$

so the norm of the square is twice the square of the norm; the mechanism is the cross term $2\tilde Q_1\tilde Q_2$ in $(\tilde Q_1+\tilde Q_2)^{2}$, which a norm of squared moduli cannot cancel. Composition is bounded by two:

$$
H(\tilde Q_1\tilde Q_2)\le2H(\tilde Q_1)H(\tilde Q_2),
$$

from the Hilbert–Schmidt inequality $2H=\lVert\rho_{\mathrm{rep}}(\tilde Q)\rVert_{\mathrm{HS}}^{2}$ and the factor $2$ of the trace convention. The constant is attained: with $\tilde Q_1=(-1+i)\vec e_x+(-1-i)\vec e_y$ and $\tilde Q_2=e_t-i\vec e_z$, $H(\tilde Q_1)=4$, $H(\tilde Q_2)=2$ and $\tilde Q_1\tilde Q_2=(-2+2i)\vec e_x+(-2-2i)\vec e_y$ has $H=16$ — ratio exactly $2$, and no larger ratio was found in a search over three hundred thousand pairs of small Gaussian-integer elements. The excess is the normalisation of a pure state: the factor $2$ is $1/H(\tilde\Pi_{\mathrm{id},\vec u})$, since a minimal projection has $H$-norm $\tfrac12$; an amplitude is not an algebra norm but a norm that agrees with composition only up to the normalisation of the states it is made of.

The norm is blind to the sector — $\tilde Q$ and $i\tilde Q$ have the same $H$ and lie in opposite sectors — and it does not determine the element: the state map has five-dimensional fibres in an eight-dimensional algebra, so a state determines three numbers where an element needs eight, the missing five being the frame and the scale.

## What the Article Does Not Claim

- The amplitude is not the mass: $H=\lvert N\rvert\cosh\Xi$ is exact, and the identification holds only on elements with no boost, the central phases times real quaternions.
- The $H$-pair is not the four-factor word $\varrho\exp(i\theta)\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$: the pair is defined on the whole algebra with a partial isometry second factor, the word needs the complement of the cone with a $*$-unitary second factor.
- The $H$-norm is not an algebra norm; any argument treating the amplitude as a charge, a rate or a weight multiplying under convolution is unsupported.
- The state map is not injective and cannot be inverted.
- The purity reading is about one element, not a subsystem: it does not license the inference that every pure state of a composite is null, and it computes no reduced state.
- The decomposition removes nothing: it is an identity in the algebra, not a quotient or a coarse-graining.
- The objection that $H$ is just the Euclidean norm on $\mathbb{C}^{4}$ is correct about the formula and wrong about the consequence: a probability amplitude is an element of a Hilbert space, its norm is a sum of squared moduli, and the group preserving it is the unitary group and nothing larger.

## Five-Sentence Summary

1. Every element is a Hermitian positive amplitude times a partial-isometry frame, with the positive factor first, unique once the two ideals are imposed, and with the amplitude an explicit element $ae_t+i\vec W/(2a)$ whose two numbers are fixed by $H$ and $\lvert N\rvert$.
2. The amplitude carries the $H$-norm unchanged and the $N$-norm in modulus, while the frame carries the two ideals and has $H$-norm one half of its rank, that is $1$, $\tfrac12$ or $0$.
3. $H$ is invariant under both-sided $*$-unitary multiplication, that group is exactly the one that preserves it, and $H$ is the unique positive definite form with that property — so the amplitude is the coordinate of the double coset the largest compact group cannot move.
4. The amplitude is continuous everywhere and the frame jumps on the cone and at the origin, and the two singular values give $2H=\sigma_1^{2}+\sigma_2^{2}$, $\lvert N\rvert=\sigma_1\sigma_2$, hence $H=\lvert N\rvert\cosh\Xi$ with the state's Bloch length $\tanh\Xi$.
5. The norm is not multiplicative but bounded by $H(\tilde Q_1\tilde Q_2)\le2H(\tilde Q_1)H(\tilde Q_2)$, sharp and attained, the factor two being the inverse norm of a minimal projection.

## One-Sentence Version

The polar decomposition writes every element as a positive amplitude, which is exactly the Hermitian norm, times a frame whose norm is half its rank, and the amplitude is the mass times the boost factor rather than the mass.

## What This Simplification Omits

- The six-element worked table, the two counterexamples' full detail, the discussion of the half-norm and the two singular-value table, the readings I.8.a to I.8.k, the Summary of Notation and Further Reading.

Kept: the pair with its order and reason; the closed form with $2a^{2}=H+\lvert N\rvert$, $\lvert\vec W\rvert^{2}=H^{2}-\lvert N\rvert^{2}$ and the cone equality; the sector statement for the amplitude; the four uniqueness conditions with both counterexamples; the two invariants with their derivations in brief; the frame as partial isometry with both projections, the group $U(2)$ of dimension four, the three-valued norm table and the half-rank law; the frame-versus-phase distinction; the two-sided invariance, the group identity and the Schur argument; the two senses of frame; the four-measure table; the cone forms, the $\epsilon$-family jump, the no-Moore–Penrose remark, the origin and the half-norm; the singular values with all three identities, the orbit invariant, the Doppler parametrisation; the $\cosh\Xi$ identity with the ten-digit check; the state map with $\tanh\Xi$ and the distinction from the CFT correspondence; the scale-blindness and the state/charge division; the non-multiplicativity example, the bound with the Hilbert–Schmidt reason, the sharp witness and the $2$ as inverse minimal-projection norm; the sector blindness and the five-dimensional fibres.
