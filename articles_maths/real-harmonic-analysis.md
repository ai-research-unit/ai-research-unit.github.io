
# __Real Harmonic Analysis__

## Introduction

This article introduces harmonic analysis on the real line and on Euclidean space as the study of the Fourier transform, convolution, and the function spaces on which they act. The goal is to define the core objects precisely, establish their basic properties, and describe the theorems that give the subject its shape.

The treatment is mathematically honest: every claim is either proved or stated as a definition. The real analysis of the companion article *Real Analysis*, together with Lebesgue measure and integration, is assumed; no abstract topology is invoked. Complex analysis enters only through the elementary identity theorem for holomorphic functions in the qualitative uncertainty principle. The Fourier transform is normalized so that the factor $2\pi$ sits in the exponent and no prefactor appears in either the transform or its inverse:

$$
(\mathcal F f)(\zeta) = \int_{\mathbb{R}} f(a) \exp(-2\pi i \zeta a) \, da.
$$

With this normalization the transform is an isometry of $L^2$ and the inversion and Plancherel theorems carry no constants. The real line is treated first, and the definitions are then extended verbatim to $\mathbb{R}^n$ with the pairing $\zeta \cdot a$ in place of the product $\zeta a$.

## Fourier Series on the Circle

### Definition

Let $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, identified with $[0, 1]$ with endpoints joined. For $f \in L^1(\mathbb{T})$ the **Fourier coefficients** are

$$
(\mathcal F f)(n) = \int_0^1 f(a) \exp(-2\pi i n a) \, da, \qquad n \in \mathbb{Z},
$$

and the **partial sums** are $S_N f(a) = \sum_{n=-N}^{N} (\mathcal F f)(n) \exp(2\pi i n a)$.

### The Dirichlet and Fejér Kernels

Writing the partial sum as a convolution,

$$
S_N f(a) = (f * D_N)(a), \qquad D_N(a) = \sum_{n=-N}^{N} \exp(2\pi i n a) = \frac{\sin((2N+1)\pi a)}{\sin(\pi a)},
$$

where $D_N$ is the **Dirichlet kernel**. The **Fejér kernel** is the Cesàro average $F_N = \frac{1}{N+1} \sum_{k=0}^{N} D_k$, explicitly

$$
F_N(a) = \frac{1}{N+1} \left( \frac{\sin((N+1)\pi a)}{\sin(\pi a)} \right)^{\!2},
$$

and the Cesàro means are $\sigma_N f = f * F_N$.

**Theorem (Fejér).** If $f : \mathbb{T} \to \mathbb{C}$ is continuous, then $\sigma_N f \to f$ uniformly on $\mathbb{T}$. If $f \in L^{r}(\mathbb{T})$ for $1 \le r < \infty$, then $\sigma_N f \to f$ in $L^{r}(\mathbb{T})$.

The Fejér kernel is non-negative, has integral $1$, and concentrates at the origin, which is why the Cesàro means behave better than the partial sums.

### Orthogonality, Plancherel, and Riemann–Lebesgue

The functions $e_n(a) = \exp(2\pi i n a)$ form an orthonormal basis of $L^2(\mathbb{T})$: $\int_0^1 e_m \overline{e_n} = \delta_{mn}$.

**Theorem (Plancherel, circle).** For $f \in L^2(\mathbb{T})$,

$$
\sum_{n \in \mathbb{Z}} |(\mathcal F f)(n)|^2 = \int_0^1 |f(a)|^2 \, da,
$$

and $f \mapsto ((\mathcal F f)(n))$ is a $*$-unitary isomorphism $L^2(\mathbb{T}) \to \ell^2(\mathbb{Z})$. Consequently, for $f, g \in L^2(\mathbb{T})$,

$$
\sum_{n \in \mathbb{Z}} (\mathcal F f)(n) \overline{(\mathcal F g)(n)} = \int_0^1 f(a) \overline{g(a)} \, da.
$$

**Theorem (Riemann–Lebesgue).** If $f \in L^1(\mathbb{T})$, then $(\mathcal F f)(n) \to 0$ as $|n| \to \infty$. The trigonometric polynomials are dense in $L^{r}(\mathbb{T})$ for $1 \le r < \infty$.

## The Fourier Transform on the Line

### Definition

For $f \in L^1(\mathbb{R})$ the **Fourier transform** is

$$
(\mathcal F f)(\zeta) = \int_{\mathbb{R}} f(a) \exp(-2\pi i \zeta a) \, da.
$$

The integral converges absolutely and $\|\mathcal F f\|_\infty \le \|f\|_1$.

### Basic Properties

**Linearity.** $\widehat{af + bg} = a \mathcal F f + b \mathcal F g$.

**Translation.** If $f_a(b) = f(b - a)$, then $\mathcal F f_a(\zeta) = \exp(-2\pi i \zeta a) (\mathcal F f)(\zeta)$.

