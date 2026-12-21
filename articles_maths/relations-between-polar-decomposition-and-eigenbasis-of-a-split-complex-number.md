# __Relations between Polar Decomposition and Eigenbasis of a Split-Complex Number__

## Introduction

A split-complex number carries two decompositions of the same element. The **eigenvalue decomposition** of *Eigenvalue Decomposition and Eigenbasis of a Split-Complex Number* writes $Q=q+jq'$ as

$$
Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--},
\qquad
\lambda_\pm=q\pm q',
\quad
\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j),
$$

with $\lambda_\pm$ the eigenvalues and $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ the fixed central idempotents. The **polar decomposition** of *Polar Decomposition of Split-Complex Numbers* writes an invertible $Q$ as

$$
Q=\epsilon\exp(Q_{\log})=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j),
\qquad
Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}},
$$

with $\varrho>0$, $\theta_{\mathrm{hpa}}\in\mathbb{R}$ and $\epsilon\in\{\pm1,\pm j\}$ the component sign. This article states the dictionary between the two writings. It repeats no proof from the three source articles: the spectrum and the idempotents are those of the eigenvalue article, and the exponential, the logarithm and the components are those of the elementary and polar articles.

The two decompositions answer different questions. The spectral writing separates $Q$ into its two real coordinates $\lambda_+=q+q'$ and $\lambda_-=q-q'$, with fixed directions $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$. The polar writing separates $Q$ into a positive modulus $\varrho$, a hyperbolic angle $\theta_{\mathrm{hpa}}$, and a discrete sign $\epsilon$ that records the component. The dictionary is therefore a change of coordinates on the group of invertibles: the continuous pair $(\lambda_+,\lambda_-)$ is replaced by $(\varrho,\theta_{\mathrm{hpa}})$, and the two signs of $\lambda_\pm$ are replaced by the single discrete factor $\epsilon$.

**The results.** The eigenvalues are recovered from the polar data by

$$
\lambda_\pm=\sigma_\pm\,\varrho\,e^{\pm\theta_{\mathrm{hpa}}},
\qquad
\sigma_\pm=\operatorname{sgn}\lambda_\pm,
$$

where the sign pair $(\sigma_+,\sigma_-)$ is the spectral reading of $\epsilon$. The polar data are recovered from the eigenvalues by

$$
\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert},
\qquad
\theta_{\mathrm{hpa}}=\tfrac12\ln\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert,
$$

and $\epsilon$ is the component determined by the signs of $\lambda_\pm$. The product of the eigenvalues is $\lambda_+\lambda_-=q^2-q'{}^2=(q+q')(q-q')$, and the ratio is the exponential of twice the hyperbolic angle, up to the sign of $q^2-q'{}^2$. The dictionary is a bijection between the four components of ${\mathbb{C}_{\mathrm{spl}}}^\times$ and the four sign patterns.

| Question | Answer |
|---|---|
| Element | $Q=q+jq'$ |
| Eigenvalues | $\lambda_\pm=q\pm q'$ |
| Eigenprojections | $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$, fixed and central |
| Polar parameters | $\varrho>0$, $\theta_{\mathrm{hpa}}\in\mathbb{R}$, $\epsilon\in\{\pm1,\pm j\}$ |
| Eigenvalues from polar data | $\lambda_\pm=\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}$ |
| Polar data from eigenvalues | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\theta_{\mathrm{hpa}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$ |
| Sign pattern | $(\sigma_+,\sigma_-)$ is the spectral reading of $\epsilon$ |
| Factor decompositions | $\varrho=\varrho\Pi_{\mathrm{id},++}+\varrho\Pi_{\mathrm{id},--}$, $\epsilon=\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$, $e^{\theta_{\mathrm{hpa}} j}=e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ |
| Exponential on idempotents | $\exp(Q_{\log})=\varrho e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\varrho e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ |
| Common domain | the invertibles, $q^2-q'{}^2=\lambda_+\lambda_-\neq0$ |
| Spectral domain | all $Q$; the zero divisors have a spectrum but no polar word |
| Kernel | trivial: no continuous period |

## The Two Decompositions

### The Eigenvalue Decomposition

For $Q=q+jq'$, the spectrum is

$$
\sigma(Q)=\{\lambda_+,\lambda_-\},
\qquad
\lambda_+=q+q'=Q_+,
\quad
\lambda_-=q-q'=Q_-.
$$

The eigenvalues are real, and they are distinct exactly when $q'\neq0$. In that case

$$
Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--},
\qquad
\Pi_{\mathrm{id},++}=\frac{1+j}{2},\quad \Pi_{\mathrm{id},--}=\frac{1-j}{2},
$$

with $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ primitive, orthogonal, complete and central. These are the statements of *Eigenvalue Decomposition and Eigenbasis of a Split-Complex Number*, §*The Spectrum and the Characteristic Polynomial*, §*The Eigenprojections* and §*The Eigenvalue Decomposition*. In the scalar case $q'=0$, the eigenvalue is repeated, $\lambda_+=\lambda_-=q$, and the decomposition is the one-term writing $Q=q\cdot1$.

