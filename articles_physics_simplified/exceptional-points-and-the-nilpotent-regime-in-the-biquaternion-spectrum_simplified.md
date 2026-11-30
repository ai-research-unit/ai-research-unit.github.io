# __Exceptional Points and the Nilpotent Regime in the Biquaternion Spectrum (simplified)__

----> <a href="../articles_physics/exceptional-points-and-the-nilpotent-regime-in-the-biquaternion-spectrum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spectrum of $\tilde Q=Q_te_t+\vec Q$ degenerates exactly when $B^{2}=(\vec Q,\vec Q)=0$, and the scalar part decides which degeneracy lies there: $\vec Q=0$ gives a diabolic point (semisimple, minimal polynomial $X-Q_t$), while $\vec Q\ne0$ gives an exceptional point — a single Jordan block in which the two eigenvalues coalesce, the eigenprojections diverge, and a perturbation splits the eigenvalues as $\sqrt{\epsilon}$, not $\epsilon$.

**Symbols:** $\tilde Q=Q_te_t+\vec Q$ a biquaternion with scalar part $Q_t$ and vector part $\vec Q$; $(\vec Q,\vec Q)$ the complex bilinear form on the vector part; $B$ the branch with $B^{2}=(\vec Q,\vec Q)$; $\eta_\pm=Q_t\pm iB$ the eigenvalues; $p_{\tilde Q}(X)$ the characteristic polynomial; $\mathcal D_{\mathrm{disc}}$ its discriminant; $\tilde\Pi_{\mathrm{id},\pm}$ the eigenprojections with axis $\vec Z=-i\vec Q/B$; $\mathsf M_2$ the $2\times2$ matrix model; $\tilde\pi_{\mathrm{nil}}$ the nilpotent with $\tilde\pi_{\mathrm{nil}}^{2}=0$; $\epsilon$ the family parameter.

## The Load-Bearing Ideas

### 1. The discriminant, and the two degeneracies

The characteristic polynomial and discriminant are $p_{\tilde Q}(X)=X^{2}-2Q_tX+\langle\tilde Q\rangle_{\natural}$ and $\mathcal D_{\mathrm{disc}}=4(Q_t^{2}-\langle\tilde Q\rangle_{\natural})=-4B^{2}$, so the spectrum degenerates exactly on $B=0$ — one complex equation on the vector part, hence two real equations, the isotropic cone $(\vec Q,\vec Q)=0$ of the complexified vector space. The minimal polynomial then separates the cases: for $\vec Q=0$ it is $X-Q_t$ with normal form $\operatorname{diag}(Q_t,Q_t)$, a diabolic degeneracy; for $\vec Q\ne0$ it is $(X-Q_t)^{2}$ with normal form a Jordan block, an exceptional degeneracy. A real vector part has $(\vec Q,\vec Q)=\sum_\imath Q_\imath^{2}$ vanishing only at $\vec Q=0$; a Hermitian element has $\vec Q=i\vec q$ with $(\vec Q,\vec Q)=-\sum_\imath q_\imath^{2}$, also vanishing only at zero — so both real and Hermitian cases admit only the diabolic kind.

### 2. At the exceptional point the projections disappear

With $\vec Q\ne0$ and $B=0$ both eigenvalues equal $Q_t$, while the non-degenerate eigenprojections $\tilde\Pi_{\mathrm{id},\pm}=\frac12(e_t\pm\vec Z)$ with $\vec Z=-i\vec Q/B$, $\vec Z^{2}=e_t$, are undefined at $B=0$: as $B\to0$ the coefficients of the axis are of order $1/B$ and leave every bounded set, so the two idempotents do not coalesce — they disappear. The element is a single Jordan block: $\mathsf M_2(\tilde Q)\sim Q_tI_2+\mathsf M_2(\tilde\pi_{\mathrm{nil}})$ with $\mathsf M_2(\tilde\pi_{\mathrm{nil}})^{2}=0$. Two normal forms follow: the invertible Jordan case $Q_t\ne0$ has $\tilde Q=Q_te_t+\tilde\pi_{\mathrm{nil}}$, is invertible, has exponential $e^{Q_t}(e_t+\tilde\pi_{\mathrm{nil}})$ and logarithm $\operatorname{Log}\tilde Q=\operatorname{Log}Q_t\,e_t+\vec Q/Q_t$; the nilpotent case $Q_t=0$ has $\tilde Q=\tilde\pi_{\mathrm{nil}}$, is not invertible, has $\exp(\tilde\pi_{\mathrm{nil}})=e_t+\tilde\pi_{\mathrm{nil}}$ with inverse $e_t-\tilde\pi_{\mathrm{nil}}$, and has no logarithm at all. So the exponential of a nilpotent is invertible, while the nilpotent itself is not: the exceptional point is outside the image of the exponential when $Q_t=0$, and inside it, on a Jordan fibre, when $Q_t\ne0$.

### 3. The square-root splitting