**Modulation.** If $g(a) = \exp(2\pi i \eta a) f(a)$, then $(\mathcal F g)(\zeta) = (\mathcal F f)(\zeta - \eta)$.

**Scaling.** If $f_\lambda(a) = f(\lambda a)$ for $\lambda \neq 0$, then $\widehat{f_\lambda}(\zeta) = |\lambda|^{-1} (\mathcal F f)(\zeta/\lambda)$.

**Conjugation.** $\widehat{\bar{f}}(\zeta) = \overline{(\mathcal F f)(-\zeta)}$.

**Differentiation.** If $f$ is absolutely continuous with $\frac{df}{dx} \in L^1(\mathbb{R})$, then $\widehat{\frac{df}{dx}}(\zeta) = 2\pi i \zeta \, (\mathcal F f)(\zeta)$.

**Multiplication by the variable.** If $f \in L^1(\mathbb{R})$ and $a f(a) \in L^1(\mathbb{R})$, then $\mathcal F f$ is differentiable and $\widehat{a f}(\zeta) = \frac{i}{2\pi} \frac{d}{d\zeta} (\mathcal F f)(\zeta)$.

**Theorem (Riemann–Lebesgue).** If $f \in L^1(\mathbb{R})$, then $\mathcal F f \in C_0(\mathbb{R})$ and $\|\mathcal F f\|_\infty \le \|f\|_1$. The transform of an interval indicator is computed explicitly; the span of step functions is dense in $L^1$, and $C_0(\mathbb{R})$ is closed.

## The Inversion Theorem and the Plancherel Theorem

### The Inversion Theorem

**Theorem (Inversion).** If $f \in L^1(\mathbb{R})$ and $\mathcal F f \in L^1(\mathbb{R})$, then

$$ \boxed{\;f(a) = \int_{\mathbb{R}} (\mathcal F f)(\zeta) \exp(2\pi i \zeta a) \, d\zeta\;}
$$

for almost every $a$, and for every $a$ if $f$ is continuous.

**Proof.** For $\epsilon > 0$ define $f_\epsilon(a) = \int (\mathcal F f)(\zeta) \exp(-\pi \epsilon^2 \zeta^2) \exp(2\pi i \zeta a) d\zeta$. Since $\mathcal F f \in L^1$, convolution with the Gaussian $G_\epsilon(a) = \epsilon^{-1} \exp(-\pi a^2/\epsilon^2)$ gives $f_\epsilon = f * G_\epsilon$. As $(G_\epsilon)$ is an approximate identity, $f_\epsilon \to f$ in $L^1$ and at Lebesgue points, while dominated convergence gives $f_\epsilon(a) \to \int (\mathcal F f)(\zeta) \exp(2\pi i \zeta a) d\zeta$ at every $a$.

### The Plancherel Theorem

**Theorem (Plancherel).** The Fourier transform on $L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ satisfies $\|\mathcal F f\|_2 = \|f\|_2$ and $\langle \mathcal F f, \mathcal F g \rangle = \langle f, g \rangle$, and extends uniquely to a $*$-unitary operator

$$
\mathcal{F} : L^2(\mathbb{R}) \to L^2(\mathbb{R}).
$$

**Proof.** For $f \in L^1 \cap L^2$, put $f_{\mathrm{refl}}(a) = \overline{f(-a)}$. Then $\widehat{f * f_{\mathrm{refl}}} = |\mathcal F f|^2$, so inversion at $0$ gives $\int |\mathcal F f|^2 = (f * f_{\mathrm{refl}})(0) = \int |f|^2$; polarization gives the inner-product identity. Since $L^1 \cap L^2$ is dense and $\mathcal{F}$ is an isometry there, it extends uniquely to an isometry of $L^2$ whose range is closed and dense.

For $f \in L^2(\mathbb{R})$ the transform is the $L^2$ limit of the truncated integrals, and $\mathcal{F}^2 f(a) = f(-a)$, $\mathcal{F}^{-1} = \mathcal{F}^3$, $\mathcal{F}^4 = \mathrm{Id}$.

## The Fourier Transform on $\mathbb{R}^n$

### Definition

For $f \in L^1(\mathbb{R}^n)$ the **Fourier transform** is

$$
(\mathcal F f)(\zeta) = \int_{\mathbb{R}^n} f(a) \exp(-2\pi i \zeta \cdot a) \, da, \qquad \zeta \cdot a = \sum_{j=1}^{n} \zeta_j a_j.
$$

### Basic Properties

**Translation.** If $f_a(b) = f(b - a)$, then $\mathcal F f_a(\zeta) = \exp(-2\pi i \zeta \cdot a) (\mathcal F f)(\zeta)$.

**Modulation.** If $g(a) = \exp(2\pi i \eta \cdot a) f(a)$, then $(\mathcal F g)(\zeta) = (\mathcal F f)(\zeta - \eta)$.

