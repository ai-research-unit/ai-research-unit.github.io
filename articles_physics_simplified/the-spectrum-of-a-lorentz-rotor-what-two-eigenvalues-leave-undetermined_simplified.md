# __The Spectrum of a Lorentz Rotor: What Two Eigenvalues Leave Undetermined (simplified)__

----> <a href="../articles_physics/the-spectrum-of-a-lorentz-rotor-what-two-eigenvalues-leave-undetermined.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Lorentz rotor has two eigenvalues whose product is one — two real numbers — while the rotor carries six, so the spectrum fixes the boost magnitude and the rotation angle and leaves the axis, the eigenbasis, the sheet and the order undetermined; the missing datum is the angle between the two axes, and the ambiguity is a positive-dimensional family, not a curiosity.

## The Load-Bearing Ideas

### 1. The spectrum is one complex number, hence two real parameters

With $\mu_1,\mu_2$ the eigenvalues of $\mathsf M_2(\tilde U_{\mathrm{lor}})$, $\mu_1\mu_2=\det\mathsf M_2(\tilde U_{\mathrm{lor}})=1$, so the spectrum is determined by the single complex number $\mu=\mu_1$, the other being $\mu^{-1}$. Writing $\mu=\varrho e^{i\theta_{\mathrm{pha}}}$ (the modulus and the polar phase): $\log\varrho$ is a rapidity-like number measuring the boost part, and $\theta_{\mathrm{pha}}$ measures the rotation part — on a rotation it is half the rotation angle, $\theta_{\mathrm{pha}}=\theta_{\mathrm{rot}}/2$. That is exactly the intuition a reader brings — a Lorentz transformation has a boost magnitude and a rotation angle — and the surprise is that the intuition stops there. For the two families the spectrum is smaller still: a boost of rapidity $\theta_{\mathrm{rap}}$ has eigenvalues $e^{\pm\theta_{\mathrm{rap}}/2}$, real positive, so its spectrum is one real number and is silent about the axis; a rotation of angle $\theta_{\mathrm{rot}}$ has $e^{\pm i\theta_{\mathrm{rot}}/2}$ on the unit circle, so its spectrum is the phase only.

### 2. The count: four equals two plus two, six equals two plus four

A normal element (one satisfying $\tilde U\tilde U^{*}=\tilde U^{*}\tilde U$) is unitarily diagonalisable; boosts and rotations are normal, and so is any product of a boost and a rotation about the same axis; general elements are not, and for them the diagonalisation does not exist at all. The diagonalising $\tilde V$ is not unique: if $\tilde V$ works so does $\tilde V\tilde W$ for any diagonal unitary $\tilde W$, and modulo the overall phase the residual freedom is $\tilde W=\operatorname{diag}(e^{i\theta_{\mathrm{rot}}/2},e^{-i\theta_{\mathrm{rot}}/2})$ — a circle, and that parameter is precisely the one the spectrum cannot see. Hence

$$
\underbrace{4}_{\text{normal elements}}=\underbrace{2}_{\text{spectrum}}+\underbrace{2}_{\text{axis}},\qquad \underbrace{6}_{\text{group}}=\underbrace{2}_{\text{spectrum}}+\underbrace{4}_{\text{everything else}}.
$$

Both counts are exact and say the same thing: the spectrum is a small quotient. The count tells a reader where to look for the missing information: for a boost the two missing parameters are the axis; for a general element the axis plus the two parameters measuring the failure of normality — and that failure is not small: it is the Thomas–Wigner rotation, invisible to the spectrum.

### 3. What the spectrum does and does not determine

It determines the product of the boost magnitude and the sign of the rotation angle through $\mu\bar\mu$, the determinant (fixed), the trace $\mu+\mu^{-1}$ and hence the hyperbolic or trigonometric function of the parameter, and whether the element is elliptic, hyperbolic or parabolic. It does not determine: the axis — every boost of a given rapidity in every direction has the same spectrum, and the set is a two-sphere; the eigenbasis — even with the axis fixed, the projectors are determined only up to the residual phase; the sheet — $\tilde U$ and $-\tilde U$ give the same Lorentz transformation and different spectra $-\mu_1,-\mu_2$, whose product is still one, so the spectrum carries one bit that the transformation does not, and misses four real parameters that it does; and the order — the spectrum is a set, and the two eigenvalues are interchangeable.

