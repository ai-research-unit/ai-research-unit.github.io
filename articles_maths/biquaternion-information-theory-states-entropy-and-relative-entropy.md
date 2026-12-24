# __Informational Theory on Biquaternions: States, Entropy and Relative Entropy__

## Introduction

This is the lead article of the Informational Theory on Biquaternions series. It fixes the objects that every later article uses: the Hermitian slice of the biquaternion algebra, the positive cone, the normalised states, the von Neumann entropy, and the relative entropy. All definitions are given inside the biquaternion algebra; the general finite-dimensional theory is the upstream [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html), with the parent lead [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html), and this series is its specialisation at $\mathbb B\cong M_2(\mathbb C)$.

**Scope and division of labour.** This series is a purely mathematical treatment of finite-dimensional information theory in the biquaternion algebra and the lift of the Part V classical/asymptotic results. Every definition and proof is stated inside the algebra; no physical model or interpretation is used as a hypothesis. The general finite-dimensional upstream is [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html) and the parent lead [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html); this series is the specialisation at $\mathbb B\cong M_2(\mathbb C)$, and the corresponding general article is cited in each entry. Part V is upstream only for the classical/asymptotic statements, not for the finite-dimensional core. The general-dimension theorem articles (Schmidt decomposition, MUB/Kochen–Specker, no-cloning/no-deleting, Bell operator bounds) are physics-owned and are not lifted from this series.

**Order of the twenty-two.** The series has twenty-three articles: this lead and twenty-two entries — the sector article, regularity and radiality (4), channels and measurements (2), composite systems and registers (1), entropy and information (3), protocols (1), thermality and information thermodynamics (2) and asymptotics and tensor powers (8). The regularity and radiality group is the four stratum articles of the informational sector: [The Regular Radial Stratum in the Informational Sector: Apotent Elements](the-regular-radial-stratum-in-the-informational-sector-apotent-elements.html), [The Regular Non-Radial Stratum in the Informational Sector: Scaled Unipotent Elements](the-regular-non-radial-stratum-in-the-informational-sector-scaled-unipotent-elements.html), [The Non-Regular Radial Stratum in the Informational Sector: Scaled Idempotent Elements](the-non-regular-radial-stratum-in-the-informational-sector-scaled-idempotent-elements.html) and [The Non-Regular Non-Radial Stratum in the Informational Sector: Nilpotent Elements](the-non-regular-non-radial-stratum-in-the-informational-sector-nilpotent-elements.html); the general stratum articles over the whole algebra are [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) and [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html). The thermality group now has two entries: the merged Gibbs, KMS and thermal-time article and the information-thermodynamics article. Nine lifts of Part V are present: entropy rates and tensor powers sits in entropy and information, and the other eight in asymptotics and tensor powers. Three of the nine lifts are adapted in physics (entropy rates, large deviations, codes); the other six are mathematics-only. Two Part V articles have no biquaternion lift (`information-theory-entropy-rate-and-capacity` and `asymptotic-entropy-of-random-walks-and-amenability`); these asymmetries are deliberate. The parent lead is [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html), the common object is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html), and the minimality of the algebra is [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

**Conventions of the biquaternion series.**

| Item | Convention |
|---|---|
| Entropy base | Nats in the algebra and thermodynamic statements; bits are displayed as $S/\ln 2$; $1$ bit $=\ln 2$ nats; every display names the base when it is not the article's default |
| State | Positive Hermitian element $\tilde\rho\in\mathbb B_\Psi$ with $2\,\mathrm{Sc}\,\tilde\rho=1$; physics also writes $\tilde{Ϛ}_\Psi$ for the same object |
| Trace | $2\,\mathrm{Sc}$ on one factor; $2^n\,\mathrm{Sc}$ on $\mathbb B^{\otimes n}$ equals the matrix trace of $M_{2^n}(\mathbb C)$ |
| Channel | Completely positive trace-preserving map; defined on $\mathbb B_\Psi$ and extended complex-linearly to $\mathbb B$ |
| Relative entropy | Umegaki form $2\,\mathrm{Sc}\,\tilde\rho(\log\tilde\rho-\log\sigma)$ in nats |
| Informational sector | The Hermitian slice $\mathbb B_\Psi$, also named the informational sector; the definition is stated immediately below the table |
| Forms | The two forms of the theory are the restrictions to $\mathbb B_\Psi$ of the plain bilinear form $P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2)=q_{1t}q_{2t}+\vec q'_1\cdot\vec q'_2$ (Euclidean, inertia $(4,0)$) and the quaternionic bilinear form $N(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=q_{1t}q_{2t}-\vec q'_1\cdot\vec q'_2$ (Minkowski, inertia $(1,3)$); on $\mathbb B_\Psi$ the four algebraic forms collapse to these two, the plain sesquilinear form $H$ coinciding with $P$ and the quaternionic sesquilinear form with $N$ |
| Null cone | $\{N=0\}\cap\mathbb B_\Psi=\{q_t^2=|\vec q'|^2\}$ is the light cone, the boundary of the Lorentz cone $C$ and the pure boundary of the state set; it is the intersection of the Hermitian slice with the ambient zero-divisor cone $\{N=0\}\subset\mathbb B$ |

**Definition (the informational sector).** The Hermitian subspace of the biquaternion algebra,
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^*=\tilde Q\}=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\},
$$
the fixed space of Hermitian conjugation, is also named the **informational sector**. The name is the sector convention of *Reserved Letters Conventions*: the glyph $\Psi$ labels the sector in $\mathbb B_\Psi$ and in $\tilde Q_\Psi$. The complementary anti-Hermitian subspace $\mathbb B_\Phi=\{\tilde Q\in\mathbb B:\tilde Q^*=-\tilde Q\}$ is the material sector, treated in [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The comparison series is [The Two Sectors on Biquaternions: Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html), the third series under the same parent. Throughout this series the two phrases *Hermitian subspace* and *informational sector* denote the same object.

The convention of the algebra is that of *The Plain Bilinear Product* and *The Biquaternion Algebra as a JB-Algebra*. Thus
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H,\qquad
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^*=\tilde Q\}
   =\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\},