| Spectral item | Value |
|---|---|
| Spectrum | $\{\lambda_+,\lambda_-\}=\{q+q',q-q'\}$ |
| Sum | $\lambda_++\lambda_-=2q$ |
| Product | $\lambda_+\lambda_-=q^2-q'{}^2$ |
| Distinctness | $\lambda_+\neq\lambda_-\iff q'\neq0$ |
| Eigenprojections | $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$ |
| Decomposition | $Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}$ |

### The Polar Decomposition

Every unit $Q\in{\mathbb{C}_{\mathrm{spl}}}^\times=\{q^2-q'{}^2\neq0\}$ has a unique writing

$$
Q=\epsilon\exp(Q_{\log})=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j),
\qquad
Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}},
$$

with $\varrho>0$, $\theta_{\mathrm{hpa}}\in\mathbb{R}$ and $\epsilon\in\{\pm1,\pm j\}$. The factor $\varrho=\sqrt{\lvert q^2-q'{}^2\rvert}$ is the modulus, $\theta_{\mathrm{hpa}}$ is the hyperbolic angle, and $\epsilon$ is the component sign; the unit factor is $u=\epsilon\exp(\theta_{\mathrm{hpa}} j)=Q/\varrho$, of modulus one. These are the statements of *Polar Decomposition of Split-Complex Numbers*, §*The Decomposition*, §*Existence and Uniqueness* and §*The Four Components*.

| Polar item | Value |
|---|---|
| Domain | ${\mathbb{C}_{\mathrm{spl}}}^\times=\{Q:q^2-q'{}^2\neq0\}$ |
| Decomposition | $Q=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j)$ |
| Modulus | $\varrho=\sqrt{\lvert q^2-q'{}^2\rvert}>0$ |
| Angle | $\theta_{\mathrm{hpa}}\in\mathbb{R}$ |
| Component sign | $\epsilon\in\{\pm1,\pm j\}$ |
| Exponent | $Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}}$ |
| Kernel | $\{0\}$ |
| Fibre of the polar map | one point on each component, empty off the invertibles |

### The Common Domain

The spectral decomposition exists for every $Q$, including the zero divisors and the zero element. The polar decomposition exists exactly on the invertibles. The two conditions that separate the regimes are

$$
q'\neq0\quad\text{(distinct eigenvalues)},
\qquad
q^2-q'{}^2=\lambda_+\lambda_-\neq0\quad\text{(invertibility)}.
$$

They are independent: a zero divisor has $q'\neq0$ and $q^2-q'{}^2=0$, so it has two distinct eigenvalues and no polar word. The table records the four possibilities.

| Condition | Spectrum | Polar decomposition |
|---|---|---|
| $q'\neq0$, $q^2-q'{}^2\neq0$ | two distinct nonzero eigenvalues | exists, and the component sign is one of four |
| $q'\neq0$, $q^2-q'{}^2=0$ | two distinct eigenvalues, one zero | does not exist: $Q$ is a zero divisor |
| $q'=0$, $q^2\neq0$ | one repeated nonzero eigenvalue | exists with $\theta_{\mathrm{hpa}}=0$ and $\epsilon=\operatorname{sgn}q$ |
| $q'=0$, $q^2-q'{}^2=0$ | the eigenvalue $0$ | does not exist: $Q=0$ |

The spectral domain is therefore strictly larger than the polar domain. The gap is exactly the null set $q^2-q'{}^2=0$: the nonzero zero divisors and the zero element, on which the eigenvalue decomposition survives and the logarithm does not.

## The Dictionary

### The Eigenvalues from the Polar Parameters

Let $Q=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j)$ be an invertible element, and let $\sigma_\pm=\operatorname{sgn}\lambda_\pm$. Applying the eigenvalue relations $Q\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}=\lambda_\pm\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ to the polar writing gives

$$
\lambda_\pm=\sigma_\pm\,\varrho\,e^{\pm\theta_{\mathrm{hpa}}}.
$$

The formula is checked on the two idempotents:

$$
Q\Pi_{\mathrm{id},++}=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j)\Pi_{\mathrm{id},++},
\qquad
\exp(\theta_{\mathrm{hpa}} j)\Pi_{\mathrm{id},++}=e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++},
\qquad
\epsilon\Pi_{\mathrm{id},++}=\sigma_+\Pi_{\mathrm{id},++},
$$

and similarly for $\Pi_{\mathrm{id},--}$; the signs $\sigma_\pm$ are the eigenvalues of the component sign $\epsilon$, read through $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$. The table lists the four components.

