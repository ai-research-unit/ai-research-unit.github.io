# __The Hamilton Root Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion__

## Introduction

Throughout this article $\tilde Q$ lies in the N-Regular stratum, so $N\neq0$. Off the wall, $B^2\neq0$, the element lies in $\Sigma_{11}$ and the eigenbasis is available; on the wall, $B^2=0$, it lies in $\Sigma_{10}$ and a Jordan chain replaces the eigenbasis. The body of the article reads the pairing off the wall, and §*On the Wall* carries the same regrouping to $\Sigma_{10}$.

Every element of $\Sigma_{11}$ carries the complete polar decomposition, the ordered product of a positive real scale, a central phase and two unit factors,

$$
\tilde{Q} = \varrho\,\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}
= \varrho\,\exp(i\theta_{\mathrm{pha}})\,\exp\Bigl(i\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr)\,\exp\Bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr) .
$$

The four factors, algebraic and exponential, are those of *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Four Factors*: the scale $\varrho>0$, the central phase $\exp(i\theta_{\mathrm{pha}})$ with $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$, the Hermitian positive boost $\tilde U_{\mathrm b}$ of rapidity $\theta_{\mathrm{bst}}\ge0$ and the unit real rotor $\tilde u_{\mathrm r}$ of angle $\theta_{\mathrm{rot}}\in[0,2\pi]$. They are unique, so they can be grouped in pairs in exactly three ways. This article reads the grouping that puts the scale with the phase.

**The Hamilton root pairing** is the grouping that multiplies the scale into the phase and the boost into the rotor. The two central factors multiply into the complex modulus $\varrho\exp(i\theta_{\mathrm{pha}})$; the two unit factors multiply into the non-central factor $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$, the Lorentz transformation of the word. On the domain of the pairing that product is a single exponential $\exp(\vec U\Theta)$ of a **root** of $-e_t$. Write $\tilde Q = Q_te_t+\vec Q$ in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $\vec Q = Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The axis $\vec U$ is the root proportional to $\vec Q$, normalised by $\vec U^2 = -e_t$, and $\Theta$ is the complex angle of the exponential, fixed by $\cos\Theta = Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ and $\sin\Theta = B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$, where $B^2 = \langle\vec Q,\vec Q\rangle_{\natural} = Q_x^2+Q_y^2+Q_z^2$.

$$
\tilde{Q} = \varrho\,e^{i\theta_{\mathrm{pha}}}\,\exp(\vec U\Theta), \qquad \varrho\,e^{i\theta_{\mathrm{pha}}} = \varrho\,\exp(i\theta_{\mathrm{pha}}), \qquad \exp(\vec U\Theta) = \tilde U_{\mathrm b}\,\tilde u_{\mathrm r}.
$$

This is the **Hamilton representation** of the biquaternion literature. The name records the axis: $\vec U$ is a root of $-e_t$, and $\vec{Ζ}=-i\vec U$ is the pure root of $+1$ that *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors*, attaches to it. The two halves of the article read the same word at these two roots. The basis in which that root diagonalises left multiplication — the eigenbasis, with its two nilpotents — carries the four basis elements and the two spinor spaces; §*The Eigenbasis and the Spinor Spaces* fixes the vocabulary used throughout.

The pairing is **partial**: its second factor is a single exponential only where the axis $\vec U=\vec Q/B$ is defined, which requires the vector part to be non-null. It is partial in both the factorisation and the construction, unlike the quaternion pairing, which is partial in the construction only. There are two partial pairings: this one, and the quaternion pairing, in which the scale is grouped with the rotor; the third grouping, in which the scale is grouped with the boost and the phase with the rotor, is not partial and is *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*.

**The approach.** The article follows the skeleton shared by the three pairing articles: the results imported, the pairing and its two factors, existence and domain, the comparison of the three bracketings, and the three conjugations. It inserts, between the two factors and the existence theorem, the eigenbasis and the two spinor spaces, where the Hamilton data are the diagonal values. It adds a second half, the **root reading**, which reads the same word at the roots of one and collects the four-factor form, the two-exponent form, the single exponential and the idempotent exponential in one table. The first half is the Hamilton representation itself; the second is the same representation at the elements where the non-central factors close. The two halves are related by $\vec{Ζ}=-i\vec U$: multiplying the axis by $-i$ gives the pure root of $+1$ attached to the element. The four factors are taken from *The Complete Polar Decomposition of an N-Regular Biquaternion*, and the exponential and the logarithm from *Biquaternion Elementary Functions*; the imported proofs are cited rather than repeated. No physics is invoked.

**The result.** On the complement of the N-null cone and of the quadric cone $\langle\vec Q,\vec Q\rangle_{\natural}=0$, the element factors as $\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$, with $\varrho\,e^{i\theta_{\mathrm{pha}}}$ the complex modulus, $\vec U=\vec Q/B$ the root of $-1$ parallel to the vector part and $\Theta$ the complex angle. The pairing is collected in the table.

| item | the Hamilton pairing |
|---|---|
| grouping | the scale with the phase, the boost with the rotor |
| first factor | $\varrho\exp(i\theta_{\mathrm{pha}})=\sqrt{\langle\tilde Q\rangle_{\natural}}$, a complex scalar |
| second factor | $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\tilde Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$, a unit element |
| equation | $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$ |
| axis | $\vec U=\vec Q/B$, $B^{2}=\langle\vec Q,\vec Q\rangle_{\natural}$, $\vec U^{2}=-e_t$ |
| angle | $\cos\Theta=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$, $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ |
| domain | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$ |
| classical limit | the quaternion polar form for a real quaternion |
| position among the three | the only central first factor and the only unit second factor |

The second half reads the same word at the roots of one, where it closes; the roots of one carry a second exponential form, a single exponential of the halving idempotent, and the two forms are tied by the product of the last two factors. The two exponents of the non-central factors, $i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ and $\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$, are one Hermitian and one real pure element; they do not commute in general, and the exponent of the single exponential is their sum exactly when the axes are parallel or one factor is central.

## The Results Used

The article takes the following results as established and does not prove them again.

| result | established in | used here for |
|---|---|---|
| the four factors, their ranges and their order | *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Four Factors* | the word that is bracketed |
| existence and uniqueness of the word on $\langle\tilde Q\rangle_{\natural}\neq0$ | *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*Existence and Uniqueness* | the factorisation $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$ and the uniqueness of the regrouping |
| the eigenvalues, the axis, the pure root and the eigenprojections | *The Spectrum of a Biquaternion*, §*The Spectral Criterion*, and *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors* | the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}$, the axis $\vec U=\vec Q/B$, the root $\vec{Ζ}$ and $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ |
| the closed forms of the exponential and the logarithm | *Biquaternion Elementary Functions*, §*The Closed Form* and §*The Eigenvalue Formula* | the exponential $\exp(\tilde Q)$ and the logarithm of the second factor |
| the roots of one and their idempotents | *The Square Roots of One in the Biquaternion Algebra and The Two Idempotents of a Root of One*, §*The Roots of One* and §*The Two Idempotents of a Root* | the second half |
| the eigenbasis, its nilpotents and the spinor spaces | *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions*, and *The N-Regular Radial Stratum: Apotent Elements*, §*The Eigenbasis, the Nilpotents, and the Peirce Corners* and §*The Spinor Spaces and their Coordinates* | the eigenbasis, the diagonal action and the spinor spaces of §*The Eigenbasis and the Spinor Spaces* |
| the hyperbolic form of a non-trivial root | *The Square Roots of One in the Biquaternion Algebra*, §*The Hyperbolic Normal Form*, and §*The Root From Its Coordinates* of this article | the two directions and the rapidity of §*The Two Pure Elements* |
| the idempotent exponential form and the extraction $-i\tilde{Ζ}$ | §*The Idempotent Exponential Form* and §*The Bridge Between the Two Forms* of this article, on the halving map of *The Two Idempotents of a Root of One*, §*The Correspondence with the Roots of One* | §*The Idempotent Exponential Form* and §*The Bridge Between the Two Forms* |
| the Peirce decomposition | *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions* | the idempotents and the four corners |
| the polar decomposition of the ordinary quaternions | *Modulus–Unit Polar Decomposition of Quaternions*, §*The Two Factors* | the classical limit |

The classification, the hyperbolic form, the idempotent exponential and the bridge are cited, not re-proved. The article adds three things: the placement of the Hamilton data in the eigenbasis and the two spinor spaces, in §*The Eigenbasis and the Spinor Spaces*; the reading of a root on the two exponents of the word and the bracket that forbids their sum, in §*The Two Exponents*; and the single exponential of the whole domain with its Baker–Campbell–Hausdorff gap, in §*The Single Exponential*.

## The Pairing

### The Definition

The Hamilton representation is the pairing of the scale with the phase against the boost with the rotor:

$$
\tilde{Q} = \varrho\,e^{i\theta_{\mathrm{pha}}}\,\exp(\vec U\Theta), \qquad \varrho\,e^{i\theta_{\mathrm{pha}}} = \varrho\,\exp(i\theta_{\mathrm{pha}}) = \sqrt{\langle\tilde Q\rangle_{\natural}}, \qquad \exp(\vec U\Theta) = \tilde U_{\mathrm b}\,\tilde u_{\mathrm r} .
$$

The modulus is the complex scalar $\varrho\,e^{i\theta_{\mathrm{pha}}}$ of the polar decomposition, and the exponential is the whole rotor part, boost and rotation together. The identification of $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with a single exponential is the content of the construction of *The Complete Polar Decomposition of an N-Regular Biquaternion*, and it is why the Hamilton representation generalises the quaternion polar decomposition: when all four coefficients are real, $\tilde U_{\mathrm b} = e_t$, $\tilde u_{\mathrm r}$ is the unit quaternion, and the representation reduces to $\tilde Q = \varrho\exp(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r})$ term by term.

Both non-central factors of the complete polar decomposition are themselves exponentials of a single element, so the Hamilton factor is the single exponential of a **product of two exponentials**: the boost is $\tilde U_{\mathrm b}=\exp(i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b})$ and the rotor is $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r})$, with the closed forms of §*The Decomposition* of *The Complete Polar Decomposition of an N-Regular Biquaternion*. Each exponent is a parameter times a root of $\pm e_t$: $i\vec u_{\mathrm b}$ is a Hermitian root of $+e_t$ and $\vec u_{\mathrm r}$ a real pure root of $-e_t$. Their product is again a single exponential because it has unit norm, and on the domain of the representation its angle and axis are read from the element as the complex $\Theta$ and the root $\vec U$; on aligned words $\Theta=\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}$, while in general the two parameters do not separate. The exponent of that single exponential is a complex multiple $\Theta\vec U$ of a root of $-e_t$, and it is the sum $i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}+\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ of the two exponents of the factors exactly when the two axes are parallel or one of the two factors is central, as the second half shows.