$$
where $e_t$ is the identity and $i$ is the central scalar imaginary. An element lies in the informational sector $\mathbb B_\Psi$; its matrix image is tested by
$$
\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q),
$$
and the star is the composite ${}^*=\overline{{}^{\natural}}$ of quaternion and coefficient conjugation. The trace symbol belongs to the named matrix image; at the element level the corpus uses $\mathrm{Sc}$.

## States and the Positive Cone

**Definition.** The **positive cone** of $\mathbb B_\Psi$ is
$$
C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}
 =\{\tilde Q\bullet \tilde Q:\tilde Q\in\mathbb B_\Psi\}
 =\{q_te_t+i\vec q':q_t\ge |\vec q'|\}.
$$
The middle equality is the cone-of-squares identity of *The Biquaternion Algebra as a JB-Algebra*; the last display is the Lorentz cone.

**Definition.** A **state** is an element $\tilde\rho\in C$ with
$$
2\,\mathrm{Sc}(\tilde\rho)=1.
$$
Equivalently, a state is
$$
\tilde\rho=\frac12\bigl(e_t+i\vec r\cdot\mathbf e\bigr),\qquad \vec r\in\mathbb R^3,\quad |\vec r|\le1.
$$

**Proposition (spectral form).** Every state has a spectral resolution
$$
\tilde\rho=p_+\tilde\Pi_{\mathrm{id},++} +p_-\tilde\Pi_{\mathrm{id},--},
\qquad p_\pm=\frac{1\pm|\vec r|}{2}\ge0,\quad p_++p_-=1,
$$
where, for $\vec r\ne0$,
$$
\tilde\Pi_{\mathrm{id},++}=\frac12\left(e_t+ i\frac{\vec r}{|\vec r|}\cdot\mathbf e\right)
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac12\left(e_t- i\frac{\vec r}{|\vec r|}\cdot\mathbf e\right)
$$
are orthogonal rank-one Hermitian idempotents. The state is pure exactly when $|\vec r|=1$, in which case $\tilde\rho$ is a rank-one idempotent; it is maximally mixed exactly when $\vec r=0$, in which case $\tilde\rho=e_t/2$.

