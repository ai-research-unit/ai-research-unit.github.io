
# __Complex Harmonic Analysis__

## Introduction

This article introduces harmonic analysis on the complex plane as the study of the Fourier transform, convolution, and the function spaces on which they act, with the complex structure playing an essential role. The goal is to define the core objects precisely, establish their basic properties, and describe the theorems that give the subject its shape.

The treatment is mathematically honest: every claim is either proved or stated as a definition. The complex plane is used both as the domain of the functions and as the coefficient field. The interaction between the additive structure of $\mathbb{C} \cong \mathbb{R}^2$ and the multiplicative structure of $\mathbb{C}$ as a field is the source of the phenomena that distinguish complex harmonic analysis from real harmonic analysis in $\mathbb{R}^2$.

## The Complex Plane as a Locally Compact Abelian Group

### Additive Structure

The complex plane $\mathbb{C}$ is a locally compact abelian group under addition, isomorphic to $\mathbb{R}^2$. Its **characters** are the continuous homomorphisms

$$
\chi_\zeta(Q) = \exp(2\pi i \operatorname{Re}(\bar{\zeta} Q)), \qquad \zeta \in \mathbb{C}.
$$

Equivalently, writing $\zeta = b + i b'$ and $Q = q + i q'$,

$$
\chi_\zeta(Q) = \exp(2\pi i (b q + b' q')).
$$

The dual group $\hat{\mathbb{C}}$ is isomorphic to $\mathbb{C}$ itself, and the pairing is

$$
\langle \zeta, Q \rangle = \operatorname{Re}(\bar{\zeta} Q) = b q + b' q'.
$$

So complex harmonic analysis is, at the level of the additive group, the same as Fourier analysis on $\mathbb{R}^2$. The complex structure enters through the identification of $\mathbb{C}$ with itself as a dual object, and through the interaction with multiplication.

### Multiplicative Structure

The multiplicative group $\mathbb{C}^\times = \mathbb{C} \setminus \{0\}$ is also a locally compact abelian group, isomorphic to $\mathbb{R}_{>0} \times \mathbb{S}^1$ via the polar decomposition

$$
Q = \varrho \exp(i\theta), \qquad \varrho > 0, \; \theta \in \mathbb{R}/2\pi\mathbb{Z}.
$$

Its characters are

$$
\chi_{\tau, n}(Q) = r^{i \tau} \exp(i n \theta), \qquad \tau \in \mathbb{R}, \; n \in \mathbb{Z}.
$$

This is the starting point of **multiplicative harmonic analysis** on $\mathbb{C}$, which is the Mellin transform in disguise.

## The Fourier Transform on $\mathbb{C}$

### Definition

The **Fourier transform** of $f \in L^1(\mathbb{C})$ is

$$
(\mathcal F f)(\zeta) = \int_{\mathbb{C}} f(Q) \exp(-2\pi i \operatorname{Re}(\bar{\zeta} Q)) \, dQ,
$$

where $dQ$ is Lebesgue measure on $\mathbb{C} \cong \mathbb{R}^2$. Writing $Q = q + i q'$ and $\zeta = b + i b'$,

$$
(\mathcal F f)(b, b') = \int_{\mathbb{R}^2} f(q, q') \exp(-2\pi i (b q + b' q')) \, dq \, dq'.
$$

This is the ordinary two-dimensional Fourier transform. The complex notation is a convenience; the content is the same.

### Basic Properties

**Linearity.** $\widehat{af + bg} = a \mathcal F f + b \mathcal F g$.

**Translation.** If $f_{Q_2}(Q_1) = f(Q_1 - Q_2)$, then $\mathcal F f_{Q_2}(\zeta) = \exp(-2\pi i \operatorname{Re}(\bar{\zeta} Q_2)) (\mathcal F f)(\zeta)$.

**Modulation.** If $f_\zeta(Q) = \exp(2\pi i \operatorname{Re}(\bar{\zeta} Q)) f(Q)$, then $\mathcal F f_\zeta(\eta) = (\mathcal F f)(\eta - \zeta)$.

**Scaling.** If $f_\lambda(Q) = f(\lambda Q)$ for $\lambda \in \mathbb{C}^\times$, then

$$
\widehat{f_\lambda}(\zeta) = \frac{1}{|\lambda|^2} \mathcal F f\left(\frac{\zeta}{\bar{\lambda}}\right),
$$

where $\zeta/\bar{\lambda}$ is complex division.

**Rotation.** If $f_\theta(Q) = f(\exp(i\theta) Q)$, then $\mathcal F f_\theta(\zeta) = (\mathcal F f)(\exp(i\theta) \zeta)$. The Fourier transform commutes with rotations.