The counterexample is two boosts of the same rapidity along distinct axes: $\tilde U=\exp(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u)$ and $\tilde U'=\exp(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u')$ with $\vec u\neq\vec u'$ have the same spectrum and are different elements — conjugate to one another by a rotation, so the family is one conjugacy class and the conjugating element is precisely the frame change the spectrum does not record; the family is two-dimensional. Verified at $\theta_{\mathrm{rap}}=0.8$ with axes $\vec e_x$ and $\vec e_y$: both have $e^{\theta_{\mathrm{rap}}/2}=1.491825$ and $e^{-\theta_{\mathrm{rap}}/2}=0.670320$ to six places, while the matrices differ by a norm of $0.821505$ — not a small discrepancy but a difference of the same order as the elements themselves. So the counterexample is not exotic: two of the three coordinate axes give it, and every pair of distinct axes does.

### 4. What must be added

The spectrum plus the two eigenprojectors $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ fixes the element completely, $\tilde U=\mu_+\tilde\Pi_{\mathrm{id},++}+\mu_-\tilde\Pi_{\mathrm{id},--}$ with $\Pi_\pm^{2}=\Pi_\pm$, $\Pi_\pm^{*}=\Pi_\pm$, $\operatorname{tr}\Pi_\pm=1$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$. A Hermitian idempotent of trace one is determined by a point of $S^{2}$ — it is $\tfrac12(e_t+\vec u_n\cdot\vec\sigma)$ in matrix language — so the projectors carry two real parameters, and two plus two is four, the dimension of the normal elements. Physically $\tilde\Pi_{\mathrm{id},++}$ is the state the boost stretches and $\tilde\Pi_{\mathrm{id},--}$ the state it squeezes; for a boost along $\vec u_{\mathrm b}$ they are the two spin states along $\vec u_{\mathrm b}$ — "the frame" is exactly the choice of the two states, and the axis is the line that separates them.

| data | real parameters | what it fixes |
|---|---|---|
| spectrum $\{\mu,\mu^{-1}\}$ | $2$ | the boost magnitude and the rotation angle |
| eigenprojectors $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$ | $2$ | the axis |
| order | $1$ bit | which eigenvalue is associated with which projector |
| sheet | $1$ bit | the sign of the rotor, invisible to the Lorentz transformation |
| total | $4$ continuous | a normal element |

### 5. One spectrum, one two-dimensional class

Fix a spectrum: the frames with it are $\{\tilde U(\vec n,\theta_{\mathrm{rap}}):\lvert\vec n\rvert=1\}\times\mathbb{Z}_2$ for a boost — every axis, in both sheets — a two-dimensional family, connected apart from the sheet label, and one equivalence class of "has the same spectrum". So the spectrum discards two of the three continuous parameters and one of the two discrete ones; that is the quantitative form of the loss, and no amount of care with the spectrum recovers it.

The worked element is

$$
\tilde Q=\bigl(1-\tfrac{i}{2}\bigr)e_t+\tfrac{1+i}{\sqrt2}\vec e_x+\tfrac{1}{\sqrt2}\vec e_y+\tfrac{i}{2}\vec e_z,
$$

with word $\theta_{\mathrm{rap}}=1.762747$, $\vec u_{\mathrm b}=\vec e_x$, $\theta_{\mathrm{rot}}=\tfrac{\pi}{2}$, $\vec u_{\mathrm r}=(\vec e_x+\vec e_y)/\sqrt2$, $c=\tfrac{1}{\sqrt2}$. Its spectrum is $\eta_1=1.624811-1.300243i$, $\eta_2=0.375189+0.300243i$, moduli $2.081019$ and $0.480534$, arguments $\mp0.674889$, sum $2Q_t=2-i$ and product $N=1$. The normal-case formulas — rapidity as the logarithm of the modulus ratio, angle as twice the argument — return $\log(2.081019/0.480534)=1.465715$ and $2\times0.674889=1.349778$, that is $1.466$ and $1.350$, not the true $1.763$ and $1.571$: the gap is $0.3$ in the rapidity and $0.22$ in the angle, a quarter of a radian in each case, and not a rounding effect.