| Component | Condition | $\epsilon$ | $\sigma_+$ | $\sigma_-$ | Unit factor eigenvalues | Exponent eigenvalues |
|---|---|---|---|---|---|---|
| Future cone | $q>\lvert q'\rvert$ | $1$ | $+$ | $+$ | $e^{\theta_{\mathrm{hpa}}}$, $e^{-\theta_{\mathrm{hpa}}}$ | $\ln \varrho+\theta_{\mathrm{hpa}}$, $\ln \varrho-\theta_{\mathrm{hpa}}$ |
| Past cone | $q<-\lvert q'\rvert$ | $-1$ | $-$ | $-$ | $-e^{\theta_{\mathrm{hpa}}}$, $-e^{-\theta_{\mathrm{hpa}}}$ | $\ln \varrho+\theta_{\mathrm{hpa}}$, $\ln \varrho-\theta_{\mathrm{hpa}}$ |
| Right spacelike | $q'>\lvert q\rvert$ | $j$ | $+$ | $-$ | $e^{\theta_{\mathrm{hpa}}}$, $-e^{-\theta_{\mathrm{hpa}}}$ | $\ln \varrho+\theta_{\mathrm{hpa}}$, $\ln \varrho-\theta_{\mathrm{hpa}}$ |
| Left spacelike | $q'<-\lvert q\rvert$ | $-j$ | $-$ | $+$ | $-e^{\theta_{\mathrm{hpa}}}$, $e^{-\theta_{\mathrm{hpa}}}$ | $\ln \varrho+\theta_{\mathrm{hpa}}$, $\ln \varrho-\theta_{\mathrm{hpa}}$ |

The exponent eigenvalues are always $\ln \varrho\pm\theta_{\mathrm{hpa}}$; the component sign changes the eigenvalues of the unit factor, not those of the exponent. This is the discrete part of the dictionary.

The two spectral invariants of the polar data are

$$
\lambda_+\lambda_-=\sigma_+\sigma_-\,\varrho^2,
\qquad
\frac{\lambda_+}{\lambda_-}=\frac{\sigma_+}{\sigma_-}e^{2\theta_{\mathrm{hpa}}}.
$$

Since $\sigma_+\sigma_-=\operatorname{sgn}(q^2-q'{}^2)$ and $\sigma_+/\sigma_-=\operatorname{sgn}(q^2-q'{}^2)$, both identities reduce to

$$
\lambda_+\lambda_-=q^2-q'{}^2,
\qquad
\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert=e^{2\theta_{\mathrm{hpa}}}.
$$

The product is independent of the component; the modulus of the ratio is the exponential of twice the hyperbolic angle.

### The Polar Parameters from the Eigenvalues

For an invertible element $Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}$, the modulus and the angle are

$$
\boxed{\; \varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}=\sqrt{\lvert q^2-q'{}^2\rvert},
\qquad
\theta_{\mathrm{hpa}}=\tfrac12\ln\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert \;}
$$

The component sign is recovered from the signs of the two eigenvalues:

| $(\sigma_+,\sigma_-)$ | Component | $\epsilon$ |
|---|---|---|
| $(+,+)$ | future cone | $1$ |
| $(-,-)$ | past cone | $-1$ |
| $(+,-)$ | right spacelike | $j$ |
| $(-,+)$ | left spacelike | $-j$ |

The exponent is then $Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}}$, with real eigenvalues $\ln \varrho\pm\theta_{\mathrm{hpa}}=\ln\lvert\lambda_\pm\rvert$. The imaginary parts of the complex logarithms of $\lambda_\pm$ are $0$ or $\pi$, and they are carried by $\epsilon$, not by a continuous angle. This is the exact point at which the split-complex dictionary differs from the complex one: the sign of a real eigenvalue is a discrete datum, not a phase.

**Proposition (the dictionary).** On the group of invertibles, the map

$$
\boxed{\; (\varrho,\theta_{\mathrm{hpa}},\epsilon)\longmapsto(\lambda_+,\lambda_-)=(\sigma_+\varrho e^{\theta_{\mathrm{hpa}}},\sigma_-\varrho e^{-\theta_{\mathrm{hpa}}}) \;}
$$

is a bijection from the four components, each parametrised by $(\varrho,\theta_{\mathrm{hpa}})\in(0,\infty)\times\mathbb{R}$, onto the four open quadrants of $\mathbb{R}^2$. Its inverse is the formula above.

*Proof.* The forward map gives $\lambda_+\lambda_-=\sigma_+\sigma_-\varrho^2e^{0}=q^2-q'{}^2$, whose sign is $\sigma_+\sigma_-$, and $\lvert\lambda_+/\lambda_-\rvert=e^{2\theta_{\mathrm{hpa}}}$. Hence $\varrho$ and $\theta_{\mathrm{hpa}}$ are recovered by the displayed formulas, and the sign pair is recovered from $\lambda_\pm$. Conversely, the formulas reproduce $\lambda_\pm$ from $(\varrho,\theta_{\mathrm{hpa}},\epsilon)$.

### The Eigenprojections

The eigenprojections are the fixed idempotents $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$; they do not depend on $Q$ and are not part of the polar data. In the polar writing they read the unit factor:

$$
\frac{Q}{\varrho}=\epsilon\exp(\theta_{\mathrm{hpa}} j)
=\frac{\lambda_+}{\varrho}\Pi_{\mathrm{id},++}+\frac{\lambda_-}{\varrho}\Pi_{\mathrm{id},--}
=\sigma_+e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\sigma_-e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}.
$$

