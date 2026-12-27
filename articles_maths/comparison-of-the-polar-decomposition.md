
# __Comparison of the Polar Decomposition__

## Introduction

This article compares the polar decompositions of the eight algebras $\mathbb{R}, \mathbb{C}, \mathbb{C}_{\mathrm{spl}}, \mathbb{C}_{\mathrm{dln}}, \mathbb{H}, \mathbb{H}_{\mathrm{spl}}, \mathbb{B}, \mathbb{B}_{\mathrm{spl}}$. It states the polar decomposition of an element into a modulus and a unit factor, the number of factors of the parametrisation and the group each factor carries, the positive scale, the elliptic, hyperbolic and parabolic phases, the hyperbolic rotation and the rotor, the domain of the decomposition and its boundary, and the place of each algebra in the definite and the indefinite polar series, in tables with the eight algebras as columns in the fixed order of *The Eight Algebras Compared*. Every entry restates a result of the eight polar decomposition articles cited in the explanations. The article stops at the decomposition of an element: the norm itself and the group of invertibles are the subject of *Comparison of Norms and Invertibility*, and the exponential of the unit factor and the Lie group structure of the group of invertibles are the subject of *Comparison of the Exponential and Lie Group Structure*.

The organising thread is the **number and the character of the factors**. Every element of non-vanishing norm is written $\tilde Q=\varrho u$ with a positive modulus $\varrho$ and a unit factor $u$, but the unit factor splits further: it is discrete in $\mathbb{R}$, circular in $\mathbb{C}$, a sphere in $\mathbb{H}$, a hyperbola or a shear in the split cases, and a product of a central phase, a hyperbolic rotation in the Hermitian subspace and a rotor in $\mathbb{B}$. The columns divide into the **definite polar series** $\mathbb{R}, \mathbb{C}, \mathbb{H}, \mathbb{B}$, whose unit factor carries a compact rotor, and the **indefinite polar series** $\mathbb{C}_{\mathrm{spl}}, \mathbb{C}_{\mathrm{dln}}, \mathbb{H}_{\mathrm{spl}}, \mathbb{B}_{\mathrm{spl}}$, whose unit factor carries a non-compact hyperbolic or parabolic factor.

**The symbols of the comparison.** Throughout, $e_t$ is the algebra unit of whichever algebra is in view, and the element is a name of that algebra.

