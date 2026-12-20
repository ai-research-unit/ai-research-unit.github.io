# __Relations between Polar Decomposition and Eigenbasis of a Reduced Biquaternion__

## Introduction

A reduced biquaternion carries two decompositions of the same element. The **eigenvalue decomposition** of *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion* writes $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ as

$$
\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-},
\qquad
\lambda_\pm=Q_{\mathrm{id},\pm}=Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}},
\quad
\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r}),
$$

with $\lambda_\pm$ the complex eigenvalues and $\Pi_{\mathrm{id},\pm}$ the fixed central idempotents. The **polar decomposition** of *Polar Decomposition of Reduced Biquaternions* writes an invertible element $\breve Q$ as

$$
\breve Q=\exp(\breve Q_{\log})
=\varrho\bigl(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}\bigr)\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}}),
\qquad
\breve Q_{\log}=\ln\varrho+i\vec u_{\mathrm r}\theta_{\mathrm{bst}}+i\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\theta_{\mathrm{phb}},
$$

with $\varrho>0$, $\theta_{\mathrm{bst}}\in\mathbb{R}$ and $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ modulo the lattice $\Lambda$. This article states the dictionary between the two writings. It repeats no proof from the three source articles: the spectrum and the idempotents are those of the eigenvalue article, and the exponential, the logarithm and the polar word are those of the elementary and polar articles.

The two decompositions answer different questions. The spectral writing separates $\breve Q$ into its two complex components $\lambda_+=Q_{\mathrm{sc}}+Q_{\mathrm{vect}}$ and $\lambda_-=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}$, with fixed directions $\Pi_{\mathrm{id},\pm}$. The polar writing separates it into a modulus $\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})$ and a torus factor $u=\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$, which carry the two real scales $\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}}$ and the two phases $\theta_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$. The dictionary is a change of coordinates on the group of invertibles: the two complex numbers $\lambda_\pm$ are replaced by the four real numbers $(\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$, and the product and ratio of the eigenvalues give the sum and difference of the two phases.

**The results.** The eigenvalues are recovered from the polar data by

$$
\lambda_+=\varrho e^{i\theta_{\mathrm{pha}}}e^{\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}}},
\qquad
\lambda_-=\varrho e^{i\theta_{\mathrm{pha}}}e^{-\theta_{\mathrm{bst}}-i\theta_{\mathrm{phb}}},
$$

so that

$$
\lambda_+\lambda_-=\varrho^2e^{2i\theta_{\mathrm{pha}}}=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2,
\qquad
\frac{\lambda_+}{\lambda_-}=e^{2\theta_{\mathrm{bst}}}e^{2i\theta_{\mathrm{phb}}}.
$$

The polar data are recovered from the eigenvalues by

$$
\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert},
\qquad
\theta_{\mathrm{bst}}=\tfrac12\ln\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert,
\qquad
\theta_{\mathrm{pha}}=\tfrac12\bigl(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-\bigr),
\qquad
\theta_{\mathrm{phb}}=\tfrac12\bigl(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-\bigr),
$$

with $\operatorname{Arg}$ the principal argument in $(-\pi,\pi]$. The first two formulas give the modulus and the boost; the last two give the two phases, and the principal diamond selects the representative. The dictionary is a bijection on the group of invertibles, and the exponential's lattice is the spectral ambiguity of the two complex logarithms.

| Question | Answer |
|---|---|
| Element | $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ |
| Eigenvalues | $\lambda_\pm=Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}}$ |
| Eigenprojections | $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$, fixed and central |
| Polar parameters | $\varrho>0$, $\theta_{\mathrm{bst}}\in\mathbb{R}$, $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})\in\mathbb{R}^2/\Lambda$ |
| Eigenvalues from polar data | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ |
| Polar data from eigenvalues | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\theta_{\mathrm{bst}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$ |
| Phases from eigenvalues | $\theta_{\mathrm{pha}}=\tfrac12(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-)$, $\theta_{\mathrm{phb}}=\tfrac12(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-)$ |
| Factor decompositions | $\breve M_{\mathrm{mod}}=\varrho_+\Pi_{\mathrm{id},+}+\varrho_-\Pi_{\mathrm{id},-}$ with $\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}}$; $u=e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-}$ with $\theta_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$ |
| Exponential on idempotents | $\exp(\breve Q_{\log})=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ |
| Product | $\lambda_+\lambda_-=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2$ |
| Ratio | $\lambda_+/\lambda_-=e^{2\theta_{\mathrm{bst}}}e^{2i\theta_{\mathrm{phb}}}$ |
| Common domain | the invertibles, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0$ |
| Spectral domain | all $\breve Q$; the zero divisors have a spectrum but no polar word |
| Kernel | $2\pi i\mathbb{Z}\oplus\pi i(1+i\vec u_{\mathrm r})\mathbb{Z}\cong\mathbb{Z}^2$ |

## The Two Decompositions

### The Eigenvalue Decomposition

For $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$, the spectrum is

$$
\sigma(\breve Q)=\{\lambda_+,\lambda_-\}
=\{Q_{\mathrm{sc}}+Q_{\mathrm{vect}},\,Q_{\mathrm{sc}}-Q_{\mathrm{vect}}\}.
$$

The eigenvalues are complex, and they are distinct exactly when $Q_{\mathrm{vect}}\neq0$. In that case

$$
\boxed{\;
\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-},
\qquad
\Pi_{\mathrm{id},\pm}=\frac{1\pm i\vec u_{\mathrm r}}{2}
\;},
$$

with $\Pi_{\mathrm{id},\pm}$ primitive, orthogonal, complete and central. These are the statements of *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion*, §*The Spectrum and the Characteristic Polynomial*, §*The Eigenprojections* and §*The Eigenvalue Decomposition*. In the scalar case $Q_{\mathrm{vect}}=0$, the eigenvalue is repeated, $\lambda_+=\lambda_-=Q_{\mathrm{sc}}$, and the decomposition is the one-term writing $\breve Q=Q_{\mathrm{sc}}\cdot1$.