The modulus $\varrho$ is scalar and disappears from the eigenprojections; the component sign $\epsilon$ acts on them by the sign pair $(\sigma_+,\sigma_-)$; the angle $\theta_{\mathrm{hpa}}$ acts by the hyperbolic factor $e^{\pm\theta_{\mathrm{hpa}}}$. The spectral decomposition of $Q$ and the spectral decomposition of its unit factor therefore have the same idempotents and eigenvalues differing by the scalar $\varrho$.

| Object | Eigenvalue decomposition | Polar reading |
|---|---|---|
| $Q$ | $\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}$ | $\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j)$ |
| Unit factor $Q/\varrho$ | $\sigma_+e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\sigma_-e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ | $\epsilon\exp(\theta_{\mathrm{hpa}} j)$ |
| Exponent $Q_{\log}$ | $(\ln \varrho+\theta_{\mathrm{hpa}})\Pi_{\mathrm{id},++}+(\ln \varrho-\theta_{\mathrm{hpa}})\Pi_{\mathrm{id},--}$ | $\ln \varrho+j\theta_{\mathrm{hpa}}$ |
| Modulus $\varrho$ | $\varrho\Pi_{\mathrm{id},++}+\varrho\Pi_{\mathrm{id},--}$ | $\varrho$ |
| Component sign $\epsilon$ | $\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$ | $\epsilon$ |

The table shows the division of labour: the eigenvalues carry the continuous scale $\varrho$ and angle $\theta_{\mathrm{hpa}}$, the idempotents are fixed, and the discrete factor $\epsilon$ is the spectral sign pair.

### The Factors One by One

Each factor of the polar word has its own spectral decomposition on the fixed idempotents. The modulus is scalar, the component sign is the sign pair, and the hyperbolic factor is the exponential of $\theta_{\mathrm{hpa}} j$:

$$
\varrho=\varrho\Pi_{\mathrm{id},++}+\varrho\Pi_{\mathrm{id},--},
\qquad
\epsilon=\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--},
\qquad
e^{\theta_{\mathrm{hpa}} j}=e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}.
$$

The unit factor and the element follow:

$$
u=\epsilon e^{\theta_{\mathrm{hpa}} j}
=\sigma_+e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\sigma_-e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--},
\qquad
Q=\varrho u
=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}.
$$

The table collects the five levels.

| Factor | Closed form | Spectral decomposition | Eigenvalues |
|---|---|---|---|
| Modulus | $\varrho$ | $\varrho\Pi_{\mathrm{id},++}+\varrho\Pi_{\mathrm{id},--}$ | $\varrho,\varrho$ |
| Component sign | $\epsilon$ | $\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$ | $\sigma_+,\sigma_-$ |
| Hyperbolic factor | $e^{\theta_{\mathrm{hpa}} j}$ | $e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ | $e^{\theta_{\mathrm{hpa}}},e^{-\theta_{\mathrm{hpa}}}$ |
| Unit factor | $u=\epsilon e^{\theta_{\mathrm{hpa}} j}$ | $\sigma_+e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\sigma_-e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ | $\sigma_+e^{\theta_{\mathrm{hpa}}},\sigma_-e^{-\theta_{\mathrm{hpa}}}$ |
| Element | $Q=\varrho\epsilon e^{\theta_{\mathrm{hpa}} j}$ | $\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}$ | $\lambda_\pm=\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}$ |

The table is the split-complex analogue of the factor table of the biquaternion article, with two differences: the idempotents are fixed, and there are only four components, so the factor $\epsilon$ is discrete and no axes occur.

### The Exponential on the Idempotents

The exponent is

$$
Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}}
=(\ln \varrho+\theta_{\mathrm{hpa}})\Pi_{\mathrm{id},++}+(\ln \varrho-\theta_{\mathrm{hpa}})\Pi_{\mathrm{id},--},
$$

and its exponential acts on the two idempotents by

$$
\exp(Q_{\log})
=e^{\ln \varrho+\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{\ln \varrho-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}
=\varrho e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\varrho e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}.
$$

On the future cone, where $\epsilon=1$, this is $Q$. On the other three components $Q=\epsilon\exp(Q_{\log})$, and the exponent is the logarithm of the future-cone element $\varrho e^{\theta_{\mathrm{hpa}} j}$, not of $Q$ itself. In every component the eigenvalues of the exponent are $\ln \varrho\pm\theta_{\mathrm{hpa}}=\ln\lvert\lambda_\pm\rvert$, while the eigenvalues of $Q$ are $\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}$. The exponential sees the modulus and the absolute values of the eigenvalues; the signs are the discrete factor $\epsilon$, outside the image of the exponential.

This is the exact sense in which the exponential is a bijection onto the future cone and the polar word is a section of the word map, not a logarithm, on the other three components. The kernel is trivial, and the failure is not multivaluedness but the four-component cover.

### What Each Side Carries