### The Statement

**Theorem (the representation).** Let $\tilde Q=Q_te_t+\vec Q$ with $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$, and put

$$
\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}},\qquad B=\sqrt{\langle\vec Q,\vec Q\rangle_{\natural}},\qquad \vec U=\frac{\vec Q}{B},\qquad \cos\Theta=\frac{Q_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}},\qquad \sin\Theta=\frac{B}{\varrho\,e^{i\theta_{\mathrm{pha}}}}.
$$

Then $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}(\cos\Theta+\vec U\sin\Theta)$.

The axis and the eigenvalues are those of *The Spectrum of a Biquaternion*, §*The Spectral Criterion*: $\vec U^2=-e_t$, $\lambda_\pm=Q_t\pm iB$, and the definitions above are the polar form $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ of the spectrum. The branch of $\varrho\,e^{i\theta_{\mathrm{pha}}}$ is fixed by the polar word and the branch of $B$ by the choice of $\vec U$; the replacement $B\mapsto-B$ exchanges the two eigenvalues and the two eigenprojections, which is the label ambiguity of §*The Spectral Decomposition* of that article.

**The axis.** The normalisation $\vec U^2=-e_t$ is what $B=\sqrt{\langle\vec Q,\vec Q\rangle_{\natural}}$ provides. The axis is not an arbitrary root of $-1$ but the one parallel to the vector part, and that parallelism is what makes the representation canonical. When the vector part is null, $B=0$ and the axis does not exist; that is the domain restriction below.

### The Exponential of the Element

The representation is a statement about $\tilde Q$ itself, not about its exponential. The exponential is the closed form of *Biquaternion Elementary Functions*, §*The Closed Form*: for $\tilde Q=Q_te_t+B\vec U$ with $\vec U^2=-e_t$,

$$
\exp(\tilde Q)=\exp(Q_t)\bigl(\cos B\,e_t+\sin B\,\vec U\bigr),
$$

and it is not re-derived here. Its data $(\exp(Q_t),B)$ coincide with the Hamilton data $(\varrho\,e^{i\theta_{\mathrm{pha}}},\Theta)$ only when $\langle\tilde Q\rangle_{\natural}=\exp(2Q_t)$ and $\Theta=B$; in general it is the logarithm, not the exponential, that recovers $(\varrho\,e^{i\theta_{\mathrm{pha}}},\Theta)$ from the element (*Biquaternion Elementary Functions*, §*The Logarithm*). The distinction matters whenever an element and its exponential are both in play, as for the exponential map of $\mathbb{B}^{\times}$ in *Biquaternion Lie Group and Exponential Structure*.

## The First Factor: The Complex Modulus

The first factor is the complex modulus of the polar decomposition,

$$
\varrho\exp(i\theta_{\mathrm{pha}}) = \sqrt{\langle\tilde Q\rangle_{\natural}},
\qquad \varrho>0,\quad \theta_{\mathrm{pha}}\in(-\pi/2,\pi/2] .
$$

It is central, so it commutes with the second factor, and it carries the whole norm, $\langle\varrho\,e^{i\theta_{\mathrm{pha}}}\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. The principal branch of the square root is the one of the polar word, so the modulus is unique; its two constituents are the scale $\varrho$ and the phase $\exp(i\theta_{\mathrm{pha}})$.

The modulus is the eigenvalue data of *The Spectrum of a Biquaternion*, §*The Spectral Criterion*: it is the common modulus of $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ read in §*The Statement*, so that $\lambda_+\lambda_-=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. The article uses that identification and does not re-derive the eigenvalue decomposition.

| aspect | value |
|---|---|
| formula | $\varrho\exp(i\theta_{\mathrm{pha}})=\sqrt{\langle\tilde Q\rangle_{\natural}}$ |
| kind | complex scalar, central |
| modulus | $\varrho=\lvert\varrho\,e^{i\theta_{\mathrm{pha}}}\rvert$, the magnitude of the complex square root of $\langle\tilde Q\rangle_{\natural}$ |
| eigenvalue reading | $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ |
| conjugation | $\varrho^{\natural}=\varrho$, $\overline{\varrho}=\varrho^{*}$ |
| role | the first factor, the only central first factor of the three |

## The Second Factor: The Lorentz Transformation

The second factor is the whole non-central part of the polar word, the boost and the rotor multiplied,

$$
\tilde U_{\mathrm{lor}} = \tilde U_{\mathrm b}\,\tilde u_{\mathrm r} = \exp(\vec U\Theta) = \frac{\tilde{Q}}{\varrho\,e^{i\theta_{\mathrm{pha}}}} ,
\qquad \tilde U_{\mathrm{lor}}\,\tilde U_{\mathrm{lor}}{}^{\natural} = e_t .
$$

It is a boost of rapidity $\theta_{\mathrm{bst}}$ about $\vec u_{\mathrm b}$ times a rotation of angle $\theta_{\mathrm{rot}}$ about $\vec u_{\mathrm r}$; the boost alone is the Hermitian case $\tilde u_{\mathrm r}=e_t$. In the physical interpretation $\tilde U_{\mathrm{lor}}$ is the **Lorentz rotor**, whose congruence is the Lorentz transformation: the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}$ carries the scale and the phase, so every element of the domain is a complex scalar times a Lorentz rotor. The rotor of the bilinear two-sided operator of the companion articles is this factor, written $\tilde U$ there.

| aspect | value |
|---|---|
| formula | $\tilde U_{\mathrm{lor}}=\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\exp(\vec U\Theta)=\tilde Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ |
| kind | unit-norm element, the Lorentz transformation |
| norm | $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ |
| constituents | the boost of rapidity $\theta_{\mathrm{bst}}$ about $\vec u_{\mathrm b}$ and the rotor of angle $\theta_{\mathrm{rot}}$ about $\vec u_{\mathrm r}$ |
| exponent | $\Theta\vec U$, a complex multiple of a root of $-e_t$ |
| role | the second factor, the whole non-central part of the word |

The factor is a single exponential on the whole domain, but its exponent is not the sum of the two exponents of the factors. That is the subject of the second half.

## The Eigenbasis and the Spinor Spaces

**The basis.** The Hamilton data are the eigenvalue data of *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors*, read in the eigenbasis of *The N-Regular Radial Stratum: Apotent Elements*, §*The Eigenbasis, the Nilpotents, and the Peirce Corners*. The pure root of $+1$ attached to the axis is $\vec{Ζ}=-i\vec U$, the eigenprojections are $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$, and the two mixed Peirce corners are the complex lines spanned by the nilpotents $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$ and $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$, normalised by

$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad \vec\Pi_{\mathrm{nil},-+}^2=0 .
,\qquad 
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad \vec\Pi_{\mathrm{nil},+-}^2=0 .
$$

The four elements $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ form a $\mathbb{C}$-basis of $\mathbb{B}$, the **eigenbasis**.

**The diagonal action.** In that basis left multiplication by $\tilde Q$ is diagonal,

$$
\tilde Q\tilde\Pi_{\mathrm{id},++}=\lambda_+\tilde\Pi_{\mathrm{id},++} ,\qquad
\tilde Q\vec\Pi_{\mathrm{nil},+-}=\lambda_+\vec\Pi_{\mathrm{nil},+-} ,\qquad
\tilde Q\vec\Pi_{\mathrm{nil},-+}=\lambda_-\vec\Pi_{\mathrm{nil},-+} ,\qquad
\tilde Q\tilde\Pi_{\mathrm{id},--}=\lambda_-\tilde\Pi_{\mathrm{id},--} ,
$$

with $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$. The basis is therefore an eigenbasis of the operator $L_{\tilde Q}$, with the eigenvalues $(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$. The second factor of the pairing is the same operator stripped of the modulus: since $\varrho\,e^{i\theta_{\mathrm{pha}}}$ is central, $L_{\tilde U_{\mathrm{lor}}}=(\varrho\,e^{i\theta_{\mathrm{pha}}})^{-1}L_{\tilde Q}$ is diagonal in the same basis, with the values $(\exp(i\Theta),\exp(i\Theta),\exp(-i\Theta),\exp(-i\Theta))$. The Hamilton modulus is thus the common factor of the two eigenvalues, $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$, of $L_{\tilde Q}$, and the Hamilton angle is half the difference of their logarithms: the pairing is the polar form of the spectrum.

**The two spinor spaces.** The two Peirce carriers, which here are the minimal left ideals,

$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+} ,\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}
$$

are the two **spinor spaces**, and $\mathbb{B}=S_+\oplus S_-$ (*The N-Regular Radial Stratum: Apotent Elements*, §*The Spinor Spaces and their Coordinates*). Each carries both eigenvalues, with eigenbasis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ on $S_+$ and $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ on $S_-$; the two eigenvalues are distinct there, so the eigenbasis of each space is unique up to a rescaling of each vector. A general element is not a spinor: it has one component in $S_+$ and one in $S_-$.

**The matrix model.** With the assignment

$$
\mathsf M_2^Q(\tilde\Pi_{\mathrm{id},++})=E_{11},\quad
\mathsf M_2^Q(\vec\Pi_{\mathrm{nil},+-})=E_{12},\quad
\mathsf M_2^Q(\vec\Pi_{\mathrm{nil},-+})=E_{21},\quad
\mathsf M_2^Q(\tilde\Pi_{\mathrm{id},--})=E_{22},
$$

the two spinor spaces are the two columns, and

$$
\mathsf M_2^Q(\tilde Q)=\operatorname{diag}(\lambda_+,\lambda_-),\qquad
\mathsf M_2^Q(\tilde U_{\mathrm{lor}})=\operatorname{diag}\bigl(\exp(i\Theta),\exp(-i\Theta)\bigr).
$$

Both columns are acted on by the same diagonal matrix, which is the matrix form of the statement that $L_{\tilde Q}$ preserves each left ideal and has the same spectrum on each. The pairing of this article is the scalar reading of that diagonal.

## Existence, Uniqueness and the Domain

### The Theorem

