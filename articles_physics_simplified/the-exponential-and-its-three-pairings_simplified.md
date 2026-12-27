# __The Exponential and Its Three Pairings (simplified)__

----> <a href="../articles_physics/the-exponential-and-its-three-pairings.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every invertible-off-the-cone element has one word — $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with $\tilde U_{\mathrm b}=\exp(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$ and $\tilde u_{\mathrm r}=\exp(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r})$, eight real parameters in a chart on the group of invertibles — and four factors can be bracketed in exactly three ways, giving three pairings whose first factors are a complex scalar, a real quaternion and a Hermitian positive element, only one of which is total.

**The potency name.** The word exists off the N-null cone; on $\Sigma_{10}$ the unit factor is a **scaled unipotent**, $\tilde Q/Q_t=e_t+$ a nilpotent.

## The Load-Bearing Ideas

### 1. The word: a scale, a phase, a boost, a rotor

The parameter count is $1+1+(1+2)+(1+2)=8$, the real dimension of the group of invertibles, so the word is a chart on that group and not on the algebra: it says what an element is at one instant, not how it got there. The seven data are $\varrho=\sqrt{\lvert N\rvert}$ (the scale, with $N=Q_t^{2}+B^{2}$ the norm and $B^{2}$ the square of the vector part), $\theta_{\mathrm{pha}}=\tfrac12\operatorname{Arg}N$ (the phase), $\cosh\theta_{\mathrm{rap}}=\lVert\tilde Q\rVert^{2}/\lvert N\rvert$ (the rapidity), the boost axis from the imaginary parts of the cross products, and the rotor recovered from the rest. Verified: on three random elements of $\Sigma_{11}$ (the apotent stratum) ($N\neq0$, $B^{2}\neq0$) the reconstruction differs from the original by at most $1.5\times10^{-16}$, and the two unit factors have norm one to $1\times10^{-16}$. The word is unique up to the directions where an axis is undefined. The eigenvalues are $\eta_\pm=Q_t\pm iB$, distinct and nonzero exactly on $\Sigma_{11}$, coalescent on $\Sigma_{10}$ ($N\neq0$, $B^{2}=0$); their product is the norm and their sum twice the trace.

### 2. Two walls, and only one is fatal

At the N-null cone $N=0$ the scale collapses and the rapidity diverges in the same breath, and the product has a finite limit that is an N-null element. At the spectral cone $B^{2}=0$ the word has a finite limit and the eigenbasis does not: the two eigenvalues coalesce, the minimal polynomial becomes a square, and the idempotents diverge while the Cartan factors converge. The polar decomposition is continuous across the spectral wall and the spectral decomposition is not, and that asymmetry is the sharpest mathematical statement in the section.

### 3. Three bracketings, three moduli

| pairing | first factor | second factor | norm of the first | norm of the second |
|---|---|---|---|---|
| Hamilton | $\varrho\,e^{i\theta_{\mathrm{pha}}}$, a complex scalar | $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | $e_t$ |
| quaternion | $\tilde q=\varrho\tilde u_{\mathrm r}$, a real quaternion | $\exp(i\tilde\Theta)=e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}$ | $e^{2i\theta_{\mathrm{pha}}}$ |
| Cartan | $\tilde Q_H=\varrho\tilde U_{\mathrm b}$, Hermitian positive | $\tilde Q_0=e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}$, $*$-unitary | $\varrho^{2}$ | $e^{2i\theta_{\mathrm{pha}}}$ |

The first factor's kind is the pairing's contribution: a complex scalar is invariant under every conjugation, a real quaternion is a spatial frame, a Hermitian positive element is an amplitude — the three pairings are three answers to the question what of an element survives a motion of the algebra, and the answers differ because the motions differ. They are three readings of one element and not three summands of it: the first factors have real dimensions $4$, $2$ and $4$, which add to $10$ against the algebra's $8$, and the redundancy is exactly the scale $\varrho$, which all three carry — so no statement of the form $\tilde Q=\tilde q+\varrho e^{i\theta_{\mathrm{pha}}}+\tilde Q_H$ exists, and no conservation law attaches to a factor.

The domains are not nested, and the Cartan pairing is the reference because its domain contains the others. Cartan is total on the complement of the N-null cone (both factors are functions of the element alone); Hamilton needs $B^{2}\neq0$ because its axis is $\vec U=\vec Q/B$ with $\vec U^{2}=-e_t$; the quaternion construction needs the real quaternion part of $\tilde Q$ invertible, which is a condition on the element's real part, not the modulus's. The witness $i\vec e_x+i\vec e_y$ has norm $-2$, so the quaternion factorisation exists, and real part $0$, so its construction does not; $i\vec e_x$ is missed by both partial pairings and caught by Cartan; $e_t+i\vec e_x$ lies on the N-null cone and no pairing exists. Verified: Hamilton reproduces $\tilde Q$ to $1.3\times10^{-15}$ with unit second factor to $2.4\times10^{-15}$; the quaternion product to $1.8\times10^{-15}$ with real-quaternion modulus to $3\times10^{-16}$ and $N(\tilde q)=\varrho^{2}$ to $2\times10^{-15}$; Cartan has $\tilde Q_H$ Hermitian to $0$, $\tilde Q_H^{2}=\tilde Q\tilde Q^{*}$ to $8.9\times10^{-16}$, $\tilde Q_0\tilde Q_0^{*}=e_t$ to $6.6\times10^{-16}$ and the product to $4.0\times10^{-16}$.

The two Cartan exponents lie in the two sectors — $\ln\tilde Q_H=\ln\varrho\,e_t+i\tfrac12\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ Hermitian, $\ln\tilde Q_0=i\theta_{\mathrm{pha}}e_t+\tfrac12\theta_{\mathrm{rot}}\vec u_{\mathrm r}$ anti-Hermitian — but the factors themselves are typed by their involutions and not by their logarithms, and conflating the two typings is the error the sector articles warn against.