| Spectral datum | What it fixes | Formula | What it leaves free |
|---|---|---|---|
| $\lambda_+\lambda_-$ | modulus and the sign of the product | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\sigma_+\sigma_-=\operatorname{sgn}(\lambda_+\lambda_-)$ | the exchange $\sigma_+\leftrightarrow\sigma_-$, one bit |
| $\lambda_+/\lambda_-$ | hyperbolic angle and the sign of the ratio | $\theta_{\mathrm{hpa}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$, $\sigma_+/\sigma_-=\operatorname{sgn}(\lambda_+/\lambda_-)$ | the exchange $\sigma_+\leftrightarrow\sigma_-$, one bit |
| Sign pair $(\sigma_+,\sigma_-)$ | component sign | the table of components | — |
| $\lambda_\pm$ | the element | $Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}$ | — |
| $\varrho,\theta_{\mathrm{hpa}},\epsilon$ | the element | $Q=\varrho\epsilon e^{\theta_{\mathrm{hpa}} j}$ | — |
| $Q_{\log}$ | the future-cone part | $\exp(Q_{\log})=\varrho e^{\theta_{\mathrm{hpa}} j}$ | the component sign |

Read down the table for the direction spectral to polar and up for the direction polar to spectral. Because the idempotents are fixed and the sign pair is discrete, every row closes: no continuous degree of freedom is left. This is the structural difference from the biquaternion case, where the eigenprojections vary and the eigenvalues leave a one-parameter family.

## The Regimes

The spectral regimes of the eigenvalue article and the components of the polar article fit together as follows.

| Regime | Condition | Spectral data | Polar data |
|---|---|---|---|
| Distinct interior | $q'\neq0$, $q^2-q'{}^2\neq0$ | $\lambda_+\neq\lambda_-$, both nonzero | $\varrho>0$, $\theta_{\mathrm{hpa}}\in\mathbb{R}$, one of four $\epsilon$ |
| Zero divisor | $q'\neq0$, $q^2-q'{}^2=0$ | $\lambda_+\neq\lambda_-$, one zero | none: not an invertible element |
| Scalar nonzero | $q'=0$, $q\neq0$ | $\lambda_+=\lambda_-=q$ | $\varrho=\lvert q\rvert$, $\theta_{\mathrm{hpa}}=0$, $\epsilon=\operatorname{sgn}q$ |
| Zero | $q'=0$, $q=0$ | $\lambda_+=\lambda_-=0$ | none |
| Scaled unipotent | absent: the algebra is reduced | — | — |
| Nilpotent | absent: only $Q=0$ | — | — |

### The Zero-Divisor Regime

A nonzero zero divisor has $q^2-q'{}^2=0$ and $q'\neq0$, so $q'=\pm q$ and

$$
Q=q(1\pm j)=2q\,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}.
$$

Its eigenvalues are $\lambda_+=2q$, $\lambda_-=0$ for $Q=2q\Pi_{\mathrm{id},++}$, and they are exchanged for $Q=2q\Pi_{\mathrm{id},--}$. The spectrum is distinct, and the eigenvalue decomposition exists. The polar decomposition does not: the angle formula gives $\theta_{\mathrm{hpa}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert=+\infty$, and the logarithm of the zero eigenvalue does not exist. The zero-divisor cone is the boundary of the polar domain, not a spectral degeneration.

### The Scalar Regime

For $Q=q$ with $q\neq0$, the two eigenvalues coincide at $q$. The polar data are $\varrho=\lvert q\rvert$, $\theta_{\mathrm{hpa}}=0$ and $\epsilon=\operatorname{sgn}q$; the unit factor is $\epsilon=\pm1$. The repeated eigenvalue is therefore not a repeated polar datum: the angle vanishes and the two-term spectral writing collapses to $Q=q\Pi_{\mathrm{id},++}+q\Pi_{\mathrm{id},--}$, while the polar writing keeps the single modulus and the single sign.

### The Absence of the Defective and Nilpotent Regimes

The algebra is $\mathbb{R}\times\mathbb{R}$, hence reduced. There is no nonzero nilpotent, so there is no defective regime and no nilpotent boundary. Every element is semisimple; the only Non-Radiality is the scalar case, and the only polar boundary is the zero-divisor cone. This is the structural difference from the biquaternion dictionary, where the defective and nilpotent regimes are nonempty and the eigenprojections vary.

## The Exponential and the Logarithm

### The Kernel

The exponential of $\mathbb{C}_{\mathrm{spl}}$ has trivial kernel, $\ker\exp=\{0\}$ (*Split-Complex Elementary Functions*, §*The Exponential*). In spectral terms, if $X=x+jy$ then

$$
\exp(X)=e^{x}\bigl(\cosh y+j\sinh y\bigr),
\qquad
\lambda_\pm(\exp X)=e^{x\pm y},
$$

so $\exp X=1$ exactly when $e^{x+y}=e^{x-y}=1$, that is when $x+y=x-y=0$, hence $X=0$. There is no lattice and no continuous period. This is the spectral reason why the polar exponent $Q_{\log}$ is unique: the two real eigenvalues $\ln \varrho\pm\theta_{\mathrm{hpa}}$ are the logarithms of $\lvert\lambda_\pm\rvert$, and the only ambiguity is the discrete sign pair.

### The Fibre

For an invertible element $Q$, the equation $\exp X=Q$ has exactly one solution, and it exists exactly when $Q$ lies in the future cone $F$. In spectral coordinates the condition is $\lambda_\pm>0$, and the solution is

$$
\boxed{\; X=\tfrac12\ln(\lambda_+\lambda_-)+\tfrac12\ln\frac{\lambda_+}{\lambda_-}\,j
=\ln \varrho+j\theta_{\mathrm{hpa}} \;}
$$

For the other three components, the polar writing is not a logarithm of $Q$ but a logarithm of $\epsilon Q$:

$$
Q=\epsilon\exp(Q_{\log}),
\qquad
\epsilon Q\in F,
\qquad
Q_{\log}=\operatorname{Log}(\epsilon Q).
$$

The fibre of the exponential is therefore one point on $F$ and empty on the other three components. The extended polar map $(\epsilon,X)\mapsto\epsilon\exp X$ is a bijection from $\{\pm1,\pm j\}\times\mathbb{R}^2$ onto ${\mathbb{C}_{\mathrm{spl}}}^\times$; its "fibre" over $Q$ is the single pair $(\epsilon,Q_{\log})$.

| Item | Value |
|---|---|
| Kernel | $\{0\}$ |
| Fibre of $\exp$ over $Q$ | one point if $Q\in F$, empty otherwise |
| Extended fibre | one pair $(\epsilon,Q_{\log})$ per unit |
| Spectral condition for $\exp X=Q$ | $\lambda_+(Q)>0$ and $\lambda_-(Q)>0$ |
| Spectral coordinates of $X$ | $(\ln\lvert\lambda_+\rvert,\ln\lvert\lambda_-\rvert)$ up to the sign pair |

The table records the essential difference from the reduced biquaternion and biquaternion cases: there the exponential has a nontrivial kernel and a lattice of periods; here the discrete factor is finite and the kernel is trivial.

## The Matrix Picture

Under the regular representation,

$$
\mathsf M_2(Q)=\begin{pmatrix}q&q'\\q'&q\end{pmatrix},
\qquad
S=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
S\,\mathsf M_2(Q)\,S^{-1}
=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}.
$$