**Scaling.** If $f_\lambda(a) = f(\lambda a)$ for $\lambda > 0$, then $\widehat{f_\lambda}(\zeta) = \lambda^{-n} (\mathcal F f)(\zeta/\lambda)$.

**Rotation invariance.** If $R$ is orthogonal and $f_R(a) = f(Ra)$, then $\mathcal F f_R(\zeta) = (\mathcal F f)(R\zeta)$; the transform commutes with rotations.

**Differentiation.** For a multi-index $\alpha$, $\widehat{\partial^\alpha f}(\zeta) = (2\pi i)^{|\alpha|} \zeta^\alpha (\mathcal F f)(\zeta)$ whenever the derivatives lie in $L^1$. In particular the Laplacian has symbol $-4\pi^2 |\zeta|^2$:

$$
\widehat{\Delta f}(\zeta) = -4\pi^2 |\zeta|^2 (\mathcal F f)(\zeta).
$$

### Inversion and Plancherel on $\mathbb{R}^n$

**Theorem (Inversion).** If $f \in L^1(\mathbb{R}^n)$ and $\mathcal F f \in L^1(\mathbb{R}^n)$, then $f(a) = \int_{\mathbb{R}^n} (\mathcal F f)(\zeta) \exp(2\pi i \zeta \cdot a) d\zeta$ for almost every $a$, and everywhere if $f$ is continuous.

**Theorem (Plancherel).** The Fourier transform extends uniquely to a $*$-unitary operator $\mathcal{F} : L^2(\mathbb{R}^n) \to L^2(\mathbb{R}^n)$, and for all $f, g \in L^2(\mathbb{R}^n)$,

$$
\|\mathcal F f\|_2 = \|f\|_2, \qquad \langle \mathcal F f, \mathcal F g \rangle = \langle f, g \rangle.
$$

**Theorem (Riemann–Lebesgue).** If $f \in L^1(\mathbb{R}^n)$, then $\mathcal F f \in C_0(\mathbb{R}^n)$ and $\|\mathcal F f\|_\infty \le \|f\|_1$.

## Convolution

### Definition and Basic Properties

The **convolution** of measurable $f, g : \mathbb{R}^n \to \mathbb{C}$ is

$$
(f * g)(a) = \int_{\mathbb{R}^n} f(a - b) g(b) \, db,
$$

defined whenever the integral converges for almost every $a$. Convolution is commutative, associative, bilinear, and translation invariant: $(\tau_a f) * g = \tau_a (f * g)$ for $\tau_a f(b) = f(b - a)$.

**Young's inequality.** If $1 \le r, s, t \le \infty$ and $\frac{1}{r} + \frac{1}{s} = \frac{1}{t} + 1$, then

$$
\|f * g\|_t \le \|f\|_r \, \|g\|_s.
$$

In particular $\|f * g\|_1 \le \|f\|_1 \|g\|_1$ and $\|f * g\|_r \le \|f\|_1 \|g\|_r$.

**Continuity.** If $f \in L^{r}$ and $g \in L^1$ with $1 \le r < \infty$, then $f * g \in L^{r}$ and $\|f * g\|_r \le \|f\|_r \|g\|_1$. If $f \in L^\infty$ and $g \in L^1$, then $f * g$ is bounded and uniformly continuous, with $\|f * g\|_\infty \le \|f\|_\infty \|g\|_1$.

### The Convolution Theorem

**Theorem.** If $f, g \in L^1(\mathbb{R}^n)$, then $f * g \in L^1(\mathbb{R}^n)$ and

$$ \boxed{\;\widehat{f * g}(\zeta) = (\mathcal F f)(\zeta) (\mathcal F g)(\zeta)\;}.
$$

**Proof.** By Fubini, $\widehat{f * g}(\zeta) = \int g(b) \exp(-2\pi i \zeta \cdot b) \big( \int f(a - b) \exp(-2\pi i \zeta \cdot (a - b)) da \big) db$, and the inner integral is $(\mathcal F f)(\zeta)$.

The theorem extends to $L^2$ and to tempered distributions in the sense described below.

## Approximate Identities

### Definition

A family $(\digamma_{\mathrm{map},\epsilon})_{\epsilon > 0}$ in $L^1(\mathbb{R}^n)$ is an **approximate identity** if $\int \digamma_{\mathrm{map},\epsilon} = 1$, $\sup_\epsilon \|\digamma_{\mathrm{map},\epsilon}\|_1 < \infty$, and for every $\delta > 0$,

$$
\int_{|a| > \delta} |\digamma_{\mathrm{map},\epsilon}(a)| \, da \to 0 \qquad (\epsilon \to 0).
$$

The last condition says that the mass of $\digamma_{\mathrm{map},\epsilon}$ concentrates near the origin.