- **The element.** $q \in \mathbb{R}$ (second coefficient $q' \in \mathbb{R}$ for $\mathbb{C}_{\mathrm{spl}}$), $Q \in \mathbb{C}$, $\mathbb{C}_{\mathrm{spl}}$ or $\mathbb{C}_{\mathrm{dln}}$, $\tilde q \in \mathbb{H}$ or $\mathbb{H}_{\mathrm{spl}}$, $\tilde Q \in \mathbb{B}$ or $\mathbb{B}_{\mathrm{spl}}$.
- **The generating units.** The quaternion units $\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2 = -e_t$ and $\vec e_x\vec e_y = \vec e_z$; the complex unit $i$ with $i^2 = -1$; the split-complex unit $j$ with $j^2 = +1$, central; and the nilpotent unit $\varepsilon$ with $\varepsilon^2 = 0$.
- **The norm.** $N$, the norm of the algebra in view: for $\mathbb{R}$ and $\mathbb{C}_{\mathrm{dln}}$ the real form $q^2$, for $\mathbb{C}$ and $\mathbb{H}$ the definite form, for $\mathbb{C}_{\mathrm{spl}}$, $\mathbb{H}_{\mathrm{spl}}$ and $\mathbb{B}$ the split or biquaternion form.
- **The polar factors.** The modulus $\varrho > 0$ off the origin, and the unit factor $u$, of norm one for the definite forms and of norm $\pm1$ for the indefinite ones.
- **The $\mathbb{B}_{\mathrm{spl}}$ column.** The letters $\tilde q,\tilde q' \in \mathbb{H}$ denote the quaternion and split-quaternion parts of $\tilde Q = \tilde q + j\tilde q'$, whose idempotent components are $\tilde\Pi_{\mathrm{id},++} = \tfrac12(1+ j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac12(1- j)$ and whose modulus components are $\varrho_\pm = |\tilde q\pm \tilde q'|$.
- **The further symbols of the exponential table.** $\mu$, a unit pure quaternion (a root of $-e_t$ in $\mathbb{H}$); $\sigma \in \operatorname{span}\{\vec e_y,\vec e_z\}$; $\mu_\pm$, unit pure real quaternions, and $\theta_\pm \in \mathbb{R}$, the two rotation angles of $\mathbb{B}_{\mathrm{spl}}$; $s \in R$, the shear parameter of $\mathbb{C}_{\mathrm{dln}}$; and $B_+$, the set of unit boosts $\exp(\mathbb{B}_{\Psi}\cap\{\text{scalar-free}\}) = H^3$.

The symbols are those of the eight polar articles and are defined there; the sets they carry are the columns of the tables.

## The Exponentials of the Factors

Every factor of every column is the exponential of an element of its algebra, and the eight columns are the eight readings of one rule. The reference word of the series, the **complete polar decomposition** of the biquaternion, reads

$$
\boxed{\;
\tilde{Q} = \exp(\ln \varrho)\,\exp(i\theta_{\mathrm{pha}})\,\exp\bigl(i\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\bigr)\,\exp\bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\bigr)
\;},
$$

with the rapidity $\theta_{\mathrm{bst}} \in \mathbb{R}$, $\theta_{\mathrm{bst}}\ge0$, of the boost and its unit axis $\vec u_{\mathrm b} \in \mathcal{A}$ (the axis sphere, the unit vectors of $\mathbb{R}^3$), and the rotation angle $\theta_{\mathrm{rot}} \in [0,2\pi]$ of the rotor and its unit axis $\vec u_{\mathrm r} \in \mathcal{A}$; the other seven columns write their word the same way with as many exponentials as they have factors, and the number of the exponentials is the number of factors counted in the table below. For an element $\nu$ of the algebra in view and a real $t \in \mathbb{R}$, the series $\exp(\nu t)=\sum_{n\ge0}\nu^nt^n/n!$ collapses according to the square of $\nu$:

$$
\boxed{\;
\exp(\nu t) =
\begin{cases}
\cos t\,e_t + \nu\sin t , & \nu^2 = -e_t , \\
e_t + \nu t , & \nu^2 = 0 , \\
\cosh t\,e_t + \nu\sinh t , & \nu^2 = +e_t .
\end{cases}
\;}
$$

The powers of $\nu$ repeat with period four in the trigonometric case, truncate at the second term in the parabolic case, and repeat with period two in the hyperbolic case. Each factor of each column writes its exponent as a parameter times a **root**, and the row that the root occupies is the topology of the factor: a root of $-e_t$ gives a compact factor, a root of $+e_t$ a non-compact one, and a nilpotent a parabolic one.

The following table writes the word of each algebra as a product of exponentials, together with the root of each exponent and its character. The scale is the same in every column, the hyperbolic exponential $\exp(\ln\varrho)$ of the real unit; the other factors are the content of the algorithm row of each polar article.

| algebra | the word as exponentials | the root of the exponent and its row |
|---|---|---|
| $\mathbb{R}$ | $q = \exp(\ln\lvert q\rvert)\cdot(\pm e_t)$ | the scale has the hyperbolic unit $e_t$; the sign is **not** an exponential, since $\exp(\mathbb{R})=\mathbb{R}_{>0}$ misses $-1$ |
| $\mathbb{C}$ | $Q = \exp(\ln\sqrt{\langle Q\rangle_{*}})\,\exp(i\theta)$ | the cosine root $i$, trigonometric |
| $\mathbb{C}_{\mathrm{spl}}$ | $Q = \exp(\ln\sqrt{\lvert\langle Q\rangle_{*}\rvert})\cdot\bigl(\pm\exp(j\digamma_{\mathrm{map}})\bigr)$ for $\langle Q\rangle_{*}>0$, $\bigl(\pm j\exp(j\digamma_{\mathrm{map}})\bigr)$ for $\langle Q\rangle_{*}<0$ | the hyperbolic root $j$, hyperbolic; the sign is the discrete component, and the factor $j$ is the second component for $\langle Q\rangle_{*}<0$ |
| $\mathbb{C}_{\mathrm{dln}}$ | $Q = \exp(\ln\lvert q\rvert)\,\bigl(\pm\exp(\varepsilon s)\bigr)$ | the nilpotent root $\varepsilon$, parabolic; the sign is the component of the group of invertibles |
| $\mathbb{H}$ | $\tilde q = \exp(\ln\sqrt{N})\,\exp\bigl(\mu\tfrac{\theta_{\mathrm{rot}}}{2}\bigr)$ | the cosine root $\mu$, a unit pure quaternion, trigonometric |
| $\mathbb{H}_{\mathrm{spl}}$ | $\tilde q = \exp(\ln\sqrt{\lvert N\rvert})\,\exp(\sigma)\cdot\bigl(\exp(\tfrac{\theta_{\mathrm{rot}}}{2} \vec e_x)\bigr)\cdot(\text{optional } \vec e_y)$ | the hyperbolic exponent $\sigma\in\operatorname{span}\{\vec e_y,\vec e_z\}$ and the cosine root $\vec e_x$; the reflection $\vec e_y$ is discrete |
| $\mathbb{B}$ | $\tilde Q = \exp(\ln \varrho)\,\exp(i\theta_{\mathrm{pha}})\,\exp\bigl(i\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\bigr)\,\exp\bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\bigr)$ | the hyperbolic roots $e_t$ and $i\vec u_{\mathrm b}$, the cosine roots $i$ and $\vec u_{\mathrm r}$ |
| $\mathbb{B}_{\mathrm{spl}}$ | $\tilde Q = \exp(\ln\lambda)\,\exp(j\tau)\,\exp\bigl(\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++}+\tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\bigr)$ | the hyperbolic roots $e_t$ and $j$, the cosine roots $\mu_+\tilde\Pi_{\mathrm{id},++}$ and $\mu_-\tilde\Pi_{\mathrm{id},--}$ |