The polar decomposition is the same identity read through the two factors:

$$
\mathsf M_2(Q)=\mathsf M_2(\epsilon)\,\exp(\ln \varrho\,I+\theta_{\mathrm{hpa}} K),
\qquad
K=\mathsf M_2(j)=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

The matrix $\mathsf M_2(\epsilon)$ is $I$, $-I$, $K$ or $-K$ for $\epsilon=1,-1,j,-j$; its eigenvalues are the sign pair $(\sigma_+,\sigma_-)$. The exponential factor has eigenvalues $e^{\ln \varrho\pm\theta_{\mathrm{hpa}}}=\varrho e^{\pm\theta_{\mathrm{hpa}}}$. Hence the eigenvalues of the product are $\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}=\lambda_\pm$, which is the dictionary in matrix form.

| Matrix | Eigenvalues | Spectral role |
|---|---|---|
| $\mathsf M_2(Q)$ | $\lambda_+,\lambda_-$ | the element |
| $\mathsf M_2(\epsilon)$ | $\sigma_+,\sigma_-$ | the component sign |
| $\exp(\ln \varrho\,I+\theta_{\mathrm{hpa}} K)$ | $\varrho e^{\theta_{\mathrm{hpa}}},\varrho e^{-\theta_{\mathrm{hpa}}}$ | the modulus and the angle |
| $S\,\mathsf M_2(Q)\,S^{-1}$ | $\lambda_+,\lambda_-$ | the diagonal form |

The matrix picture shows that the polar decomposition is not a different decomposition of the matrix: it is the factorisation of the diagonal matrix $\operatorname{diag}(\lambda_+,\lambda_-)$ into a sign matrix and a positive diagonal matrix. The sign matrix is discrete, and the positive diagonal is the exponential of the real diagonal $(\ln \varrho+\theta_{\mathrm{hpa}},\ln \varrho-\theta_{\mathrm{hpa}})$.

The full case-by-case computation is in *Worked Examples of Polar Decomposition of Split-Complex Numbers*; the examples here isolate the dictionary.

### The Four Components of One Modulus and One Angle

Take $\varrho=4$ and $\theta_{\mathrm{hpa}}=\ln2$. The four components are obtained by the four values of $\epsilon$:

| $\epsilon$ | $Q=\varrho\epsilon\exp(\theta_{\mathrm{hpa}} j)$ | $\lambda_+$ | $\lambda_-$ | $(\sigma_+,\sigma_-)$ |
|---|---|---|---|---|
| $1$ | $4(\cosh\ln2+j\sinh\ln2)=5+3j$ | $8$ | $2$ | $(+,+)$ |
| $-1$ | $-5-3j$ | $-8$ | $-2$ | $(-,-)$ |
| $j$ | $4j(\cosh\ln2+j\sinh\ln2)=3+5j$ | $8$ | $-2$ | $(+,-)$ |
| $-j$ | $-3-5j$ | $-8$ | $2$ | $(-,+)$ |