**Carrier level.** The state $\tilde\rho$ is an element of the Hermitian slice $\mathbb B_\Psi$, not a vector in the spinor module $S=\mathbb C^2$. A module vector $v$ is an auxiliary amplitude representative; its rank-one image is $vv^{*}/(v^{*}v)$, and a central phase leaves that element unchanged. No ket or bra is used for the state.

*Proof.* The Hermitian element $q_te_t+i\vec q'$ has eigenvalues $q_t\pm|\vec q'|$ with the displayed rank-one idempotents. Setting $q_t=1/2$ and $\vec q'=\vec r/2$ gives the result.

**Proposition (purity and the determinant).** On normalised states,
$$
2\,\mathrm{Sc}(\tilde\rho^2)=1-2\det\tilde\rho=\frac{1+|\vec r|^2}{2},
\qquad
\det\tilde\rho=\frac{1-|\vec r|^2}{4}\ge0.
$$
The determinant vanishes exactly on the pure boundary.

*Proof.* The characteristic polynomial of the matrix display is $\lambda^2-\lambda+\det\tilde\rho$. Evaluating $\tilde\rho^2-\tilde\rho=-\det\tilde\rho\,e_t$ at $e_t$ and applying $2\mathrm{Sc}$ gives $2\mathrm{Sc}(\tilde\rho^2)-1=-2\det\tilde\rho$; the displayed value of $\det\tilde\rho$ follows from the eigenvalues $p_\pm$.

**The four strata of the state space.** On the Hermitian slice $\tilde Q=q_t e_t+i\vec q'\cdot\mathbf e$, one has $N(\tilde Q)=q_t^2-|\vec q'|^2$ and $B^2(\tilde Q)=-|\vec q'|^2$. The four strata of *Introduction to the Four Strata of Regularity and Radiality* therefore restrict to
$$
\Sigma_{00}\cap\mathbb B_\Psi=\{0\},\qquad
\Sigma_{01}\cap\mathbb B_\Psi=\{q_t^2=|\vec q'|^2,\ q_t\ne0\},
$$
$$
\Sigma_{10}\cap\mathbb B_\Psi=\mathbb R^\times e_t,\qquad
\Sigma_{11}\cap\mathbb B_\Psi=\{q_t^2\ne|\vec q'|^2,\ \vec q'\ne0\},
$$
the apex, the light cone minus the apex (the scaled idempotents), the punctured time axis (the scaled unipotents) and the complement of the time axis and the light cone (the apotents). On the normalised state set $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$, $|\vec r|\le1$, the strata are the purity cells:

| state | condition | stratum |
|---|---|---|
| pure boundary | $|\vec r|=1$ | $\Sigma_{01}\cap\mathbb B_\Psi$ |
| maximally mixed | $\vec r=0$ ($\tilde\rho=e_t/2$) | $\Sigma_{10}\cap\mathbb B_\Psi$ |
| generic mixed | $0<|\vec r|<1$ | $\Sigma_{11}\cap\mathbb B_\Psi$ |
| — | no normalised state | $\Sigma_{00}\cap\mathbb B_\Psi=\{0\}$ |

Each of the four cells is developed in its own article: [The Regular Radial Stratum in the Informational Sector: Apotent Elements](the-regular-radial-stratum-in-the-informational-sector-apotent-elements.html), [The Regular Non-Radial Stratum in the Informational Sector: Scaled Unipotent Elements](the-regular-non-radial-stratum-in-the-informational-sector-scaled-unipotent-elements.html), [The Non-Regular Radial Stratum in the Informational Sector: Scaled Idempotent Elements](the-non-regular-radial-stratum-in-the-informational-sector-scaled-idempotent-elements.html) and [The Non-Regular Non-Radial Stratum in the Informational Sector: Nilpotent Elements](the-non-regular-non-radial-stratum-in-the-informational-sector-nilpotent-elements.html); the sign of $N$ on the two sectors is [The Sign of the Norm on the Two Sectors](synthesis-the-sign-of-the-norm-on-the-two-sectors.html).

## Entropy

**Definition.** The **von Neumann entropy** of a state is
$$
S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)
     =-p_+\ln p_+-p_-\ln p_-,