| Spectral item | Value |
|---|---|
| Spectrum | $\{\lambda_+,\lambda_-\}=\{Q_{\mathrm{sc}}+Q_{\mathrm{vect}},Q_{\mathrm{sc}}-Q_{\mathrm{vect}}\}$ |
| Sum | $\lambda_++\lambda_-=2Q_{\mathrm{sc}}$ |
| Product | $\lambda_+\lambda_-=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2$ |
| Distinctness | $\lambda_+\neq\lambda_-\iff Q_{\mathrm{vect}}\neq0$ |
| Eigenprojections | $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ |
| Decomposition | $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ |

### The Polar Decomposition

Every unit $\breve Q\in{\mathbb{B}_{\mathrm{red}}}^\times=\{Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0\}$ has a unique writing

$$
\boxed{\;
\breve Q=\exp(\breve Q_{\log})
=\breve M_{\mathrm{mod}}\,u,
\qquad
\breve Q_{\log}=\ln\varrho+i\vec u_{\mathrm r}\theta_{\mathrm{bst}}+i\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\theta_{\mathrm{phb}}
\;},
$$

with

$$
\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}),
\qquad
u=\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}}),
$$

and $\varrho>0$, $\theta_{\mathrm{bst}}\in\mathbb{R}$, $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ in the principal diamond $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ (boundary half-open). The factor $\breve M_{\mathrm{mod}}$ is the modulus, $u$ the unit factor, $\theta_{\mathrm{bst}}$ the boost, and $\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ the two phases. These are the statements of *Polar Decomposition of Reduced Biquaternions*, §*The Decomposition*, §*Existence and Uniqueness* and §*The Exponential Coordinates*.

| Polar item | Value |
|---|---|
| Domain | ${\mathbb{B}_{\mathrm{red}}}^\times=\{\breve Q:Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0\}$ |
| Decomposition | $\breve Q=\breve M_{\mathrm{mod}}\,u=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ |
| Modulus | $\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})$, $\varrho>0$ |
| Unit factor | $u=\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ |
| Parameters | $\ln\varrho,\theta_{\mathrm{bst}}\in\mathbb{R}$; $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})\in\mathbb{R}^2/\Lambda$ |
| Principal domain | $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ |
| Kernel | $2\pi i\mathbb{Z}\oplus\pi i(1+i\vec u_{\mathrm r})\mathbb{Z}\cong\mathbb{Z}^2$ |
| Fibre of the exponential | $\operatorname{Log}\breve Q+\ker\exp\cong\mathbb{Z}^2$ |

### The Common Domain

The spectral decomposition exists for every $\breve Q$, including the zero divisors and the zero element. The polar decomposition exists exactly on the invertibles. The two conditions that separate the regimes are

$$
Q_{\mathrm{vect}}\neq0\quad\text{(distinct eigenvalues)},
\qquad
Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=\lambda_+\lambda_-\neq0\quad\text{(invertibility)}.
$$

They are independent: a zero divisor has $Q_{\mathrm{vect}}\neq0$ and $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$, so it has two distinct eigenvalues and no polar word. The table records the four possibilities.

| Condition | Spectrum | Polar decomposition |
|---|---|---|
| $Q_{\mathrm{vect}}\neq0$, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0$ | two distinct nonzero eigenvalues | exists, unique in the principal diamond |
| $Q_{\mathrm{vect}}\neq0$, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$ | two distinct eigenvalues, one zero | does not exist: $\breve Q$ is a zero divisor |
| $Q_{\mathrm{vect}}=0$, $Q_{\mathrm{sc}}^2\neq0$ | one repeated nonzero eigenvalue | exists with $\theta_{\mathrm{bst}}=\theta_{\mathrm{phb}}=0$ and $u=\exp(i\theta_{\mathrm{pha}})$ |
| $Q_{\mathrm{vect}}=0$, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$ | the eigenvalue $0$ | does not exist: $\breve Q=0$ |

The spectral domain is strictly larger than the polar domain. The gap is exactly the null set $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$: the nonzero zero divisors and the zero element, on which the eigenvalue decomposition survives and the logarithm does not.

## The Dictionary

### The Eigenvalues from the Polar Parameters

Let $\breve Q=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ be an invertible element. Since $\breve Q\Pi_{\mathrm{id},\pm}=\lambda_\pm\Pi_{\mathrm{id},\pm}$, $i\vec u_{\mathrm r}\Pi_{\mathrm{id},+}=\Pi_{\mathrm{id},+}$ and $i\vec u_{\mathrm r}\Pi_{\mathrm{id},-}=-\Pi_{\mathrm{id},-}$, the eigenvalue on $\Pi_{\mathrm{id},+}$ is the coefficient of $\Pi_{\mathrm{id},+}$:

$$
\lambda_+=\varrho e^{i\theta_{\mathrm{pha}}}\bigl(\cosh\theta_{\mathrm{bst}}+\sinh\theta_{\mathrm{bst}}\bigr)\bigl(\cos\theta_{\mathrm{phb}}+i\sin\theta_{\mathrm{phb}}\bigr)
=\varrho e^{i\theta_{\mathrm{pha}}}e^{\theta_{\mathrm{bst}}}e^{i\theta_{\mathrm{phb}}}
=\varrho e^{i\theta_{\mathrm{pha}}}e^{\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}}},
$$

and on $\Pi_{\mathrm{id},-}$ the signs of $\theta_{\mathrm{bst}}$ and $\theta_{\mathrm{phb}}$ are reversed:

$$
\lambda_-=\varrho e^{i\theta_{\mathrm{pha}}}e^{-\theta_{\mathrm{bst}}}e^{-i\theta_{\mathrm{phb}}}
=\varrho e^{i\theta_{\mathrm{pha}}}e^{-\theta_{\mathrm{bst}}-i\theta_{\mathrm{phb}}}.
$$

The two formulas are the componentwise reading of the closed form: the scalar factor $\varrho e^{i\theta_{\mathrm{pha}}}$ multiplies both eigenvalues, and the split factor $\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}}$ enters with opposite signs. The table collects the data.