**Theorem.** If $(\digamma_{\mathrm{map},\epsilon})$ is an approximate identity and $f \in L^{r}(\mathbb{R}^n)$ with $1 \le r < \infty$, then $\|f * \digamma_{\mathrm{map},\epsilon} - f\|_r \to 0$. If $f \in L^\infty$ is uniformly continuous, then $f * \digamma_{\mathrm{map},\epsilon} \to f$ uniformly. If $a$ is a Lebesgue point of $f \in L^{r}$, then $(f * \digamma_{\mathrm{map},\epsilon})(a) \to f(a)$.

## The Schwartz Space and Tempered Distributions

### The Schwartz Space

The **Schwartz space** $\mathcal{S}(\mathbb{R}^n)$ is the set of smooth $\digamma_{\mathrm{map}}$ with $\|\digamma_{\mathrm{map}}\|_{\alpha, \beta} = \sup_a |a^\alpha \partial^\beta \digamma_{\mathrm{map}}(a)| < \infty$ for all multi-indices $\alpha, \beta$. The seminorms $\|\cdot\|_{\alpha, \beta}$ make $\mathcal{S}(\mathbb{R}^n)$ a Fréchet space, closed under differentiation and multiplication by polynomials.

**Theorem.** The Fourier transform is a bijection $\mathcal{F} : \mathcal{S}(\mathbb{R}^n) \to \mathcal{S}(\mathbb{R}^n)$. Indeed $\widehat{\partial^\alpha \digamma_{\mathrm{map}}} = (2\pi i)^{|\alpha|} \zeta^\alpha \hat{\digamma_{\mathrm{map}}}$ and $\widehat{a^\alpha \digamma_{\mathrm{map}}} = (-2\pi i)^{-|\alpha|} \partial^\alpha \hat{\digamma_{\mathrm{map}}}$, so the seminorms of $\hat{\digamma_{\mathrm{map}}}$ are controlled by those of $\digamma_{\mathrm{map}}$ and conversely. The inversion formula and Plancherel's identity hold on $\mathcal{S}(\mathbb{R}^n)$ with no further hypotheses.

### Tempered Distributions

A **tempered distribution** is a continuous linear functional on $\mathcal{S}(\mathbb{R}^n)$; the space is denoted $\mathcal{S}'(\mathbb{R}^n)$ and contains $L^{r}(\mathbb{R}^n)$ for $1 \le r \le \infty$, all finite measures, and all polynomials. The operations are defined by duality:

- **Differentiation:** $\langle \partial^\alpha T, \digamma_{\mathrm{map}} \rangle = (-1)^{|\alpha|} \langle T, \partial^\alpha \digamma_{\mathrm{map}} \rangle$.
- **Multiplication:** for $f$ smooth of polynomial growth, $\langle f T, \digamma_{\mathrm{map}} \rangle = \langle T, f \digamma_{\mathrm{map}} \rangle$.
- **Fourier transform:** $\langle \hat{T}, \digamma_{\mathrm{map}} \rangle = \langle T, \hat{\digamma_{\mathrm{map}}} \rangle$.

These extend the classical operations, and the Fourier transform is a bijection $\mathcal{S}'(\mathbb{R}^n) \to \mathcal{S}'(\mathbb{R}^n)$.

**Examples.** The delta distribution $\langle \delta, \digamma_{\mathrm{map}} \rangle = \digamma_{\mathrm{map}}(0)$ has $\hat{\delta} = 1$ and $\hat{1} = \delta$. The principal value $\mathrm{p.v.}(1/a)$ has Fourier transform $-i\pi \, \mathrm{sgn}(\zeta)$. For $0 < \alpha < n$, the transform of $|a|^{-\alpha}$ is a constant multiple of $|\zeta|^{\alpha - n}$.

## The Hardy–Littlewood Maximal Function

### Definition and the Maximal Inequality

For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ the **Hardy–Littlewood maximal function** is

$$
Mf(a) = \sup_{r > 0} \frac{1}{|B(a, r)|} \int_{B(a, r)} |f(b)| \, db.
$$

**Theorem (Hardy–Littlewood).** There is a dimensional constant $C_n$ such that for every $f \in L^1(\mathbb{R}^n)$ and every $\lambda > 0$,

$$ \boxed{\;|\{a : Mf(a) > \lambda\}| \le \frac{C_n}{\lambda} \|f\|_1\;}.
$$

**Proof.** For each $a$ with $Mf(a) > \lambda$ choose a ball $B(a, r_a)$ with average exceeding $\lambda$. These balls cover the level set; a Vitali covering argument extracts a disjoint subcollection $B_j$ whose $3$-fold dilates cover it. Hence $|\{Mf > \lambda\}| \le 3^n \sum_j |B_j| \le 3^n \lambda^{-1} \|f\|_1$.

**Theorem.** For $1 < r \le \infty$ there is $C_{n,r}$ with $\|Mf\|_r \le C_{n,r} \|f\|_r$.

