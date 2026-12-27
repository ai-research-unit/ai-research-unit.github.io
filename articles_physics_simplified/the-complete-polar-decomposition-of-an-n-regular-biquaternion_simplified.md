# __The Complete Polar Decomposition of an N-Regular Biquaternion (simplified)__

----> <a href="../articles_physics/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The quaternionic norm $N(\tilde Q)=Q_t^{2}+B^{2}$ (with $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ and $Q_t,\vec Q$ the scalar and vector parts) is the only multiplicative one of the four algebraic norms, it decides invertibility by $\tilde Q^{\natural}\tilde Q=N(\tilde Q)e_t$, and its zero set — the N-null cone — is the wall that splits the algebra into the group of invertibles and the cone; off that wall the element has a four-factor word $\tilde Q=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ whose modulus $\varrho e^{i\theta_{\mathrm{pha}}}$ is the principal square root of the norm, so that the norm is the mass squared and the sector supplies the sign.

## The Load-Bearing Ideas

### 1. The norm: one number, one identity, five equivalent criteria

$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=Q_t^{2}+B^{2},\qquad
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N(\tilde Q)\,e_t,\qquad
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}\ (N\neq0),
$$

with ${}^{\natural}$ the quaternion conjugation; in the matrix model the norm is the determinant, $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$, and the conjugate is the adjugate. It is a quadratic form of the eight real coordinates with complex coefficients and is not a length: on the real quaternion subspace it is the Euclidean form of inertia $(4,0)$, on the pure imaginary line negative definite, on the material sector the Minkowski form of inertia $(3,1)$ — one formula, four sign patterns.

Multiplicativity is one line: $N(\tilde Q_2\tilde Q_1)=N(\tilde Q_2)N(\tilde Q_1)$, from reading the identity twice, $(\tilde Q_2\tilde Q_1)(\tilde Q_2\tilde Q_1)^{\natural}=\tilde Q_2\tilde Q_1\tilde Q_1^{\natural}\tilde Q_2^{\natural}=N(\tilde Q_1)N(\tilde Q_2)e_t$. The norm is not additive: $N(X+Y)=N(X)+N(Y)+2\langle X,Y\rangle$, and the cross term is the interference that can cancel the sum — two elements of norm one can add to norm zero and two of norm zero to norm two, which is what an indefinite form does and why the interval rather than the weight measures a composition.

The five equivalent forms of invertibility (for $\tilde Q\neq0$): $N(\tilde Q)\neq0$; $\tilde Q$ invertible in the plain product; $\tilde Q$ not a zero divisor; left multiplication by $\tilde Q$ injective; right multiplication by $\tilde Q$ injective. The chain closes because if $N(\tilde Q)=0$ with $\tilde Q\neq0$ then $\tilde Q\tilde Q^{\natural}=0$ with $\tilde Q^{\natural}\neq0$, so the translation kills a non-zero element. The origin is excluded because it has zero norm and is neither a zero divisor nor invertible.

### 2. The two cases: the group and the cone

| Condition on $N$ | Set | Name |
|---|---|---|
| $N\neq0$ | $\mathbb{B}^{\times}=\{N\neq0\}$ | N-regular case: the group of invertibles |
| $N=0$ | $\mathcal N=\{N=0\}$ | degenerate case: the N-null cone |

The two sets have opposite topology: the group is open and dense, the cone is closed, of real codimension two, and is the boundary of the group. There is no third state — the algebra is the disjoint union. The cone has an apex and two strata split by the scalar part,

$$
\mathcal N=\{0\}\uplus\mathcal N_{\mathrm{p}}\uplus\mathcal N_{\mathrm{np}},\qquad \mathcal N_{\mathrm{p}}=\{Q_t=0,\ \tilde Q\neq0\},\qquad \mathcal N_{\mathrm{np}}=\{Q_t\neq0\},
$$