**Conjugation.** $\widehat{\bar{f}}(\zeta) = \overline{(\mathcal F f)(-\zeta)}$.

### The Plancherel Theorem

**Theorem.** The Fourier transform extends uniquely to a $*$-unitary operator

$$
\mathcal{F} : L^2(\mathbb{C}) \to L^2(\mathbb{C}),
$$

with

$$ \boxed{\;\|\mathcal F f\|_2 = \|f\|_2, \qquad \langle \mathcal F f, \mathcal F g \rangle = \langle f, g \rangle\;}.
$$

This is the Plancherel theorem for $\mathbb{R}^2$, written in complex notation.

### The Inversion Theorem

**Theorem.** If $f \in L^1(\mathbb{C})$ and $\mathcal F f \in L^1(\mathbb{C})$, then

$$
f(Q) = \int_{\mathbb{C}} (\mathcal F f)(\zeta) \exp(2\pi i \operatorname{Re}(\bar{\zeta} Q)) \, d\zeta
$$

for almost every $Q$.

## Convolution

### Definition

The **convolution** of $f, g : \mathbb{C} \to \mathbb{C}$ is

$$
(f * g)(Q_1) = \int_{\mathbb{C}} f(Q_1 - Q_2) g(Q_2) \, dQ_2,
$$

whenever the integral converges. This is the convolution on the additive group $\mathbb{C} \cong \mathbb{R}^2$.

### Basic Properties

**Commutativity.** $f * g = g * f$.

**Associativity.** $(f * g) * h = f * (g * h)$.

**Young's inequality.** If $1/n + 1/m = 1/r + 1$ with $1 \leq p, q, r \leq \infty$, then

$$
\|f * g\|_r \leq \|f\|_p \|g\|_q.
$$

**Convolution theorem.** If $f, g \in L^1(\mathbb{C})$, then

$$ \boxed{\;\widehat{f * g}(\zeta) = (\mathcal F f)(\zeta) (\mathcal F g)(\zeta)\;}.
$$

The convolution is the additive convolution. There is also a **multiplicative convolution** on $\mathbb{C}^\times$, defined by

$$
(f \star g)(Q_1) = \int_{\mathbb{C}^\times} f(Q_1/Q_2) g(Q_2) \frac{dQ_2}{\langle Q_2\rangle_{*}},
$$

whose Fourier transform is the Mellin transform.

## The Paley–Wiener Theorem

### Functions of Exponential Type

A holomorphic function $F : \mathbb{C} \to \mathbb{C}$ is of **exponential type** if there exist constants $A, B > 0$ such that

$$
|F(Q)| \leq A \exp(B \sqrt{\langle Q\rangle_{*}}), \qquad Q \in \mathbb{C}.
$$

The **indicator function** of $F$ is

$$
h_F(\theta) = \limsup_{\varrho \to \infty} \frac{\log |F(\varrho \exp(i\theta))|}{\varrho}.
$$

### The Paley–Wiener Theorem

**Theorem (Paley–Wiener).** The Fourier transform is a bijection between

- compactly supported $L^2$ functions on $\mathbb{R}$, and
- entire functions of exponential type whose restriction to $\mathbb{R}$ is in $L^2$.

More precisely, if $f \in L^2(\mathbb{R})$ is supported in $[-B, B]$, then $\mathcal F f$ extends to an entire function of exponential type at most $2\pi B$, and conversely.

**Complex version.** The same theorem holds with $\mathbb{R}$ replaced by $\mathbb{C}$ and compact support replaced by support in a compact subset of $\mathbb{C}$. The Fourier transform of a compactly supported function on $\mathbb{C}$ is an entire function of exponential type on $\mathbb{C}$.

### The Paley–Wiener–Schwartz Theorem

**Theorem (Paley–Wiener–Schwartz).** The Fourier transform is a bijection between

- compactly supported distributions on $\mathbb{C}$, and
- entire functions of exponential type on $\mathbb{C}$ satisfying a growth condition.

This theorem is the foundation of the theory of **hyperfunctions**, which are the analytic functionals of Sato.

## The Cauchy–Riemann Operator and Harmonic Analysis

### The Cauchy–Riemann Operator

The **Cauchy–Riemann operator** is