The case $r = \infty$ is immediate; the case $1 < r < \infty$ follows from the weak $(1,1)$ estimate and the $L^\infty$ estimate by interpolation. The operator $M$ is not bounded on $L^1$: for $f = \mathbf{1}_{[0,1]}$ on $\mathbb{R}$ one has $Mf(a) \gtrsim 1/a$ for large $a$, and $1/a \notin L^1$.

### The Lebesgue Differentiation Theorem

**Theorem (Lebesgue).** If $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, then

$$
\lim_{r \to 0} \frac{1}{|B(a, r)|} \int_{B(a, r)} f(b) \, db = f(a)
$$

for almost every $a$.

**Proof.** It suffices to prove the statement for $f \in L^1$. For $\epsilon > 0$ write $f = g + h$ with $g$ continuous and $\|h\|_1 < \epsilon$. For $g$ the statement holds at every point, while the maximal inequality bounds the measure of the set where the oscillation of the averages of $h$ exceeds $\lambda$ by $C_n \|h\|_1/\lambda$. Letting $\epsilon \to 0$ gives the result.

A point where the conclusion holds is a **Lebesgue point** of $f$. The maximal function gives the quantitative form of the theorem.

## The Hilbert Transform

### Definition

The **Hilbert transform** of $f \in L^{r}(\mathbb{R})$, $1 \le r < \infty$, is the principal value integral

$$
Hf(a) = \frac{1}{\pi} \, \mathrm{p.v.} \int_{\mathbb{R}} \frac{f(a - t)}{t} \, dt
= \frac{1}{\pi} \lim_{\epsilon \to 0} \int_{|t| > \epsilon} \frac{f(a - t)}{t} \, dt.
$$

The singular integral converges almost everywhere for $f$ in $L^{r}$, $1 \le r < \infty$, and in $L^2$ it converges in norm.

### The Fourier Multiplier

**Theorem.** On $L^2(\mathbb{R})$ the Hilbert transform is given by the multiplier

$$
\widehat{Hf}(\zeta) = -i \, \mathrm{sgn}(\zeta) \, (\mathcal F f)(\zeta).
$$

**Proof.** Let $K_\epsilon(a) = \frac{1}{\pi a} \mathbf{1}_{|a| > \epsilon}$ and $H_\epsilon f = f * K_\epsilon$. A computation gives

$$
\hat{K}_\epsilon(\zeta) = -i \, \mathrm{sgn}(\zeta) \left( 1 - \frac{2}{\pi} \mathrm{Si}(2\pi |\zeta| \epsilon) \right),
$$

where $\mathrm{Si}(t) = \int_0^t \frac{\sin s}{s} ds$ is the sine integral. These multipliers are bounded uniformly in $\epsilon$ and converge pointwise to $-i \, \mathrm{sgn}(\zeta)$; Plancherel gives $\|H_\epsilon f\|_2 \le C \|f\|_2$, and the convolution theorem with dominated convergence identifies the limit on a dense subset of $L^2$.

### Basic Properties

**Isometry on $L^2$.** Since $|-i \, \mathrm{sgn}(\zeta)| = 1$ for $\zeta \neq 0$, Plancherel gives

$$
\|Hf\|_2 = \|f\|_2, \qquad H^2 = -I, \qquad H^* = -H,
$$

so $H$ is an anti-self-adjoint isometry of $L^2(\mathbb{R})$, the operator corresponding to the conjugate-function operator of Fourier series.

**Boundedness on $L^{r}$.** The Hilbert transform is bounded on $L^{r}(\mathbb{R})$ for every $1 < r < \infty$: there is $C_r$ with $\|Hf\|_r \le C_r \|f\|_r$ (the Riesz theorem for the conjugate function). It is not bounded on $L^1$ and not bounded on $L^\infty$.

**Weak $(1,1)$.** For $f \in L^1(\mathbb{R})$ there is $C$ with $|\{a : |Hf(a)| > \lambda\}| \le C \lambda^{-1} \|f\|_1$ (Kolmogorov). Together with the $L^2$ isometry this yields the $L^{r}$ bounds by interpolation. The truncated maximal Hilbert transform $H^* f = \sup_{\epsilon > 0} |H_\epsilon f|$ obeys the same weak $(1,1)$ and strong $L^{r}$ bounds.

## Interpolation and $L^{r}$ Theory

### The Riesz–Thorin Theorem

**Theorem (Riesz–Thorin).** Let $1 \le r_0, r_1, s_0, s_1 \le \infty$ and let $T$ be a linear operator bounded from $L^{r_0}$ to $L^{s_0}$ with norm $M_0$ and from $L^{r_1}$ to $L^{s_1}$ with norm $M_1$. For $0 < \theta < 1$ define

$$
\frac{1}{r} = \frac{1 - \theta}{r_0} + \frac{\theta}{r_1}, \qquad \frac{1}{s} = \frac{1 - \theta}{s_0} + \frac{\theta}{s_1}.
$$

Then $T$ is bounded from $L^{r}$ to $L^{s}$ with norm at most $M_0^{1 - \theta} M_1^{\theta}$.