obeying the rank-one law $\tilde Q^{2}=2Q_t\tilde Q$: at $Q_t\neq0$ the element is a complex multiple of a nontrivial idempotent, at $Q_t=0$ it is a nilpotent of index two and its own annihilator, and on the cone $Q_t=0\iff\tilde Q^{2}=0\iff B^{2}=0$. The cone is stable under multiplication (multiplicativity) and is not a subspace: two N-null elements add to an N-null element only when proportional, and a check on a hundred random null pairs found a non-null sum in every case. The norm vanishes nowhere else: on the centre $N(Q_te_t)=Q_t^{2}$, on the real quaternion subspace it is a sum of four real squares, on the vector subspace $N(\vec Q)=B^{2}$ a sum of three — the cone is carried by the mixed subspaces, where one coordinate is imaginary and another real. So the two cases are two values of one function, not two kinds of element: the massless case is the zero level of the interval, and the particle content on that level is imported.

### 3. The modulus and the angle: the branch, and the sector sign

$$
\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=N(\tilde Q),\qquad \varrho=\lvert N\rvert^{1/2}>0,
$$

with the root placed in the half-plane $\mathcal H=\{\operatorname{Re}(\varrho e^{i\theta_{\mathrm{pha}}})>0\}\cup\{it:t>0\}$ and the closed form

$$
\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\frac{\lvert N\rvert+\operatorname{Re}N}{2}}+i\operatorname{sgn}\bigl(\operatorname{Im}N\bigr)\sqrt{\frac{\lvert N\rvert-\operatorname{Re}N}{2}},\qquad \operatorname{sgn}(0)=+1 .
$$

The branch is the only convention in the whole decomposition: change it and the phase and the rotor both change sign while their product does not. Writing $N=\lvert N\rvert e^{iΞ_{\mathrm{wfn}}}$ with $-\pi<Ξ_{\mathrm{wfn}}\le\pi$, the angle is $\theta_{\mathrm{pha}}=Ξ_{\mathrm{wfn}}/2$, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ — a half-circle, halved by the square root, so a rotation by $2\pi$ of the norm is a rotation by $\pi$ of the modulus; the phase and the rotor angle are both angles in the double cover of the circle and are independent.

On the material sector the angle is not free: $\tilde R=ir_te_t+\vec r$ with real $r_t,\vec r$ gives $N=-r_t^{2}+\lvert\vec r\rvert^{2}\in\mathbb{R}$, so

$$
e^{i\theta_{\mathrm{pha}}}=\begin{cases}1,&N>0\ \text{(spacelike)},\\ i,&N<0\ \text{(timelike)},\\ \text{undefined},&N=0\ \text{(lightlike)},\end{cases}
$$

and the scale has two names: the proper length of a spacelike displacement, and $m$ on a timelike four-vector, where $N=-m^{2}$ and $m=\varrho$. Matter sits at the endpoint of the phase interval — the phase $i$ is the boundary value $Ξ_{\mathrm{wfn}}/2=\pi/2$, reached because the norm is real and negative, which is the definition of timelike. The angle is a sign label on the sector and a free parameter off it.

### 4. The four-factor word, and two bracketings of it

On the invertibles the two-factor pair refines:

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}
=\varrho\,e^{i\theta_{\mathrm{pha}}}
\exp\Bigl(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\Bigr)
\exp\Bigl(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr),
$$

with $\vec u_{\mathrm b},\vec u_{\mathrm r}$ the boost and rotor axes (real unit three-vectors).

| Factor | Closed form | Constraint | Real dimension | Type |
|---|---|---|---|---|
| scale $\varrho$ | $\varrho$ | $\varrho>0$ | $1$ | positive real, central |
| phase | $e^{i\theta_{\mathrm{pha}}}$ | $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$ | $1$ | unit complex scalar, central |
| boost $\tilde U_{\mathrm b}$ | $\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | $N(\tilde U_{\mathrm b})=1$ | $3$ | Hermitian positive, norm one |
| rotor $\tilde u_{\mathrm r}$ | $\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | $N(\tilde u_{\mathrm r})=1$ | $3$ | unit real quaternion |

The dimensions add to eight, and the addition is a theorem: $1+1+3+3=8$, the real dimension of the algebra; the scale and phase are central, the boost and rotor do not commute, and the boost stands on the left by definition. The word is a coordinate system on the group of invertibles whose only non-global chart is the phase's branch cut. The four factors bracket two ways: the Cartan pair $\tilde Q_H=\varrho\tilde U_{\mathrm b}$, $\tilde Q_0=e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}$, and the modulus–unit pair $\varrho e^{i\theta_{\mathrm{pha}}}$, $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ — size versus orientation, and complex scaling versus unimodular part; neither is finer, and the second exists only on the group because it divides by the modulus.