| Quantity | Value |
|---|---|
| Eigenvalues | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ |
| Product | $\lambda_+\lambda_-=\varrho^2e^{2i\theta_{\mathrm{pha}}}=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2$ |
| Ratio | $\lambda_+/\lambda_-=e^{2(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}=e^{2\theta_{\mathrm{bst}}}e^{2i\theta_{\mathrm{phb}}}$ |
| Moduli | $\lvert\lambda_\pm\rvert=\varrho e^{\pm\theta_{\mathrm{bst}}}$ |
| Arguments | $\operatorname{Arg}\lambda_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$ (mod $2\pi$) |
| Sum of arguments | $\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-=2\theta_{\mathrm{pha}}$ (mod $2\pi$) |
| Difference of arguments | $\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-=2\theta_{\mathrm{phb}}$ (mod $2\pi$) |

The product gives the modulus and the total phase; the ratio gives the boost and the relative phase:

$$
Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=\varrho^2e^{2i\theta_{\mathrm{pha}}},
\qquad
\frac{\lambda_+}{\lambda_-}=e^{2\theta_{\mathrm{bst}}}e^{2i\theta_{\mathrm{phb}}}.
$$

The polar parameters are therefore the polar coordinates of the product and the ratio, with the branch fixed by the principal diamond. This is the exact structural difference from the split-complex case: the modulus of the ratio is a positive real number and carries only the boost; here it is a nonzero complex number and carries the boost and one phase.

### The Polar Parameters from the Eigenvalues

For an invertible element $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$, the modulus and the boost are

$$
\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}=\sqrt{\lvert Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\rvert},
\qquad
\theta_{\mathrm{bst}}=\tfrac12\ln\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert.
$$

The phases are read from the principal arguments:

$$
\theta_{\mathrm{pha}}=\tfrac12\bigl(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-\bigr),
\qquad
\theta_{\mathrm{phb}}=\tfrac12\bigl(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-\bigr),
$$

so that $\theta_{\mathrm{pha}}+\theta_{\mathrm{phb}}=\operatorname{Arg}\lambda_+$ and $\theta_{\mathrm{pha}}-\theta_{\mathrm{phb}}=\operatorname{Arg}\lambda_-$. The principal diamond contains the pair: $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert=\max(\lvert\operatorname{Arg}\lambda_+\rvert,\lvert\operatorname{Arg}\lambda_-\rvert)\le\pi$. The formulas for $\theta_{\mathrm{pha}}$ and $\theta_{\mathrm{phb}}$ use the individual arguments, not the argument of the product or of the ratio: the latter are defined only modulo $2\pi$ and their halves only modulo $\pi$, which is the lattice ambiguity.

**Proposition (the dictionary).** On the group of invertibles, the map

$$
\boxed{\;
(\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})\longmapsto
(\lambda_+,\lambda_-)
=\bigl(\varrho e^{i\theta_{\mathrm{pha}}}e^{\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}}},\ \varrho e^{i\theta_{\mathrm{pha}}}e^{-\theta_{\mathrm{bst}}-i\theta_{\mathrm{phb}}}\bigr)
\;}
$$

is a bijection from $\{\varrho>0,\ \theta_{\mathrm{bst}}\in\mathbb{R},\ \lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi\}$, with the boundary half-open, onto the set of pairs of nonzero complex numbers. Its inverse is the formula above.

*Proof.* The map is the coordinate change of *Polar Decomposition of Reduced Biquaternions*, §*The Four Real Coordinates*, with $C_\pm=\lambda_\pm$; its inverse and its lattice ambiguity are established there. The only new point is the identification $C_\pm=\lambda_\pm$, which is the eigenvalue formula of *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion*.

The inverse formulas are collected in the table.

| Polar parameter | Spectral formula | Range |
|---|---|---|
| $\varrho$ | $\lvert\lambda_+\lambda_-\rvert^{1/2}$ | $(0,\infty)$ |
| $\theta_{\mathrm{bst}}$ | $\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$ | $\mathbb{R}$ |
| $\theta_{\mathrm{pha}}$ | $\tfrac12(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-)$ | $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ |
| $\theta_{\mathrm{phb}}$ | $\tfrac12(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-)$ | $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ |

### The Eigenprojections

The eigenprojections are the fixed idempotents $\Pi_{\mathrm{id},\pm}$; they do not depend on $\breve Q$ and are not part of the polar data. In the polar writing they read the two factors separately:

$$
\breve Q=\breve M_{\mathrm{mod}}\,u
=\varrho_+e^{i\theta_+}\Pi_{\mathrm{id},+}+\varrho_-e^{i\theta_-}\Pi_{\mathrm{id},-},
\qquad
u=e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-},
$$

with

$$
\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}},
\qquad
\theta_+=\theta_{\mathrm{pha}}+\theta_{\mathrm{phb}},
\quad
\theta_-=\theta_{\mathrm{pha}}-\theta_{\mathrm{phb}}.
$$

The modulus has eigenvalues $\varrho_\pm$, the unit factor has eigenvalues $e^{i\theta_\pm}$, and the product has eigenvalues $\lambda_\pm=\varrho_\pm e^{i\theta_\pm}$. The exponent has eigenvalues $\ln\varrho_\pm+i\theta_\pm$, which are logarithms of $\lambda_\pm$. The table records the three levels.

| Object | Eigenvalue decomposition | Polar reading |
|---|---|---|
| $\breve Q$ | $\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ | $\breve M_{\mathrm{mod}}\,u$ |
| Modulus $\breve M_{\mathrm{mod}}$ | $\varrho_+\Pi_{\mathrm{id},+}+\varrho_-\Pi_{\mathrm{id},-}$ | $\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})$ |
| Unit factor $u$ | $e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-}$ | $\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ |
| Exponent $\breve Q_{\log}$ | $(\ln\varrho_++i\theta_+)\Pi_{\mathrm{id},+}+(\ln\varrho_-+i\theta_-)\Pi_{\mathrm{id},-}$ | $\ln\varrho+i\vec u_{\mathrm r}\theta_{\mathrm{bst}}+i\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\theta_{\mathrm{phb}}$ |

The table shows the division of labour: the modulus carries the two scales $\varrho_\pm$, the unit factor carries the two phases $\theta_\pm$, and the exponent carries the two complex logarithms. The idempotents are fixed at every level.

### The Factors One by One

Each factor of the polar word has its own spectral decomposition on the fixed idempotents:

$$
\varrho=\varrho\Pi_{\mathrm{id},+}+\varrho\Pi_{\mathrm{id},-},
\qquad
\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}=e^{\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},+}+e^{-\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},-},
$$