The reason is visible in the scalar part. For a word whose axes make an angle $\gamma$,

$$
Q_t=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}\cos\tfrac{\theta_{\mathrm{rot}}}{2}-i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\sin\tfrac{\theta_{\mathrm{rot}}}{2}\,c,\qquad c=\cos\gamma,
$$

and the two angles do not fix $Q_t$ unless $c$ is known. For the element above, $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}=\sqrt2$ and $\sinh\tfrac{\theta_{\mathrm{rap}}}{2}=1$, so the real part is $\sqrt2\cdot\tfrac{1}{\sqrt2}=1$ and the imaginary part $\tfrac{1}{\sqrt2}\cdot\tfrac{1}{\sqrt2}=\tfrac12$, giving $Q_t=1-\tfrac{i}{2}$; a reader who uses the parallel-axis formula gets the real part $1$ and misses the imaginary part entirely, hence a real spectrum where the element has a complex one. So the two named angles are not functions of the spectrum: the spectrum carries $(\log\varrho,\theta_{\mathrm{pha}})$ while the frame carries $(\theta_{\mathrm{rap}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r})$ up to the sheet, and the direction between the axes is the missing datum.

A symmetry the axis count hides: conjugating by a rotation about the boost axis, $\tilde U\mapsto\tilde R_{\xi_{\mathrm{pot}}}\tilde U\tilde R_{\xi_{\mathrm{pot}}}^{*}$ with $\tilde R_{\xi_{\mathrm{pot}}}=\exp(\tfrac{\xi_{\mathrm{pot}}}{2}\vec u_{\mathrm b})$, fixes the boost factor (the rotation commutes with $\tilde U_\Psi$), rotates the rotation axis about the boost axis, and preserves the eigenvalues — so one spectrum carries a one-parameter family of frames in which only the azimuth of the rotation axis about the boost axis changes. For the worked element the eigenvalues are $1.624811-1.300243i$ and $0.375189+0.300243i$ at $\xi_{\mathrm{pot}}=0$, $0.3$, $1$ and $2.5$ radians alike, to six decimal places: the frames differ, the spectrum does not.

### 6. The two discrete choices, the weights, and the degenerate case

The order: nothing in the spectrum says which eigenvalue goes with which projector; exchanging them replaces $\mu$ by $\mu^{-1}$, that is, reverses the sign of the parameter, so the order is the choice of sign of the rapidity or angle, fixed by requiring $\theta_{\mathrm{rap}}\ge0$ — a convention, since the boost along $\vec u$ with rapidity $\theta_{\mathrm{rap}}$ equals the boost along $-\vec u$ with $-\theta_{\mathrm{rap}}$ and the spectrum is the same. The sheet: $\tilde U$ and $-\tilde U$ are different elements with different spectra and the same transformation, so a statement about the spectrum is a statement about the rotor and not the transformation, and the sheet must be fixed separately, by positivity of the boost factor.

The eigenvalues are the two Weyl weights: the fundamental representation has weights $w_\pm=\pm\tfrac12$ and the adjoint has roots $\pm\alpha$, so the fundamental's eigenvalues are $\pm\tfrac12\alpha$ — one factor of two, the same factor that makes the fundamental a spinor rather than a vector; the weights sum to zero (the determinant is one), and with the Weyl vector $\rho=\tfrac12\alpha$ the shifted weights are $\{0,1\}$, the two integers labelling a two-level system — which is why the eigenvalues are written as $e^{\pm\theta_{\mathrm{rap}}/2}$ rather than as a symmetric pair about one, and why the second Casimir's eigenvalues are $m(m+1)$ rather than $m^{2}$. This is not a tautology: the weights are linear functionals on the Cartan subalgebra computed from the root system and exist before any exponential; the content is that exponentiating a weight functional evaluated on a generator reproduces the matrix eigenvalue.

