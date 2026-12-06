# __Exceptional Points and the Nilpotent Regime in the Biquaternion Spectrum__

----> <a href="exceptional-points-and-the-nilpotent-regime-in-the-biquaternion-spectrum_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

An exceptional point is a degeneracy at which two eigenvalues coincide **and** the two eigenstates merge into one. It is not the same as a degeneracy at which the eigenvalues coincide and the eigenstates stay independent. The first is a Jordan block, the second is a diagonalisable block, and only the first has no eigenprojections.

The biquaternion spectrum has both. For $\tilde Q=Q_te_t+\vec Q$ the eigenvalues are $\eta_{\pm}=Q_t\pm iB$ with $B^2=(\vec Q,\vec Q)$. They coincide exactly when $B=0$. If $\vec Q=0$ the element is central and semisimple: the degeneracy is diabolic. If $\vec Q\neq0$ and $B=0$ the element is a single Jordan block: the degeneracy is exceptional. The second case is the subject of this article.

The article owns the question, not the theorem. The spectrum and the eigenprojections are those of *The Biquaternion Eigenvalue Decomposition*; the spectral-degenerate cone and the Jordan normal form are those of *The Spectrum of a Biquaternion*. The exponential of the nilpotent is that of *Biquaternion Elementary Functions*. What is added here is the reading of the degenerate point, the distinction from the diabolic point, the two normal forms, and the boundary of the physical claim.

## The Results It Uses

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| The spectrum, the characteristic polynomial and the discriminant | [The Biquaternion Eigenvalue Decomposition](../../../articles_maths/the-biquaternion-eigenvalue-decomposition.html) |
| The eigenprojections and the Hermitian case | [The Biquaternion Eigenvalue Decomposition](../../../articles_maths/the-biquaternion-eigenvalue-decomposition.html) |
| The spectral-degenerate cone and the Jordan normal form | [The Spectrum](../../../articles_maths/the-spectrum-of-a-biquaternion.html) |
| The exponential in the nilpotent regime | [Biquaternion Elementary Functions](../../../articles_maths/biquaternion-elementary-functions.html) |
| The logarithm of a Jordan block | [Biquaternion Elementary Functions](../../../articles_maths/biquaternion-elementary-functions.html) |
| The two strata of the zero-divisor cone | *The Complete Polar Decomposition of an N-Regular Biquaternion* |
| The nilpotents and their square-zero property | [Nilpotents](../../../articles_maths/the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html) |

## The Discriminant and the Degeneracy

The characteristic polynomial and its discriminant are

$$
\boxed{\;p_{\tilde Q}(X)=X^2-2Q_tX+\langle\tilde Q\rangle_{\natural},
\qquad
\mathcal{D}_{\mathrm{disc}}=4\left(Q_t^2-\langle\tilde Q\rangle_{\natural}\right)=-4B^2\;}.
$$

The spectrum degenerates exactly on the discriminant locus $\mathcal{D}_{\mathrm{disc}}=0$, that is, on $B=0$. That locus is one complex equation on the vector part, hence two real equations: the **isotropic cone** $(\vec Q,\vec Q)=0$ of the complex vector space, of real dimension four inside the six real dimensions of $\vec Q$.

The scalar part decides which degeneracy lies there.

| Condition | $\vec Q$ | Minimal polynomial | Normal form of $\mathsf M_2(\tilde Q)$ | Degeneracy |
| --- | --- | --- | --- | --- |
| $B=0$ | $\vec Q=0$ | $X-Q_t$ | $\operatorname{diag}(Q_t,Q_t)$ | diabolic |
| $B=0$ | $\vec Q\neq0$ | $(X-Q_t)^2$ | $\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$ | exceptional |

A real vector part has $(\vec Q,\vec Q)=\sum_{\imath\in\{x,y,z\}} Q_{\imath}^2$, which vanishes only at $\vec Q=0$. A Hermitian element has $\vec Q=i\vec q$ with $\vec q$ real, and $(\vec Q,\vec Q)=-\sum_{\imath\in\{x,y,z\}} q_{\imath}^2$, which also vanishes only at $\vec Q=0$. The exceptional locus therefore contains no real vector part and no Hermitian element: **an exceptional point needs complex, non-Hermitian coefficients.** That is the algebraic reason the phenomenon belongs to the non-Hermitian programme and not to the Hermitian spectral theorem.

## The Exceptional Point

**The eigenvalues coalesce and the eigenprojections diverge.**

Let $\vec Q\neq0$ and $B=0$. The eigenvalues are both $Q_t$. The eigenprojection formula of the non-degenerate regime is