$$
with the convention $0\ln0=0$. This is the natural-logarithm entropy, measured in **nats**. The base-2 entropy in **bits** is
$$
S_{\mathrm{bit}}(\tilde\rho)=\frac{S(\tilde\rho)}{\ln 2}
     =-p_+\log_2p_+-p_-\log_2p_-.
$$

**Proposition (Bloch-vector formula).** For $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$,
$$
S(\tilde\rho)=h_{\mathrm{nat}}\!\left(\frac{1+|\vec r|}{2}\right),
\qquad
h_{\mathrm{nat}}(p)=-p\ln p-(1-p)\ln(1-p).
$$

*Proof.* Substitute $p_\pm=(1\pm|\vec r|)/2$ in the definition.

**Proposition (norm form).** Let $N(\tilde\rho)=\langle\tilde\rho\rangle_{\natural}=\det\tilde\rho$ be the biquaternion norm of *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*. On a normalised state $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$,
$$
N(\tilde\rho)=\frac{1-|\vec r|^2}{4}=\frac14(1-|\vec r|^2)\in\left[0,\frac14\right],
$$
and the eigenvalues are
$$
p_\pm=\frac{1\pm\sqrt{1-4N(\tilde\rho)}}{2}.
$$
Therefore
$$
S(\tilde\rho)=h_{\mathrm{nat}}\!\left(\frac{1+\sqrt{1-4N(\tilde\rho)}}{2}\right),
$$
so the von Neumann entropy is a function of the biquaternion norm alone, increasing from $0$ at $N=0$ to $\ln2$ at $N=\frac14$.

*Proof.* The determinant of $q_te_t+i\vec q'$ is $q_t^2-|\vec q'|^2$; setting $q_t=\frac12$ and $\vec q'=\vec r/2$ gives the expression for $N$. The eigenvalues are $\frac{1\pm|\vec r|}{2}$ and $|\vec r|=\sqrt{1-4N}$; substitution in the Bloch-vector formula gives the entropy.

**Theorem (normalisation, invariance, concavity).** For every state $\tilde\rho$,
$$
0\le S(\tilde\rho)\le \ln 2\quad\text{nats},
\qquad
0\le S_{\mathrm{bit}}(\tilde\rho)\le1\quad\text{bit}.
$$
The lower bound is attained at pure states, the upper bound at $e_t/2$. The entropy is invariant under every $*$-unitary conjugation $\tilde\rho\mapsto \tilde U\tilde\rho\tilde U^*$, and it is concave on the state set.

*Proof.* On a two-level state the eigenvalues are $p_+,p_-\ge0$ with $p_++p_-=1$, and $S=h_{\mathrm{nat}}(p_+)$ with $h_{\mathrm{nat}}$ concave and maximal at $1/2$, with maximum $\ln2$. This gives the bounds. A $*$-unitary conjugation preserves the spectrum. Concavity follows from the spectral functional calculus: for $\tilde\rho_t=(1-t)\tilde\rho_0+t\tilde\rho_1$,
$$
-S(\tilde\rho_t)=2\mathrm{Sc}(\tilde\rho_t\log\tilde\rho_t)
 \le (1-t)2\mathrm{Sc}(\tilde\rho_0\log\tilde\rho_0)+t\,2\mathrm{Sc}(\tilde\rho_1\log\tilde\rho_1),
$$
by operator convexity of $x\mapsto x\log x$ on the positive cone; the resulting inequality says precisely that $S$ is concave. Equality holds if and only if $\tilde\rho_0=\tilde\rho_1$.

**Proposition (diagonal specialization).** If $\tilde\rho=p\tilde\Pi_{\mathrm{id},++} +(1-p)\tilde\Pi_{\mathrm{id},--}$ is diagonal in a Peirce basis, then
$$
S(\tilde\rho)=H_{\mathrm{nat}}(p,1-p)=h_{\mathrm{nat}}(p)
$$
in nats, equivalently $H_2(p,1-p)=h_2(p)$ in bits. Thus the classical Shannon entropy is the restriction of the biquaternion entropy to the diagonal Peirce states.

## Relative Entropy