$$
e^{i\theta_{\mathrm{pha}}}=e^{i\theta_{\mathrm{pha}}}\Pi_{\mathrm{id},+}+e^{i\theta_{\mathrm{pha}}}\Pi_{\mathrm{id},-},
\qquad
e^{-\vec u_{\mathrm r}\theta_{\mathrm{phb}}}=e^{i\theta_{\mathrm{phb}}}\Pi_{\mathrm{id},+}+e^{-i\theta_{\mathrm{phb}}}\Pi_{\mathrm{id},-}.
$$

The modulus, the unit factor and the element follow:

$$
\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})
=\varrho e^{\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},+}+\varrho e^{-\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},-},
$$

$$
u=e^{i\theta_{\mathrm{pha}}}e^{-\vec u_{\mathrm r}\theta_{\mathrm{phb}}}
=e^{i(\theta_{\mathrm{pha}}+\theta_{\mathrm{phb}})}\Pi_{\mathrm{id},+}+e^{i(\theta_{\mathrm{pha}}-\theta_{\mathrm{phb}})}\Pi_{\mathrm{id},-},
\qquad
\breve Q=\breve M_{\mathrm{mod}} u
=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}.
$$

The table collects the seven levels.

| Factor | Closed form | Spectral decomposition | Eigenvalues |
|---|---|---|---|
| Radius | $\varrho$ | $\varrho\Pi_{\mathrm{id},+}+\varrho\Pi_{\mathrm{id},-}$ | $\varrho,\varrho$ |
| Boost factor | $\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}$ | $e^{\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},+}+e^{-\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},-}$ | $e^{\theta_{\mathrm{bst}}},e^{-\theta_{\mathrm{bst}}}$ |
| Central phase | $e^{i\theta_{\mathrm{pha}}}$ | $e^{i\theta_{\mathrm{pha}}}\Pi_{\mathrm{id},+}+e^{i\theta_{\mathrm{pha}}}\Pi_{\mathrm{id},-}$ | $e^{i\theta_{\mathrm{pha}}},e^{i\theta_{\mathrm{pha}}}$ |
| Relative phase | $e^{-\vec u_{\mathrm r}\theta_{\mathrm{phb}}}$ | $e^{i\theta_{\mathrm{phb}}}\Pi_{\mathrm{id},+}+e^{-i\theta_{\mathrm{phb}}}\Pi_{\mathrm{id},-}$ | $e^{i\theta_{\mathrm{phb}}},e^{-i\theta_{\mathrm{phb}}}$ |
| Modulus | $\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})$ | $\varrho_+\Pi_{\mathrm{id},+}+\varrho_-\Pi_{\mathrm{id},-}$ | $\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}}$ |
| Unit factor | $u=e^{i\theta_{\mathrm{pha}}}e^{-\vec u_{\mathrm r}\theta_{\mathrm{phb}}}$ | $e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-}$ | $e^{i\theta_\pm}$ |
| Element | $\breve Q=\breve M_{\mathrm{mod}} u$ | $\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ |

The central phase has the same eigenvalue on both idempotents; the relative phase is the factor that distinguishes them. This is the reduced-biquaternion analogue of the boost and rotor split: the boost $\theta_{\mathrm{bst}}$ and the relative phase $\theta_{\mathrm{phb}}$ act with opposite signs, while the total phase $\theta_{\mathrm{pha}}$ acts with the same sign.

### The Exponential on the Idempotents

The exponent splits as

$$
\breve Q_{\log}=\ln\varrho+i\vec u_{\mathrm r}\theta_{\mathrm{bst}}+i\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\theta_{\mathrm{phb}}
=(\ln\varrho+\theta_{\mathrm{bst}}+i\theta_+)\Pi_{\mathrm{id},+}+(\ln\varrho-\theta_{\mathrm{bst}}+i\theta_-)\Pi_{\mathrm{id},-},
$$

with $\theta_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$. Its exponential acts on the two idempotents by

$$
\exp(\breve Q_{\log})
=e^{\ln\varrho+\theta_{\mathrm{bst}}+i\theta_+}\Pi_{\mathrm{id},+}+e^{\ln\varrho-\theta_{\mathrm{bst}}+i\theta_-}\Pi_{\mathrm{id},-}
=\varrho_+e^{i\theta_+}\Pi_{\mathrm{id},+}+\varrho_-e^{i\theta_-}\Pi_{\mathrm{id},-}
=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}=\breve Q.
$$

The eigenvalues of the exponent are $\ln\varrho_\pm+i\theta_\pm$, the principal complex logarithms of $\lambda_\pm$; the eigenvalues of $\breve Q$ are their exponentials. The lattice $\Lambda$ is exactly the ambiguity of the two logarithms: adding $2\pi i m$ on $\Pi_{\mathrm{id},+}$ and $2\pi i n$ on $\Pi_{\mathrm{id},-}$ leaves the exponential unchanged, and the principal diamond selects one representative.

### What Each Side Carries

| Spectral datum | What it fixes | Formula | What it leaves free |
|---|---|---|---|
| $\lambda_+\lambda_-$ | radius and total phase | $\varrho=\lvert\lambda_+\lambda_-\rvert^{1/2}$, $2\theta_{\mathrm{pha}}=\arg(\lambda_+\lambda_-)$ | $\theta_{\mathrm{pha}}$ modulo $\pi$ |
| $\lambda_+/\lambda_-$ | boost and relative phase | $\theta_{\mathrm{bst}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$, $2\theta_{\mathrm{phb}}=\arg(\lambda_+/\lambda_-)$ | $\theta_{\mathrm{phb}}$ modulo $\pi$ |
| Individual arguments | the representative | $\theta_\pm=\operatorname{Arg}\lambda_\pm$, $\theta_{\mathrm{pha}}=\tfrac12(\theta_++\theta_-)$, $\theta_{\mathrm{phb}}=\tfrac12(\theta_+-\theta_-)$ | — (the representative is fixed) |
| $\lambda_\pm$ | the element | $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ | — |
| $\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ | the element | $\breve Q=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})e^{i\theta_{\mathrm{pha}}}e^{-\vec u_{\mathrm r}\theta_{\mathrm{phb}}}$ | the lattice |
| $\breve Q_{\log}$ | the element | $\exp(\breve Q_{\log})=\breve Q$ | the kernel lattice |