$$
\tilde\Pi_{\mathrm{id},\pm}=\frac12\left(e_t\pm\vec{Ζ}\right),
\qquad
\vec{Ζ}=-\frac{i\vec Q}{B},
\qquad
\vec{Ζ}^2=e_t,
$$

and it is not defined at $B=0$. In the exceptional approach, with $\vec Q\to\vec Q_0\neq0$ and $B\to0$, the axis $\vec{Ζ}$ has coefficients of order $1/B$ and leaves every bounded set. The two idempotents do not coalesce; they disappear. There is no pair of nonzero orthogonal idempotents in the centraliser of $\tilde Q$, because that centraliser is $\{ae_t+b\vec Q\}$ and its only idempotents are $0$ and $e_t$.

The element is a single Jordan block. In the matrix model,

$$
\boxed{\;\mathsf M_2(\tilde Q)\sim
\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}
=Q_tI_2+\mathsf M_2(\tilde\pi_{\mathrm{nil}}),
\qquad
\mathsf M_2(\tilde\pi_{\mathrm{nil}})=\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
\mathsf M_2(\tilde\pi_{\mathrm{nil}})^2=0\;}.
$$

The two normal forms are separated by the scalar part.

| Case | Condition | Normal form | Unit? | Exponential |
| --- | --- | --- | --- | --- |
| Invertible Jordan | $B=0$, $\vec Q\neq0$, $Q_t\neq0$ | $Q_t e_t+\tilde\pi_{\mathrm{nil}}$, $\tilde\pi_{\mathrm{nil}}^2=0$ | yes | $e^{Q_t}(e_t+\tilde\pi_{\mathrm{nil}})$ |
| Nilpotent | $B=0$, $\vec Q\neq0$, $Q_t=0$ | $\tilde\pi_{\mathrm{nil}}$, $\tilde\pi_{\mathrm{nil}}^2=0$ | no | $e_t+\tilde\pi_{\mathrm{nil}}$ |

The second row is the sharp one. The element $\tilde\pi_{\mathrm{nil}}$ is a nonzero zero divisor, yet $\exp(\tilde\pi_{\mathrm{nil}})=e_t+\tilde\pi_{\mathrm{nil}}$ is invertible, with inverse $e_t-\tilde\pi_{\mathrm{nil}}$. The exponential of a nilpotent is unipotent, and the unipotent line $h_t\mapsto e_t+t\tilde\pi_{\mathrm{nil}}$ is a line of invertibles whose tangent at the identity is a zero divisor. The zero divisor is the velocity of the line, not a point of it.

The logarithm exists in the first row and fails in the second. In the invertible row,

$$
\operatorname{Log}\tilde Q=\operatorname{Log}Q_t\,e_t+\frac{\vec Q}{Q_t},
$$

and in the nilpotent row the element has no logarithm at all, because it is not invertible. The exceptional point itself is therefore not a point of the image of the exponential when $Q_t=0$, and it is a point of the image, on a Jordan fibre, when $Q_t\neq0$.

### The Square-Root Splitting

The eigenvalue splitting near the point is the mark of the Jordan block. Take a linear family

$$
\tilde Q(\epsilon)=\tilde Q_0+\epsilon\tilde Q_1,
\qquad
B(\epsilon)^2=2\epsilon(\vec Q_0,\vec Q_1)+\epsilon^2(\vec Q_1,\vec Q_1),
$$

with $\tilde Q_0$ on the discriminant. For a generic direction $(\vec Q_0,\vec Q_1)\neq0$,

$$
\boxed{\;B(\epsilon)=\sqrt{2\epsilon(\vec Q_0,\vec Q_1)}\left(1+O(\epsilon)\right),
\qquad
\eta_{\pm}(\epsilon)=Q_t(\epsilon)\pm iB(\epsilon)\;}.
$$

The splitting is of order $\sqrt{\epsilon}$, not $\epsilon$. That is the defining behaviour of an exceptional point: a perturbation that is linear in the parameter produces a square-root response, because the two eigenvalues are the two branches of a square root. The sign of the branch is a choice, and the two branches meet at $\epsilon=0$.

The square root is also the boundary of the reading. The formula is a statement about a chosen family and a chosen direction; the algebra supplies the normal form at the point, not the family. A different direction can give a different coefficient, and a direction with $(\vec Q_0,\vec Q_1)=0$ gives a splitting of higher order. The $\sqrt{\epsilon}$ law is generic, not universal.

## Diabolic and Exceptional

The two degeneracies are different normal forms, and the difference is visible without a family.