**Theorem (the Hamilton pairing).** Let $\tilde Q\in\mathbb{B}$ with $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$. Then $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}(\cos\Theta+\vec U\sin\Theta)$ with $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}$, $B=\sqrt{\langle\vec Q,\vec Q\rangle_{\natural}}$, $\vec U=\vec Q/B$, $\cos\Theta=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ and $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$. The factors are unique once the branches of $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and $B$ are fixed.

The factorisation exists whenever the four-factor word exists and the vector part is non-null, because the axis $\vec U=\vec Q/B$ must be defined. The existence of the four factors needs no separate argument; the single exponential is the construction of *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Hamilton root pairing*. What the pairing adds is the reading of the two factors as a complex modulus and a single exponential.

### Uniqueness and the Branch Choices

The representation is unique once two branch choices are fixed. The parameters $(\varrho\,e^{i\theta_{\mathrm{pha}}},B,\vec U,\Theta)$ are not independent: $B$ is a square root of $\langle\vec Q,\vec Q\rangle_{\natural}$, $\varrho\,e^{i\theta_{\mathrm{pha}}}$ a square root of the norm, $\vec U=\vec Q/B$, and the angle solves $\cos\Theta=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ and $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$. The two square-root branches act as follows.

| branch | replacement | compensating change | effect on $\tilde Q$ |
|---|---|---|---|
| $\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $\varrho\,e^{i\theta_{\mathrm{pha}}}\mapsto-\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $\Theta\mapsto\Theta+\pi$ | none: $\cos\Theta$ and $\sin\Theta$ both change sign |
| $B$ | $B\mapsto-B$ | $\vec U\mapsto-\vec U$, $\Theta\mapsto-\Theta$ | none: $B\vec U$ and $\vec U\sin\Theta$ are unchanged |
| $\Theta$ | $\Theta\mapsto\Theta+2\pi k$ | none | none |

The first two rows are the branch ambiguities of the two square roots; the third is the period of the angle. The sign of the axis is the sign of $B$, and the sign of $\Theta$ follows once $\cos\Theta$ is fixed, so there is no independent sign choice for the axis or for the angle. Fixing the branches of $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and $B$ leaves the angle modulo $2\pi$, which is precisely the multivaluedness of the logarithm: the branches of $\log\tilde Q$ differ by the kernel of the exponential, and the powers inherit the ambiguity. This is why the logarithm and the powers are many-valued on $\mathbb{B}^\times$ while the exponential is single-valued.

### The Domain

The Hamilton representation is therefore available on

$$
\left\{\tilde{Q} : \langle\tilde Q\rangle_{\natural}\neq0 \ \text{ and } \ \langle\vec Q,\vec Q\rangle_{\natural}\neq0\right\},
$$

which is the complement of the union of the N-null cone and the quadric cone $\langle\vec Q,\vec Q\rangle_{\natural} = 0$. The second condition is independent of the first: the element $1+\vec e_x+i\vec e_y$ has $\langle\tilde Q\rangle_{\natural} = 1$ and $\langle\vec Q,\vec Q\rangle_{\natural} = 1+i^2 = 0$, so it is invertible and has no Hamilton representation. It is the Non-Radial case $B=0$, $\vec Q\neq0$ of *The Jordan Basis of a Non-Radial Biquaternion*, §*The Conditions inside the Non-Radial Strata*: a single Jordan block, written $Q_te_t+N$ with $N^2=0$, which has no eigenvalue decomposition. The eigenbasis of §*The Eigenbasis and the Spinor Spaces* does not exist there, since the root $\vec{Ζ}=-i\vec U$ is undefined. The element $e_t+i\vec e_x$, on the other hand, has $\langle\vec Q,\vec Q\rangle_{\natural} = -1\neq0$ and $\langle\tilde Q\rangle_{\natural}=0$: it has a Hamilton axis but lies on the N-null cone. Within its domain the representation is unique up to the period of $\Theta$ once the branches of $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and $B$ are fixed.

## The Three Pairings

### The Three Bracketings

The four factors can be bracketed in exactly three ways, and each bracketing is a pairing. The table records the two factors and the norm each carries; the domains are the subject of the next subsection.

| pairing | first factor | second factor | norm of the first factor | norm of the second factor |
|---|---|---|---|---|
| Hamilton | $\varrho\exp(i\theta_{\mathrm{pha}})$, complex scalar | $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | $e_t$ |
| quaternion | $\tilde q=\varrho\tilde u_{\mathrm r}$, real quaternion | $\exp(i\tilde{Ξ})=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}$ | $\exp(2i\theta_{\mathrm{pha}})$ |
| Cartan | $\tilde H=\varrho\tilde U_{\mathrm b}$, Hermitian positive | $\tilde U=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}$, $*$-unitary | $\varrho^{2}$ | $\exp(2i\theta_{\mathrm{pha}})$ |

The three rows split the same norm $\varrho^{2}\exp(2i\theta_{\mathrm{pha}})$ in three ways. The Hamilton row is the only one that puts the whole norm in its first factor and leaves a unit second factor. The quaternion and Cartan rows put the scale in the first factor and the phase in the second; what distinguishes them is the kind of the first factor, a real quaternion in one and a Hermitian positive element in the other. The three moduli are therefore a complex scalar, a real quaternion and a Hermitian positive element, and the four-factor word is the reference in which the scale stands alone.

### The Domains and the Witnesses

Five elements separate the cases. The Hamilton axis needs $B^{2}=\langle\vec Q,\vec Q\rangle_{\natural}\neq0$, the quaternion construction needs $\langle\tilde Q\rangle_{\natural}\neq0$ and $\tilde q_r\neq0$, and the Cartan pairing needs only $\langle\tilde Q\rangle_{\natural}\neq0$.

| element | $\langle\tilde Q\rangle_{\natural}$ | $\langle\vec Q,\vec Q\rangle_{\natural}$ | $\tilde q_r$ | Hamilton | quaternion construction | Cartan |
|---|---|---|---|---|---|---|
| $(1+i)e_t+\vec e_x+2\vec e_y$ | $5+2i$ | $5$ | $e_t+\vec e_x+2\vec e_y$ | yes | yes | yes |
| $1+\vec e_x+i\vec e_y$ | $1$ | $0$ | $1+\vec e_x$ | no | yes | yes |
| $i\vec e_x+i\vec e_y$ | $-2$ | $-2$ | $0$ | yes | no | yes |
| $i$ | $-1$ | $0$ | $0$ | no | no | yes |
| $e_t+i\vec e_x$ | $0$ | $-1$ | $e_t$ | no word | no word | no word |

The first line is the generic case, in which all three pairings exist and regroup the same four factors in three ways. The second line separates this pairing: the vector part is null, so no axis exists. The third line separates the quaternion construction, and the fourth line is missed by both partial pairings. The fifth line separates the conditions of the factorisation: $e_t+i\vec e_x$ has a Hamilton axis and a quaternion part to divide by, and lies on the N-null cone, where no word exists.

The two senses of partial are separated in the table.

| pairing | factorisation exists when | construction exists when |
|---|---|---|
| Hamilton | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$ | the same |
| quaternion | $\langle\tilde Q\rangle_{\natural}\neq0$ | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\tilde q_r\neq0$ |
| Cartan | $\langle\tilde Q\rangle_{\natural}\neq0$ | the same |

The Hamilton row is partial in both senses: its single exponential needs the axis $\vec U=\vec Q/B$, so it fails where the vector part is null, and the factorisation fails with it. The quaternion row is partial in its construction only; the Cartan row in neither.

The two partial domains are not nested, and the Cartan domain contains both; *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Domains and the Witnesses* records the exact cover of the complement of the N-null cone.

### What This Pairing Carries

The Hamilton row is the only one whose modulus is central. Its modulus and angle are the eigenvalue data of *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors*, $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$, read in the eigenbasis of §*The Eigenbasis and the Spinor Spaces*, and its second factor is the unit element $\tilde Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ itself. The pairing generalises the quaternion polar decomposition: when all four coefficients are real the boost is trivial and the word reduces to $\tilde Q=\varrho\exp(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r})$ term by term.

## Behaviour Under the Three Conjugations

The algebra has three nontrivial conjugations: quaternion conjugation ${}^{\natural}$, the anti-automorphism fixing the centre $\mathbb{B}_{C}$; complex conjugation $\bar{\cdot}$, the automorphism conjugating every coefficient; and Hermitian conjugation ${}^{*} = {}^{\natural}\circ\bar{\cdot}$, the two operations commuting because one acts on the coefficients and the other on the units. The three act on the Hamilton data as follows.

### The Hamilton Data

In $\tilde{Q} = \varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$ the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and the angle $\Theta$ are complex scalars and therefore central, while the axis $\vec U$ is pure, so that $\vec U^{\natural} = -\vec U$. Quaternion conjugation fixes the centre and reverses a pure element, complex conjugation is an automorphism and conjugates the coefficients of the axis as it conjugates the rest, and Hermitian conjugation does both. The axis of a conjugated element is again a root of $-1$, and it is read off the conjugate: complex conjugation carries $\vec U$ to $\bar{\vec U}$, quaternion conjugation to $-\vec U$, and Hermitian conjugation to $-\bar{\vec U}$:

$$
(\tilde{Q})^{\natural} = \varrho\,e^{i\theta_{\mathrm{pha}}}\exp(-\vec U\Theta), \qquad \bar{\tilde{Q}} = \bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}\exp(\bar{\vec U}\,\bar{\Theta}), \qquad \tilde{Q}^{*} = \bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}\exp(-\bar{\vec U}\,\bar{\Theta}) .
$$

| conjugation | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $\vec U$ | $\Theta$ | result |
|---|---|---|---|---|
| quaternion ${}^{\natural}$ | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $-\vec U$ | $\Theta$ | $\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(-\vec U\Theta)$ |
| complex $\bar{\cdot}$ | $\bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}$ | $\bar{\vec U}$ | $\bar{\Theta}$ | $\bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}\exp(\bar{\vec U}\bar{\Theta})$ |
| Hermitian ${}^{*}$ | $\bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}$ | $-\bar{\vec U}$ | $\bar{\Theta}$ | $\bar{\varrho\,e^{i\theta_{\mathrm{pha}}}}\exp(-\bar{\vec U}\bar{\Theta})$ |

The consistency of the second row is a consequence of $\langle\bar{\tilde Q}\rangle_{\natural} = \overline{\langle\tilde Q\rangle_{\natural}}$, hence $\varrho\,e^{i\theta_{\mathrm{pha}}}(\bar{\tilde{Q}}) = \overline{\varrho\,e^{i\theta_{\mathrm{pha}}}(\tilde{Q})}$: the modulus conjugates, the angle conjugates, and the axis conjugates coefficientwise. Quaternion conjugation is the operation that reverses the axis, complex conjugation the one that reverses nothing, and Hermitian conjugation the one that does both.