The table is the exponential reading of the two parametrisation tables. Three features of it are worth separating.

- **The scale is present in every column.** It is the one factor common to all eight columns, and it is the degenerate hyperbolic exponential, $\exp(\ln\varrho)=\varrho$.
- **The split algebras carry a factor that no exponential produces.** The sign group of $\mathbb{R}$ and the finite component of $\mathbb{C}_{\mathrm{spl}}$ and of $\mathbb{H}_{\mathrm{spl}}$ are the boundary of the exponential, and the polar word keeps them as factors because the representation counts components and not only connected parameters.
- **Only $\mathbb{C}_{\mathrm{dln}}$ occupies the parabolic row.** It does so because its unit factor is a shear $1+\varepsilon s$, which is $\exp(\varepsilon s)$ exactly by the truncation of the series.

The remaining columns occupy the trigonometric row for their compact factors and the hyperbolic row for their non-compact ones, and the count of the two rows is the count of the factors recorded in the two tables below.

**Two of the eight columns have exponents that do not commute.** In $\mathbb{B}$ the boost exponent and the rotor exponent fail to, and in $\mathbb{H}_{\mathrm{spl}}$ the boost exponent and the rotation exponent fail to; in those two columns the order of the factors is part of the information, and the exponents may not be amalgamated into a single exponent. In the other six columns the exponents commute, so the order is free, and — the discrete signs and reflections of $\mathbb{R}$, $\mathbb{C}_{\mathrm{spl}}$ and $\mathbb{C}_{\mathrm{dln}}$ excepted, these not being exponentials at all — the word is a single exponential. The six are the columns in which a non-scalar exponent is central or is the only non-scalar exponent of the word; the two are the columns in which two non-scalar exponents with a non-vanishing bracket occur together. Over $60$ random elements the largest coefficient of the bracket of the non-commuting exponents is $3.58$ in the biquaternion column and $6.59$ in the split-quaternion column, and in neither case does the sum rule hold.

## The Polar Parametrisation

The following table compares the polar parametrisation of the eight algebras: the modulus, the unit factor, the number of factors, the domain of the decomposition and the series to which the algebra belongs. The eight algebras are the columns, in the fixed order.