**Definition.** For states $\tilde\rho,\sigma$ with supports satisfying the usual finite-dimensional convention, the **biquaternion relative entropy** is
$$
S(\tilde\rho\|\sigma)=2\,\mathrm{Sc}\bigl(\tilde\rho(\log\tilde\rho-\log\sigma)\bigr),
$$
where $\log$ is the natural logarithm. In bits divide by $\ln 2$.

**Theorem (nonnegativity and equality).** For all states $\tilde\rho,\sigma$,
$$
S(\tilde\rho\|\sigma)\ge0,
$$
with equality if and only if $\tilde\rho=\sigma$. The quantity is not symmetric in its two arguments.

*Proof.* Write the spectral resolutions $\tilde\rho=\sum_i p_iP_i$ and $\sigma=\sum_j q_j\tilde Q_j$. For each $i$ the numbers $w_{ij}=2\,\mathrm{Sc}(P_i\tilde Q_j)$ are nonnegative and sum to $1$ over $j$. The function $x\mapsto-\ln x$ is convex, so Jensen's inequality gives
$$
2\,\mathrm{Sc}\bigl(\tilde\rho(\log\tilde\rho-\log\sigma)\bigr)
 =\sum_i p_i\ln p_i-\sum_{i,j}p_i\ln q_j\,2\,\mathrm{Sc}(P_i\tilde Q_j)
 \ge\sum_i p_i\ln p_i-\sum_i p_i\ln\!\Bigl(\sum_jq_j2\,\mathrm{Sc}(P_i\tilde Q_j)\Bigr).
$$
The inner sums are the diagonal weights $w_i=2\,\mathrm{Sc}(P_i\sigma)$, so the last expression is the ordinary relative entropy of $(p_i)$ and $(w_i)$ and is nonnegative. Equality in both Jensen's inequality and the relative-entropy bound holds if and only if $\tilde\rho=\sigma$.

**Theorem (data processing).** Let $\mathcal E:\mathbb B\to\mathbb B$ be a CPTP map. Then for all states $\tilde\rho,\sigma$,
$$
S(\mathcal E(\tilde\rho)\|\mathcal E(\sigma))\le S(\tilde\rho\|\sigma).
$$

*Proof.* By the Kraus representation $\mathcal E(\tilde\rho)=\sum_lM_l\tilde\rho M_l^*$ with $\sum_lM_l^*M_l=e_t$, and by the variational identity
$$
S(\tilde\rho\|\sigma)=\sup_{H=H^*}\left\{2\,\mathrm{Sc}(\tilde\rho H)-\ln\left(2\,\mathrm{Sc}(e^H\sigma)\right)\right\}
$$
(valid for faithful $\sigma$; the general case follows by restriction to supports). For each $H$, apply the cyclic trace and the identity $\sum_lM_l^*M_l=e_t$; the supremum over $H$ is then bounded by the original variational expression for $\tilde\rho,\sigma$. The limiting case is obtained by continuity. A proof using the Stinespring dilation and the monotonicity of relative entropy under partial trace is equivalent and is stated in *Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*.