## The Root Reading

The second half reads the same four-factor word at the elements where it closes, $\tilde{Ζ}^2=e_t$. The classification of the roots is that of *The Square Roots of One in the Biquaternion Algebra and The Two Idempotents of a Root of One*, and the exponential forms are read here on the polar word. The readings are collected in the table.

| reading | object | form | what it shows |
|---|---|---|---|
| four factors | $\tilde Q$ | $\varrho\exp(i\theta_{\mathrm{pha}})\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the word that is bracketed |
| non-central root | $\tilde{Ζ}$ | $i\,\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the word at a root of $+1$ of norm $-e_t$ |
| two exponents | $\mathcal H,\mathcal R$ | $i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$, $\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | the factors are exponentials; their bracket measures the failure of additivity |
| single exponential | $-i\tilde{Ζ}$ | $\exp(\vec U'\frac{\pi}{2})=\vec U'$ | the product is one exponential, with a real angle on the root set |
| idempotent | $\tilde{Ζ}$ | $\exp(i\pi\tilde\Pi_{\mathrm{id},--})$ | one exponential of an idempotent |
| bridge | $\tilde{Ζ}$, $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $-i\tilde{Ζ}=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the two forms determine each other |

The first row is the word of the first half; the other five are the readings of this half, and the table is the order of the subsections. The classification, the hyperbolic form, the idempotent form and the bridge are cited; the bracket of the two exponents and the single exponential on the whole domain are what this half adds.

### The Word at a Root of One

The roots of $+1$ are classified in *The Square Roots of One in the Biquaternion Algebra*, §*The Roots of One*: they are $\pm e_t$ and the pure roots $\vec{Ζ}$ with $\vec{Ζ}^2=e_t$. Taking norms in $\tilde{Ζ}^2=e_t$ gives $\langle\tilde{Ζ}\rangle_{\natural}=\pm e_t$, because the norm is multiplicative, so the polar word of a root has one of two shapes.

| norm | word | condition on the factors |
|---|---|---|
| $e_t$ | $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\theta_{\mathrm{bst}}=0$ and $\theta_{\mathrm{rot}}\in\{0,2\pi\}$ |
| $-e_t$ | $i\,\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\vec u_{\mathrm b}\perp\vec u_{\mathrm r}$ and $\theta_{\mathrm{rot}}=\pi$ |

The first row is the central pair. A root of unit norm has $\varrho=1$ and $\theta_{\mathrm{pha}}=0$, so its word is the unit product itself, and the only roots of unit norm are $\pm e_t$. The second row is the non-central family: the norm $-e_t$ forces $\exp(2i\theta_{\mathrm{pha}})=-1$, hence $\exp(i\theta_{\mathrm{pha}})=i$, and the unit product must itself square to $-e_t$, which on the two axes is the orthogonality of the axes together with the half-turn of the rotor, $\tilde u_{\mathrm r}=\vec u_{\mathrm r}$. The family has four real parameters, the rapidity $\theta_{\mathrm{bst}}$, the rotor axis (two) and the boost axis in the plane orthogonal to it (one), which is the dimension of the classification.

### The Root From Its Coordinates

The coordinates give the two factors directly. Write $Ζ_\mu=\zeta_\mu+i\zeta'_\mu$ and collect the real triples $\vec\zeta=(\zeta_x,\zeta_y,\zeta_z)$ and $\vec\zeta'=(\zeta'_x,\zeta'_y,\zeta'_z)$. The single complex equation $Ζ_x^2+Ζ_y^2+Ζ_z^2=-1$ is the pair

$$
\vec\zeta\cdot\vec\zeta'=0,\qquad \lvert\vec\zeta'\rvert^2-\lvert\vec\zeta\rvert^2=1,
$$

so the two triples are orthogonal and the imaginary one is the longer. In the hyperbolic form $\tilde{Ζ}=\exp(t\,i\vec u_{\mathrm b})\,i\vec u_{\mathrm n}$ read from these coordinates, the two halves are $\vec\zeta=-\sinh t\,\vec u_{\mathrm b}\vec u_{\mathrm n}$ and $\vec\zeta'=\cosh t\,\vec u_{\mathrm n}$, so the reading is

$$
\cosh t=\lvert\vec\zeta'\rvert,\qquad \sinh t=\lvert\vec\zeta\rvert,\qquad \vec u_{\mathrm n}=\frac{\vec\zeta'}{\lvert\vec\zeta'\rvert},\qquad \vec u_{\mathrm b}=\Bigl(\frac{\vec\zeta}{\lvert\vec\zeta\rvert}\Bigr)\vec u_{\mathrm n}.
$$

The imaginary triple therefore carries the rotor axis, $\vec u_{\mathrm r}=\vec u_{\mathrm n}$, and the real triple the boost axis; the rapidity of the polar word is $\theta_{\mathrm{bst}}=2t$. The reconstruction of the root from the two triples is the hyperbolic form itself, which the cited article proves. The polar word names the same two factors and adds nothing on the root set.

### The Two Exponents

The two non-central factors are exponentials, and the elements whose exponentials they are, rather than the factors themselves, are the primitive data of the word. The two exponents are

$$
\mathcal H=i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b},\qquad \mathcal R=\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},\qquad \tilde U_{\mathrm b}=\exp(\mathcal H),\qquad \tilde u_{\mathrm r}=\exp(\mathcal R).
$$

| exponent | formula | kind | square | exponential |
|---|---|---|---|---|
| $\mathcal H$ | $i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ | Hermitian, in $\mathbb{B}_{\Psi}$ | $\frac{\theta_{\mathrm{bst}}^2}{4}e_t$ | the boost $\tilde U_{\mathrm b}$ |
| $\mathcal R$ | $\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | real pure, in $\mathbb{B}_{\Phi}\cap\mathbb{B}_{V}$ | $-\frac{\theta_{\mathrm{rot}}^2}{4}e_t$ | the rotor $\tilde u_{\mathrm r}$ |

The Hermitian exponent is the real $\frac{\theta_{\mathrm{bst}}}{2}$ times the Hermitian root $i\vec u_{\mathrm b}$ of $+e_t$, and the real pure exponent the real $\frac{\theta_{\mathrm{rot}}}{2}$ times the root $\vec u_{\mathrm r}$ of $-e_t$. On the exponents, the two non-central factors are the two halves of the Hermitian split of the exponent, which *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion* reads at the level of the element.

**The root on the exponents.** On the root set the rotor is pure, so $\theta_{\mathrm{rot}}=\pi$ and the rotor exponent is the same quarter turn $\mathcal R=\frac{\pi}{2}\vec u_{\mathrm r}$ for every root; the roots are separated by the rapidity inside $\mathcal H$ and by the two directions, and the closing condition $\tilde{Ζ}^2=e_t$ is exactly their orthogonality,

$$
\tilde{Ζ}=i\exp(\mathcal H)\exp(\mathcal R),\qquad \tilde\Pi_{\mathrm{id},++}=\frac12\bigl(e_t+ i\exp(\mathcal H)\exp(\mathcal R)\bigr).
,\qquad 
\tilde{Ζ}=i\exp(\mathcal H)\exp(\mathcal R),\qquad \tilde\Pi_{\mathrm{id},--}=\frac12\bigl(e_t- i\exp(\mathcal H)\exp(\mathcal R)\bigr).
$$

**The bracket.** The two exponents do not commute in general, and their bracket is

$$
[\mathcal H,\mathcal R]=i\frac{\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}}{2}\bigl(\vec u_{\mathrm b}\times\vec u_{\mathrm r}\bigr),
$$

nonzero as soon as $\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}\neq0$ and the two axes are not parallel. On the root set, where the axes are orthogonal and $\theta_{\mathrm{rot}}=\pi$, it is the Hermitian root $i\vec u_{\mathrm b}\vec u_{\mathrm r}$ of $+e_t$ multiplied by the real $\frac{\pi\theta_{\mathrm{bst}}}{2}$,

$$
[\mathcal H,\mathcal R]=i\frac{\pi\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\vec u_{\mathrm r},\qquad \bigl(i\vec u_{\mathrm b}\vec u_{\mathrm r}\bigr)^2=e_t .
$$

A non-zero bracket is exactly what forbids adding the exponents, and the roots of norm $-e_t$ are the elements on which it does not vanish, except at the Hermitian root $\theta_{\mathrm{bst}}=0$.

### The Single Exponential

Whether the word adds is decided by the bracket of the two factors, and the non-Hermitian roots of one are its extreme case. The bracket of the two factors is

$$
[\tilde U_{\mathrm b},\tilde u_{\mathrm r}] = 2i\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\bigl(\vec u_{\mathrm b}\times\vec u_{\mathrm r}\bigr) ,
$$

so the two factors commute exactly when the two axes are parallel or one of the two factors is central,

$$
[\tilde U_{\mathrm b},\tilde u_{\mathrm r}] = 0 \iff \vec u_{\mathrm b}\parallel\vec u_{\mathrm r} \ \text{ or } \ \theta_{\mathrm{bst}} = 0 \ \text{ or } \ \theta_{\mathrm{rot}}\in\{0,2\pi\} .
$$

Call such a word **aligned**. The parallelism is a condition of codimension two on the element, the two axes being two independent directions of the axis sphere, while the central cases are lower-dimensional; a generic element is therefore not aligned. The worked example below is aligned because its two axes were chosen collinear, which is a special choice.

**The roots of norm $-e_t$ are aligned only at the Hermitian root.** The axes of a root of norm $-e_t$ are orthogonal, so the bracket of a root is $2i\sinh\frac{\theta_{\mathrm{bst}}}{2}(\vec u_{\mathrm b}\times\vec u_{\mathrm r})$, which vanishes only at $\theta_{\mathrm{bst}} = 0$, the Hermitian root $i\vec u_{\mathrm r}$ whose boost is trivial. Apart from that root, the roots of norm $-e_t$ sit at one extreme of the bracket and the aligned elements at the other.

**An aligned word is a single exponential with a complex number inside.** With $\vec u_{\mathrm b} = \epsilon\vec u_{\mathrm r} = \epsilon\vec u$ and $\epsilon = \pm1$, the two exponents add, their sum is one complex number times the common direction, and the product of the two factors is the single exponential

$$
\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \exp(\mathcal H+\mathcal R) = \exp\Bigl(\Bigl(\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}\Bigr)\vec u\Bigr) = \cos\Bigl(\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}\Bigr)e_t+\sin\Bigl(\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}\Bigr)\vec u .
$$