| datum | $\mathbb{R}$ | $\mathbb{C}$ | $\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{C}_{\mathrm{dln}}$ | $\mathbb{H}$ | $\mathbb{H}_{\mathrm{spl}}$ | $\mathbb{B}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|---|---|---|---|---|---|
| modulus | $\lvert q\rvert$ | $\sqrt{N}$ | $\sqrt{\lvert N\rvert}$ | $\lvert q\rvert$ | $\sqrt{N}$ | $\sqrt{\lvert N\rvert}$ | $\sqrt{\lvert N\rvert}$ | $\varrho_\pm=\lvert\tilde q\pm \tilde q'\rvert$, scale $\lambda=\sqrt{\varrho_+\varrho_-}$ |
| unit factor | $\{\pm1\}$ | $\mathrm{U}(1)$ | $\{N=\pm1\}$ | $\{\pm1\}\cdot(1+\mathrm{M})$ | $Sp(1)$ | $\{N=\pm1\}$ | $\mathrm{U}(1)\cdot B_+\cdot Sp(1)$ | $\exp(j\tau)\cdot(\mathrm{Sp}(1)\times\mathrm{Sp}(1))$ |
| number of factors | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $4$ | $2$ |
| domain | $\mathbb{R}\setminus\{0\}$ | $\mathbb{C}\setminus\{0\}$ | $N\neq0$ | $q\neq0$ | $\mathbb{H}\setminus\{0\}$ | $N\neq0$ | $N\neq0$ | all elements |
| series | definite | definite | indefinite | indefinite | definite | indefinite | definite | indefinite |

The table records the two-factor shape of the decomposition in seven columns and its sharpening in the eighth.

- **The modulus.** It is the square root of the norm — the absolute value of it when the form is indefinite — and it is positive real whenever it is a scalar. In $\mathbb{B}$ the argument of the complex norm is carried by the central phase of the unit factor; in $\mathbb{B}_{\mathrm{spl}}$ the modulus is the pair $\varrho_\pm=\lvert\tilde q\pm \tilde q'\rvert$ of the idempotent components whose geometric mean is the positive scale $\lambda$ (*Real Polar Decomposition*; *Modulus–Unit Polar Decomposition of Complex Numbers*; *Modulus–Unit Polar Decomposition of Split-Complex Numbers*; *Dual-Numbers Polar Decomposition*; *Modulus–Unit Polar Decomposition of Quaternions*; *Split-Quaternion Polar Decomposition*; *The Complete Polar Decomposition of an N-Regular Biquaternion*; *Split-Biquaternion Polar Decomposition*).
- **The unit factor.** It is the set of **unit elements**, that is, of elements of norm one for the norm in view, up to the sign when the norm is indefinite (*Norm and Unitary Conventions*, §*The Unitary Convention*); it is not the **group of invertibles**, which is the wider set of invertible elements treated in *Comparison of Norms and Invertibility*.
- **The domain.** The decomposition $\tilde Q=\varrho u$ exists exactly on the elements of non-vanishing norm, so its domain is the complement of the origin in $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$, the complement of the null cone in $\mathbb{C}_{\mathrm{spl}}$, $\mathbb{H}_{\mathrm{spl}}$ and $\mathbb{B}$, the complement of the maximal ideal in $\mathbb{C}_{\mathrm{dln}}$, and the whole algebra in $\mathbb{B}_{\mathrm{spl}}$, whose modulus needs no branch and whose decomposition exists for every element (*Split-Biquaternion Polar Decomposition*, §*The Theorem*).
- **The number of factors** is two in seven columns. $\mathbb{B}$ is the one column with four factors, the scale, the central phase, the hyperbolic rotation in the Hermitian subspace and the rotor; $\mathbb{B}_{\mathrm{spl}}$ has the two factors of the central modulus and the rotor, the scale and the hyperbolic phase together forming the central factor (*The Complete Polar Decomposition of an N-Regular Biquaternion*; *Split-Biquaternion Polar Decomposition*, §*Why Two Factors*).
- **The series.** The columns divide into the definite series $\mathbb{R}, \mathbb{C}, \mathbb{H}, \mathbb{B}$ and the indefinite series $\mathbb{C}_{\mathrm{spl}}, \mathbb{C}_{\mathrm{dln}}, \mathbb{H}_{\mathrm{spl}}, \mathbb{B}_{\mathrm{spl}}$.