The table is the dictionary in one line: the modulus and the angle are common, and the four sign patterns are the four components. The product $\lambda_+\lambda_-$ is $16$ in the first two rows and $-16$ in the last two, equal to $q^2-q'{}^2$; the ratio $\lvert\lambda_+/\lambda_-\rvert$ is $4=e^{2\theta_{\mathrm{hpa}}}$ in every row.

### From the Spectrum to the Polar Data

| $Q$ | $\lambda_+$ | $\lambda_-$ | $\varrho$ | $\theta_{\mathrm{hpa}}$ | $\epsilon$ |
|---|---|---|---|---|---|
| $5+3j$ | $8$ | $2$ | $4$ | $\ln2$ | $1$ |
| $3+5j$ | $8$ | $-2$ | $4$ | $\ln2$ | $j$ |
| $-5-3j$ | $-8$ | $-2$ | $4$ | $\ln2$ | $-1$ |
| $-3-5j$ | $-8$ | $2$ | $4$ | $\ln2$ | $-j$ |
| $3$ | $3$ | $3$ | $3$ | $0$ | $1$ |
| $-3$ | $-3$ | $-3$ | $3$ | $0$ | $-1$ |
| $1+j$ | $2$ | $0$ | — | — | none: zero divisor |

The first four rows have the same modulus and angle and differ only by the component. The scalar rows have a repeated eigenvalue and a vanishing angle. The last row has a distinct spectrum and no polar decomposition: it is the zero-divisor boundary.

### A Direct Check

For $Q=3+5j$, the eigenvalues are $\lambda_+=8$ and $\lambda_-=-2$, so

$$
\varrho=\sqrt{\lvert8\cdot(-2)\rvert}=4,
\qquad
\theta_{\mathrm{hpa}}=\tfrac12\ln\left\lvert\frac{8}{-2}\right\rvert=\ln2,
\qquad
(\sigma_+,\sigma_-)=(+,-),
$$

hence $\epsilon=j$. The reconstruction is

$$
4j\exp(j\ln2)=4j\left(\frac54+\frac34j\right)=3+5j.
$$

The exponent is $Q_{\log}=\ln4+j\ln2$, with eigenvalues $\ln4\pm\ln2=\ln8$ and $\ln2$, which are the logarithms of $\lvert\lambda_+\rvert=8$ and $\lvert\lambda_-\rvert=2$. The complex logarithm of $\lambda_-=-2$ is $\ln2+i\pi$; the imaginary part $\pi$ is the spectral sign, carried by $\epsilon=j$ and not by $\theta_{\mathrm{hpa}}$.

## Summary

For a split-complex unit $Q=q+jq'$, the eigenvalue decomposition and the polar decomposition are related by

$$
Q=\lambda_+\Pi_{\mathrm{id},++}+\lambda_-\Pi_{\mathrm{id},--}
=\varrho\,\epsilon\exp(\theta_{\mathrm{hpa}} j),
\qquad
\lambda_\pm=\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}},
$$

with $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$, $\sigma_\pm=\operatorname{sgn}\lambda_\pm$, $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$ and $\theta_{\mathrm{hpa}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$. The component sign $\epsilon$ is the spectral sign pair. The dictionary is a bijection on the group of invertibles; the zero divisors have a spectrum but no polar word, and the scalar elements have a repeated eigenvalue and a vanishing angle.

### Main Results

The table collects the formulas in one place.

| Result | Expression |
|---|---|
| Eigenvalues from polar data | $\lambda_\pm=\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}$ |
| Polar data from eigenvalues | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\theta_{\mathrm{hpa}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$ |
| Sign pair | $(\sigma_+,\sigma_-)$ is the spectral reading of $\epsilon$ |
| Factor decompositions | $\varrho=\varrho\Pi_{\mathrm{id},++}+\varrho\Pi_{\mathrm{id},--}$, $\epsilon=\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$, $e^{\theta_{\mathrm{hpa}} j}=e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ |
| Exponential on idempotents | $\exp(Q_{\log})=\varrho e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+\varrho e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ |
| Product | $\lambda_+\lambda_-=q^2-q'{}^2=\varrho^2\operatorname{sgn}(q^2-q'{}^2)$ |
| Ratio | $\lvert\lambda_+/\lambda_-\rvert=e^{2\theta_{\mathrm{hpa}}}$ |
| Exponent eigenvalues | $\ln \varrho\pm\theta_{\mathrm{hpa}}=\ln\lvert\lambda_\pm\rvert$ |
| Kernel of $\exp$ | $\{0\}$ |
| Fibre of $\exp$ | one point on $F$, empty elsewhere |
| Zero divisors | distinct spectrum, no polar decomposition |
| Scalars | repeated eigenvalue, $\theta_{\mathrm{hpa}}=0$, $\epsilon=\operatorname{sgn}q$ |

### The Dictionary Across the Three Algebras

The table compares the three relation articles; in the split-complex column, $\sigma_\pm=\operatorname{sgn}\lambda_\pm$; in the biquaternion column, $\tilde U=U_te_t+\vec U=\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ is the unit factor and $\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$.