The number inside is the rotation half-angle plus $i$ times the rapidity half-angle, and it is exactly the complex angle of the Hamilton representation of that element: on the aligned words $\Theta = \frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}$ and $\vec U = \vec u$ up to sign. The aligned line is where the two halves of the article meet term by term, the complex angle of the element degenerating into the sum of its two exponents.

**Away from the aligned line the exponents do not add.** The product is then not the exponential of the sum, and the gap is the Baker–Campbell–Hausdorff series of the two exponents,

$$
\Theta\vec U = \mathcal H+\mathcal R+\frac{1}{2}[\mathcal H,\mathcal R]+\frac{1}{12}\bigl[\mathcal H,[\mathcal H,\mathcal R]\bigr]-\frac{1}{12}\bigl[\mathcal R,[\mathcal H,\mathcal R]\bigr]+\cdots ,
$$

whose leading term is half the bracket. On 100 random pairs with the rapidity and the rotation angle both between $0.02$ and $0.12$, the relative deviation $\lvert\Theta\vec U-(\mathcal H+\mathcal R)\rvert/\lvert\Theta\vec U\rvert$, in the Euclidean norm of the coefficients, is bounded as in the table.

| truncation of $\Theta\vec U$ | relative deviation |
|---|---|
| $\mathcal H+\mathcal R$ | $\le 3.9\times10^{-2}$ |
| $+\frac{1}{2}[\mathcal H,\mathcal R]$ | $\le 1.0\times10^{-3}$ |
| $+$ the two cubic terms | $\le 2.1\times10^{-5}$ |

**The single exponential does not need the alignment.** The product $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ has norm one and is the element $\tilde Q$ stripped of its central modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}$, and dividing by the central $\varrho\,e^{i\theta_{\mathrm{pha}}}$ leaves the Hamilton axis and the complex angle unchanged, both being read from the ratio of the parts of the element. The product is therefore a single exponential with a complex number inside on the whole domain,

$$
\boxed{\;\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \exp(\vec U\Theta)\;},
$$

with the same root $\vec U$ of $-e_t$ and the same complex $\Theta$ as the element, its exponent $\Theta\vec U$ being a complex multiple of a root. The single exponential is thus the reward of the norm being one, which is general, and not of the commutativity, which is exceptional; what commutativity buys is only the identity of the exponent $\Theta\vec U$ with the sum $\mathcal H+\mathcal R$ of the two given exponents.

**On the root set the complex number collapses to a real one.** The extracted element $-i\tilde{Ζ} = \tilde U_{\mathrm b}\tilde u_{\mathrm r}$ is pure, so $\cos\Theta = 0$, the complex angle is the real quarter turn $\Theta = \frac{\pi}{2}$, and the extracted element, a unit-norm root of $-e_t$, is its own quarter-turn exponential,

$$
-i\tilde{Ζ} = \tilde U_{\mathrm b}\tilde u_{\mathrm r} = \exp\Bigl(\vec U'\frac{\pi}{2}\Bigr) = \vec U' , \qquad \vec U' = -i\tilde{Ζ} .
$$

The non-Hermitian roots of one are therefore the elements furthest from the aligned case and, at the same time, the elements whose single exponential carries a real number in place of the complex one. The complex angle is not lost with them: it is the aligned words that carry the genuinely complex number $\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}$ of the subsection above.

### The Idempotent Exponential Form

Every root of one is the exponential of its halving idempotent. Since $\tilde\Pi_{\mathrm{id},--}$ is idempotent the exponential series truncates,

$$
\exp(i\pi\tilde\Pi_{\mathrm{id},--})=e_t+\bigl(\exp(i\pi)-1\bigr)\tilde\Pi_{\mathrm{id},--}=e_t-2\tilde\Pi_{\mathrm{id},--}=\tilde{Ζ},
$$

so

$$
\tilde{Ζ}=\exp(i\pi\tilde\Pi_{\mathrm{id},--}),\qquad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})
$$

The identity is the idempotency of $\tilde\Pi_{\mathrm{id},--}$, and the halving is that of *The Two Idempotents of a Root of One*, §*The Correspondence with the Roots of One*. The form is a single exponential of one element where the polar word is an ordered product of four. The two ends of the halving are the trivial roots: $\tilde{Ζ}=e_t$ gives $\tilde\Pi_{\mathrm{id},--}=0$, and $\tilde{Ζ}=-e_t$ gives $\tilde\Pi_{\mathrm{id},--}=e_t$.

### The Bridge Between the Two Forms

The two forms are tied by the product of the last two factors. On a root of norm $-e_t$ the word is $\tilde{Ζ}=i\tilde U_{\mathrm b}\tilde u_{\mathrm r}$, so left multiplication by $-i$ extracts that product, and the halving idempotent and the exponent split as

$$
-i\tilde{Ζ}=\tilde U_{\mathrm b}\tilde u_{\mathrm r},\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-i\tilde U_{\mathrm b}\tilde u_{\mathrm r}\bigr),\qquad
i\pi\tilde\Pi_{\mathrm{id},--}=\tfrac{i\pi}{2}e_t+\tfrac{\pi}{2}\tilde U_{\mathrm b}\tilde u_{\mathrm r}.
$$

The central part of the exponent is fixed at $\tfrac{i\pi}{2}e_t$, and the two-factor part is the last two factors of the word multiplied by the real half-turn. These are the statements of the cited article, §*The Idempotent Exponential Form of a Root*; they are recorded here because the extracted product is the second factor of the Hamilton pairing of the root: with $\varrho\,e^{i\theta_{\mathrm{pha}}}=i$ on the norm $-e_t$ family,

$$
\tilde U_{\mathrm{lor}}=\frac{\tilde{Ζ}}{\varrho\,e^{i\theta_{\mathrm{pha}}}}=-i\tilde{Ζ}=\tilde U_{\mathrm b}\tilde u_{\mathrm r}.
$$

### The Hermitian Roots

The roots of one that are Hermitian, $\tilde{Ζ}^{*}=\tilde{Ζ}$, are the zero-rapidity case. On a root of norm $-e_t$ the word is $\tilde{Ζ}=i\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with $\tilde u_{\mathrm r}$ pure and the axes orthogonal, and

$$
\tilde{Ζ}^{*}-\tilde{Ζ}=2\sinh\tfrac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b}\vec u_{\mathrm r},
$$

which vanishes exactly when the boost is trivial. The Hermitian roots are therefore the central pair and the purely imaginary family,

$$
\tilde{Ζ}=\pm e_t,\qquad \tilde{Ζ}=i\vec u_{\mathrm n}\quad(\vec u_{\mathrm n}\in\mathcal{A}),
$$

as in *The Square Roots of One in the Biquaternion Algebra*, §*The Roots of One*. In the idempotent form the halving element of a Hermitian root is Hermitian.

### The Two Pure Elements

**The two directions.** The root set is generated by two orthogonal unit pure real quaternions and one rapidity: the rotor axis $\vec u_{\mathrm r}$, the boost axis $\vec u_{\mathrm b}$ and $\theta_{\mathrm{bst}}\ge0$. Their product $\vec u_{\mathrm b}\vec u_{\mathrm r}$ is the third unit pure direction, perpendicular to both, and

$$
\tilde{Ζ}=i\cosh\tfrac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm r}-\sinh\tfrac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b}\vec u_{\mathrm r},\qquad \tilde{Ζ}^2=e_t,\qquad \langle\tilde{Ζ}\rangle_{\natural}=-e_t
$$

(§*The Root From Its Coordinates* above, and *The Square Roots of One in the Biquaternion Algebra*, §*The Non-Hermitian Roots*). The root is pure and lies in the plane of the two directions; at zero rapidity it is the Hermitian root $i\vec u_{\mathrm r}$, a single direction, and the boost switches the second direction on.

**The element.** The same two non-central factors, dialled by the central scale and the central phase, are the general element of the domain,

$$
\tilde Q=\varrho\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\mathrm b}\tilde u_{\mathrm r}.
$$

An element whose non-central factors are those of the root is the central multiple $\tilde Q=-i\,\varrho\exp(i\theta_{\mathrm{pha}})\,\tilde{Ζ}$ of it; in general the element carries its own two factors, of the same kind.

**The idempotents and the spinor spaces.** The halving map carries the root to the pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$, and the Peirce decomposition of *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions*, splits the algebra into the four corners. The eigenbasis of §*The Eigenbasis and the Spinor Spaces* completes the two idempotents by the nilpotents of the two mixed corners and reads the same split as $\mathbb{B}=S_+\oplus S_-$, the two spinor spaces. The chain is thus

$$
\text{two pure directions}\;\longrightarrow\;\text{the root}\;\longrightarrow\;\text{the idempotents}\;\longrightarrow\;\text{the Peirce corners and the spinor spaces},
$$

and the same two directions, with their angles and the central dial, give the general element.

## On the Wall

The root $\vec U=\vec Q/B$ does not exist on the wall, and the angle loses its continuous part. The pairing is not abandoned there: the root is replaced by the nilpotent direction of the element and the angle by the exact logarithm. The sections below state the failure, give the exact replacement, take the limit from the open sector, and work the examples.

### The Root and Its Failure

The N-regular pairing needs three things: $B\neq0$, a choice of square root $B$, and the root $\vec U=\vec Q/B$ with $\vec U^2=-e_t$. On $\Sigma_{10}$ the vector part is null, $B^2=0$, so the second and third fail. The vector part is not a complex multiple of a root of $-e_t$; it is a nilpotent,

$$
\vec Q=Q_t\vec Q_{\mathrm{nil}},
\qquad
\vec Q_{\mathrm{nil}}^2=0,
\qquad
\vec Q_{\mathrm{nil}}\neq0
$$

on the non-scalar part. There is no unit axis parallel to it, because its length is zero.

The angle fails in the same way. In the N-regular sector $\cos\Theta=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ and $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$; on the wall $\sin\Theta=0$ and $\cos\Theta=\pm1$, so $\Theta$ is a multiple of $\pi$ and carries no continuous information. The exponent $\vec U\Theta$ is a product of a divergent root and a vanishing angle, and its limit depends on the path.

### The Degenerate Hamilton Form

The exact replacement is read from the normal form. Let