### 5. The two walls, and how each fails

| Wall | Equation | What happens | What survives |
|---|---|---|---|
| N-null cone | $N=0$ | $\varrho\to0$, $\theta_{\mathrm{rap}}\to\infty$ | the two-factor pair, rank one |
| spectral cone | $B^{2}=0$ | the eigenvalues coalesce, $\vec Z$ diverges | the word, and the four factors |

The N-null cone is where the word has no domain — no scale and no phase, because the number they are made from is zero. Approaching it, the scale and rapidity move in opposite directions with a finite product:

$$
\tilde Q(\theta)=K\,e^{-\theta/2}\,\omega\exp\Bigl(i\frac{\theta}{2}\vec u_{\mathrm b}\Bigr)\tilde u_{\mathrm r}\longrightarrow\frac{K\omega}{2}\bigl(e_t+i\vec u_{\mathrm b}\bigr)\tilde u_{\mathrm r},\qquad\theta\to\infty,
$$

with $K>0$ and $\lvert\omega\rvert=1$: every member is invertible with scale $Ke^{-\theta/2}$ and rapidity $\theta$, and the limit is a nonzero N-null element of rank one. The Hermitian norm stays finite, $H(\tilde Q)=\varrho^{2}\cosh\theta_{\mathrm{rap}}=K^{2}e^{-\theta}\cosh\theta\to K^{2}/2$, the trace of the rank-one projection — one measure collapses, one diverges, one stays finite, and the finiteness of the last is why the two-factor pair survives the wall.

The spectral cone fails differently: at $B^{2}=0$ the eigenvalues coalesce and the root $\vec Z=-i\vec Q/B$ diverges, so no spectral idempotent has a limit; but the word does, because the modulus is continuous in the norm and the Cartan factors are continuous functions of the unit factor. The polar data pass through the spectral wall; the spectral data do not. The two cones meet on the nilpotent stratum, the only place where both decompositions fail, and they are otherwise independent — so an element can be N-regular in the norm and Non-Radial, or the reverse. "The massless limit" names the first wall and not the second: the element survives, the amplitude survives, the frame loses a rank, and nothing about the spectrum is involved — a Non-Radial element can be perfectly massive.

### 6. Three pairings, one group, and the winding

The same four factors bracket three ways: the Cartan pairing $\varrho\tilde U_{\mathrm b}$ times $e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}$, defined whenever $N\neq0$; the Hamilton root pairing $\varrho e^{i\theta_{\mathrm{pha}}}$ times $\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\cos\Theta+\vec U\sin\Theta$ with $\cos\Theta=Q_t/(\varrho e^{i\theta_{\mathrm{pha}}})$, $\sin\Theta=B/(\varrho e^{i\theta_{\mathrm{pha}}})$, $\vec U=\vec Q/B$, needing $B^{2}\neq0$; and the quaternion pairing, needing a nonzero real-coefficient part. Only the Cartan pairing divides by nothing and so is defined on the whole group; the other two fail together exactly on the nonzero pure imaginary scalars $\tilde Q=i\,e_t$ ($c\in\mathbb{R}$, $c\neq0$), invertible with no real part and no spectral direction. Three notions of magnitude are not interchangeable: $\varrho e^{i\theta_{\mathrm{pha}}}$ is a square root of the product of the two eigenvalues, $N$ that product without the root, $\varrho\tilde U_{\mathrm b}$ the amplitude — hence the letters.

The decomposition is a coordinate on the group: $\digamma_{\mathrm{map}}:\mathbb{B}^{\times}\to\mathcal H\times SL_2(\mathbb{C})$, $\digamma_{\mathrm{map}}(\tilde Q)=(\varrho e^{i\theta_{\mathrm{pha}}},\tilde U)$, is a bijection, the matrix-model reading being the factorisation of an invertible matrix into a scalar and a determinant-one matrix. The norm-one part is $SL_2(\mathbb{C})$, of real dimension six (two parameters for scale and phase, one complex equation removing two), inside which the Hermitian positive elements of norm one form a hyperbolic space of dimension three and the rotor a sphere of dimension three; the group retracts onto $U(2)=\{e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}\}$, so every invertible element is homotopic to a unitary one. The winding is carried by the phase alone:

$$
\pi_1(\mathbb{B}^{\times})\cong\mathbb{Z},\qquad \pi_3(\mathbb{B}^{\times})\cong\mathbb{Z},\qquad \pi_2(\mathbb{B}^{\times})=0,
$$

the generator of $\pi_1$ the loop of the phase around the cone, the rotor sphere simply connected, and the boost adding no loops because hyperbolic space is contractible.

## What the Article Does Not Claim

- The norm is the product of the eigenvalues ($N=\eta_+\eta_-=Q_t^{2}+B^{2}$), so it fixes the mass shell as a level set and nothing about spin, charge or multiplicity.
- The word exists only off two cones; on the N-null cone it does not exist, and the limit is not a member of the chart: the four-factor word does not exist at the massless limit.
- The three pairings are three notions of magnitude; a statement about "the magnitude" without the letter says nothing.
- Nothing in the group section is dynamics: the invertibles are the elements with an inverse, the retraction is a homotopy, and the winding number is a class of loops.
- The spectral cone destroys the eigenbasis, not the word; the two failures are independent and neither implies the other.
- The origin satisfies the norm condition and is neither a zero divisor nor invertible, which is why the criterion is stated for $\tilde Q\neq0$.

## Five-Sentence Summary

1. The quaternionic norm is $Q_t^{2}+B^{2}$, multiplicative, equal to the determinant, and it decides invertibility by $\tilde Q^{\natural}\tilde Q=Ne_t$, so the algebra is the disjoint union of the open dense group $\{N\neq0\}$ and the closed codimension-two cone $\{N=0\}$.
2. The cone has an apex and two strata — the nilpotents with $Q_t=0$ and the complex multiples of idempotents with $Q_t\neq0$ — obeys $\tilde Q^{2}=2Q_t\tilde Q$, is closed under multiplication and is not a subspace.
3. Off the cone the element is a scale times a central phase times a boost times a rotor, of real dimensions $1+1+3+3=8$, bracketed as the Cartan pair or the modulus–unit pair.
4. The modulus is the principal square root of the norm on the branch $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$, the scale is the geometric mean of the two eigenvalues, and on the material sector the phase takes only the values $1$ and $i$, with the scale the proper length or $m$.
5. The word lives off two independent walls — the N-null cone, where the scale collapses and the rapidity diverges while $H$ stays finite, and the spectral cone, where the eigenbasis collapses and the word survives — and only the Cartan pairing is defined on the whole group, whose $\pi_1$ is generated by the phase.

## One-Sentence Version

One multiplicative complex number decides invertibility and carries the mass squared, and its principal square root splits an invertible element into scale, central phase, boost and rotor, with the sector deciding the sign.

## What This Simplification Omits

- The worked table of six elements, the massless-pair section, the readings I.9.a to I.9.l, the Summary of Notation and Further Reading.

Kept: the norm with all four sign patterns; the identity, the inverse and the determinant formula; multiplicativity and its one-line proof; the non-additivity with the cross term and both cancellation examples; the five equivalent invertibility criteria with the origin exclusion; the two-case partition with the topology, the apex and the two strata, the rank-one law and its equivalences, stability, non-subspace with the hundred-pair check, and the nowhere-else-vanishing argument; the modulus and the branch with the half-plane, the closed form, the half-circle range and the double-cover remark; the material-sector table with proper length and $m$, and the endpoint reading; the four-factor word with the dimension table and the addition theorem; both bracketings; the two-wall table with the family, $Ke^{-\theta/2}$, $\theta$, and $H\to K^{2}/2$; the spectral-cone divergence and the continuity division; the nilpotent meeting and independence; the three pairings with the $i\,e_t$ exception; the $\digamma_{\mathrm{map}}$ bijection, the dimension count, the retraction and the three homotopy groups.