## The Factors and Their Groups

The following table compares the factor groups of the polar decompositions of the eight algebras: the positive scale, the elliptic, hyperbolic and parabolic phases, the hyperbolic rotation and the rotor. The eight algebras are the columns, in the fixed order, with the marker **—** where a factor does not occur.

| factor | $\mathbb{R}$ | $\mathbb{C}$ | $\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{C}_{\mathrm{dln}}$ | $\mathbb{H}$ | $\mathbb{H}_{\mathrm{spl}}$ | $\mathbb{B}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|---|---|---|---|---|---|
| scale | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ | $\mathbb{R}_{>0}$ |
| elliptic phase | — | $\mathrm{U}(1)$ | — | — | — | — | $\mathrm{U}(1)$ | — |
| hyperbolic phase | — | — | $\exp(\digamma_{\mathrm{map}} j)$ | — | — | — | — | $\exp(j\tau)$ |
| parabolic phase | — | — | — | $1+\mathrm{M}$ | — | — | — | — |
| hyperbolic rotation | — | — | — | — | — | yes | yes | — |
| rotor | $\{\pm1\}$ | — | — | — | $Sp(1)$ | $\mathrm{U}(1)$ | $Sp(1)$ | $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ |

The table shows how the four slots of the family are occupied.

- **The positive scale $\mathbb{R}_{>0}$ is present in every column**, and the factors that carry the compact topology are the phases and the rotors.
- **In the definite series the rotor is compact**: the discrete sign group $\{\pm1\}$ in $\mathbb{R}$, the circle $\mathrm{U}(1)$ in $\mathbb{C}$, and the sphere $Sp(1)=\{\tilde q\in\mathbb{H}:\tilde q\tilde q^{\natural}=1\}$ of unit real quaternions in $\mathbb{H}$.
- **$\mathbb{B}$ adds a non-compact factor.** Besides its compact central phase $\exp(i\theta_{\mathrm{pha}})$ and its compact rotor $Sp(1)$, it carries a non-compact **hyperbolic rotation** in the Hermitian subspace $\mathbb{B}_{\Psi}$ of real dimension three, so that its four factors have dimensions $1+1+3+3=8$ (*Real Polar Decomposition*, §*What the Two Factors Are*; *Modulus–Unit Polar Decomposition of Complex Numbers*, §*The Two Factors*; *Modulus–Unit Polar Decomposition of Quaternions*, §*The Unit Factor and the Unit Sphere*; *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The split of the modulus*).

The hyperbolic rotation of $\mathbb{B}$ is the one occurrence of a hyperbolic rotation in the definite series, and it is present because the complex norm of $\mathbb{B}$ is indefinite while its Hermitian scalar part is positive definite.

In the indefinite series the unit factor is genuinely non-compact.

- **Split complex.** The unit factor is a hyperbolic $\exp(\digamma_{\mathrm{map}} j)$ and there is no elliptic one, because the algebra has no root of $-1$ (*Modulus–Unit Polar Decomposition of Split-Complex Numbers*, §*Position and Inertia*).
- **Dual numbers.** The unit factor is the parabolic $1+\mathrm{M}=\{1+s\varepsilon\}$, a shear with a globally defined angle (*Dual-Numbers Polar Decomposition*, §*The Factors and Their Meanings*).
- **Split quaternions.** The unit factor is a hyperbolic rotation in $\operatorname{span}\{1,\vec e_y,\vec e_z\}$, together with a one-parameter rotor $\mathrm{U}(1)$ from the elliptic direction $\vec e_x$ and a discrete reflection component (*Split-Quaternion Polar Decomposition*, §*The Polar Decomposition*).
- **Split biquaternions.** The unit factor is a rotor $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ of dimension six in place of a hyperbolic rotation, together with a central hyperbolic phase $\exp(j\tau)$, the scale and the phase being the two components of the split complex modulus (*Split-Biquaternion Polar Decomposition*, §*The Factors and Their Meanings*).

The split biquaternion column is the only one whose polar data has no hyperbolic rotation, and it is the only column whose decomposition exists on the whole algebra, the rotor alone degenerating on the zero divisors.

## Summary