Degeneracy: $\eta_+=\eta_-$ requires $\operatorname{tr}^{2}=4$, that is $H_t^{2}=1$; for a Hermitian unit-norm element $H_t$ real with $1=H_t^{2}-\sum\lvert H_{\imath}\rvert^{2}$, so $H_t^{2}\ge1$ with equality if and only if the vector part vanishes. Hence $\eta_+=\eta_-$ if and only if $\tilde H=\pm e_t$: at $e_t$ both eigenvalues are $1$ and the projectors are undefined; at $-e_t$ both are $-1$ and the element is not Hermitian positive, hence not an admissible boost factor. The limit $\theta_{\mathrm{rap}}\to\infty$ is *not* degenerate: the eigenvalues run to $\infty$ and $0$ and stay distinct — a reader who expects degeneracy at the speed of light looks in the wrong place; the degenerate end is $\theta_{\mathrm{rap}}=0$, the identity. For a rotation the eigenvalues coincide exactly when $\theta_{\mathrm{rot}}\in\{0,2\pi\}$ — the same two elements, $\pm e_t$, and for the same reason, total scalar action.

## What the Article Does Not Claim

- The spectrum does not determine the frame, and the class of frames sharing a spectrum is positive-dimensional — of dimension two.
- The two named angles are not functions of the spectrum, and the parallel-axis formula for $Q_t$ is wrong when the axes are not parallel.
- The spectrum carries one bit the transformation does not (the sheet), so statements about it are about the rotor, not the congruence class.
- The speed-of-light limit is not the degenerate case, and the eigenvalues stay distinct at every finite rapidity.

## Five-Sentence Summary

1. Two eigenvalues with product one give one complex number, hence two real parameters — a boost magnitude and a rotation angle — while the rotor has six.
2. The count is exact: four normal parameters split into two spectral plus a two-sphere of axes, and six general parameters into two plus four, the extra two measuring the failure of normality, which is the Thomas–Wigner rotation.
3. The spectrum misses the axis, the eigenbasis, the order and the sheet, and the counterexample is two boosts of equal rapidity along different axes, whose matrices differ by $0.821505$ at rapidity $0.8$.
4. Adding the two eigenprojectors fixes the element, and the worked element shows why: its spectrum read by the normal-case formulas returns $1.466$ and $1.350$ instead of $1.763$ and $1.571$, the missing datum being the cosine of the angle between the axes.
5. The two remaining choices are discrete — the order, fixed by $\theta_{\mathrm{rap}}\ge0$, and the sheet, fixed by positivity — and the eigenvalues themselves are the two Weyl weights, $\pm\tfrac12$ of the roots.

## One-Sentence Version

Two eigenvalues carry the size of a boost and the size of a rotation and nothing else: the direction, the eigenbasis, the sheet and the order must be supplied separately, and the datum the spectrum most quietly omits is the angle between the two axes.

## What This Simplification Omits

- The proof of unitary diagonalisability, the dimension-count derivations, the weight and root computations in full, the remaining verification runs, and the Summary of Notation and Further Reading.

Kept: the product-one statement with both eigenvalues; the modulus and phase readings with $\theta_{\mathrm{pha}}=\theta_{\mathrm{rot}}/2$; both families' spectra; the normality definition with its examples and the failure for general elements; the residual diagonal freedom and the circle; both dimension counts; both lists of what is and is not determined; the sheet-bit comparison; the counterexample with conjugacy, both-dimensionality and the $0.8$/$1.491825$/$0.670320$/$0.821505$ check; the projector completeness with all four conditions, the $S^{2}$ parametrisation and the stretch/squeeze reading; the five-row data table; the two-dimensional class with $\mathbb{Z}_2$; the worked element with its full word, both eigenvalues, both moduli, both arguments, sum and product; both normal-case readings and both gaps; the $Q_t$ formula with $c=\cos\gamma$ and the numerical substitution; the parallel-axis error; the conjugacy-about-the-boost-axis family with $\xi_{\mathrm{pot}}=0,0.3,1,2.5$; the order and sheet choices with the $\theta_{\mathrm{rap}}\ge0$ convention; the weight/root dictionary with $\rho$ and both consequences; the non-tautology remark; the degeneracy criterion with the $H_t^{2}\ge1$ argument and both elements; and the speed-of-light correction.