| Feature | Split-complex | Reduced biquaternion | Biquaternion |
|---|---|---|---|
| Eigenvalues | $\lambda_\pm=q\pm q'$ | $\lambda_{\pm} = Q_t \mp iQ_r$ | $\lambda_\pm=Q_t\pm i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}$ |
| Eigenprojections | fixed $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | fixed $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | variable $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ |
| Polar parameters | $\varrho,\theta_{\mathrm{hpa}},\epsilon$ | $\varrho,\theta_{\mathrm{hpa}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ | $\varrho,\theta_{\mathrm{pha}},Ξ_{\mathrm{wfn}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r}$ |
| Eigenvalues from polar data | $\sigma_\pm \varrho e^{\pm\theta_{\mathrm{hpa}}}$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{hpa}}+i\theta_{\mathrm{phb}})}$ | $\varrho e^{i\theta_{\mathrm{pha}}}\bigl(U_t\pm i(\vec U\cdot\vec U)^{1/2}\bigr)$ |
| Polar factors from spectrum | $\varrho$, $\epsilon=\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$, $e^{\theta_{\mathrm{hpa}} j}=e^{\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{hpa}}}\Pi_{\mathrm{id},--}$ | $\breve M_{\mathrm{mod}}=\varrho_+\Pi_{\mathrm{id},++}+\varrho_-\Pi_{\mathrm{id},--}$, $u=e^{i\theta_+}\Pi_{\mathrm{id},++}+e^{i\theta_-}\Pi_{\mathrm{id},--}$ | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++}+\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}$, $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ |
| Discrete data | $\epsilon\in(\mathbb{Z}/2)^2$ | lattice $\Lambda$ in $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ | none |
| Polar domain | $q^2-q'{}^2\neq0$ | $Q_t^{2} + Q_r^{2} \neq 0$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ |
| Spectral domain | all $Q$ | all $\breve Q$ | $Q_x^2+Q_y^2+Q_z^2\neq0$, or $\vec Q=0$ |
| Zero divisors | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| Zero element | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| Scaled unipotent elements | absent | absent | polar word, no two-term spectrum |
| Nilpotent elements | absent | absent | no polar word, no spectrum |

Read down a column for one algebra and across a row for one concept. The first three rows are the common pattern: two eigenvalues, two eigenprojections, a polar word. The fourth and fifth rows are the dictionary; they are explicit in the two commutative cases and obstructed in the noncommutative case by the variable eigenprojections. The last rows record the domain and the degeneracies.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, $j^2=1$ | the split-complex algebra |
| $Q=q+jq'$ | a split-complex number |
| $\lambda_\pm=q\pm q'$ | the eigenvalues |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$ | the fixed central idempotents |
| $q^2-q'{}^2=\lambda_+\lambda_-$ | the product |
| $\varrho=\sqrt{\lvert q^2-q'{}^2\rvert}$ | the modulus |
| $\theta_{\mathrm{hpa}}$ | the hyperbolic angle |
| $\epsilon\in\{\pm1,\pm j\}$ | the component sign |
| $\sigma_\pm=\operatorname{sgn}\lambda_\pm$ | the eigenvalue signs |
| $Q_{\log}=\ln \varrho+j\theta_{\mathrm{hpa}}$ | the exponent |
| $\epsilon\exp(\theta_{\mathrm{hpa}} j)=Q/\varrho$ | the unit factor |
| $\ker\exp=\{0\}$ | the trivial kernel |
| $\operatorname{sgn}$ | the sign of a nonzero real number |

## Further Reading

- [Worked Examples of Polar Decomposition of Split-Complex Numbers](worked-examples-of-polar-decomposition-of-split-complex-numbers.html), for the eight cases and the reconstruction tables.
- [Worked Examples of Polar Decomposition with Eigenbasis of Split-Complex Numbers](worked-examples-of-polar-decomposition-with-eigenbasis-of-split-complex-numbers.html), for the same eight cases read in the eigenbasis, with the idempotents and the spinors.
- [Eigenvalue Decomposition and Eigenbasis of a Split-Complex Number](eigenvalue-decomposition-and-eigenbasis-of-a-split-complex-number.html), for the spectrum, the characteristic polynomial, the idempotents and the degenerate regimes.
- [Split-Complex Elementary Functions](split-complex-elementary-functions.html), for the exponential, the logarithm and the branches.
- [Polar Decomposition of Split-Complex Numbers](polar-decomposition-of-split-complex-numbers.html), for the decomposition, the components, existence and uniqueness, and the matrix picture.
- [Modulus–Unit Polar Decomposition of Split-Complex Numbers](modulus-unit-polar-decomposition-of-split-complex-numbers.html), for the modulus and the unit factor.
- [Split-Complex Exponential and Lie Group Structure](split-complex-exponential-and-lie-group-structure.html), for the group of invertibles and the exponential parametrisation.
- [Relations between Polar Decomposition and Eigenbasis of a Reduced Biquaternion](relations-between-polar-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the reduced biquaternion analogue.
- *Relations between Polar Decomposition and Eigenbasis of a Biquaternion*, for the noncommutative analogue.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the notation.