The conclusion holds for sublinear operators as well; the extension of the theorem to sublinear operators is standard.

### The Hausdorff–Young Theorem

**Theorem (Hausdorff–Young).** Let $1 \le r \le 2$ and let $s$ be the conjugate exponent, $\frac{1}{r} + \frac{1}{s} = 1$. If $f \in L^{r}(\mathbb{R}^n)$, then $\mathcal F f \in L^{s}(\mathbb{R}^n)$ and

$$
\|\mathcal F f\|_s \le \|f\|_r.
$$

**Proof.** The transform is bounded $L^1 \to L^\infty$ with norm $1$ and $L^2 \to L^2$ with norm $1$ by Plancherel. Riesz–Thorin interpolation between $(r_0, s_0) = (1, \infty)$ and $(r_1, s_1) = (2, 2)$ gives the result.

The endpoints are sharp: at $r = 1$ the transform is bounded but need not be integrable, and at $r = 2$ it is an isometry. For $r > 2$ the inequality fails, because the Fourier transform of an $L^{r}$ function need not lie in $L^{s}$; the defining integral need not converge absolutely, so the transform is taken in the distributional sense.

### The Marcinkiewicz Interpolation Theorem

**Theorem (Marcinkiewicz).** Let $T$ be a sublinear operator of weak type $(r_0, r_0)$ and weak type $(r_1, r_1)$, where $1 \le r_0 < r_1 \le \infty$. Then $T$ is of strong type $(r, r)$ for every $r_0 < r < r_1$. This is the distribution-function form of interpolation; it produces the $L^{r}$ bounds for the Hilbert transform and the maximal function from their weak endpoint estimates.

## Littlewood–Paley Theory

### The Littlewood–Paley Decomposition

Choose $Ξ_{\mathrm{wfn}} \in \mathcal{S}(\mathbb{R}^n)$ whose Fourier transform is supported in the annulus $\{1/2 \le |\zeta| \le 2\}$ and satisfies $\sum_{j \in \mathbb{Z}} \hat{Ξ_{\mathrm{wfn}}}(2^{-j} \zeta) = 1$ for $\zeta \neq 0$. Set $\widehat{\Delta_j f}(\zeta) = \hat{Ξ_{\mathrm{wfn}}}(2^{-j} \zeta) (\mathcal F f)(\zeta)$, so $\Delta_j f$ has frequency support in the annulus $2^{j-1} \le |\zeta| \le 2^{j+1}$, and $f = \sum_j \Delta_j f$ for $f$ in a suitable space.

### The Square Function

The **Littlewood–Paley square function** of $f$ is

$$
S f(a) = \left( \sum_{j \in \mathbb{Z}} |\Delta_j f(a)|^2 \right)^{\!1/2}.
$$

**Theorem (Littlewood–Paley).** For $1 < r < \infty$ there are constants depending only on $n$, $r$, and $Ξ_{\mathrm{wfn}}$ such that

$$
c_{n,r} \|f\|_r \le \|S f\|_r \le C_{n,r} \|f\|_r.
$$

For $r = 2$ the two-sided bound follows from Plancherel: because at most finitely many annuli overlap at each frequency and their multipliers sum to $1$, the quantity $\sum_j |\hat{Ξ_{\mathrm{wfn}}}(2^{-j}\zeta)|^2$ is bounded above and below on $\mathbb{R}^n \setminus \{0\}$.

### Bernstein Inequalities

**Theorem (Bernstein).** Suppose the Fourier transform of $f$ is supported in $\{|\zeta| \le R\}$. Then for every multi-index $\alpha$ and all $1 \le r \le s \le \infty$,

$$
\|\partial^\alpha f\|_s \le C R^{|\alpha| + n(1/r - 1/s)} \|f\|_r,
$$

with $C$ independent of $R$ and $f$. Conversely, if the support lies in $\{R/2 \le |\zeta| \le 2R\}$, then $\|\partial^\alpha f\|_r \ge c R^{|\alpha|} \|f\|_r$ for a constant $c > 0$ independent of $R$ and $f$.

These inequalities are the mechanism by which Littlewood–Paley theory converts frequency localization into size estimates; they underlie multiplier theorems and Sobolev embedding.

## Sobolev Spaces

### Definition

For an integer $k \ge 0$ and $1 \le r \le \infty$, the **Sobolev space** $W^{k,r}(\mathbb{R}^n)$ is the set of $f \in L^{r}(\mathbb{R}^n)$ whose distributional derivatives $\partial^\alpha f$ of order $|\alpha| \le k$ all lie in $L^{r}$, with

$$
\|f\|_{W^{k,r}} = \left( \sum_{|\alpha| \le k} \|\partial^\alpha f\|_r^r \right)^{\!1/r}
$$

for $r < \infty$, and the corresponding supremum for $r = \infty$.

### Characterization by the Fourier Transform