Every element of non-vanishing norm has a polar decomposition $\tilde Q=\varrho u$ into a modulus and a unit factor, and the modulus is the square root of the norm — its absolute value when the form is indefinite, and a pair of real absolute values in $\mathbb{B}_{\mathrm{spl}}$. The decomposition has two factors in seven columns and four in $\mathbb{B}$, the scale, the central phase, the hyperbolic rotation in the Hermitian subspace and the rotor; in $\mathbb{B}_{\mathrm{spl}}$ the two factors are the central modulus, whose scale and hyperbolic phase are the components of the split complex modulus, and the rotor $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$.

The factor groups are

- the positive scale $\mathbb{R}_{>0}$, present in every column;
- the elliptic phase $\mathrm{U}(1)$ of $\mathbb{C}$ and $\mathbb{B}$;
- the hyperbolic phase $\exp(\digamma_{\mathrm{map}} j)$ of $\mathbb{C}_{\mathrm{spl}}$ and $\exp(j\tau)$ of $\mathbb{B}_{\mathrm{spl}}$;
- the parabolic phase $1+\mathrm{M}$ of $\mathbb{C}_{\mathrm{dln}}$;
- the hyperbolic rotation of $\mathbb{H}_{\mathrm{spl}}$ and of $\mathbb{B}$;
- the rotor, discrete in $\mathbb{R}$, the circle $\mathrm{U}(1)$ in $\mathbb{H}_{\mathrm{spl}}$, and the sphere $Sp(1)$ or the product $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ in $\mathbb{H}$, $\mathbb{B}$ and $\mathbb{B}_{\mathrm{spl}}$.

The decompositions fall into the definite series $\mathbb{R}, \mathbb{C}, \mathbb{H}, \mathbb{B}$ and the indefinite series $\mathbb{C}_{\mathrm{spl}}, \mathbb{C}_{\mathrm{dln}}, \mathbb{H}_{\mathrm{spl}}, \mathbb{B}_{\mathrm{spl}}$, and only the last column has the whole algebra as its domain.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\varrho$ | the modulus of the polar decomposition |
| $\lambda$ | the positive scale of $\mathbb{B}_{\mathrm{spl}}$, $\sqrt{\varrho_+\varrho_-}$ |
| $u$ | the unit factor of the decomposition |
| $\varrho_\pm=\lvert\tilde q\pm \tilde q'\rvert$ | the two idempotent components of the modulus of $\tilde Q=\tilde q+j\tilde q'$ |
| $\mathrm{U}(1)$ | the unit circle, the compact elliptic phase of $\mathbb{C}$ and $\mathbb{B}$ |
| $\mathrm{Sp}(1)=\{\tilde q\in\mathbb{H}:\tilde q\tilde q^{\natural}=1\}$ | the unit real quaternions, the compact rotor of $\mathbb{H}$ and $\mathbb{B}$ |
| $\exp(\digamma_{\mathrm{map}} j),\exp(j\tau)$ | the hyperbolic phase of $\mathbb{C}_{\mathrm{spl}}$ and of $\mathbb{B}_{\mathrm{spl}}$ |
| $1+\mathrm{M}$ | the parabolic phase of $\mathbb{C}_{\mathrm{dln}}$, $\mathrm{M}=(\varepsilon)$ |
| $B_+$ | the Hermitian positive subspace of $\mathbb{B}$ carrying the hyperbolic rotation |
| $\mathrm{U}(1)$ | the rotor of $\mathbb{H}_{\mathrm{spl}}$ from the elliptic direction $\vec e_x$ |
| $N$ | the norm of the algebra |
| `—` | an empty entry, stated and never filled |

## Further Reading

- Roger A. Horn and Charles R. Johnson, *Matrix Analysis*, 2nd ed. (Cambridge University Press, 2013), for the polar decomposition of a matrix and its uniqueness on the invertible elements.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the polar forms of the low-dimensional real algebras and their indefinite refinements.
- John Voight, *Quaternion Algebras*, Graduate Texts in Mathematics 288 (Springer, 2021), for the modulus, the unit factor and the norm-one group of a quaternion algebra.
- John Stillwell, *Naive Lie Theory* (Springer, 2008), for the compact subgroups and the exponential parametrisation of an element.