The product and the ratio determine $\theta_{\mathrm{pha}}$ and $\theta_{\mathrm{phb}}$ only modulo $\pi$; the individual arguments fix the representative in the principal diamond, and then the dictionary is a bijection. There is no continuous free direction once the individual arguments are used: the eigenprojections are fixed, so the four polar parameters are coordinates on the group of invertibles, not a section of a larger word map.

## The Regimes

The spectral regimes of the eigenvalue article and the polar coordinates fit together as follows.

| Regime | Condition | Spectral data | Polar data |
|---|---|---|---|
| Distinct interior | $Q_{\mathrm{vect}}\neq0$, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0$ | $\lambda_+\neq\lambda_-$, both nonzero | $\varrho>0$, $\theta_{\mathrm{bst}}\in\mathbb{R}$, $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ in the diamond |
| Zero divisor | $Q_{\mathrm{vect}}\neq0$, $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$ | $\lambda_+\neq\lambda_-$, one zero | none: not an invertible element |
| Scalar nonzero | $Q_{\mathrm{vect}}=0$, $Q_{\mathrm{sc}}\neq0$ | $\lambda_+=\lambda_-=Q_{\mathrm{sc}}$ | $\varrho=\lvert Q_{\mathrm{sc}}\rvert$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{phb}}=0$, $\theta_{\mathrm{pha}}=\operatorname{Arg}Q_{\mathrm{sc}}$ |
| Zero | $Q_{\mathrm{sc}}=Q_{\mathrm{vect}}=0$ | $\lambda_+=\lambda_-=0$ | none |
| Jordan | absent: the algebra is reduced | — | — |
| Nilpotent | absent: only $\breve Q=0$ | — | — |

### The Zero-Divisor Regime

A nonzero zero divisor has $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=0$ and $Q_{\mathrm{vect}}\neq0$, so $\lambda_+\lambda_-=0$ and one eigenvalue vanishes. The element is a nonzero complex multiple of one of the fixed idempotents,

$$
\breve Q=\lambda_+\Pi_{\mathrm{id},+}\quad\text{or}\quad\breve Q=\lambda_-\Pi_{\mathrm{id},-},
\qquad
\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r}).
$$

Its spectrum is distinct, and the eigenvalue decomposition exists. The polar decomposition does not: the boost formula diverges, $\theta_{\mathrm{bst}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert\to\pm\infty$, when one eigenvalue is zero, and the complex logarithm of the zero eigenvalue does not exist. The zero-divisor set is the boundary of the polar domain, not a spectral degeneration.

### The Scalar Regime

For $\breve Q=Q_{\mathrm{sc}}$ with $Q_{\mathrm{sc}}\neq0$, the two eigenvalues coincide at $Q_{\mathrm{sc}}$. The polar data are $\varrho=\lvert Q_{\mathrm{sc}}\rvert$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{phb}}=0$ and $\theta_{\mathrm{pha}}=\operatorname{Arg}Q_{\mathrm{sc}}$; the unit factor is $e^{i\theta_{\mathrm{pha}}}$, the complex phase of $Q_{\mathrm{sc}}$. The repeated eigenvalue is therefore not a repeated polar datum: the boost and the relative phase vanish, and the two-term spectral writing collapses to $\breve Q=Q_{\mathrm{sc}}\Pi_{\mathrm{id},+}+Q_{\mathrm{sc}}\Pi_{\mathrm{id},-}$, while the polar writing keeps the modulus and the single phase.

### The Absence of the Jordan and Nilpotent Regimes

The algebra is $\mathbb{C}\times\mathbb{C}$, hence reduced. There is no nonzero nilpotent, so there is no Jordan-block regime and no nilpotent boundary. Every element is semisimple; the only spectral degeneracy is the scalar case, and the only polar boundary is the zero-divisor set. This is the structural difference from the biquaternion dictionary, where the Jordan and nilpotent regimes are nonempty and the eigenprojections vary.

## The Exponential and the Logarithm

### The Kernel

The exponential of $\mathbb{B}_{\mathrm{red}}$ has kernel

$$
\ker\exp=2\pi i(\mathbb{Z}\Pi_{\mathrm{id},+}\oplus\mathbb{Z}\Pi_{\mathrm{id},-})
=2\pi i\mathbb{Z}\oplus\pi i(1+i\vec u_{\mathrm r})\mathbb{Z}\cong\mathbb{Z}^2,
$$

generated by $2\pi i$ and $\pi i(1+i\vec u_{\mathrm r})$ (*Reduced Biquaternion Elementary Functions*, §*The Kernel and the Image*). In spectral terms, a logarithm is a pair $(\log\lambda_+,\log\lambda_-)$, and adding $2\pi i k$ to the first and $2\pi i l$ to the second gives the same element. In the phases this is

$$
(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})\longmapsto\bigl(\theta_{\mathrm{pha}}+\pi(k+l),\ \theta_{\mathrm{phb}}+\pi(k-l)\bigr),
$$

which is the lattice $\Lambda=\langle(2\pi,0),(\pi,\pi)\rangle$. The scalar period $2\pi i$ shifts $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ by $(2\pi,0)$; the split period $\pi i(1+i\vec u_{\mathrm r})$ shifts it by $(\pi,\pi)$. The period $\pi i(1-i\vec u_{\mathrm r})$ shifts it by $(\pi,-\pi)$ and is the difference of the other two modulo $2\pi$.

| Kernel element | Shift in $(\log\lambda_+,\log\lambda_-)$ | Shift in $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ |
|---|---|---|
| $2\pi i$ | $(2\pi i,2\pi i)$ | $(2\pi,0)$ |
| $\pi i(1+i\vec u_{\mathrm r})$ | $(2\pi i,0)$ | $(\pi,\pi)$ |
| $\pi i(1-i\vec u_{\mathrm r})$ | $(0,2\pi i)$ | $(\pi,-\pi)$ |

### The Fibre

For an invertible element $\breve Q$, the fibre of the exponential is

$$
\exp^{-1}(\breve Q)=\operatorname{Log}\breve Q+\ker\exp\cong\mathbb{Z}^2.
$$