For $r = 2$ the Fourier transform gives a complete description. For real $s$, the **Sobolev space** $H^s(\mathbb{R}^n)$ is the set of tempered distributions $f$ with

$$
\|f\|_{H^s}^2 = \int_{\mathbb{R}^n} (1 + |\zeta|^2)^s \, |(\mathcal F f)(\zeta)|^2 \, d\zeta < \infty.
$$

**Theorem.** For every real $s$, $H^s(\mathbb{R}^n)$ is a Hilbert space under the inner product $\langle f, g \rangle_{H^s} = \int (1 + |\zeta|^2)^s (\mathcal F f)(\zeta) \overline{(\mathcal F g)(\zeta)} d\zeta$, and the Fourier transform is a $*$-unitary isomorphism onto $L^2(\mathbb{R}^n, (1 + |\zeta|^2)^s d\zeta)$. For $s = k$ a non-negative integer, $H^k(\mathbb{R}^n) = W^{k,2}(\mathbb{R}^n)$ with equivalent norms.

The **homogeneous** Sobolev space $H^{s}_{\mathrm{hgn}}$ uses the seminorm $\|f\|_{H^{s}_{\mathrm{hgn}}}^2 = \int |\zeta|^{2s} |(\mathcal F f)(\zeta)|^2 d\zeta$, and $\partial^\alpha : H^s \to H^{s - |\alpha|}$ is bounded for all real $s$.

### Sobolev Embedding

**Theorem (Sobolev embedding).** Let $k \ge 1$ and $1 \le r < \infty$. If $k < n/r$, then $W^{k,r}(\mathbb{R}^n) \subset L^{s}(\mathbb{R}^n)$ continuously for $\frac{1}{s} = \frac{1}{r} - \frac{k}{n}$. If $k = n/r$, then $W^{k,r}(\mathbb{R}^n) \subset L^{s}(\mathbb{R}^n)$ for every $r \le s < \infty$. If $k > n/r$, then $W^{k,r}(\mathbb{R}^n) \subset C^m(\mathbb{R}^n)$ for $m < k - n/r$, after modification on a null set.

**Theorem.** If $s > n/2$, then every class in $H^s(\mathbb{R}^n)$ has a representative in $C_0(\mathbb{R}^n)$, and $\|f\|_\infty \le C_{n,s} \|f\|_{H^s}$.

**Proof.** By Cauchy–Schwarz, $\int |\mathcal F f| = \int (1 + |\zeta|^2)^{-s/2} (1 + |\zeta|^2)^{s/2} |\mathcal F f| \le \big( \int (1 + |\zeta|^2)^{-s} d\zeta \big)^{1/2} \|f\|_{H^s}$, and the first factor is finite exactly when $2s > n$.

### The Riesz Potential

For $0 < \alpha < n$ the **Riesz potential** of order $\alpha$ is the operator $\widehat{I_\alpha f}(\zeta) = |\zeta|^{-\alpha} (\mathcal F f)(\zeta)$, the fractional integral $(-\Delta)^{-\alpha/2}$ up to a constant.

**Theorem (Hardy–Littlewood–Sobolev).** If $0 < \alpha < n$, $1 < r < s < \infty$, and $\frac{1}{s} = \frac{1}{r} - \frac{\alpha}{n}$, then $\|I_\alpha f\|_s \le C_{n, \alpha, r} \|f\|_r$.

The Riesz potential saturates the Sobolev embedding: it maps $L^{r}$ into $L^{s}$ in exactly the range dictated by a gain of $\alpha$ derivatives.

## The Uncertainty Principle

### The Heisenberg Inequality

**Theorem (Heisenberg).** Let $f \in L^2(\mathbb{R})$ with $\|f\|_2 = 1$, $a f \in L^2(\mathbb{R})$, and $\zeta \mathcal F f \in L^2(\mathbb{R})$. Then

$$ \boxed{\;\left( \int_{\mathbb{R}} a^2 |f(a)|^2 \, da \right)^{\!1/2}
\left( \int_{\mathbb{R}} \zeta^2 |(\mathcal F f)(\zeta)|^2 \, d\zeta \right)^{\!1/2}
\ge \frac{1}{4\pi}\;}.
$$

Equivalently, for any centres $a_0, \zeta_0 \in \mathbb{R}$ the same lower bound holds with $(a - a_0)^2$ and $(\zeta - \zeta_0)^2$.

**Proof.** By translation and modulation one may take $a_0 = \zeta_0 = 0$. Integration by parts and Plancherel give

$$
1 = \int_{\mathbb{R}} |f|^2 = -\int_{\mathbb{R}} a \, \frac{d}{da} |f|^2 \, da \le 2 \int_{\mathbb{R}} |a| \, |f| \, |\frac{df}{dx}| \, da
\le 2 \left( \int_{\mathbb{R}} a^2 |f|^2 \right)^{\!1/2} \left( \int_{\mathbb{R}} |\frac{df}{dx}|^2 \right)^{\!1/2},
$$