For a linear family $\tilde Q(\epsilon)=\tilde Q_0+\epsilon\tilde Q_1$ with $\tilde Q_0$ on the discriminant, $B(\epsilon)^{2}=2\epsilon(\vec Q_0,\vec Q_1)+\epsilon^{2}(\vec Q_1,\vec Q_1)$, and for a generic direction $B(\epsilon)=\sqrt{2\epsilon(\vec Q_0,\vec Q_1)}(1+O(\epsilon))$, so $\eta_\pm(\epsilon)=Q_t(\epsilon)\pm iB(\epsilon)$ splits as $\sqrt{\epsilon}$, not $\epsilon$ — the defining behaviour of an exceptional point, the two eigenvalues being the two branches of a square root. The formula is a statement about a chosen family and direction: the algebra supplies the normal form at the point, not the family, and a different direction can give a different coefficient.

### 4. Diabolic and exceptional are different normal forms

| Question | Diabolic point | Exceptional point |
| --- | --- | --- |
| Condition | $\vec Q=0$ | $B=0$, $\vec Q\ne0$ |
| Minimal polynomial | $X-Q_t$ | $(X-Q_t)^{2}$ |
| Eigenvectors | every vector | one, up to scale |
| Eigenprojections | every complete pair, not unique | none |
| Centraliser | all of $\mathbb{B}$ | $\{ae_t+b\vec Q\}$ |
| Idempotents in the centraliser | every idempotent | only $0$ and $e_t$ |
| Response to a perturbation | linear | square root |
| Matrix normal form | $\operatorname{diag}(Q_t,Q_t)$ | one Jordan block |

A diabolic point is a degeneracy with the algebra still semisimple — the kind of a Dirac point where two bands touch with independent states; an exceptional point is a degeneracy with the algebra non-semisimple; the diabolic is the only degeneracy available in the Hermitian sector.

### 5. The readings, and the pole order

The readings: an exceptional point is the coalescence of two modes, as in non-Hermitian physics where two resonances of an open system are tuned until they coincide; the Jordan block is a one-way coupling, the nilpotent mapping the missing direction onto the surviving one; the square-root splitting is the measured mark; the nilpotent is not a particle — $\vec Q$ with $\vec Q^{2}=0$ is the complex isotropic model of a lightlike direction, not a four-momentum and not a real lightlike displacement, which has $Q_t\ne0$. The unipotent line $\exp(tN)=e_t+tN$ is a reversible motion with a zero-divisor velocity, invertible for every finite $t$. And the decisive one: a repeated root is a pole of order two, so the resolvent of $Q_tI_2+\mathsf M_2(\tilde\pi_{\mathrm{nil}})$ is $(z-Q_t)^{-1}I_2+(z-Q_t)^{-2}N$, while the diabolic normal form $Q_tI_2$ gives only a simple pole; the transform $\frac{1}{2\pi i}\oint\frac{\exp(i\theta_{\mathrm{frt}})e^{\kappa_{\mathrm{dmp}}t}}{(\zeta-Q_t)^{2}}d\zeta=it\exp(iQ_tt)$ shows the direction the nilpotent acts on responds with an amplitude growing linearly, while the diabolic direction's is bounded — the two degeneracies have the same spectrum and different pole orders, which is why a spectrum alone cannot distinguish them.

## What the Article Does Not Claim

The spectrum, the eigenprojections, the spectral-degenerate cone and the Jordan form are the companion articles' results; this article owns the question, not the theorem. The algebra supplies the normal form at a point, not a family: an exceptional point is a property of a parametrised family, and the biquaternion alone is only a Jordan block; the $\sqrt{\epsilon}$ law needs the family and the direction. The exceptional locus is complex, so a physical reading of an exceptional point requires a non-Hermitian effective description. A resonance pole is not an exceptional point: the pole $z_\star=E_0+\mathcal E_{\mathrm{shift}}-\frac{i}{2}\Gamma$ is a complex eigenvalue of the centre. And an exceptional point is not a measurement: the eigenprojections disappear, so the Born rule has nothing to project on.

## Five-Sentence Summary

1. The spectrum degenerates exactly where $B^{2}=(\vec Q,\vec Q)=0$, and the scalar part picks diabolic from exceptional.
2. At an exceptional point the eigenvalues coalesce and the eigenprojections diverge, leaving a single Jordan block.
3. The invertible Jordan case has a logarithm and an invertible exponential; the nilpotent case has no logarithm, though its exponential is invertible.
4. A linear perturbation splits the eigenvalues as $\sqrt{\epsilon}$, the defining signature of the exceptional point.
5. The same spectrum with pole order two rather than one is why the two degeneracies differ, and why a spectrum alone cannot tell them apart.

## One-Sentence Version

Where the biquaternion spectrum degenerates with a nonzero vector part, the element becomes a Jordan block whose eigenvalues split as $\sqrt{\epsilon}$ and whose eigenprojections vanish, in contrast with the semisimple diabolic degeneracy at zero vector part.

## What This Simplification Omits

- The source table of prerequisite results; the full centraliser computation; the detailed resolvent discussion; the notation table and further reading.

Kept: the claim; the symbol list; the discriminant and both normal forms; the disappearance of the projections, both normal forms with their exponentials and logarithms; the square-root splitting; the eight-row diabolic/exceptional table; the readings including the pole-order argument; all five disclaimers.