In the principal diamond exactly one point of the fibre lies, so the polar data $(\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ are unique in the diamond and unique modulo $\Lambda$ in general. This is the spectral content of the uniqueness theorem of *Polar Decomposition of Reduced Biquaternions*: the ambiguity is one integer for each eigenvalue, and the diamond is a fundamental domain for the two integers.

| Item | Value |
|---|---|
| Kernel | $\mathbb{Z}^2$, generated by $2\pi i$ and $\pi i(1+i\vec u_{\mathrm r})$ |
| Fibre | $\operatorname{Log}\breve Q+\mathbb{Z}^2$ |
| Fundamental domain | $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$, area $2\pi^2$ |
| Spectral coordinates of the exponent | $(\log\lambda_+,\log\lambda_-)$ modulo $2\pi i\mathbb{Z}^2$ |
| Polar coordinates | $(\ln\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ with $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ modulo $\Lambda$ |

The table records the exact correspondence: the two integer ambiguities of the spectral logarithms are the two integer ambiguities of the phases, and the principal diamond is the image of the product of the two principal strips.

## The Matrix Picture

In the complex basis $\{1,i\vec u_{\mathrm r}\}$ the left multiplication by $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ is

$$
\mathsf M(\breve Q)=\begin{pmatrix}Q_{\mathrm{sc}}&Q_{\mathrm{vect}}\\Q_{\mathrm{vect}}&Q_{\mathrm{sc}}\end{pmatrix},
\qquad
S=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
S\,\mathsf M(\breve Q)\,S^{-1}
=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}.
$$

The polar decomposition is the same identity read through the two factors:

$$
\mathsf M(\breve Q)=\mathsf M(\breve M_{\mathrm{mod}})\,\mathsf M(u),
$$

with

$$
\mathsf M(\breve M_{\mathrm{mod}})=\begin{pmatrix}\varrho\cosh\theta_{\mathrm{bst}}&\varrho\sinh\theta_{\mathrm{bst}}\\\varrho\sinh\theta_{\mathrm{bst}}&\varrho\cosh\theta_{\mathrm{bst}}\end{pmatrix},
\qquad
\mathsf M(u)=\begin{pmatrix}e^{i\theta_{\mathrm{pha}}}\cos\theta_{\mathrm{phb}}&ie^{i\theta_{\mathrm{pha}}}\sin\theta_{\mathrm{phb}}\\ie^{i\theta_{\mathrm{pha}}}\sin\theta_{\mathrm{phb}}&e^{i\theta_{\mathrm{pha}}}\cos\theta_{\mathrm{phb}}\end{pmatrix}.
$$

The first has eigenvalues $\varrho e^{\pm\theta_{\mathrm{bst}}}=\varrho_\pm$; the second has eigenvalues $e^{i(\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}})}=e^{i\theta_\pm}$; the product has eigenvalues $\lambda_\pm=\varrho_\pm e^{i\theta_\pm}$. The diagonalisation by $S$ is the matrix form of the dictionary.

| Matrix | Eigenvalues | Spectral role |
|---|---|---|
| $\mathsf M(\breve Q)$ | $\lambda_+,\lambda_-$ | the element |
| $\mathsf M(\breve M_{\mathrm{mod}})$ | $\varrho e^{\theta_{\mathrm{bst}}},\varrho e^{-\theta_{\mathrm{bst}}}$ | the modulus and the boost |
| $\mathsf M(u)$ | $e^{i(\theta_{\mathrm{pha}}+\theta_{\mathrm{phb}})},e^{i(\theta_{\mathrm{pha}}-\theta_{\mathrm{phb}})}$ | the two phases |
| $S\,\mathsf M(\breve Q)\,S^{-1}$ | $\lambda_+,\lambda_-$ | the diagonal form |

The matrix picture shows that the polar decomposition is the factorisation of the diagonal matrix $\operatorname{diag}(\lambda_+,\lambda_-)$ into a positive real diagonal factor $\operatorname{diag}(\varrho e^{\theta_{\mathrm{bst}}},\varrho e^{-\theta_{\mathrm{bst}}})$ and a $*$-unitary diagonal factor $\operatorname{diag}(e^{i\theta_+},e^{i\theta_-})$. The boost is the logarithm of the ratio of the two positive scales; the phases are the arguments.

The full case-by-case computation is in *Worked Examples of Polar Decomposition of Reduced Biquaternions*; the examples here isolate the dictionary.

### A Generic Element

Take $\breve Q=3+4i+i\vec u_{\mathrm r}(1-i)$, with $Q_{\mathrm{sc}}=3+4i$ and $Q_{\mathrm{vect}}=1-i$. The eigenvalues are

$$
\lambda_+=Q_{\mathrm{sc}}+Q_{\mathrm{vect}}=4+3i,
\qquad
\lambda_-=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}=2+5i.
$$

The dictionary gives

$$
\varrho=\sqrt{\lvert(4+3i)(2+5i)\rvert}=\sqrt{5\sqrt{29}}=5.189009928268833,
\qquad
\ln\varrho=1.6465429137136687,
$$

$$
\theta_{\mathrm{bst}}=\tfrac12\ln\left\lvert\frac{4+3i}{2+5i}\right\rvert
=\tfrac12\ln\frac{5}{\sqrt{29}}=-0.03710500127956826,
$$

and

$$
\theta_{\mathrm{pha}}=\tfrac12\bigl(\operatorname{Arg}(4+3i)+\operatorname{Arg}(2+5i)\bigr)=0.916895529237908,
$$

$$
\theta_{\mathrm{phb}}=\tfrac12\bigl(\operatorname{Arg}(4+3i)-\operatorname{Arg}(2+5i)\bigr)=-0.27339442044462364.
$$

The exponent is

$$
\operatorname{Log}\breve Q=1.6465429137+0.9168955292\,i
-0.0371050013\,i\vec u_{\mathrm r}+0.2733944204\,\vec u_{\mathrm r},
$$

and the reconstruction is

$$
\exp(\operatorname{Log}\breve Q)=3+4i+i\vec u_{\mathrm r}(1-i),
$$

with Euclidean error $1.9\times10^{-15}$. The product and ratio are

$$
\lambda_+\lambda_-=-7+26i,
\qquad
\frac{\lambda_+}{\lambda_-}=\frac{23-14i}{29},
$$

whose modulus and arguments give $\varrho^2=5\sqrt{29}$ and $2\theta_{\mathrm{pha}},2\theta_{\mathrm{phb}}$.

### A Table of Examples