### 4. Normality is what makes rate and frame separable

In general the two polar factors do not commute with the element, so they are not diagonal in its eigenbasis, and the eigenbasis is not a polar basis. The spectrum still determines the eigenvalues of the unit factor and stops there: it gives one complex equation for three real unknowns — the rapidity, the angle and the axes. Exactly on the normal set the two frames coincide and the word collapses to a single exponential. Verified: for a normal element both commutators vanish at $4.5\times10^{-16}$; for the non-normal example they are $1.7$ and $1.0$ in Euclidean norm, and the normal-case formula would give a rapidity of $1.466$ where the true rapidity is $1.763$; the worked example exhibits two different words with the same spectrum.

### 5. The degenerate stratum is rigid, not a limit

On $\Sigma_{10}$ the normal form is $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^{2}=0$, the unit factor is $\varepsilon(e_t+\vec Q_{\mathrm{nil}})$, the two angles are tied by one equation, $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\varepsilon$, the two axes are orthogonal on the non-scalar part, and the closed form reduces the four word parameters to one complex number, one angle and a frame. The logarithm is exact and truncated: $\operatorname{Log}\tilde Q=\log Q_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^{2}=0$. This is the flow that cannot be split, and the impossibility is algebraic rather than numerical — a sector with one angle of freedom instead of two is a sector with a prediction.

### 6. One slot carries half the angle, two slots the full angle

A one-sided operator is a representation, so its exponential is the exponential of the element: $\exp(tL_{\tilde Q})=L_{\exp(t\tilde Q)}$, with eigenvalues $e^{t\eta_\pm}$ twice each, determinant $e^{4tQ_t}$ and trace $4e^{tQ_t}\cos(tB)$. The two-sided operator is quadratic, its exponential is not the exponential of an element, and its eigenvalues are the four products $\eta_i\bar\eta_j$, its determinant $e^{4t\lvert Q_t\rvert^{2}}$. The scale doubles its exponent, the phase produces nothing, the boost and the rotor double theirs: a boost of rapidity $\theta$ has one-slot eigenvalues $e^{\pm\theta/2}$ and two-slot eigenvalues $e^{\pm\theta}$ — the spinor sees the half-angle and the vector the full angle, and the factor two between them is the whole of the bookkeeping that separates the two actions. The exponential is onto the group of invertibles and excludes exactly the N-null cone; a logarithm exists on the invertibles and only there, and the fibre is the kernel, a lattice on the diagonal part and continuous off it.

## What the Article Does Not Claim

- No dynamics: the entry decomposes an element and says nothing about its evolution; a chart does not supply a vector field, and the word is not claimed to be conserved.
- No preferred pairing: the three are three dictionaries with three domains, and the entry refuses to name a fundamental one.
- The gap is not removable: off the normal set the spectrum does not determine the word, and no additional spectral data repairs it, because the missing data are the relative orientation of two frames and not a spectral quantity.
- The degenerate stratum is rigid, not approximate: the locking relation is an equality, nothing is a limit of the N-regular case, and the closed form on $\Sigma_{10}$ is exact.
- The exponentials are two objects: the one-sided one is the exponential of the element, the two-sided one is not, and its determinant involves $\lvert Q_t\rvert^{2}$ rather than $Q_t$ — any formula transferred between them must be checked, the central element being where the difference is smallest and still visible.
- The readings are the archive's, each labelled, bounded and carried at length elsewhere.

## Five-Sentence Summary

1. Every element off the N-null cone has one word of eight real parameters — scale, phase, boost, rotor — which is a chart on the group of invertibles and not on the algebra.
2. At the N-null cone the scale collapses with a diverging rapidity, while at the spectral cone the word has a finite limit and the eigenbasis does not, an asymmetry between the polar and the spectral decomposition.
3. Four factors bracket three ways, giving the Hamilton, quaternion and Cartan pairings, of which the Cartan is total on the complement of the N-null cone and the other two fail on the spectral cone or on a vanishing real part.
4. Normality is exactly where the rate and the frame separate, the spectrum otherwise giving one complex equation for three real unknowns, with a measured rapidity gap of $1.466$ against $1.763$.
5. The degenerate stratum is rigid with a truncated logarithm, and the one-slot exponential sees half-angles where the two-slot exponential sees full angles, with a determinant in $\lvert Q_t\rvert^{2}$.

## One-Sentence Version

An invertible element is a scale, a phase and two exponentials whose four factors bracket in exactly three ways, the Cartan bracketing alone covering the whole complement of the N-null cone, and the split into rate and frame is itself splittable only on the normal set.

## What This Simplification Omits

- The sixteen-article source table, the derivation of the seven data, the non-normal worked example in full, the closed-form algebra of the degenerate stratum, the eight interpretation notes individually, the Summary of Notation and Further Reading.

Kept: the word with all four factors and all eight parameters; the uniqueness caveat; the reconstruction and unit-factor residuals; the eigenpair statement with both sectors; both walls and the continuity asymmetry; the three-pairing table with norms; the dimension count $4+2+4=10$ against $8$; the no-summation and no-conservation statement; the three domains with their conditions and the five witnesses; all four verification residuals; the two Cartan exponents and the involution typology; the normality criterion with both commutator numbers and the $1.466$/$1.763$ gap; the two-words-one-spectrum example; the degenerate normal form, the angle lock, orthogonal axes, the truncated logarithm and the rigidity; the one-slot formula and its determinant and trace; the two-slot spectrum and determinant; the doubling rule with the half-angle/full-angle statement; the log's image and fibre; every listed limit.