$$
\tilde Q=Q_t\bigl(e_t+\vec Q_{\mathrm{nil}}\bigr),
\qquad
\vec Q_{\mathrm{nil}}^2=0,
\qquad
Q_t\neq0,
\qquad
\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=Q_t^2,
\qquad
\varepsilon=\frac{Q_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}}=\pm1.
$$

Then $Q_t=\varepsilon\varrho\,e^{i\theta_{\mathrm{pha}}}$ and

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\bigl(\varepsilon e_t+\varepsilon\vec Q_{\mathrm{nil}}\bigr).
$$

Since $\exp(\vec Q_{\mathrm{nil}})=e_t+\vec Q_{\mathrm{nil}}$, the element is

$$
\boxed{\;
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp\Bigl(\vec Q_{\mathrm{nil}}+i\pi\frac{1-\varepsilon}{2}\Bigr).
\;}
$$

The exponent has a nilpotent noncentral part $\vec Q_{\mathrm{nil}}$ and a central part $0$ or $i\pi$. The central part is the sign: for $\varepsilon=+1$ it is absent, and for $\varepsilon=-1$ it is the principal logarithm of $-1$.

**Theorem (the degenerate Hamilton form).** Every element of $\Sigma_{10}$ is the product of its complex modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and the exponential of $\vec Q_{\mathrm{nil}}+i\pi(1-\varepsilon)/2$. The factorization is unique, and the exponent is the exact logarithm of the unit factor.

*Proof.* The normal form gives $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ and $Q_t=\varepsilon\varrho\,e^{i\theta_{\mathrm{pha}}}$. The exponential of a nilpotent truncates, $\exp(\vec Q_{\mathrm{nil}})=e_t+\vec Q_{\mathrm{nil}}$, and the central term contributes the sign. The exponent is $\operatorname{Log}\tilde Q-\log\varrho\,e^{i\theta_{\mathrm{pha}}}=\operatorname{Log}\tilde U$, which is unique in the branch of *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Exact Logarithm at the Wall*.

The first factor is the complex modulus, as in the N-regular pairing. The second factor is not the exponential of a root times an angle; it is the exponential of a nilpotent, and its noncentral part is the logarithm of a unipotent element.

### The Limit From the N-Regular Sector

Approach the wall along an N-regular family with $B\neq0$. The root $\vec U=\vec Q/B$ diverges as $B\to0$, and the angle obeys $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})\to0$. The limit of the product $\vec U\Theta$ depends on the sign $\varepsilon=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$.

For $\varepsilon=+1$, $\cos\Theta\to1$ and $\Theta\sim B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$. Then

$$
\vec U\Theta=\frac{\vec Q}{B}\Theta\longrightarrow\frac{\vec Q}{\varrho\,e^{i\theta_{\mathrm{pha}}}}=\vec Q_{\mathrm{nil}},
\qquad
\exp(\vec U\Theta)\longrightarrow\exp(\vec Q_{\mathrm{nil}})=e_t+\vec Q_{\mathrm{nil}}.
$$

For $\varepsilon=-1$, $\cos\Theta\to-1$ and $\Theta\to\pi$ while $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$. Then

$$
\vec U\Theta=\frac{\vec Q}{B}\bigl(\pi+O(B)\bigr)
=\pi\frac{\vec Q}{B}+O(1),
$$

which diverges. The root-angle product has no finite limit, and the Hamilton pairing fails at the wall on this side. The exact form above is the replacement in both cases: it keeps the central sign and the nilpotent exponent together, and it does not require the divergent root.

The limit shows what survives and what does not. The modulus survives, the exponential survives, and the nilpotent direction survives. The root does not survive, and the angle does not survive as a continuous parameter. This is the same phenomenon as the survival of the polar word and the failure of the eigenbasis on the wall.

### Worked Examples at the Wall

#### The Standard Scaled Unipotent Element

Take $\tilde Q=e_t+\vec e_x+i\vec e_y$. Then $Q_t=1$, $\varrho\,e^{i\theta_{\mathrm{pha}}}=1$, $\varepsilon=1$ and $\vec Q_{\mathrm{nil}}=\vec e_x+i\vec e_y$. The degenerate Hamilton form is

$$
\tilde Q=\exp(\vec e_x+i\vec e_y)=e_t+\vec e_x+i\vec e_y,
$$

because the square of the exponent vanishes. The N-regular root does not exist: $B=0$. The single exponential is exact, and its exponent is the logarithm of the element.

#### The Negative Scaled Unipotent Element

Take $\tilde Q=-e_t-\vec e_x-i\vec e_y$. Then $Q_t=-1$, $\varrho\,e^{i\theta_{\mathrm{pha}}}=1$, $\varepsilon=-1$ and $\vec Q_{\mathrm{nil}}=\vec e_x+i\vec e_y$. The form is

$$
\tilde Q=\exp\bigl(\vec e_x+i\vec e_y+i\pi\bigr)
=-\exp(\vec e_x+i\vec e_y)
=-e_t-\vec e_x-i\vec e_y.
$$

The central $i\pi$ is the sign of the scalar part. It is the only difference from the previous case, and it is the reason the degenerate pairing needs the exact logarithm rather than the N-regular root.

#### The Scalar Line

On the scalar line $\vec Q_{\mathrm{nil}}=0$ and $\tilde Q=Q_te_t$. The form is

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp\Bigl(i\pi\frac{1-\varepsilon}{2}\Bigr),
$$

which is $\varrho\,e^{i\theta_{\mathrm{pha}}}$ for $\varepsilon=+1$ and $-\varrho\,e^{i\theta_{\mathrm{pha}}}$ for $\varepsilon=-1$. This is the scalar limit of the Hamilton pairing: the root and the angle disappear, and only the modulus and the sign remain.

### What the Wall Changes

| Property | N-Regular sector | Degenerate stratum |
|---|---|---|
| modulus | $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}$ | the same |
| exponent | $\vec U\Theta$, $\vec U^2=-e_t$ | $\vec Q_{\mathrm{nil}}+i\pi(1-\varepsilon)/2$, $\vec Q_{\mathrm{nil}}^2=0$ |
| root | $\vec U=\vec Q/B$ | none |
| angle | $\Theta$ with $\sin\Theta=B/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ | none; replaced by the exact logarithm |
| exponent type | complex multiple of a root of $-e_t$ | nilpotent plus a central sign |
| uniqueness | unique up to the branch of $B$ | unique in the branch of the logarithm |
| survives the wall | the root diverges | the exponent is finite and exact |

The Hamilton pairing is therefore the one pairing of the three that does not survive the wall as a pairing. The quaternion pairing survives as a regrouping, and the Cartan pairing survives as the polar decomposition of the group of invertibles. The Hamilton pairing survives only after the root is replaced by the nilpotent direction, which is a different object.

## Worked Examples off the Wall

The examples are collected in the table, with the status of the pairing and the Hamilton data. The subsections give the computations.

| element | Hamilton | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $\Theta$ | $\vec U$ |
|---|---|---|---|---|
| $(1+i)e_t+\vec e_x+2\vec e_y$ | yes | $2.278724+0.438842i$ | $1.080835-0.378137i$ | $0.447214\,\vec e_x+0.894427\,\vec e_y$ |
| $1+\vec e_x+i\vec e_y$ | no | — | — | $B=0$ |
| $i\vec e_x+i\vec e_y$ | yes | $i\sqrt2$ | $\tfrac{\pi}{2}e_t$ | $0.707107(\vec e_x+\vec e_y)$ |
| $i$ | no | $i$ | — | $\vec Q=0$ |
| root of norm $-e_t$, $\theta_{\mathrm{bst}}=1.386294$ | yes | $i$ | $\tfrac{\pi}{2}e_t$ | $1.25\,\vec u_{\mathrm r}+0.75\,i\,\vec e_z$ |
| anti-Hermitian axes, $\theta_{\mathrm{rot}}=1.2$, $\theta_{\mathrm{bst}}=0.8$ | yes | $e_t$ | $0.551851+0.307926i$ | $0.636163-0.308495i$ in $\vec e_x$, $0.878459+0.191155i$ in $\vec e_y$, $-0.117212-0.241710i$ in $\vec e_z$ |

### The Generic Element

Take $\tilde{Q} = (1+i)e_t+\vec e_x+2\vec e_y$, the worked example of the companion article. Its complete polar decomposition is

$$
\varrho = 2.320595787, \quad \theta_{\mathrm{pha}} = 0.190253189, \quad \tilde U_{\mathrm b} = 1.072349609\,e_t - 0.173166789\,i\,\vec e_x - 0.346333577\,i\,\vec e_y, \quad \tilde u_{\mathrm r} = 0.470592172\,e_t+0.394599292\,\vec e_x+0.789198585\,\vec e_y .
$$

*The Hamilton regrouping.* The vector part is $\vec Q = \vec e_x+2\vec e_y$, so $\langle\vec Q,\vec Q\rangle_{\natural} = 5$ and $B = \sqrt{5} = 2.236067978$; the axis is $\vec U = (\vec e_x+2\vec e_y)/\sqrt{5} = 0.447213595\,\vec e_x+0.894427191\,\vec e_y$, which satisfies $\vec U^2 = -e_t$. The modulus is $\varrho\,e^{i\theta_{\mathrm{pha}}} = 2.278723854+0.438842117i$, and the complex angle is fixed by

$$
\cos\Theta = \frac{Q_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}} = 0.504639332+0.341657461i, \qquad \sin\Theta = \frac{\sqrt{5}}{\varrho\,e^{i\theta_{\mathrm{pha}}}} = 0.946188580-0.182219271i ,
$$

so that $\tilde{Q} = \varrho\,e^{i\theta_{\mathrm{pha}}}(\cos\Theta+\vec U\sin\Theta)$; the identity $\exp(\vec U\Theta) = \tilde U_{\mathrm b}\tilde u_{\mathrm r}$ then holds term by term, both sides being $\tilde{Q}/(\varrho\,e^{i\theta_{\mathrm{pha}}})$, and with it the equality of the Hamilton representation with the first pairing of the four factors.

*The two exponents.* The polar data also give the two exponents of the word,

$$
\mathcal H = i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b} = -0.169107833\,i\,\vec e_x-0.338215666\,i\,\vec e_y , \qquad \mathcal R = \frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r} = 0.483363900\,\vec e_x+0.966727800\,\vec e_y ,
$$

and here $\vec u_{\mathrm b} = -\vec u_{\mathrm r}$, so the word is aligned and the exponents add. Their sum is