| Question | Diabolic point | Exceptional point |
| --- | --- | --- |
| Condition | $\vec Q=0$ | $B=0$, $\vec Q\neq0$ |
| Minimal polynomial | $X-Q_t$ | $(X-Q_t)^2$ |
| Eigenvectors | every vector | one, up to scale |
| Eigenprojections | every complete pair, not unique | none |
| Centraliser | all of $\mathbb{B}$ | $\{ae_t+b\vec Q\}$ |
| Idempotents in the centraliser | every idempotent | only $0$ and $e_t$ |
| Response to a perturbation | linear | square root |
| Matrix normal form | $\operatorname{diag}(Q_t,Q_t)$ | one Jordan block |

A diabolic point is a degeneracy of the spectrum with the algebra still semisimple. A Dirac point in a band structure is of this kind when the two bands touch with independent states. An exceptional point is a degeneracy with the algebra non-semisimple: the two states have become one. The names are standard in the non-Hermitian literature, and the table is the translation of the two normal forms into the biquaternion spectrum.

The diabolic case is the scalar vertex of *The Eigenbasis of a Spectrally Regular Biquaternion*, §*The Boundary*, and it is the only degeneracy available in the Hermitian sector. The exceptional case is the non-semisimple class, and it is the only one that destroys the eigenprojections. The two are not two degrees of a single phenomenon: one is a coincidence of eigenvalues, the other is a coincidence of eigenvalues and eigenvectors.

## Physical Readings

- **The exceptional point is a coalescence of two modes.** The two eigenvalues meet and the two eigenstates become one. The reading is the standard one of non-Hermitian physics: two resonances of an open system are tuned until they coincide, and beyond the point the two branches exchange character.
- **The Jordan block is a one-way coupling.** The matrix $Q_tI_2+\mathsf M_2(\tilde\pi_{\mathrm{nil}})$ has one eigenvector; the nilpotent $\mathsf M_2(\tilde\pi_{\mathrm{nil}})$ maps the missing direction onto the surviving one. The reading is a mode that decays into another with no return, the algebraic skeleton of a unidirectional coupling.
- **The square-root splitting is the measured mark.** A perturbation $\epsilon$ produces a frequency splitting $\propto\sqrt{\epsilon}$, and the two branches are the two sides of one square root. The reading is the standard interpolation of an exceptional-point sensor, and it is a statement about the family, not about the point alone.
- **The nilpotent is not a particle.** $\vec Q$ with $\vec Q^2=0$ is the complex isotropic model of a lightlike direction, not a four-momentum, and not a real lightlike displacement either, since that has $Q_t\neq0$ and lies in $\Sigma_{01}$; the photon of the massless spectrum is a complex multiple of an idempotent, not a nilpotent. The nilpotent stratum of the cone is the other boundary stratum, and the two must not be identified.
- **The unipotent line is a reversible motion with a zero-divisor velocity.** $\exp(tN)=e_t+tN$ is invertible for every finite $t$. The reading is that a reversible process can have a non-invertible infinitesimal generator in the limit, and the algebra keeps the two apart.
- **A repeated root is a pole of order two, and the transform is where pole order lives.** The resolvent of the normal form $Q_tI_2+\mathsf M_2(\tilde\pi_{\mathrm{nil}})$ is $(z-Q_t)^{-1}I_2+(z-Q_t)^{-2}N$, while the diabolic normal form $Q_tI_2$ gives only the first term. Inverting the frequency transform,

$$
\frac{1}{2\pi i}\oint\frac{\exp(i\theta_{\mathrm{frt}})e^{\kappa_{\mathrm{dmp}}t}}{(\zeta-Q_t)^{2}}\,d\zeta=i\,t\,\exp(iQ_t t),\qquad \theta_{\mathrm{frt}}=\operatorname{Re}\zeta\,t,\ \kappa_{\mathrm{dmp}}=-\operatorname{Im}\zeta,
$$

so the direction the nilpotent acts on responds with an amplitude that grows linearly, while the diabolic direction's is bounded. **The two degeneracies have the same spectrum and different pole orders**, which is exactly why a spectrum alone cannot tell them apart and a resolvent can.

## Limits

The algebra supplies the normal form at a point, not a family. An exceptional point is a property of a parametrised family of elements, and the biquaternion alone is only a Jordan block. The $\sqrt{\epsilon}$ law needs the family and the direction, and the algebra does not supply either.

The exceptional locus is complex. For a real vector part, and for every Hermitian element, $B=0$ forces $\vec Q=0$, so the degeneracy is diabolic. The physical reading of an exceptional point therefore requires a non-Hermitian effective description, and the step from an open system to a non-Hermitian element is an interpretation, not a theorem.