**Proposition (Bloch-vector form).** Let $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$ and let $\sigma$ have spectral weights $q_\pm=(1\pm|\vec q'|)/2$ along the unit vector $\vec n=\vec q'/|\vec q'|$. Then
$$
S(\tilde\rho\|\sigma)=-S(\tilde\rho)-\frac{1+|\vec r|\cos\theta}{2}\ln q_+
       -\frac{1-|\vec r|\cos\theta}{2}\ln q_-,
\qquad \cos\theta=\vec n\cdot\frac{\vec r}{|\vec r|}.
$$
The formula is read continuously at $\vec r=0$ or $\vec q'=0$.

*Proof.* Apply $2\mathrm{Sc}(\tilde\rho\log\sigma)$ to the spectral resolution of $\sigma$.

## Joint States and the Shannon Specialization

**Definition.** For a state $\tilde\rho_{AB}$ on the two-factor register $\mathbb B^{\otimes_{\mathbb C}2}\cong M_4(\mathbb C)$ (constructed in *Biquaternion Registers: Tensor Products, Partial Trace and Entanglement*), the **joint entropy**, **conditional entropy**, and **mutual information** are
$$
S(A)=S(\tilde\rho_A),\quad S(B)=S(\tilde\rho_B),\quad S(AB)=S(\tilde\rho_{AB}),
$$
$$
S(A|B)=S(AB)-S(B),\qquad
I(A:B)=S(A)+S(B)-S(AB),
$$
where $\tilde\rho_A$ and $\tilde\rho_B$ are the two partial traces.

**Proposition (diagonal reduction).** If $\tilde\rho_{AB}=\sum_{a,b}p(a,b)P_a\otimes \tilde Q_b$ is diagonal in a product Peirce basis, then all four quantities equal their classical Shannon counterparts based on $p(a,b)$.

*Proof.* The spectral projectors are tensor products and the eigenvalues are $p(a,b)$; collecting terms by marginal sums gives the classical formulas.

This is the sense in which the classical Shannon entropy is a specialization: it is the entropy of a commuting diagonal state, not a separate definition.

## Base Convention and Worked Checks

All algebra formulas in this subcategory use the natural logarithm $\log$; whenever a number is reported as bits it is divided by $\ln 2$. The conversion table is
$$
1\ \text{nat}=\frac{1}{\ln2}\ \text{bit}\approx1.442695\ \text{bit},
\qquad
1\ \text{bit}=\ln2\ \text{nats}\approx0.693147\ \text{nat}.
$$

**Checks.**

1. **Pure state.** $|\vec r|=1$ gives $p_+=1,p_-=0$, hence $S=0$ in both nats and bits. The purity is $1$.
2. **Maximally mixed two-level state.** $\vec r=0$ gives $p_+=p_-=1/2$, hence
   $$
   S=\ln2\ \text{nats}=1\ \text{bit}.
   $$
   This is the two-level ceiling.
3. **Diagonal mixed state.** For $p_+=3/4,p_-=1/4$ (so $|\vec r|=1/2$),
   $$
   S=h_{\mathrm{nat}}\!\left(\tfrac34\right)
    \approx0.562335\ \text{nats}
    \approx0.811278\ \text{bits}.
   $$
4. **Non-diagonal mixed state.** $\tilde\rho=\frac12(e_t+\frac12 i\vec e_z)$ is diagonal in the $e_z$ Peirce basis with the same weights $(3/4,1/4)$ and the same entropy $0.562335$ nats.
5. **Relative entropy in two orders.** Let $\tilde\rho=\mathrm{diag}(3/4,1/4)$ and $\sigma=e_t/2=\mathrm{diag}(1/2,1/2)$. Then
   $$
   S(\tilde\rho\|\sigma)=\tfrac34\ln\tfrac32+\tfrac14\ln\tfrac12
    \approx0.130812\ \text{nats},
   $$
   while
   $$
   S(\sigma\|\tilde\rho)=\tfrac12\ln\tfrac{2}{3}+\tfrac12\ln2
    \approx0.143841\ \text{nats}.
   $$
   The two differ, so relative entropy is asymmetric.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B$ | $\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ |
| $\mathbb B_\Psi$ | Hermitian slice $\{q_te_t+i\vec q'\}$ |
| $\operatorname{tr}\mathsf M_2$ | $2\,\mathrm{Sc}$ on one factor; $2^n\,\mathrm{Sc}$ on $\mathbb B^{\otimes n}$ |
| $\tilde\rho$ | state, $\tilde\rho\ge0$, $2\,\mathrm{Sc}\tilde\rho=1$ |
| $\vec r$ | Bloch vector, $|\vec r|\le1$ |
| $S(\tilde\rho)$ | $-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ in nats |
| $S_{\mathrm{bit}}$ | $S/\ln2$ |
| $S(\tilde\rho\|\sigma)$ | $2\,\mathrm{Sc}(\tilde\rho(\log\tilde\rho-\log\sigma))$ |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html). The algebra, its star and the basis.
- [The Biquaternion Algebra as a JB-Algebra](the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra). The positive cone, order unit and state space.
- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html). The spectral projectors used above.
- [Gibbs States and the Modular Hamiltonian](gibbs-states-and-the-modular-hamiltonian.html). The same relative entropy in the general Part V setting.
- [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The general classical lead, in bits.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The biquaternion norm used in the norm-form entropy.