$$
\mathcal H+\mathcal R = \bigl(0.483363900-0.169107833i\bigr)\vec e_x+\bigl(0.966727800-0.338215666i\bigr)\vec e_y ,
$$

the complex number $\frac{\theta_{\mathrm{rot}}}{2}-i\frac{\theta_{\mathrm{bst}}}{2} = 1.080834538-0.378136610i$ times the rotor axis, and it is exactly the Hamilton exponent: $\Theta\vec U = \mathcal H+\mathcal R$ to machine precision, with $\Theta = 1.080834538-0.378136610i$ and $\vec U = \vec u_{\mathrm r}$. The alignment here is an accident of the example, whose two axes were chosen collinear; the last example has the anti-Hermitian case.

### The Element with a Null Vector Part

Take $\tilde{Q} = 1+\vec e_x+i\vec e_y$. Then $\langle\tilde Q\rangle_{\natural} = 1$ but $\langle\vec Q,\vec Q\rangle_{\natural} = 1+i^2 = 0$, so $B=0$ and the Hamilton axis does not exist. The element lies in the Non-Radial case of *The Jordan Basis of a Non-Radial Biquaternion*, §*The Conditions inside the Non-Radial Strata*, where the vector part $N=\vec Q$ satisfies $N^2=0$: a single Jordan block, with no eigenvalue decomposition. The four-factor word exists, and with it the quaternion and Cartan pairings of the companion articles; only the Hamilton pairing is unavailable.

### The Element with a Vanishing Real Part

Take $\tilde{Q} = i\vec e_x+i\vec e_y$. Then $\langle\tilde Q\rangle_{\natural} = -2$ and $\langle\vec Q,\vec Q\rangle_{\natural} = -2$, so $B = i\sqrt2$ and the Hamilton axis exists, $\vec U = (\vec e_x+\vec e_y)/\sqrt2$, with $\varrho\,e^{i\theta_{\mathrm{pha}}} = i\sqrt2$, $\cos\Theta = 0$ and $\sin\Theta = 1$:

$$
\tilde Q = i\sqrt2\,\exp\Bigl(\vec U\frac{\pi}{2}\Bigr).
$$

The real quaternion part vanishes, $\tilde q_r = 0$, so the quaternion construction fails on the same element, while the Cartan pairing reads $\tilde H = \sqrt2\,e_t$ with second factor $i\vec U$. The example exhibits the Hamilton domain against the quaternion one.

### The Scalar Imaginary

Take $\tilde{Q} = i$. Then $\langle\tilde Q\rangle_{\natural} = -1$ and $\vec Q=0$, so $B=0$: the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=i$ exists but the axis and the angle do not, and the Hamilton representation is unavailable. The polar word is $i = 1\cdot\exp(i\pi/2)\cdot e_t\cdot e_t$. The element is the scalar vertex of *The Eigenbasis of a Radial Biquaternion*, §*The Boundary*. The Cartan pairing reads $i=e_t\cdot i$; the quaternion construction also fails, since $\tilde q_r=0$.

### An Element at a Root of One

Take the rotor axis $\vec u_{\mathrm r} = (\vec e_x+\vec e_y)/\sqrt2$ and a boost axis orthogonal to it, $\vec u_{\mathrm b} = (\vec e_x-\vec e_y)/\sqrt2$, with the rapidity fixed by $\cosh\tfrac{\theta_{\mathrm{bst}}}{2} = \tfrac{5}{4}$ and $\sinh\tfrac{\theta_{\mathrm{bst}}}{2} = \tfrac{3}{4}$. The two axes multiply to the third pure direction, $\vec u_{\mathrm b}\vec u_{\mathrm r} = \vec e_z$, and the root is

$$
\tilde{Ζ} = i\cosh\tfrac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm r}-\sinh\tfrac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b}\vec u_{\mathrm r} = 0.883883476\,i\,\vec e_x+0.883883476\,i\,\vec e_y-0.75\,\vec e_z , \qquad \tilde{Ζ}^2 = e_t , \qquad \langle\tilde{Ζ}\rangle_{\natural} = -e_t .
$$

Its halving idempotent and the product of the last two factors of the word are

$$
\tilde\Pi_{\mathrm{id},--} = \tfrac12(e_t-\tilde{Ζ}) = 0.5\,e_t-0.441941738\,i\,\vec e_x-0.441941738\,i\,\vec e_y+0.375\,\vec e_z , \qquad -i\tilde{Ζ} = \tilde U_{\mathrm b}\tilde u_{\mathrm r} = \tfrac{5}{4}\vec u_{\mathrm r}+i\tfrac{3}{4}\,\vec e_z ,
$$

and the root is the single exponential of its halving idempotent, $\tilde{Ζ} = \exp(i\pi\tilde\Pi_{\mathrm{id},--})$. The element is Hermitian only at zero rapidity, where it reduces to $i\vec u_{\mathrm r}$.

*The two exponents and the bracket.* The exponents of the word are

$$
\mathcal H = i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b} = 0.490129072\,i\,\vec e_x-0.490129072\,i\,\vec e_y , \qquad \mathcal R = \frac{\pi}{2}\vec u_{\mathrm r} = 1.110720735\,\vec e_x+1.110720735\,\vec e_y ,
$$

with $\theta_{\mathrm{bst}} = 1.386294361$, and their bracket is $[\mathcal H,\mathcal R] = i\frac{\pi\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\vec u_{\mathrm r} = 2.177586090\,i\,\vec e_z$, of length $2.177586090$. The two axes are orthogonal, so the root is not aligned and the exponents do not add. The Hamilton data of the root show the gap: its complex angle is the real quarter turn $\Theta = \frac{\pi}{2}$, and $\Theta\vec U$ differs from $\mathcal H+\mathcal R$ by $1.178097$ in the largest coefficient, against $1.088793$ for half the bracket, the leading term of the Baker–Campbell–Hausdorff series.

### An Element with Anti-Hermitian Axes

Take the rotor axis $\vec u_{\mathrm r} = (\vec e_x+\vec e_y)/\sqrt2$, the boost axis $\vec u_{\mathrm b} = \vec e_y$, the rotation angle $\theta_{\mathrm{rot}} = 1.2$ and the rapidity $\theta_{\mathrm{bst}} = 0.8$. The two directions meet at $45$ degrees, so the word is neither aligned nor orthogonal, and the product of the two factors is

$$
\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \bigl(0.892247531-0.163998009i\bigr)e_t+0.431631682\,\vec e_x+\bigl(0.431631682+0.339008523i\bigr)\vec e_y-0.163998009\,i\,\vec e_z .
$$

The exponents and their bracket are

$$
\mathcal H = 0.4\,i\,\vec e_y , \qquad \mathcal R = 0.424264069\,\vec e_x+0.424264069\,\vec e_y , \qquad [\mathcal H,\mathcal R] = i\frac{\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}}{2}\bigl(\vec u_{\mathrm b}\times\vec u_{\mathrm r}\bigr) = -0.339411255\,i\,\vec e_z ,
$$

and the exponents do not add: the difference $\exp(\mathcal H+\mathcal R)-\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ has Euclidean norm $0.168866$ in the coefficients. The single exponential is nevertheless there, with the genuinely complex angle and the root of $-e_t$

$$
\Theta = 0.551850513+0.307926415i , \qquad \vec U = \bigl(0.636163468-0.308495063i\bigr)\vec e_x+\bigl(0.878459065+0.191155095i\bigr)\vec e_y-\bigl(0.117212379+0.241709650i\bigr)\vec e_z ,
$$

so that $\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \cos\Theta\,e_t+\sin\Theta\,\vec U$, and the exponent $\Theta\vec U$ is a complex multiple of a root of $-e_t$ whose difference from $\mathcal H+\mathcal R$ has $\vec e_z$-component $0.169760320$ in magnitude, against $0.169705627$ for half the bracket: away from the aligned line the leading Baker–Campbell–Hausdorff term accounts for the gap along the bracket.

## Summary

### Main Results

| item | result |
|---|---|
| domain | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$ |
| first factor | $\varrho\exp(i\theta_{\mathrm{pha}})=\sqrt{\langle\tilde Q\rangle_{\natural}}$, a complex scalar |
| second factor | $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\tilde Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ |
| equation | $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}(\cos\Theta+\vec U\sin\Theta)$, with $\vec U=\vec Q/B$ |
| uniqueness | the two branch choices $\varrho\,e^{i\theta_{\mathrm{pha}}}\mapsto-\varrho\,e^{i\theta_{\mathrm{pha}}}$ with $\Theta\mapsto\Theta+\pi$, and $B\mapsto-B$ with $\vec U\mapsto-\vec U$, $\Theta\mapsto-\Theta$; fixed by the branches, leaving $\Theta$ modulo $2\pi$ |
| complex conjugation | $\varrho\,e^{i\theta_{\mathrm{pha}}}$, $\Theta$ and $\vec U$ all conjugate |
| quaternion conjugation | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and $\Theta$ fixed, $\vec U\mapsto-\vec U$ |
| Hermitian conjugation | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and $\Theta$ conjugate, $\vec U\mapsto-\bar{\vec U}$ |
| degenerate limits | a non-scalar real quaternion gives the quaternion polar form; a complex scalar has no Hamilton representation |
| eigenbasis and spinors | in the eigenbasis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ the operator $L_{\tilde Q}$ is $\operatorname{diag}(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$; the two spinor spaces $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are the two columns of $\mathsf M_2^Q$ |
| classical case | the polar decomposition of the ordinary quaternions |

The Hamilton pairing groups the scale with the phase into the complex modulus $\varrho\exp(i\theta_{\mathrm{pha}})$ and the boost with the rotor into the unit factor $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$. Its modulus is the eigenvalue data of *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors*, and its second factor is the Lorentz transformation of the word. It is the only pairing whose modulus is central, and it is partial in both senses: the axis $\vec U=\vec Q/B$ needs the vector part non-null, although the four-factor grouping exists on the whole complement of the N-null cone.

The second half reads the same word at a root of one, $\tilde{Ζ}^2=e_t$. Apart from the central pair $\pm e_t$, the non-Hermitian roots are generated by two orthogonal unit pure quaternions and one rapidity, and the Hermitian roots $i\vec u_{\mathrm n}$ are the zero-rapidity case; every root has both a two-factor form and the single exponential $\tilde{Ζ}=\exp(i\pi\tilde\Pi_{\mathrm{id},--})$ of its halving idempotent.

### The Roots of One

| root | norm | form in the word | axes | $\mathcal H$ | $\mathcal R$ | commute? |
|---|---|---|---|---|---|---|
| $e_t$ | $e_t$ | central | none | $0$ | $0$ | yes |
| $-e_t$ | $e_t$ | central | arbitrary | $0$ | $\pi\vec u$ (any $\vec u$) | yes |
| $i\vec u_{\mathrm n}$ | $-e_t$ | $i\vec u_{\mathrm n}$ | boost trivial | $0$ | $\tfrac{\pi}{2}\vec u_{\mathrm n}$ | yes |
| non-Hermitian | $-e_t$ | $i\tilde U_{\mathrm b}\,\vec u_{\mathrm r}$ | $\vec u_{\mathrm b}\perp\vec u_{\mathrm r}$ | $i\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ | $\tfrac{\pi}{2}\vec u_{\mathrm r}$ | no |

The two exponents of the word, the Hermitian $\mathcal H=i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ and the real pure $\mathcal R=\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$, add exactly on the aligned words, where the two axes are parallel or one factor is central. Elsewhere the sum is corrected by the Baker–Campbell–Hausdorff series, whose leading term is half the bracket $[\mathcal H,\mathcal R]=i\frac{\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}}{2}(\vec u_{\mathrm b}\times\vec u_{\mathrm r})$. The product is nevertheless a single exponential on the whole domain, with the complex multiple $\Theta\vec U$ of a root of $-e_t$ as its exponent. At the wall the root is gone and the single exponential survives as $\exp(\vec Q_{\mathrm{nil}})$, a nilpotent whose square vanishes.