A resonance pole is not an exceptional point. The pole $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ of *The Unstable State and the Complex Energy Pole in Biquaternionic Form* is a complex eigenvalue of the centre, a point of the resolvent; it is not a degeneracy of the biquaternion spectrum and it does not require a Jordan block. The two complex-energy phenomena are different, and the article keeps them apart.

An exceptional point is not a measurement. The eigenprojections disappear at the point, so the Born rule has nothing to project on. The probability calculus of a non-normal element is the subject of *Biorthogonal Quantum Mechanics and the Biquaternion Spectrum*, and it needs a metric that the exceptional point does not supply.

## Summary

- The spectrum of $\tilde Q=Q_te_t+\vec Q$ degenerates exactly when $B^2=(\vec Q,\vec Q)=0$.
- The scalar part separates a diabolic point ($\vec Q=0$, semisimple) from an exceptional point ($\vec Q\neq0$, a Jordan block).
- At an exceptional point the two eigenvalues coalesce, the eigenprojections diverge, and the centraliser contains no nontrivial idempotent pair.
- The invertible Jordan normal form is $Q_t e_t+\tilde\pi_{\mathrm{nil}}$ with $\tilde\pi_{\mathrm{nil}}^2=0$ and $Q_t\neq0$; the nilpotent normal form is $\tilde\pi_{\mathrm{nil}}$ with $\tilde\pi_{\mathrm{nil}}^2=0$ and $Q_t=0$.
- The exponential is $\exp(Q_te_t+\vec Q)=e^{Q_t}(e_t+\vec Q)$; in particular $\exp(\tilde\pi_{\mathrm{nil}})=e_t+\tilde\pi_{\mathrm{nil}}$ is invertible although $\tilde\pi_{\mathrm{nil}}$ is a zero divisor.
- A linear perturbation splits the eigenvalues as $\sqrt{\epsilon}$ for a generic direction; the law belongs to the family, not to the point.
- No exceptional point exists for a real vector part or for a Hermitian element; the phenomenon needs complex coefficients.
- A diabolic point is a degeneracy with a diagonalisable block, an exceptional point a degeneracy with a Jordan block; only the second lies in the Jordan regime.
- The algebra gives the normal form, not the family; a resonance pole is not an exceptional point; the point carries no probability rule.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\tilde Q=Q_te_t+\vec Q$ | a general biquaternion, $Q_t\in\mathbb{C}$, $\vec Q\in\mathbb{C}^3$ |
| $(\vec X,\vec Y)$ | the complex bilinear form $X_xY_x+X_yY_y+X_zY_z$ on the vector part |
| $B^2=(\vec Q,\vec Q)$ | the complex norm squared of the vector part |
| $\eta_{\pm}=Q_t\pm iB$ | the two eigenvalues |
| $\mathcal{D}_{\mathrm{disc}}=-4B^2$ | the discriminant of the characteristic polynomial |
| $\vec{Ζ}=-i\vec Q/B$ | the pure root of $+1$ of the non-degenerate regime, defined for $B\neq0$ |
| $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\vec{Ζ})$ | the eigenprojections, defined for $B\neq0$ |
| $\tilde\pi_{\mathrm{nil}}$ | a nonzero nilpotent, $\tilde\pi_{\mathrm{nil}}^2=0$ |

## Further Reading

- [The Biquaternion Eigenvalue Decomposition](../../../articles_maths/the-biquaternion-eigenvalue-decomposition.html), for the spectrum and the eigenprojections, and [The Spectrum](../../../articles_maths/the-spectrum-of-a-biquaternion.html) for the spectral-degenerate cone and the Jordan normal form.
- [Biquaternion Elementary Functions](../../../articles_maths/biquaternion-elementary-functions.html), for the exponential and the logarithm in the nilpotent regime.
- *The Complete Polar Decomposition of an N-Regular Biquaternion*, for the boundary of the word and the two strata of the cone.
- [Nilpotents](../../../articles_maths/the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the nilpotents and their square-zero property.
- [The Group of Invertibles, the Cone and the Orders](../../../articles_physics/the-group-of-invertibles-the-cone-and-the-orders.html), for the nilpotent stratum read physically and its distinction from the photon.
- [Biorthogonal Quantum Mechanics and the Biquaternion Spectrum](../../../articles_physics/biorthogonal-quantum-mechanics-and-the-biquaternion-spectrum.html), for the probability calculus of a non-normal element.
- [The Unstable State and the Complex Energy Pole in Biquaternionic Form](../../../articles_physics/the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form.html), for the resonance pole, which is not an exceptional point.