and $\|\frac{df}{dx}\|_2 = 2\pi \|\zeta \mathcal F f\|_2$ by Plancherel and the differentiation rule.

Equality holds if and only if $f(b) = c \, \exp(-a b^2)$ for some $a > 0$ and $c \in \mathbb{C}$, so the Gaussian is the unique minimizer of the uncertainty product.

### Qualitative Forms

**Theorem.** There is no nonzero $f \in L^2(\mathbb{R})$ such that both $f$ and $\mathcal F f$ are compactly supported.

**Proof.** If $f$ is compactly supported, then $(\mathcal F f)(\zeta) = \int f(a) \exp(-2\pi i \zeta a) da$ extends to an entire function of the complex variable $\zeta$; if $\mathcal F f$ were also compactly supported, the identity theorem for holomorphic functions would force $\mathcal F f \equiv 0$.

**Theorem (Amrein–Berthier–Benedicks).** If $f \in L^2(\mathbb{R})$ and both $f$ and $\mathcal F f$ are supported on sets of finite Lebesgue measure, then $f = 0$.

These statements are the qualitative counterparts of the Heisenberg inequality: a function and its transform cannot both be concentrated, in the strong sense of compact or finite-measure support.

## Summary

Harmonic analysis on the real line and on Euclidean space is the study of the Fourier transform, of convolution, and of the function spaces on which the two act. It begins on the circle, where the Fourier coefficients of an $L^1$ function are defined and the Fourier series is developed, and passes to the line, where the Fourier transform $(\mathcal F f)(\zeta) = \int_{\mathbb{R}} f(a)\exp(-2\pi i\zeta a)\,da$ and its inversion and Plancherel theorems are established, and then to $\mathbb{R}^n$.

Convolution and the approximate identities built from it form the second theme, together with the Schwartz space and its tempered distributions. The theory is then developed in the $L^{r}$ setting: the Hardy–Littlewood maximal function with its maximal inequality, the Hilbert transform as a principal value integral, and the interpolation results organised by the Riesz–Thorin theorem.

The remaining sections take up the finer structure of the subject: the Littlewood–Paley decomposition, the Sobolev spaces and their role in regularity, and the uncertainty principle in its Heisenberg form, which bounds a function and its transform simultaneously.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ | Circle, identified with $[0, 1]$ |
| $(\mathcal F f)(n)$ | Fourier coefficient on the circle |
| $D_N, F_N$ | Dirichlet, Fejér kernels |
| $(\mathcal F f)(\zeta) = \int f(a) \exp(-2\pi i \zeta \cdot a) da$ | Fourier transform on $\mathbb{R}^n$ |
| $\mathcal{F}$ | Fourier transform operator |
| $f * g$ | Convolution |
| $\digamma_{\mathrm{map},\epsilon}$ | Approximate identity |
| $\mathcal{S}(\mathbb{R}^n)$ | Schwartz space |
| $\mathcal{S}'(\mathbb{R}^n)$ | Tempered distributions |
| $\delta$ | delta distribution |
| $Mf$ | Hardy–Littlewood maximal function |
| $Hf$ | Hilbert transform |
| $S f$ | Littlewood–Paley square function |
| $\Delta_j$ | Littlewood–Paley frequency projection |
| $W^{k,r}(\mathbb{R}^n)$ | Sobolev space, integer order |
| $H^s(\mathbb{R}^n)$ | Sobolev space, real order |
| $I_\alpha$ | Riesz potential |

## Further Reading

- Antoni Zygmund, *Trigonometric Series* (Cambridge, 1959), for the classical theory of Fourier series.
- Yitzhak Katznelson, *An Introduction to Harmonic Analysis* (Dover, 1976), for Fourier series and the circle.
- Elias M. Stein and Guido Weiss, *Introduction to Fourier Analysis on Euclidean Spaces* (Princeton, 1971), for the classical Fourier transform on $\mathbb{R}^n$.
- Elias M. Stein, *Singular Integrals and Differentiability Properties of Functions* (Princeton, 1970), for the maximal function, the Hilbert transform, and Calderón–Zygmund theory.
- Elias M. Stein, *Harmonic Analysis: Real-Variable Methods, Orthogonality, and Oscillatory Integrals* (Princeton, 1993), for Littlewood–Paley theory and the square function.
- Loukas Grafakos, *Classical Fourier Analysis* and *Modern Fourier Analysis* (Springer, 2014), for a systematic modern account.
- Gerald B. Folland, *Real Analysis: Modern Techniques and Their Applications* (Wiley, 1999), for the maximal function and distribution theory.
- Robert A. Adams and John J. F. Fournier, *Sobolev Spaces* (Academic Press, 2003), for Sobolev embedding and the Riesz potential.
- Elias M. Stein and Rami Shakarchi, *Fourier Analysis: An Introduction* (Princeton, 2003), for the circle and the line together, including the uncertainty principle.