| $\breve Q$ | $\lambda_+$ | $\lambda_-$ | $\varrho$ | $\theta_{\mathrm{bst}}$ | $\theta_{\mathrm{pha}}$ | $\theta_{\mathrm{phb}}$ |
|---|---|---|---|---|---|---|
| $3+4i+i\vec u_{\mathrm r}(1-i)$ | $4+3i$ | $2+5i$ | $5.1890099283$ | $-0.0371050013$ | $0.9168955292$ | $-0.2733944204$ |
| $1+i$ | $1+i$ | $1+i$ | $\sqrt2$ | $0$ | $\pi/4$ | $0$ |
| $i$ | $i$ | $i$ | $1$ | $0$ | $\pi/2$ | $0$ |
| $-\vec u_{\mathrm r}$ | $i$ | $-i$ | $1$ | $0$ | $0$ | $\pi/2$ |
| $i\vec u_{\mathrm r}$ | $1$ | $-1$ | $1$ | $0$ | $\pi/2$ | $-\pi/2$ |
| $\exp(i\vec u_{\mathrm r}\ln2)$ | $2$ | $1/2$ | $1$ | $\ln2$ | $0$ | $0$ |
| $-1$ | $-1$ | $-1$ | $1$ | $0$ | $\pi$ | $0$ |

The scalar rows $1+i$, $i$ and $-1$ have $Q_{\mathrm{vect}}=0$ and repeated eigenvalues; the row $-\vec u_{\mathrm r}$ has $Q_{\mathrm{sc}}=0$ and $Q_{\mathrm{vect}}=i$, so $\lambda_+=i$ and $\lambda_-=-i$ are distinct; the row $i\vec u_{\mathrm r}$ has $\lambda_+=1$ and $\lambda_-=-1$. The zero divisor $1+i\vec u_{\mathrm r}$ has $\lambda_+=2$, $\lambda_-=0$ and no polar row.

### The Hyperbolic Line and the Phases

For $\breve Q=\exp(i\vec u_{\mathrm r}\theta_{\mathrm{bst}})=\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}$ the eigenvalues are $e^{\theta_{\mathrm{bst}}}$ and $e^{-\theta_{\mathrm{bst}}}$, both positive real; the dictionary gives $\varrho=1$, $\theta_{\mathrm{bst}}=\theta_{\mathrm{bst}}$, $\theta_{\mathrm{pha}}=\theta_{\mathrm{phb}}=0$. For $\breve Q=i$ the two eigenvalues are both $i$; the dictionary gives $\varrho=1$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{pha}}=\pi/2$, $\theta_{\mathrm{phb}}=0$. For $\breve Q=-\vec u_{\mathrm r}$ the eigenvalues are $i$ and $-i$; the dictionary gives $\varrho=1$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{pha}}=0$, $\theta_{\mathrm{phb}}=\pi/2$. For $\breve Q=i\vec u_{\mathrm r}$ the eigenvalues are $1$ and $-1$; the dictionary gives $\varrho=1$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{pha}}=\pi/2$, $\theta_{\mathrm{phb}}=-\pi/2$, on the boundary of the principal diamond. These are the same four cases as in *Worked Examples of Polar Decomposition of Reduced Biquaternions*, cases 3 to 6, read through the spectrum.

### The Kernel and the Branch

The element $-1$ has the four corner logarithms

$$
i\pi,\qquad -i\pi,\qquad i\pi i\vec u_{\mathrm r},\qquad -i\pi i\vec u_{\mathrm r},
$$

with exponents $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})=(\pi,0),(-\pi,0),(0,\pi),(0,-\pi)$, all with exponential $-1$. The differences are generated by the kernel elements $2\pi i$, $\pi i(1+i\vec u_{\mathrm r})$ and $\pi i(1-i\vec u_{\mathrm r})$. In spectral terms, the two eigenvalues of $-1$ are both $-1$, and the four logarithms are the four choices of the argument $\pm\pi$ in each eigenvalue; the principal choice $(\theta_+,\theta_-)=(\pi,\pi)$, that is $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})=(\pi,0)$, gives $i\pi$, and the other three are obtained by adding kernel elements. This is the rank-two non-uniqueness in its simplest form.

## Summary

For a reduced biquaternion unit $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$, the eigenvalue decomposition and the polar decomposition are related by

$$
\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}
=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}}),
$$

with

$$
\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})},
\qquad
\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert},
\qquad
\theta_{\mathrm{bst}}=\tfrac12\ln\left\lvert\frac{\lambda_+}{\lambda_-}\right\rvert,
$$

and

$$
\theta_{\mathrm{pha}}=\tfrac12\bigl(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-\bigr),
\qquad
\theta_{\mathrm{phb}}=\tfrac12\bigl(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-\bigr).
$$

The polar parameters are unique in the principal diamond and unique modulo the lattice $\Lambda$ in general. The zero divisors have a spectrum but no polar word; the scalar elements have a repeated eigenvalue and a vanishing boost and relative phase.

### Main Results

The table collects the formulas in one place.

| Result | Expression |
|---|---|
| Eigenvalues from polar data | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ |
| Polar data from eigenvalues | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\theta_{\mathrm{bst}}=\tfrac12\ln\lvert\lambda_+/\lambda_-\rvert$ |
| Phases from eigenvalues | $\theta_{\mathrm{pha}}=\tfrac12(\operatorname{Arg}\lambda_++\operatorname{Arg}\lambda_-)$, $\theta_{\mathrm{phb}}=\tfrac12(\operatorname{Arg}\lambda_+-\operatorname{Arg}\lambda_-)$ |
| Factor decompositions | $\breve M_{\mathrm{mod}}=\varrho_+\Pi_{\mathrm{id},+}+\varrho_-\Pi_{\mathrm{id},-}$ with $\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}}$; $u=e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-}$ with $\theta_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$ |
| Exponential on idempotents | $\exp(\breve Q_{\log})=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ |
| Product | $\lambda_+\lambda_-=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=\varrho^2e^{2i\theta_{\mathrm{pha}}}$ |
| Ratio | $\lambda_+/\lambda_-=e^{2\theta_{\mathrm{bst}}}e^{2i\theta_{\mathrm{phb}}}$ |
| Exponent eigenvalues | $\log\lambda_\pm=\ln\varrho\pm\theta_{\mathrm{bst}}+i(\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}})$ |
| Kernel of $\exp$ | $2\pi i\mathbb{Z}\oplus\pi i(1+i\vec u_{\mathrm r})\mathbb{Z}\cong\mathbb{Z}^2$ |
| Fibre of $\exp$ | $\operatorname{Log}\breve Q+\mathbb{Z}^2$ |
| Principal domain | $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ |
| Zero divisors | distinct spectrum, no polar decomposition |
| Scalars | repeated eigenvalue, $\theta_{\mathrm{bst}}=\theta_{\mathrm{phb}}=0$ |