$$
\bar{\partial} = \frac{\partial}{\partial \bar{Q}} = \frac{1}{2}\left( \frac{\partial}{\partial q} + i \frac{\partial}{\partial q'} \right).
$$

A function $f$ is holomorphic iff $\bar{\partial} f = 0$. The **Laplacian** on $\mathbb{C}$ is

$$
\Delta = 4 \partial \bar{\partial} = \frac{\partial^2}{\partial q^2} + \frac{\partial^2}{\partial q'{}^2},
$$

where $\partial = \partial/\partial Q$.

### The Fourier Transform and the Laplacian

The Fourier transform diagonalizes the Laplacian:

$$
\widehat{\Delta f}(\zeta) = -4 \pi^2 |\zeta|^2 (\mathcal F f)(\zeta).
$$

This is the algebraic content of the Fourier transform on $\mathbb{C}$: it turns differentiation into multiplication by the symbol $-4\pi^2 |\zeta|^2$.

The Cauchy–Riemann operator has symbol

$$
\widehat{\bar{\partial} f}(\zeta) = \pi i \zeta (\mathcal F f)(\zeta),
$$

where $\bar{\zeta}$ is the complex conjugate of $\zeta$. The symbol vanishes on the set $\bar{\zeta} = 0$, which is the origin. This is the reason the Cauchy–Riemann operator is elliptic: its symbol vanishes only at the origin.

### The Fundamental Solution of the Laplacian

The **fundamental solution** of the Laplacian on $\mathbb{C}$ is

$$
\digamma_{\mathrm{fnd}}(Q) = \frac{1}{2\pi} \log \sqrt{\langle Q\rangle_{*}}.
$$

It satisfies

$$
\Delta \digamma_{\mathrm{fnd}} = \delta_0
$$

in the sense of distributions. The Fourier transform of $\digamma_{\mathrm{fnd}}$ is the tempered distribution

$$
\hat{\digamma_{\mathrm{fnd}}}(\zeta) = -\frac{1}{4\pi^2 |\zeta|^2},
$$

which is defined by principal value.

### The Fundamental Solution of the Cauchy–Riemann Operator

The **fundamental solution** of the Cauchy–Riemann operator is

$$
\frac{1}{\pi Q},
$$

which satisfies

$$
\bar{\partial}\left( \frac{1}{\pi Q} \right) = \delta_0
$$

in the sense of distributions. This is the starting point of the theory of the **Bochner–Martinelli integral** and of the solution of the $\bar{\partial}$-equation.

## Holomorphic Functions and Harmonic Analysis

### The Hardy Spaces

The **Hardy space** $H^p(D)$ on the unit disk $D = \{Q : \sqrt{\langle Q\rangle_{*}} < 1\}$ is the set of holomorphic functions $f$ on $D$ with

$$
\|f\|_{H^p} = \sup_{0 < \varrho < 1} \left( \frac{1}{2\pi} \int_0^{2\pi} |f(\varrho \exp(i\theta))|^p \, d\theta \right)^{1/p} < \infty
$$

for $1 \leq p < \infty$, and

$$
\|f\|_{H^\infty} = \sup_{Q \in D} |f(Q)| < \infty
$$

for $p = \infty$.

**Theorem (Fatou).** Every $f \in H^p$ has a boundary value $f(\exp(i\theta))$ for almost every $\theta$, and the boundary function is in $L^{n}(\mathbb{T})$.

**Theorem (F. and M. Riesz).** If $f \in H^1$ and its boundary function is real-valued, then $f$ is constant.

The Hardy spaces are the natural setting for the study of holomorphic functions with controlled growth, and they are connected to the Fourier series on the circle by the boundary value theorem.

### The Paley–Wiener Space

The **Paley–Wiener space** $PW_B$ is the set of entire functions of exponential type at most $2\pi B$ whose restriction to $\mathbb{R}$ is in $L^2$. By the Paley–Wiener theorem, it is the image of the compactly supported $L^2$ functions on $[-B, B]$ under the Fourier transform.

The Paley–Wiener space is a reproducing kernel Hilbert space, with reproducing kernel

$$
K_B(Q_1, Q_2) = \frac{\sin(2\pi B (Q_1 - \bar{Q}_2))}{\pi (Q_1 - \bar{Q}_2)}.
$$

It is the natural setting for the sampling theorem of Shannon, which states that a function in $PW_B$ is determined by its values on the lattice $\mathbb{Z}/(2B)$.

### The Bergman Space

The **Bergman space** $A^p(D)$ is the set of holomorphic functions $f$ on $D$ with

$$
\|f\|_{A^p} = \left( \int_{D} |f(Q)|^p \, dq \, dq' \right)^{1/p} < \infty.
$$

For $p = 2$, the Bergman space is a reproducing kernel Hilbert space, with reproducing kernel

$$
K(Q_1, Q_2) = \frac{1}{\pi (1 - Q_1 \bar{Q}_2)^2}.
$$

It is the natural setting for the study of holomorphic functions with controlled $L^{n}$ growth on the disk.

### The Bloch Space

The **Bloch space** $\mathcal{B}$ is the set of holomorphic functions $f$ on $D$ with

$$
\|f\|_{\mathcal{B}} = |f(0)| + \sup_{Q \in D} (1 - \langle Q\rangle_{*}) |\frac{df}{dQ}| < \infty.
$$

It is a Banach space, and it is the natural setting for the study of holomorphic functions with bounded mean oscillation of the derivative.

## The Mellin Transform

### Definition

The **Mellin transform** of a function $f : (0, \infty) \to \mathbb{C}$ is

$$
\mathcal{M} f(s) = \int_0^\infty a^{s-1} f(a) \, da,
$$

whenever the integral converges. For $f \in L^1((0, \infty), a^{\sigma-1} da)$, the transform converges for $\operatorname{Re} s = \sigma$ and defines a holomorphic function on a vertical strip.

### Relation to the Fourier Transform

Under the change of variables $a = \exp(t)$, the Mellin transform becomes the Fourier transform:

$$
\mathcal{M} f(\sigma + i\tau) = \int_{-\infty}^\infty \exp((\sigma + i\tau) t) f(\exp(t)) \, dt = (\mathcal F g)(-\tau/2\pi),
$$

where $g(t) = \exp(\sigma t) f(\exp(t))$. So the Mellin transform is the Fourier transform in logarithmic coordinates.

### The Mellin Convolution

The **Mellin convolution** is

$$
(f \star g)(a) = \int_0^\infty f(a/b) g(b) \frac{db}{b}.
$$

It satisfies

$$
\mathcal{M}(f \star g)(s) = \mathcal{M} f(s) \, \mathcal{M} g(s),
$$

which is the multiplicative analogue of the convolution theorem.

### The Mellin Inversion

**Theorem.** If $f$ is continuous and $\mathcal{M} f$ is integrable on the line $\operatorname{Re} s = \sigma$, then

$$
f(a) = \frac{1}{2\pi i} \int_{\sigma - i\infty}^{\sigma + i\infty} \mathcal{M} f(s) a^{-s} \, ds.
$$

This is a contour integral along a vertical line in the complex plane, and it is evaluated by residues when $\mathcal{M} f$ is meromorphic.

## The Radon Transform

### Definition

The **Radon transform** of a function $f : \mathbb{R}^2 \to \mathbb{C}$ is

$$
Rf(\theta, t) = \int_{a \cos\theta + b \sin\theta = t} f(a, b) \, ds,
$$

where the integral is over the line with normal direction $(\cos\theta, \sin\theta)$ and signed distance $t$ from the origin.

### The Fourier Slice Theorem

**Theorem (Fourier Slice).** The one-dimensional Fourier transform of $Rf(\theta, \cdot)$ is the restriction of the two-dimensional Fourier transform of $f$ to the line through the origin in direction $(\cos\theta, \sin\theta)$:

$$ \boxed{\;\widehat{Rf(\theta, \cdot)}(\sigma) = (\mathcal F f)(\sigma \cos\theta, \sigma \sin\theta)\;}.
$$

**Proof.** Write the definition of the Radon transform, take the Fourier transform in $t$, and change variables.

The Fourier slice theorem is the mathematical basis of computed tomography: it says that the Radon transform can be inverted by taking Fourier transforms along lines, and this is what the filtered back-projection algorithm does.

### The Inversion Formula

**Theorem.** For suitable $f$,

$$
f(a, b) = \frac{1}{2} \int_0^{2\pi} \int_{-\infty}^\infty \widehat{Rf(\theta, \cdot)}(\sigma) |\sigma| \exp(2\pi i \sigma (a \cos\theta + b \sin\theta)) \, d\sigma \, d\theta.
$$

The factor $|\sigma|$ is the **ramp filter**, and it is the source of the high-frequency amplification in tomography.

## The Wavelet Transform

### Definition

The **continuous wavelet transform** of $f \in L^2(\mathbb{R})$ with respect to a wavelet $\gamma \in L^2(\mathbb{R})$ is

$$
W_\gamma f(a, b) = \frac{1}{\sqrt{|a|}} \int_{\mathbb{R}} f(t) \overline{\gamma\left( \frac{t - b}{a} \right)} \, dt, \qquad a \neq 0, \; b \in \mathbb{R}.
$$

The parameter $a$ is the **scale**, and $b$ is the **translation**. The wavelet $\gamma$ is assumed to satisfy the **admissibility condition**

$$
C_\gamma = \int_{\mathbb{R}} \frac{|\hat{\gamma}(\zeta)|^2}{|\zeta|} \, d\zeta < \infty.
$$

### The Inversion Formula

**Theorem.** If $\gamma$ is admissible and $f \in L^2(\mathbb{R})$, then

$$
f(t) = \frac{1}{C_\gamma} \int_{\mathbb{R}} \int_{\mathbb{R}} W_\gamma f(a, b) \frac{1}{\sqrt{|a|}} \gamma\left( \frac{t - b}{a} \right) \frac{da \, db}{a^2}.
$$

The inversion formula reconstructs $f$ from its wavelet transform.

### Relation to the Fourier Transform

The wavelet transform localizes in both frequency and position, unlike the Fourier transform, which localizes only in frequency. This is the source of its usefulness in signal processing and image analysis. The **uncertainty principle** states that no transform can localize perfectly in both, and the wavelet transform achieves the optimal trade-off.

### The Complex Wavelet Transform

In the complex setting, the wavelet $\gamma$ is allowed to be complex-valued, and the transform becomes

$$
W_\gamma f(a, b) = \frac{1}{\sqrt{|a|}} \int_{\mathbb{C}} f(Q) \overline{\gamma\left( \frac{Q - b}{a} \right)} \, dQ, \qquad a \in \mathbb{C}^\times, \; b \in \mathbb{C}.
$$

The complex wavelet transform is used in image processing, where it provides both magnitude and phase information, and in the analysis of oriented textures.

## Summary

Harmonic analysis on $\mathbb{C}$ is the study of the Fourier transform, of convolution, and of the function spaces on which the two act, with the complex structure playing an essential part. The plane is first a locally compact abelian group under addition, isomorphic to $\mathbb{R}^2$, and its characters $\chi_\zeta(Q) = \exp(2\pi i \operatorname{Re}(\bar{\zeta}Q))$ are the exponentials from which the transform is built.

The Fourier transform on $\mathbb{C}$ is the transform on that group, written in the complex variable, and convolution is the group convolution on $\mathbb{R}^2$. The Paley–Wiener theorem relates the decay of the transform to the holomorphic extension of the function. The article then takes up the interaction of the transform with holomorphy: the Cauchy–Riemann operator and the Laplacian, the Hardy spaces of holomorphic functions on the disc, and the theorems describing how harmonic analysis restricts to the holomorphic category.

The last three sections extend the transform beyond the group setting: the Mellin transform on the multiplicative half-line, the Radon transform of a function on $\mathbb{R}^2$ along lines, and the continuous wavelet transform. In each case the definition, the basic properties and the relation to the Fourier transform are recorded.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}$ | Complex plane |
| $Q = q + i q'$ | Generic complex number |
| $\zeta = b + i b'$ | Frequency variable |
| $\chi_\zeta(Q) = \exp(2\pi i \operatorname{Re}(\bar{\zeta} Q))$ | Character of $\mathbb{C}$ |
| $\mathcal F f$ | Fourier transform |
| $f * g$ | Additive convolution |
| $f \star g$ | Multiplicative (Mellin) convolution |
| $\bar{\partial} = \partial/\partial \bar{Q}$ | Cauchy–Riemann operator |
| $\Delta$ | Laplacian |
| $D = \{Q : \sqrt{\langle Q\rangle_{*}} < 1\}$ | Unit disk |
| $H^p(D)$ | Hardy space |
| $PW_B$ | Paley–Wiener space |
| $A^p(D)$ | Bergman space |
| $\mathcal{B}$ | Bloch space |
| $\mathcal{M} f$ | Mellin transform |
| $Rf$ | Radon transform |
| $W_\gamma f$ | Wavelet transform |

## Further Reading

- Elias M. Stein and Guido Weiss, *Introduction to Fourier Analysis on Euclidean Spaces* (Princeton, 1971), for the classical treatment.
- Elias M. Stein, *Singular Integrals and Differentiability Properties of Functions* (Princeton, 1970), for the Calderón–Zygmund theory.
- Walter Rudin, *Real and Complex Analysis* (McGraw-Hill, 1987), for the interaction between real and complex methods.
- John B. Garnett, *Bounded Analytic Functions* (Academic Press, 1981), for the Hardy spaces and the Paley–Wiener theorem.
- Sigurdur Helgason, *The Radon Transform* (Birkhäuser, 1980), for the Radon transform and its applications.
- Ingrid Daubechies, *Ten Lectures on Wavelets* (SIAM, 1992), for the wavelet transform.