### At the Wall

| Item | Value |
|---|---|
| N-regular form | $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$ |
| degenerate form | $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec Q_{\mathrm{nil}}+i\pi(1-\varepsilon)/2)$ |
| exponent | nilpotent $\vec Q_{\mathrm{nil}}$ plus central $0$ or $i\pi$ |
| modulus | $\varrho\,e^{i\theta_{\mathrm{pha}}}$, the complex square root of $N$ |
| sign | $\varepsilon=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})=\pm1$ |
| root | does not exist at $B=0$ |
| limit | $\vec U\Theta\to\vec Q_{\mathrm{nil}}$ for $\varepsilon=+1$; diverges for $\varepsilon=-1$ |
| exactness | $\exp(\vec Q_{\mathrm{nil}})=e_t+\vec Q_{\mathrm{nil}}$ |

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Q} = \varrho \exp(i\theta_{\mathrm{pha}})\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the complete polar decomposition, four factors |
| $\varrho$, $\exp(i\theta_{\mathrm{pha}})$, $\tilde U_{\mathrm b}$, $\tilde u_{\mathrm r}$ | scale, central phase, Hermitian positive boost, unit real rotor |
| $\tilde{Q} = \varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\vec U\Theta)$ | the Hamilton representation, the root pairing |
| $\tilde U_{\mathrm{lor}} = \tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the second factor, the Lorentz rotor |
| $\varrho\exp(i\theta_{\mathrm{pha}}) = \sqrt{\langle\tilde Q\rangle_{\natural}}$ | the Hamilton modulus, the complex modulus of the polar decomposition |
| $\vec U = \vec Q/B$ | the Hamilton axis, the root of $-1$ parallel to the vector part |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication by $\tilde Q$ on $\mathbb{B}$; $L_{\tilde Q}$ is diagonal in the eigenbasis, $R_{\tilde Q}$ has the left ideals $S_\pm$ as eigenspaces |
| $\vec{Ζ} = -i\vec U$ | the pure root of $+1$ attached to the axis |
| $\lambda_\pm = Q_t\pm iB = \varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ | the eigenvalues, the coefficients of the eigenvalue decomposition |
| $\tilde\Pi_{\mathrm{id},++} = \frac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--} = \frac12(e_t-\vec{Ζ})$ | the eigenprojections, primitive orthogonal idempotents |
| $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ | the nilpotents of the eigenbasis, normalised by $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the two spinor spaces, the Peirce carriers (minimal left ideals here), the two columns of $\mathsf M_2^Q$ |
| $\mathsf M_2^Q$ | the matrix model in the eigenbasis, with $\mathsf M_2^Q(\tilde Q)=\operatorname{diag}(\lambda_+,\lambda_-)$ |
| $\Theta$ | the complex angle of the single exponential; it is $\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2}$ on aligned words and does not separate in general |
| $\vec Q = Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ | the vector part of $\tilde{Q}$ |
| $\langle\vec Q,\vec Q\rangle_{\natural} = Q_x^2+Q_y^2+Q_z^2$ | the quaternionic bilinear square of the vector part |
| $B = \sqrt{\langle\vec Q,\vec Q\rangle_{\natural}}$ | the length of the vector part, in the branch that fixes the axis |
| $\tilde q_r$, $\tilde q_i$ | the real and imaginary quaternion parts of $\tilde{Q}$ |
| $\tilde q=\varrho\tilde u_{\mathrm r}$, $\tilde{Ξ}$ | the quaternion modulus and the quaternion angle of the companion pairing |
| $Q_\mu = q_\mu+iq'_\mu$ | the four complex coefficients of $\tilde{Q}$, split into their real and imaginary parts |
| $Ζ_\mu = \zeta_\mu+i\zeta'_\mu$ | the four complex coefficients of a root of one $\tilde{Ζ}$ |
| $\exp(\tilde{Q})$ | the exponential; its Hamilton data $\exp(Q_t)$ and $B$ are generally not those of $\tilde{Q}$ |
| $\tilde{Ζ}$ | a root of one, $\tilde{Ζ}^2 = e_t$; the pure root attached to the Hamilton axis is $\vec{Ζ}=-i\vec U$ |
| $\tilde\Pi_{\mathrm{id},--} = \tfrac12(e_t-\tilde{Ζ})$ | the halving idempotent of a root of one, whose exponential is the root |
| $-i\tilde{Ζ} = \tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the product of the last two factors of the polar word, read from a root of norm $-e_t$ |
| $\mathcal H = i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ | the exponent of the boost, Hermitian, in $\mathbb{B}_{\Psi}$, the real $\frac{\theta_{\mathrm{bst}}}{2}$ times the Hermitian root $i\vec u_{\mathrm b}$ of $+e_t$ |
| $\mathcal R = \frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | the exponent of the rotor, real pure, in $\mathbb{B}_{\Phi}\cap\mathbb{B}_{V}$, the real $\frac{\theta_{\mathrm{rot}}}{2}$ times the root $\vec u_{\mathrm r}$ of $-e_t$ |
| $[\mathcal H,\mathcal R] = i\frac{\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}}{2}(\vec u_{\mathrm b}\times\vec u_{\mathrm r})$ | the bracket of the two exponents, vanishing exactly on the aligned words |
| $\Theta\vec U$ | the exponent of the single exponential, a complex multiple of a root of $-e_t$; it equals $\mathcal H+\mathcal R$ exactly on the aligned words, and otherwise differs from the sum by the Baker–Campbell–Hausdorff series |
| $\vec u_{\mathrm b} = \epsilon\vec u_{\mathrm r} = \epsilon\vec u$ | the aligned case, in which $\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \exp\bigl((\frac{\theta_{\mathrm{rot}}}{2}+\epsilon i\frac{\theta_{\mathrm{bst}}}{2})\vec u\bigr)$ |
| $\vec u_{\mathrm b}$, $\vec u_{\mathrm r}$ | the boost and rotor axes, unit pure real quaternions |
| $\theta_{\mathrm{bst}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm n}$ | rapidity, rotation angle, and axis of a Hermitian root of one |
| $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ | the Hermitian and the anti-Hermitian subspaces of $\mathbb{B}$ |
| $\mathrm{Sp}(1)$, $\mathbb{B}_{H}$, $\mathcal{A}$ | the unit real quaternions, the real quaternion subspace, the unit pure real quaternions |
| ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}$ | quaternion, coefficientwise and Hermitian conjugation |

## Further Reading

- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html), §*The Eigenvalues* and §*The Eigenprojectors*, for the eigenvalues $\lambda_\pm=Q_t\pm iB$, the pure unit element $\vec U=\vec Q/B$ and the eigenprojections $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$.
- [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html), §*The Eigenbasis, the Nilpotents, and the Peirce Corners*, for the eigenbasis with its nilpotents, and the two spinor spaces, on which the Hamilton parameters and the diagonal action are read.
- [Relations between the Complete Polar Decomposition and Eigenbasis of an N-Regular Biquaternion](relations-between-the-complete-polar-decomposition-and-eigenbasis-of-an-n-regular-biquaternion.html), for the unit factor $\tilde U=\tilde Q/(\varrho\exp(i\theta_{\mathrm{pha}}))$, its eigenvalues $\exp(\pm i\Theta)$ and the eigenprojections it shares with $\tilde Q$.
- [Biquaternion Elementary Functions](biquaternion-elementary-functions.html), for the exponential, the logarithm and the powers, which fix the Hamilton parameters and carry their multivaluedness.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the four exponentials, the existence and uniqueness of the word, and the logarithms that fix the branches.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the four factors, the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}} = \sqrt{\langle\tilde Q\rangle_{\natural}}$, the domain, and the degenerate cases against which the roots of the second half are read; §*The Algorithm* of that article, for the procedure in the coordinates of the element, the five steps, the factors and the exponents with their positions; and §*The Order of the Factors* of that article, for the exponents $i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ and $\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ of the two non-central factors and for the failing sum rule; §*The Single Exponential* above is the sharpened form, where the product is nevertheless a single exponential with a complex angle.
- [The Quaternion Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion](the-quaternion-pairing-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the quaternion grouping, the other partial pairing, and the comparison of the two domains.
- [The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion](the-cartan-hermitian-pairing-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the third grouping, $\tilde{Q} = HU$, which is not partial and has the full domain.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the classification of the roots of one and the halving map to the idempotents.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html) and [Hermitian Idempotents and the Peirce Decomposition](hermitian-idempotents-and-the-peirce-decomposition.html), for the Peirce pieces into which a root of one splits the algebra through its halving idempotents.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the coordinate systems $Q_\mu = q_\mu+iq'_\mu$ used to read the coordinates of a root.
- [Modulus–Unit Polar Decomposition of Quaternions](modulus-unit-polar-decomposition-of-quaternions.html), for the quaternion polar form that the Hamilton representation generalises on the real quaternions.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the N-null cone on which the pairing fails.