### The Dictionary Across the Three Algebras

The table compares the three relation articles; in the split-complex column, $\sigma_\pm=\operatorname{sgn}\lambda_\pm$; in the biquaternion column, $\tilde U=U_te_t+\vec U=\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ is the unit factor and $\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$.

| Feature | Split-complex | Reduced biquaternion | Biquaternion |
|---|---|---|---|
| Eigenvalues | $\lambda_\pm=q\pm q'$ | $\lambda_\pm=Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}}$ | $\lambda_\pm=Q_t\pm i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}$ |
| Eigenprojections | fixed $\Pi_{\mathrm{id},\pm}$ | fixed $\Pi_{\mathrm{id},\pm}$ | variable $\tilde\Pi_{\mathrm{id},\pm}$ |
| Polar parameters | $\varrho,\theta_{\mathrm{bst}},\epsilon$ | $\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ | $\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r}$ |
| Eigenvalues from polar data | $\sigma_\pm \varrho e^{\pm\theta_{\mathrm{bst}}}$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ | $\varrho e^{i\theta_{\mathrm{pha}}}\bigl(U_t\pm i(\vec U\cdot\vec U)^{1/2}\bigr)$ |
| Polar factors from spectrum | $\varrho$, $\epsilon=\sigma_+\Pi_{\mathrm{id},+}+\sigma_-\Pi_{\mathrm{id},-}$, $e^{\theta_{\mathrm{bst}} i\vec u_{\mathrm r}}=e^{\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},+}+e^{-\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},-}$ | $\breve M_{\mathrm{mod}}=\varrho_+\Pi_{\mathrm{id},+}+\varrho_-\Pi_{\mathrm{id},-}$, $u=e^{i\theta_+}\Pi_{\mathrm{id},+}+e^{i\theta_-}\Pi_{\mathrm{id},-}$ | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},+}+\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},-}$, $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ |
| Discrete data | $\epsilon\in(\mathbb{Z}/2)^2$ | lattice $\Lambda$ in $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ | none |
| Polar domain | $q^2-q'{}^2\neq0$ | $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\neq0$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ |
| Spectral domain | all $Q$ | all $\breve Q$ | $Q_x^2+Q_y^2+Q_z^2\neq0$, or $\vec Q=0$ |
| Zero divisors | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| Zero element | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| Jordan elements | absent | absent | polar word, no two-term spectrum |
| Nilpotent elements | absent | absent | no polar word, no spectrum |

Read down a column for one algebra and across a row for one concept. The first three rows are the common pattern: two eigenvalues, two eigenprojections, a polar word. The fourth and fifth rows are the dictionary; they are explicit in the two commutative cases and obstructed in the noncommutative case by the variable eigenprojections. The last rows record the domain and the degeneracies.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ | the reduced biquaternion algebra |
| $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ | a reduced biquaternion |
| $\lambda_\pm=Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}}$ | the eigenvalues |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | the fixed central idempotents |
| $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=\lambda_+\lambda_-$ | the reduced product |
| $\varrho=\sqrt{\lvert Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2\rvert}$ | the radius |
| $\theta_{\mathrm{bst}}$ | the boost |
| $\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ | the two phases |
| $\Lambda=\langle2\pi(1,0),\pi(1,1)\rangle$ | the lattice of the phases |
| $\lvert\theta_{\mathrm{pha}}\rvert+\lvert\theta_{\mathrm{phb}}\rvert\le\pi$ | the principal diamond |
| $\breve M_{\mathrm{mod}}=\varrho(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})$ | the modulus |
| $u=\exp(i\theta_{\mathrm{pha}})\exp(-\vec u_{\mathrm r}\theta_{\mathrm{phb}})$ | the unit factor |
| $\breve Q_{\log}=\ln\varrho+i\vec u_{\mathrm r}\theta_{\mathrm{bst}}+i\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\theta_{\mathrm{phb}}$ | the exponent |
| $\varrho_\pm=\varrho e^{\pm\theta_{\mathrm{bst}}}$ | the two scales |
| $\theta_\pm=\theta_{\mathrm{pha}}\pm\theta_{\mathrm{phb}}$ | the two phase arguments |
| $\operatorname{Arg}$ | the principal argument in $(-\pi,\pi]$ |

## Further Reading

- [Worked Examples of Polar Decomposition of Reduced Biquaternions](worked-examples-of-polar-decomposition-of-reduced-biquaternions.html), for the eight cases and the reconstruction tables.
- [Worked Examples of Polar Decomposition with Eigenbasis of Reduced Biquaternions](worked-examples-of-polar-decomposition-with-eigenbasis-of-reduced-biquaternions.html), for the same eight cases read in the eigenbasis, with the idempotents and the spinors.
- [Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion](eigenvalue-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the spectrum, the characteristic polynomial, the idempotents and the degenerate regimes.
- [Reduced Biquaternion Elementary Functions](reduced-biquaternion-elementary-functions.html), for the exponential, the logarithm, the kernel and the principal domain.
- [Polar Decomposition of Reduced Biquaternions](polar-decomposition-of-reduced-biquaternions.html), for the decomposition, existence and uniqueness and the matrix picture.
- [Modulus–Unit Polar Decomposition of Reduced Biquaternions](modulus-unit-polar-decomposition-of-reduced-biquaternions.html), for the modulus, the torus and the uniqueness of the pair.
- [Relations between Polar Decomposition and Eigenbasis of a Split-Complex Number](relations-between-polar-decomposition-and-eigenbasis-of-a-split-complex-number.html), for the real two-dimensional analogue.
- *Relations between Polar Decomposition and Eigenbasis of a Biquaternion*, for the noncommutative analogue.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the notation.
