# __The Quaternion Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion__

## Introduction

Throughout this article $\tilde Q$ lies in the N-Regular stratum, so $N\neq0$. In the potency vocabulary the two sectors it uses are the apotent one, $\Sigma_{11}$, and the scaled unipotent one, $\Sigma_{10}$, the two on which the element is invertible. Off the wall, $B^2\neq0$, the element lies in $\Sigma_{11}$ and the eigenbasis is available; on the wall, $B^2=0$, it lies in $\Sigma_{10}$ and a Jordan chain replaces the eigenbasis. The body of the article reads the pairing off the wall, and §*On the Wall* carries the same regrouping to $\Sigma_{10}$.

Every element of $\Sigma_{11}$ carries the complete polar decomposition, the ordered product of a positive real scale, a central phase and two unit factors,

$$
\tilde{Q} = \varrho\,\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}
= \varrho\,\exp(i\theta_{\mathrm{pha}})\,\exp\Bigl(i\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr)\,\exp\Bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr) .
$$

The four factors, algebraic and exponential, are those of *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Four Factors*: the scale $\varrho>0$, the central phase $\exp(i\theta_{\mathrm{pha}})$ with $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$, the Hermitian positive boost $\tilde U_{\mathrm b}$ of rapidity $\theta_{\mathrm{bst}}\ge0$ and the unit real rotor $\tilde u_{\mathrm r}$ of angle $\theta_{\mathrm{rot}}\in[0,2\pi]$. They are unique, so they can be grouped in pairs in exactly three ways. This article reads the grouping that puts the scale with the rotor.

**The quaternion pairing** is the grouping that joins the scale to the rotor and the phase to the boost, and writes the element with a real quaternion modulus $\tilde q$ and a real quaternion angle $\tilde\Theta$:

$$
\tilde{Q} = \tilde q\,\exp(i\tilde\Theta), \qquad \tilde q = \varrho\,\tilde u_{\mathrm r}, \qquad \exp(i\tilde\Theta) = \exp(i\theta_{\mathrm{pha}})\,\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r} .
$$

The fourth factor of the word, the rotor $\tilde u_{\mathrm r}$, is moved to the left, past the central phase, next to the scale, and the boost is conjugated by it so that the two non-central factors can stand together on the right as one exponential. The modulus $\tilde q = \varrho\tilde u_{\mathrm r}$ is a real quaternion, and the angle is the real quaternion $\tilde\Theta = \theta_{\mathrm{pha}}+\theta_{\mathrm b}\vec u_{\mathrm b}'$, with $\theta_{\mathrm b} = \theta_{\mathrm{bst}}/2$ half the rapidity and $\vec u_{\mathrm b}' = \tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\tilde u_{\mathrm r}$ the boost axis rotated by the rotor. The element is thus determined by the two real quaternions $\tilde q$ and $\tilde\Theta$. The split itself is made by the real quaternion part $\tilde q_r$ of the element, which the construction has to invert. The pairing is not named for the complex numbers. Its only complex object is the central phase, and $\mathbb{C}$ has a polar decomposition of its own in *Modulus–Unit Polar Decomposition of Complex Numbers*; the older name *complex representation* invited a confusion that the name here avoids. One reading of the first factor is worth stating at the outset: written $\tilde q = \varrho\tilde u_{\mathrm r}$, the modulus $\tilde q$ is the polar decomposition of an ordinary quaternion in the sense of *Modulus–Unit Polar Decomposition of Quaternions*, with the same two factors and the same symbols. The pairing therefore carries the polar word of the quaternion algebra as its first factor, and only the second factor leaves that algebra.

The pairing is **partial**: its modulus is a composite object, the product of the scale and the rotor, and the pairing as constructed is available only where that object can be read from the parts of the element. The other partial pairing, the Hamilton one, groups the scale with the phase and the boost with the rotor; the third grouping, in which the scale joins the boost and the phase joins the rotor, is not partial and is *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*.

**The approach.** The article follows the skeleton shared by the three pairing articles: the results imported, the pairing and its two factors, existence and domain, the comparison of the three bracketings, the three conjugations, the degenerate limits, and the worked examples. Each result is collected in a table, and each imported proof is cited rather than repeated. The four factors are taken from *The Complete Polar Decomposition of an N-Regular Biquaternion* and *The Complete Polar Decomposition of an N-Regular Biquaternion*; the only proof of the article is the identity that ties the construction to the polar modulus. No physics is invoked.

**The result.** Writing $\tilde Q=\tilde q_r+i\tilde q_i$ with real quaternion parts, the element is the product $\tilde q\exp(i\tilde\Theta)$ of the quaternion modulus and the quaternion angle. The factorisation is a regrouping of the polar word on $\langle\tilde Q\rangle_{\natural}\neq0$; when $\tilde q_r$ is invertible, the factors are $\tilde q=\tilde q_r(\cos\tilde\Theta)^{-1}$ and $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$. The pairing is collected in the table.

| item | the quaternion pairing |
|---|---|
| grouping | the scale with the rotor, the phase with the boost |
| first factor | $\tilde q=\varrho\tilde u_{\mathrm r}$, a real quaternion, the polar modulus of $\mathbb{H}$ |
| second factor | $\exp(i\tilde\Theta)=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$, the exponential of a real quaternion |
| equation | $\tilde Q=\tilde q\exp(i\tilde\Theta)$ |
| construction | $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$, $\tilde q=\tilde q_r(\cos\tilde\Theta)^{-1}$ |
| domain | $\langle\tilde Q\rangle_{\natural}\neq0$ for the factorisation, and $\tilde q_r\neq0$ as well for the construction |
| classical limit | the polar decomposition of the ordinary quaternions |
| position among the three | the only pairing whose first factor is a real quaternion and whose second exponent is a real quaternion |

## The Results Used

The article takes the following results as established and does not prove them again.

| result | established in | used here for |
|---|---|---|
| the four factors, their ranges and their order | *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Four Factors* | the word $\tilde Q=\varrho\exp(i\theta_{\mathrm{pha}})\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ that is bracketed |
| existence and uniqueness of the word on $\langle\tilde Q\rangle_{\natural}\neq0$ | *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*Existence and Uniqueness* | the factorisation $\tilde Q=\tilde q\exp(i\tilde\Theta)$ and its domain |
| the polar decomposition of the ordinary quaternions | *Modulus–Unit Polar Decomposition of Quaternions*, §*The Two Factors* | the first factor $\tilde q=\varrho\tilde u_{\mathrm r}$ |
| the eigenvalues and the axis | *The Spectrum of a Biquaternion*, §*The Spectral Criterion* | the Hamilton row of the comparison |
| the exponential and the logarithm | *Biquaternion Elementary Functions*, §*The Exponential* and §*The Logarithm* | the second factor $\exp(i\tilde\Theta)$ |

The key identity proved here is that of the construction with the polar modulus, $\tilde q=\tilde q_r(\cos\tilde\Theta)^{-1}$; it is proved in §*The Construction From the Parts*.

## The Pairing

### The Definition

The quaternion pairing is the pairing of the scale with the rotor against the phase with the boost:

$$
\tilde{Q} = \tilde q\,\exp(i\tilde\Theta), \qquad \tilde q = \varrho\,\tilde u_{\mathrm r}, \qquad \exp(i\tilde\Theta) = \exp(i\theta_{\mathrm{pha}})\,\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r} .
$$

The modulus is a real quaternion, of norm $\langle\tilde q\rangle_{\natural} = \varrho^2$, and the exponential is central in its phase but not in its boost: the boost has been conjugated by the rotor, so that it can stand to the right of the modulus in the canonical order. Writing the conjugated boost as

$$
\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r} = \cosh\theta_{\mathrm b}\,e_t + i\sinh\theta_{\mathrm b}\,\vec u_{\mathrm b}', \qquad \theta_{\mathrm b} = \frac{\theta_{\mathrm{bst}}}{2},
$$

with $\theta_{\mathrm{bst}}$ the rapidity of $\tilde U_{\mathrm b}$ and $\vec u_{\mathrm b}'$ its axis rotated by the rotor, the exponent is

$$
\boxed{\; \tilde\Theta = \theta_{\mathrm{pha}} + \theta_{\mathrm b}\,\vec u_{\mathrm b}' \;},
$$

a real quaternion with scalar part $\theta_{\mathrm{pha}}$ and pure quaternion part $\theta_{\mathrm b}\vec u_{\mathrm b}'$. This is the arrangement in which the pairing is stated: its $\tilde\Theta$ has a scalar part and a pure part, and the two travel together.

### The Statement

The pairing is stated as follows. Write $\tilde{Q} = \tilde q_r + i\tilde q_i$ with $\tilde q_r,\tilde q_i\in\mathbb{H}$ the real and imaginary quaternion parts, suppose $\tilde q_r \neq 0$, put $\tan\tilde\Theta = \tilde q_r^{-1}\tilde q_i$ and $\tilde q = \tilde q_r(\cos\tilde\Theta)^{-1}$. Then $\tilde{Q} = \tilde q\exp(i\tilde\Theta)$ with $\tilde q$ and $\tilde\Theta$ real quaternions. The verification is the computation $\tilde q\exp(i\tilde\Theta) = \tilde q_r(\cos\tilde\Theta)^{-1}(\cos\tilde\Theta+i\sin\tilde\Theta) = \tilde q_r + i\tilde q_r\tan\tilde\Theta = \tilde q_r+i\tilde q_i$, in which the two trigonometric factors commute because they are functions of the single quaternion $\tilde\Theta$.

### The Construction From the Parts

The modulus $\tilde q = \varrho\tilde u_{\mathrm r}$ of the pairing is exactly the modulus $\tilde q_r(\cos\tilde\Theta)^{-1}$ of the construction from the element's parts. The identity is not a coincidence of two constructions; it follows from the polar decomposition. Since $\tilde q = \varrho\tilde u_{\mathrm r}$ is a real quaternion and $\exp(i\tilde\Theta)$ is the exponential of $i$ times a real quaternion, the real quaternion part of $\tilde{Q} = \tilde q\exp(i\tilde\Theta)$ is

$$
\tilde q_r = \tilde q\,\frac{\exp(i\tilde\Theta)+\exp(-i\tilde\Theta)}{2} = \tilde q\cos\tilde\Theta ,
$$

because the complex conjugation of $\exp(i\tilde\Theta)$ is $\exp(-i\tilde\Theta)$ and the modulus $\tilde q = \varrho\tilde u_{\mathrm r}$ is fixed by it. Hence $\tilde q = \tilde q_r(\cos\tilde\Theta)^{-1}$, which is the construction formula. The identity is therefore the equality of the modulus of the pairing with the modulus of the construction, not an agreement of two independent constructions.

## The First Factor: The Quaternion Modulus

The factor is the modulus of the ordinary quaternion, and its data are these.

| aspect | value |
|---|---|
| formula | $\tilde q=\varrho\tilde u_{\mathrm r}$ |
| kind | real quaternion, the modulus of the polar form of $\mathbb{H}$ |
| norm | $\langle\tilde q\rangle_{\natural}=\varrho^{2}>0$ |
| conjugation | $\bar{\tilde q}=\tilde q$ and $\tilde q^{\natural}=\tilde q^{*}=\varrho\tilde u_{\mathrm r}^{\natural}$ |
| role | the first factor; the element itself when the second factor is trivial |

### The Two-Factor Word of the Ordinary Quaternions

The modulus $\tilde q=\varrho\tilde u_{\mathrm r}$ is not a new object. Read inside the ordinary quaternions $\mathbb{H}$, it is exactly the polar decomposition $\tilde q=\varrho\tilde u_{\mathrm r}$ of *Modulus–Unit Polar Decomposition of Quaternions*, §*The Two Factors*: the same positive real $\varrho$ and the same unit factor $\tilde u_{\mathrm r}\in\mathrm{Sp}(1)$. The quaternion pairing therefore reads

$$
\tilde Q=\bigl(\varrho\,\tilde u_{\mathrm r}\bigr)\exp(i\tilde\Theta),
$$

the polar form of an ordinary quaternion followed by the exponential of a real quaternion; only the second factor leaves $\mathbb{H}$.

The companion articles give the unit factor two forms, and the pairing inherits both. The formulas are those of *Polar Decomposition of Quaternions*, §*The Two Factors* and §*The Rotor Part*, and are reproduced only to name the objects.

| form | formula | data | article |
|---|---|---|---|
| two-factor | $\tilde q=\varrho\tilde u_{\mathrm r}$ | $\varrho=\sqrt{\langle\tilde q\rangle_{\natural}}>0$, $\tilde u_{\mathrm r}\in\mathrm{Sp}(1)$ | *Modulus–Unit Polar Decomposition of Quaternions* |
| exponential | $\tilde q=\exp(\ln \varrho)\exp\bigl(\mu\tfrac{\theta}{2}\bigr)$ | $\mu=\operatorname{Vect}\tilde u_{\mathrm r}/\lvert\operatorname{Vect}\tilde u_{\mathrm r}\rvert$, $\theta=2\arccos(\operatorname{Sc}\tilde u_{\mathrm r})$ | *Polar Decomposition of Quaternions* |

The nested word has the properties that the second factor lacks. Its two factors are a positive real and a unit element, so the decomposition is unique and needs no construction and no choice of branch. It is fixed by complex conjugation, $\bar{\tilde q}=\tilde q$. And it is closed under the other two conjugations in the same shape, $\tilde q^{\natural}=\varrho\tilde u_{\mathrm r}^{\natural}$ and $\tilde q^{*}=\varrho\tilde u_{\mathrm r}^{\natural}$, again the polar decomposition of an ordinary quaternion with the same modulus $\varrho$ and the conjugated unit factor.

The correspondence is a correspondence of objects, not of names: the modulus of the pairing is the ordinary quaternion written in the two-factor form, while the Hamilton modulus is the complex scalar $\varrho\exp(i\theta_{\mathrm{pha}})$, an object of the centre. This is one of the two senses, independent of domain, in which the two named pairings are complementary; the other is recorded in §*Behaviour Under the Three Conjugations*.

## The Second Factor: The Exponential

The second factor is the exponential of a real quaternion,

$$
\exp(i\tilde\Theta) = \exp(i\theta_{\mathrm{pha}})\,\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r},
\qquad \tilde\Theta = \theta_{\mathrm{pha}}+\theta_{\mathrm b}\vec u_{\mathrm b}' ,
$$

with $\theta_{\mathrm b}=\theta_{\mathrm{bst}}/2$ and $\vec u_{\mathrm b}'=\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\tilde u_{\mathrm r}$. It is not central and not real in general: its scalar part is $\exp(i\theta_{\mathrm{pha}})\cosh\theta_{\mathrm b}$ and its vector part $\exp(i\theta_{\mathrm{pha}})\,i\sinh\theta_{\mathrm b}\,\vec u_{\mathrm b}'$. It is nevertheless the element divided on the left by the modulus,

$$
\boxed{\; \exp(i\tilde\Theta)=\tilde q^{-1}\tilde Q \;},
$$

because $\tilde q=\varrho\tilde u_{\mathrm r}$ is invertible. The modulus carries the scale, $\langle\tilde q\rangle_{\natural}=\varrho^{2}$, and the second factor the phase and the rotor-conjugated boost, $\langle\exp(i\tilde\Theta)\rangle_{\natural}=\exp(2i\theta_{\mathrm{pha}})$; the product is the norm of the element.

| aspect | value |
|---|---|
| formula | $\exp(i\tilde\Theta)=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\tilde q^{-1}\tilde Q$ |
| exponent | $\tilde\Theta=\theta_{\mathrm{pha}}+\theta_{\mathrm b}\vec u_{\mathrm b}'$, a real quaternion |
| kind | complex coefficients, neither central nor real in general |
| norm | $\langle\exp(i\tilde\Theta)\rangle_{\natural}=\exp(2i\theta_{\mathrm{pha}})$ |
| role | the second factor, the phase and the rotor-conjugated boost |

The exponential and the logarithm of a biquaternion are those of *Biquaternion Elementary Functions*, §*The Exponential* and §*The Logarithm*. The logarithm of the second factor is $i\tilde\Theta$ up to the kernel of the exponential; the article uses that result and does not compute the kernel.

## Existence, Uniqueness and the Domain

### The Theorem

**Theorem (the quaternion pairing).** Let $\tilde Q\in\mathbb{B}$ with $\langle\tilde Q\rangle_{\natural}\neq0$. Then $\tilde Q=\tilde q\exp(i\tilde\Theta)$, with $\tilde q=\varrho\tilde u_{\mathrm r}$ a real quaternion and $\tilde\Theta$ a real quaternion, as a regrouping of the polar word. If in addition $\tilde q_r\neq0$, the factors are $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$ and $\tilde q=\tilde q_r(\cos\tilde\Theta)^{-1}$.

The factorisation $\tilde Q=(\varrho\tilde u_{\mathrm r})\exp(i\tilde\Theta)$ exists whenever the four-factor word exists, that is, whenever $\langle\tilde Q\rangle_{\natural}\neq0$: it is a regrouping of unique factors, so it inherits their existence and their uniqueness. The construction from the parts is a separate statement, with a smaller domain. The two are separated below.

### Uniqueness and the Branch

The factorisation is unique because the four factors are: the two factors $\tilde q=\varrho\tilde u_{\mathrm r}$ and $\exp(i\tilde\Theta)$ are the scale-times-rotor and the phase-times-boost of a unique word, so their product is determined by the element. The construction is determined only up to $(\tilde q,\tilde\Theta)\mapsto(-\tilde q,\tilde\Theta+\pi)$, the branch ambiguity of the tangent, since $\exp(i(\tilde\Theta+\pi))=-\exp(i\tilde\Theta)$ and the two signs cancel. The sign of $\tilde q$ is fixed by the polar word: $\tilde q=\varrho\tilde u_{\mathrm r}$ with $\varrho>0$, so the representative is the one whose norm is the positive scale $\varrho$.

### The Domain

The construction from the element's parts needs $\tilde q_r^{-1}$, so it is available where the real quaternion part is invertible,

$$
\{\tilde{Q} : \tilde q_r\neq0\} ,
$$

the condition $\tilde q_r\neq0$ being equivalent to invertibility because $\mathbb{H}$ is a division algebra.

This condition is necessary but not sufficient. The construction needs both $\langle\tilde Q\rangle_{\natural}\neq0$ and $\tilde q_r\neq0$, and its domain is their intersection. The two conditions are independent. The element $i\vec e_x+i\vec e_y$ has $\langle\tilde Q\rangle_{\natural} = -2$ and $\tilde q_r=0$: the factorisation exists and the construction fails. The element $e_t+i\vec e_x$ has $\tilde q_r=e_t$ and $\langle\tilde Q\rangle_{\natural}=1+i^{2}=0$: the construction has $\tilde q_r$ to divide by and the factorisation does not exist.

On the domain of the word, however, $\tilde q_r\neq0$ is also sufficient. The tangent of a real quaternion $a+b\vec u$ is $(\tan a+\tanh b\,\vec u)/(1-\tan a\tanh b\,\vec u)$, so its image omits exactly the pure unit quaternions: the equation $\tan\tilde\Theta=T$ has a real solution unless $T^{2}=-e_t$. When it fails, $\tilde q_i=\tilde q_rT$ and
$$
\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\tilde q_r\,(e_t+iT)(e_t-iT)\,\tilde q_r^{\natural}=\tilde q_r\,(e_t+T^{2})\,\tilde q_r^{\natural}=0 .
$$
That failure is therefore on the N-null cone and nowhere else. Off the cone the tangent has a real solution, and the construction produces $\tilde q$ and $\tilde\Theta$ with $\tilde Q=\tilde q\exp(i\tilde\Theta)$. Taking norms and writing $\theta_{\mathrm{pha}}=\operatorname{Sc}\tilde\Theta$ gives $\langle\tilde Q\rangle_{\natural}=\langle\tilde q\rangle_{\natural}\exp(2i\theta_{\mathrm{pha}})=\varrho^{2}\exp(2i\theta_{\mathrm{pha}})\neq0$, since $\tilde q$ is a nonzero real quaternion. The condition $\tilde q_r\neq0$ is therefore exactly the extra condition on the word's domain, and the set $\{\tilde q_r\neq0\}$ is not contained in the word's domain.

The Hamilton domain and the quaternion construction domain are not nested either: $1+\vec e_x+i\vec e_y$ has $\tilde q_r = 1+\vec e_x \neq 0$ but no Hamilton axis, and $i\vec e_x+i\vec e_y$ has a Hamilton axis but no quaternion construction.

### The Factorisation and the Construction

The factorisation and the construction are therefore different statements. The factorisation is the regrouping of the four factors and exists on the whole complement of the N-null cone; the construction is the formula $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$ and needs the word to exist and $\tilde q_r$ invertible. On $i\vec e_x+i\vec e_y$ the factorisation is explicit,

$$
\boxed{\; i\vec e_x+i\vec e_y = \left(\vec e_x+\vec e_y\right)\,\exp\!\left(i\frac{\pi}{2}\right) \;},
$$

with modulus $\vec e_x+\vec e_y$, a real quaternion, and exponent $\pi/2$, real, while the construction has no $\tilde q_r$ to invert.

## The Three Pairings

### The Three Bracketings

The four factors can be bracketed in exactly three ways, and each bracketing is a pairing. The table records the two factors and the norm each carries; the domains are the subject of the next subsection.

| pairing | first factor | second factor | norm of the first factor | norm of the second factor |
|---|---|---|---|---|
| Hamilton | $\varrho\exp(i\theta_{\mathrm{pha}})$, complex scalar | $\exp(\vec U\Theta)=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | $e_t$ |
| quaternion | $\tilde q=\varrho\tilde u_{\mathrm r}$, real quaternion | $\exp(i\tilde\Theta)=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\varrho^{2}$ | $\exp(2i\theta_{\mathrm{pha}})$ |
| Cartan | $\tilde H=\varrho\tilde U_{\mathrm b}$, Hermitian positive | $\tilde U=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}$, $*$-unitary | $\varrho^{2}$ | $\exp(2i\theta_{\mathrm{pha}})$ |

The three rows split the same norm $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=\varrho^{2}\exp(2i\theta_{\mathrm{pha}})$ in three ways. The Hamilton row puts the whole norm in a central first factor and leaves a unit second factor. The quaternion and Cartan rows put the scale in the first factor and the phase in the second; they differ in the kind of the first factor, a real quaternion in one and a Hermitian positive element in the other. The three moduli are therefore a complex scalar, a real quaternion and a Hermitian positive element, and the four-factor word is the reference in which the scale stands alone.

### The Domains and the Witnesses

Five elements separate the cases. The Hamilton axis needs $B^{2}=\langle\vec Q,\vec Q\rangle_{\natural}\neq0$, the quaternion construction needs $\langle\tilde Q\rangle_{\natural}\neq0$ and $\tilde q_r\neq0$, and the Cartan pairing needs only $\langle\tilde Q\rangle_{\natural}\neq0$.

| element | $\langle\tilde Q\rangle_{\natural}$ | $\langle\vec Q,\vec Q\rangle_{\natural}$ | $\tilde q_r$ | Hamilton | quaternion construction | Cartan |
|---|---|---|---|---|---|---|
| $(1+i)e_t+\vec e_x+2\vec e_y$ | $5+2i$ | $5$ | $e_t+\vec e_x+2\vec e_y$ | yes | yes | yes |
| $1+\vec e_x+i\vec e_y$ | $1$ | $0$ | $1+\vec e_x$ | no | yes | yes |
| $i\vec e_x+i\vec e_y$ | $-2$ | $-2$ | $0$ | yes | no | yes |
| $i$ | $-1$ | $0$ | $0$ | no | no | yes |
| $e_t+i\vec e_x$ | $0$ | $-1$ | $e_t$ | no word | no word | no word |

The first line is the generic case, in which all three pairings exist and regroup the same four factors in three ways. The third line separates the construction of this article: the norm is $-2$, so the factorisation exists, while $\tilde q_r=0$, so the construction fails. The second line separates the Hamilton pairing, and the fourth line is missed by both partial pairings. The fifth line separates the two conditions on the quaternion construction: $\tilde q_r=e_t$ is invertible and the element lies on the cone, so neither the word nor the construction exists.

The two senses of partial are separated in the table.

| pairing | factorisation exists when | construction exists when |
|---|---|---|
| Hamilton | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$ | the same |
| quaternion | $\langle\tilde Q\rangle_{\natural}\neq0$ | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\tilde q_r\neq0$ |
| Cartan | $\langle\tilde Q\rangle_{\natural}\neq0$ | the same |

The quaternion row is partial in its construction only: the factorisation inherits the word, while the construction must invert $\tilde q_r$. The Hamilton row is partial in both senses, and the Cartan row in neither.

The Hamilton domain and the quaternion construction domain are not nested, and the Cartan domain contains both; *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Domains and the Witnesses* records the exact cover of the complement of the N-null cone.

### What This Pairing Carries

The quaternion row is the only one whose first factor is a real quaternion: it is the polar decomposition of the ordinary quaternions, and the only modulus that lies in $\mathbb{B}_{H}$. Its second factor is the only one whose exponent is a real quaternion. These two facts, and not the domain, are what the pairing contributes to the series: the factorisation is a regrouping of the word, while the construction is the formula from the parts, and §*The Domains and the Witnesses* separates their conditions.

## Behaviour Under the Three Conjugations

The algebra has three nontrivial conjugations: quaternion conjugation ${}^{\natural}$, the anti-automorphism fixing the centre $\mathbb{B}_{C}$; complex conjugation $\bar{\cdot}$, the automorphism conjugating every coefficient; and Hermitian conjugation ${}^{*} = {}^{\natural}\circ\bar{\cdot}$, the two operations commuting because one acts on the coefficients and the other on the units. The three act on the quaternion pairing below as a computation rather than as a contrast of styles; their action on the Hamilton data is computed in *The Hamilton Root Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*, and the contrast between the two is what the closing subsection records.

### The Quaternion Data

In $\tilde{Q} = \tilde q\exp(i\tilde\Theta)$ the modulus $\tilde q$ and the angle $\tilde\Theta$ are real quaternions, so $\bar{\tilde q} = \tilde q$ and $\bar{\tilde\Theta} = \tilde\Theta$, while $\tilde q^{\natural}\neq \tilde q$ and $\tilde\Theta^{\natural}\neq\tilde\Theta$ in general; the two factors need not commute, and it is this that makes the quaternion pairing the less symmetric of the two under conjugation.

**Complex conjugation.** Since $\bar{\cdot}$ is an automorphism fixing $\tilde q$ and $\tilde\Theta$ and conjugating the scalar imaginary,

$$
\bar{\tilde{Q}} = \tilde q\exp(-i\tilde\Theta) :
$$

the modulus and the angle are both unchanged and only the sign of the exponent changes. Equivalently, the canonical angle of $\bar{\tilde{Q}}$ is $-\tilde\Theta$, because the real and imaginary quaternion parts of $\bar{\tilde{Q}}$ are $(\tilde q_r,-\tilde q_i)$, whence $\tan\tilde\Theta(\bar{\tilde{Q}}) = \tilde q_r^{-1}(-\tilde q_i) = -\tan\tilde\Theta$.

**Quaternion conjugation.** Since ${}^{\natural}$ is an anti-automorphism, the two factors exchange order:

$$
(\tilde{Q})^{\natural} = \exp(i\tilde\Theta^{\natural})\,\tilde q^{\natural} ,
$$

which is not the canonical shape, the modulus of the quaternion pairing being the left factor. Recovering the canonical shape requires the parts of the conjugated element, and the result is not the conjugate angle in general. The parts of $(\tilde{Q})^{\natural}$ are $(\tilde q_r^{\natural},\tilde q_i^{\natural})$, so its angle $\tilde\Theta'$ satisfies

$$
\tan\tilde\Theta' = (\tilde q_r^{\natural})^{-1}\tilde q_i^{\natural} , \qquad\text{whereas}\qquad (\tan\tilde\Theta)^{\natural} = \tilde q_i^{\natural}(\tilde q_r^{\natural})^{-1} ,
$$

and the two agree exactly when $\tilde q_r^{\natural}$ and $\tilde q_i^{\natural}$ commute, equivalently when $\tilde q_r$ and $\tilde q_i$ commute. The commuting case is exact and the non-commuting case is genuinely different: the element

$$
\tilde{Q} = (1+\vec e_x) + i(\vec e_x+\vec e_y), \qquad \langle\tilde Q\rangle_{\natural} = 2i, \qquad \tilde q_r = 1+\vec e_x\ \text{invertible} ,
$$

has $\tan\tilde\Theta = \tfrac12(1+\vec e_x+\vec e_y-\vec e_z)$, conjugate $\tfrac12(1-\vec e_x-\vec e_y+\vec e_z)$, and angle of the conjugated element $\tan\tilde\Theta' = \tfrac12(1-\vec e_x-\vec e_y-\vec e_z)$; the two differ in the $\vec e_z$ coefficient alone, the commutator being $\tilde q_r\tilde q_i-\tilde q_i\tilde q_r = 2\vec e_z$.

**Hermitian conjugation.** Combining the two, $\tilde{Q}^{*} = \exp(-i\tilde\Theta^{\natural})\,\tilde q^{\natural}$, again with the factors in the reversed order.

The three actions are collected in the table, in the order quaternion, complex, Hermitian.

| conjugation | left factor | right factor | canonical angle |
|---|---|---|---|
| ${}^{\natural}$ | $\exp(i\tilde\Theta^{\natural})$ | $\tilde q^{\natural}$ | $\tan\tilde\Theta'=(\tilde q_r^{\natural})^{-1}\tilde q_i^{\natural}$ |
| $\bar{\cdot}$ | $\tilde q$ | $\exp(-i\tilde\Theta)$ | $-\tilde\Theta$ |
| ${}^{*}$ | $\exp(-i\tilde\Theta^{\natural})$ | $\tilde q^{\natural}$ | $-\tilde\Theta'$ |

The two anti-automorphisms reverse the order and the automorphism preserves it; the canonical angle of the conjugate is a quaternion conjugate only in the commuting case.

### What the Comparison Shows

The two named representations are distinguished by conjugation as sharply as by domain. For the Hamilton representation all three conjugations act on the parameters, ${}^{\natural}$ reversing the axis, $\bar{\cdot}$ conjugating the three parameters and ${}^{*}$ doing both, and the representation is closed under every one of them, the computation being in *The Hamilton Root Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*. For the quaternion pairing, complex conjugation touches only the scalar imaginary of the exponent, while quaternion conjugation and Hermitian conjugation exchange the order of the two factors, and quaternion conjugation carries the canonical angle to the quaternion conjugate of the angle only when the two quaternion parts of the element commute. A statement about a biquaternion and its conjugates is therefore cheapest in the representation whose conjugation action it needs, and this is a second sense, independent of domain, in which the Hamilton and quaternion pairings are complementary.

## The Two Degenerate Limits

Two exact statements identify which classical polar form each named pairing generalises. Both are cases in which the element lies in a proper subalgebra of $\mathbb{B}$: a real quaternion, or a complex scalar $z e_t$ with $z\in\mathbb{C}$ and $\operatorname{Re}z\neq0$.

| case | element | Hamilton pairing | quaternion pairing | classical form |
|---|---|---|---|---|
| non-scalar real quaternion | $q_te_t+\vec q$, $\vec q\neq0$ | $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}\in\mathbb{R}_{>0}$ and $\Theta$ real, $\vec U=\vec q/\lvert\vec q\rvert$ | $\tilde q=\tilde Q$, $\tilde\Theta=0$ | the quaternion polar form |
| complex scalar | $ze_t$, $\operatorname{Re}z\neq0$ | unavailable, $B=0$ | $\tilde q=\lvert z\rvert e_t$, $\tilde\Theta=(\arg z)e_t$ | the complex polar form |

**A real quaternion.** If all four coefficients of $\tilde{Q}$ are real and the vector part is nonzero then $\tilde{Q}\in\mathbb{B}_{H}$, the biquaternion norm $\langle\tilde Q\rangle_{\natural} = \sum_\mu q_\mu^2$ is a positive real, and with the principal branch of the square root

$$
\varrho\,e^{i\theta_{\mathrm{pha}}} = \sqrt{\langle\tilde Q\rangle_{\natural}} \in \mathbb{R}_{>0}, \qquad \cos\Theta = \frac{q_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}}\in[-1,1], \qquad \sin\Theta = \frac{|\vec q|}{\varrho\,e^{i\theta_{\mathrm{pha}}}}\in[0,1] ,
$$

so both the modulus and the angle are real and $\vec U = \vec q/|\vec q|$ is a unit pure real quaternion. The Hamilton representation is then the quaternion polar decomposition of the companion articles *Modulus–Unit Polar Decomposition of Quaternions* and *Polar Decomposition of Quaternions*, in the two forms they give it: the two-factor form $\tilde q = \varrho\tilde u_{\mathrm r}$ with $\varrho = \varrho\,e^{i\theta_{\mathrm{pha}}}$ and $\tilde u_{\mathrm r} = \exp(\vec U\Theta)$, and the exponential form $\exp(\ln \varrho)\exp(\mu\tfrac{\theta}{2})$ with $\mu = \vec U$ and $\theta = 2\Theta$, the exponential article's $\theta$ being twice the angle of the unit factor, which is $\Theta$ here. The identification is exact rather than asymptotic. The quaternion pairing is available on the same elements and is degenerate there: $\tilde q_i = 0$, hence $\tan\tilde\Theta = 0$, $\tilde\Theta = 0$ and $\tilde q = \tilde q_r = \tilde{Q}$, the element itself in the two-factor form $\tilde q = \varrho\tilde u_{\mathrm r}$ of the modulus–unit article, with $\varrho = \sqrt{\langle\tilde Q\rangle_{\natural}}$ and $\tilde u_{\mathrm r} = \tilde{Q}/\varrho$; the second factor is trivial. In this limit the two named pairings are two readings of the same two-factor word of the modulus–unit article: the quaternion pairing gives the word itself, with its second factor trivial, and the Hamilton pairing gives the exponential form of its unit factor.

**A complex scalar.** If $\tilde{Q} = ze_t$ with $z\in\mathbb{C}$ and $\operatorname{Re}z\neq0$ then the vector part vanishes, so $B = 0$ and the Hamilton representation is unavailable. This is the scalar vertex of *The Eigenbasis of a Radial Biquaternion*, §*The Boundary*: the element is semisimple with a repeated eigenvalue, and its eigenprojections are not unique. The quaternion pairing gives

$$
\tilde q_r = (\operatorname{Re}z)e_t, \qquad \tilde q_i = (\operatorname{Im}z)e_t, \qquad \tan\tilde\Theta = \frac{\operatorname{Im}z}{\operatorname{Re}z}\,e_t, \qquad \tilde q = \frac{\operatorname{Re}z}{\cos\tilde\Theta}\,e_t = |z|\,e_t ,
$$

so that $\tilde\Theta = (\arg z)e_t$ is a scalar and $\tilde{Q} = |z|\exp\!\big(i(\arg z)e_t\big)$: the quaternion pairing reduces to the ordinary complex polar form of $\mathbb{C}$, with the central scalar imaginary of the algebra in the role of the scalar imaginary of $\mathbb{C}$ and the quaternion modulus collapsed to a scalar.

The two limits are disjoint, and together they are the reason the two named pairings are complementary rather than competing: the Hamilton representation is the one whose whole word reduces to the quaternion polar form, and the quaternion pairing is the one that carries the complex polar form.

## On the Wall

On the wall the word is rigid: the axes are orthogonal, the unit factor is unipotent, and the modulus of the pairing is orthogonal to its exponent. The pairing itself survives unchanged, because it is a regrouping and not a spectral construction. The sections below state the pairing on $\Sigma_{10}$, read the rigidity on its two factors, work one example, and collect the differences from the open sector.

### The Pairing at the Wall

**Theorem (the quaternion pairing on $\Sigma_{10}$).** Let $\tilde Q\in\Sigma_{10}$ and write the polar word as above. Then

$$
\tilde Q=\tilde q\exp(i\tilde{Ξ}),
\qquad
\tilde q=\varrho\tilde u_{\mathrm r},
\qquad
\tilde{Ξ}=\theta_{\mathrm{pha}}+\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}',
$$

with $\tilde q$ a real quaternion of norm $\varrho$ and $\tilde{Ξ}$ a real quaternion. The vector part of $\tilde{Ξ}$ is orthogonal to $\tilde q$.

*Proof.* The factorisation is the regrouping of the four factors of the word, which exists on the sector. The orthogonality is the orthogonality of the axes, transported by the rotor conjugation.

The pairing is a regrouping, not a new decomposition: the factors $\tilde q$ and $\exp(i\tilde{Ξ})$ are the scale-times-rotor and the phase-times-boost of the unique word. Uniqueness is inherited from the word.

#### The Construction From the Parts

Write $\tilde Q=\tilde q_r+i\tilde q_i$ with $\tilde q_r,\tilde q_i\in\mathbb{H}$ the real and imaginary quaternion parts. Where $\tilde q_r$ is invertible,

$$
\tan\tilde{Ξ}=\tilde q_r^{-1}\tilde q_i,
\qquad
\tilde q=\tilde q_r(\cos\tilde{Ξ})^{-1}.
$$

The construction is partial. The factorisation exists on all of $\Sigma_{10}$; the construction needs $\tilde q_r\neq0$ as well. On the scalar line $\tilde Q=Q_te_t$ the real part is $\operatorname{Re}(Q_t)e_t$, so the construction fails exactly on the pure imaginary scalars, where the factorisation still exists with $\tilde q=|Q_t|e_t$ and $\tilde{Ξ}=\pm\pi/2$.

### The Rigid Inertia

The word of the sector is rigid:

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}=\varepsilon,
\qquad
\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}=0.
$$

On the non-scalar part the second equation gives $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}=0$, and the first gives $|\cos\frac{\theta_{\mathrm{rot}}}{2}|=1/\cosh\frac{\theta_{\mathrm{bst}}}{2}$ with $\varepsilon=\operatorname{sgn}\cos\frac{\theta_{\mathrm{rot}}}{2}$. The pairing reads these relations on its two factors:

| Pairing datum | Word datum | Sector condition |
|---|---|---|
| $\tilde q=\varrho\tilde u_{\mathrm r}$ | $\varrho,\theta_{\mathrm{rot}},\vec u_{\mathrm r}$ | $\lvert\tilde q\rvert=\varrho>0$ |
| $\operatorname{Sc}\tilde{Ξ}=\theta_{\mathrm{pha}}$ | $\theta_{\mathrm{pha}}$ | none beyond the branch |
| $\operatorname{Vect}\tilde{Ξ}=\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}'$ | $\theta_{\mathrm{bst}},\vec u_{\mathrm b}$ | $\vec u_{\mathrm b}'\perp\vec u_{\mathrm r}$ |
| $\cos\tilde{Ξ}=\cos\theta_{\mathrm{pha}}\cosh\frac{\theta_{\mathrm{bst}}}{2}-\sin\theta_{\mathrm{pha}}\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}'$ | the phase and the boost | $\operatorname{Sc}\cos\tilde{Ξ}=\cos\theta_{\mathrm{pha}}\cosh\frac{\theta_{\mathrm{bst}}}{2}$ |

The last row separates the phase from the boost. The rigidity is not read from $\cos\tilde{Ξ}$ alone; it relates the boost angle to the scalar part of the rotor,

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\,\operatorname{Sc}\tilde u_{\mathrm r}=\varepsilon.
$$

This is the same wall as $\operatorname{Sc}\tilde U=\pm1$, read in the pairing: $\operatorname{Sc}\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}$.

### A Worked Example at the Wall

Take

$$
\tilde Q=e_t+\vec e_x+i\vec e_y.
$$

The polar data are $\varrho=1$, $\theta_{\mathrm{pha}}=0$, $\theta_{\mathrm{bst}}=2\operatorname{arcosh}\sqrt2$, $\theta_{\mathrm{rot}}=\frac{\pi}{2}$,

$$
\vec u_{\mathrm b}=\frac{\vec e_y+\vec e_z}{\sqrt2},
\qquad
\vec u_{\mathrm r}=\frac{e_t+\vec e_x}{\sqrt2}.
$$

The quaternion modulus is

$$
\tilde q=\varrho\tilde u_{\mathrm r}=\frac{e_t+\vec e_x}{\sqrt2}.
$$

The conjugated axis is

$$
\vec u_{\mathrm b}'=\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\tilde u_{\mathrm r}
=\frac{\vec e_y-\vec e_z}{\sqrt2},
$$

and the exponent is

$$
\tilde{Ξ}=\frac{\theta_{\mathrm{bst}}}{2}\frac{\vec e_y-\vec e_z}{\sqrt2}
=\beta\vec u,
\qquad
\beta=\operatorname{arcosh}\sqrt2,
\qquad
\vec u=\frac{\vec e_y-\vec e_z}{\sqrt2}.
$$

Then

$$
\exp(i\tilde{Ξ})=\cosh\beta+i\sinh\beta\,\vec u
=\sqrt2+\frac{i}{\sqrt2}(\vec e_y-\vec e_z),
$$

and

$$
\tilde q\exp(i\tilde{Ξ})
=\frac{e_t+\vec e_x}{\sqrt2}\left(\sqrt2+\frac{i}{\sqrt2}(\vec e_y-\vec e_z)\right)
=e_t+\vec e_x+i\vec e_y.
$$

The real and imaginary quaternion parts are $\tilde q_r=e_t+\vec e_x$ and $\tilde q_i=\vec e_y$, and

$$
\tan\tilde{Ξ}=\tilde q_r^{-1}\tilde q_i
=\frac12(\vec e_y-\vec e_z)
=\tanh\beta\,\vec u,
$$

as the construction requires. The modulus and the vector part of the exponent are orthogonal, $\tilde q\perp\operatorname{Vect}\tilde{Ξ}$. The scalar part of $\cos\tilde{Ξ}$ is $\cosh\beta=\sqrt2$, and the rotor has $\operatorname{Sc}\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}=1/\sqrt2$; their product is the rigidity value $\varepsilon=1$.

### What the Wall Changes

| Property | N-Regular sector | Degenerate stratum |
|---|---|---|
| axes | not orthogonal in general | orthogonal on the non-scalar part |
| modulus and exponent | no orthogonality in general | $\tilde q\perp\operatorname{Vect}\tilde{Ξ}$ |
| scalar part of $\cos\tilde{Ξ}$ | $\cos\theta_{\mathrm{pha}}\cosh\frac{\theta_{\mathrm{bst}}}{2}$, arbitrary | $\cos\theta_{\mathrm{pha}}\cosh\frac{\theta_{\mathrm{bst}}}{2}$; the rigidity uses $\operatorname{Sc}\tilde u_{\mathrm r}$ |
| construction domain | $\tilde q_r\neq0$, plus $N\neq0$ | $\tilde q_r\neq0$, plus $N\neq0$ |
| factorisation | all of $\Sigma_{11}$ | all of $\Sigma_{10}$ |

The pairing is therefore the same regrouping on both sides of the wall. The wall is visible in the orthogonality of the two data and in the real scalar part of $\cos\tilde{Ξ}$.

## Worked Examples off the Wall

The four elements are collected in the table, with the status of the factorisation and of the construction and with the two factors. The subsections give the computations and the readings.

| element | factorisation | construction | $\tilde q$ | $\tilde\Theta$ |
|---|---|---|---|---|
| $(1+i)e_t+\vec e_x+2\vec e_y$ | yes | yes | $1.092054\,e_t+0.915705\,\vec e_x+1.831411\,\vec e_y$ | $0.190253\,e_t-0.169108\,\vec e_x-0.338216\,\vec e_y$ |
| $1+\vec e_x+i\vec e_y$ | yes | yes | $0.707107\,(e_t+\vec e_x)$ | $0.623225\,(\vec e_y-\vec e_z)$ |
| $i\vec e_x+i\vec e_y$ | yes | no | $\vec e_x+\vec e_y$ | $\tfrac{\pi}{2}e_t$ |
| $i$ | yes | no | $e_t$ | $\tfrac{\pi}{2}e_t$ |

### The Generic Element

Take $\tilde{Q} = (1+i)e_t+\vec e_x+2\vec e_y$, the worked example of the companion article. Its complete polar decomposition is

$$
\varrho = 2.320595787, \quad \theta_{\mathrm{pha}} = 0.190253189, \quad \tilde U_{\mathrm b} = 1.072349609\,e_t - 0.173166789\,i\,\vec e_x - 0.346333577\,i\,\vec e_y, \quad \tilde u_{\mathrm r} = 0.470592172\,e_t+0.394599292\,\vec e_x+0.789198585\,\vec e_y .
$$

*The regrouping.* The modulus is the real quaternion

$$
\tilde q = \varrho\tilde u_{\mathrm r} = 1.092054\,e_t + 0.915705\,\vec e_x + 1.831411\,\vec e_y ,
$$

matching the modulus $\tilde q_r(\cos\tilde\Theta)^{-1}$ of the construction with $\tilde q_r = 1+\vec e_x+2\vec e_y$, and the exponent is

$$
\tilde\Theta = \theta_{\mathrm{pha}} + \frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}' = 0.190253 - 0.169108\,\vec e_x - 0.338216\,\vec e_y ,
$$

where $\theta_{\mathrm{bst}} = 0.756273220$ is the rapidity of $\tilde U_{\mathrm b}$ and $\vec u_{\mathrm b}' = -(1,2,0)/\sqrt5$ is its axis, unchanged by the rotor because the rotor's axis is parallel to it.

The two partial regroupings of the same four factors are therefore displayed on one element, the Hamilton regrouping of it being computed in *The Hamilton Root Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*, and their moduli are visibly different objects: a complex scalar and a real quaternion. The third pairing, the Cartan pairing, groups the four factors differently again and is treated in *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*.

### The Element with a Null Vector Part

Take $\tilde{Q} = 1+\vec e_x+i\vec e_y$. Then $\langle\tilde Q\rangle_{\natural} = 1+1+i^2 = 1$ and $\langle\vec Q,\vec Q\rangle_{\natural} = 1+i^2 = 0$, so the Hamilton representation does not exist: $B = 0$ and the axis is undefined. The quaternion pairing does exist, with

$$
\varrho = 1, \qquad \theta_{\mathrm{pha}} = 0, \qquad \tilde U_{\mathrm b} = 1.414213562\,e_t + 0.707106781\,i\,\vec e_y + 0.707106781\,i\,\vec e_z, \qquad \tilde u_{\mathrm r} = 0.707106781\left(e_t+\vec e_x\right) ,
$$

so that the quaternion modulus is $\tilde q = \tilde u_{\mathrm r} = 0.707106781(e_t+\vec e_x)$. The modulus computed from the parts, $\tilde q_r(\cos\tilde\Theta)^{-1}$, is the same quaternion, and this equality is the identity proved in the section on the pairing above; the element is also the non-scalar example of that section.

### The Element with a Vanishing Real Part

Take $\tilde{Q} = i\vec e_x+i\vec e_y$. Then $\langle\tilde Q\rangle_{\natural} = -2$ and $\tilde q_r = 0$, so the construction of the quaternion pairing from the element's parts fails. The complete polar decomposition gives

$$
\varrho = \sqrt{2}, \qquad \theta_{\mathrm{pha}} = \frac{\pi}{2}, \qquad \tilde U_{\mathrm b} = e_t, \qquad \tilde u_{\mathrm r} = \frac{\vec e_x+\vec e_y}{\sqrt{2}} ,
$$

so the Hamilton representation exists, with $B = \sqrt{-2} = i\sqrt{2}$, axis $\vec U = (\vec e_x+\vec e_y)/\sqrt2$, $\varrho\,e^{i\theta_{\mathrm{pha}}} = i\sqrt2$, $\cos\Theta = 0$ and $\sin\Theta = 1$:

$$
\tilde{Q} = i\sqrt{2}\,\exp\!\left(\frac{\vec e_x+\vec e_y}{\sqrt2}\frac{\pi}{2}\right) .
$$

The quaternion pairing, on the other hand, exists with modulus $\varrho\tilde u_{\mathrm r} = \vec e_x+\vec e_y$ and exponent $\tilde\Theta = \theta_{\mathrm{pha}} = \pi/2$, as recorded above. The example therefore exhibits both the failure of the construction and the existence of the factorisation.

### The Scalar Imaginary

Take $\tilde{Q} = i$. Then $\langle\tilde Q\rangle_{\natural} = -1$, so the element is invertible and the complete polar decomposition is $i = 1\cdot \exp(i\pi/2)\cdot e_t\cdot e_t$: the scale is one and the boost and the rotor are trivial. Both partial constructions fail, since $\vec Q = 0$ and $\tilde q_r = 0$; the element is nevertheless in the domain of the polar decomposition, and the Cartan pairing, which needs only $\langle\tilde Q\rangle_{\natural}\neq0$, is available as $i = e_t\cdot i$. The example is the clearest single illustration of the difference between having a representation and being able to construct one from the element's parts.

## Summary

### Main Results

| item | result |
|---|---|
| domain | $\langle\tilde Q\rangle_{\natural}\neq0$ for the factorisation; $\tilde q_r\neq0$ for the construction, a strictly smaller set |
| first factor | $\tilde q=\varrho\tilde u_{\mathrm r}$, a real quaternion |
| second factor | $\exp(i\tilde\Theta)=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}^{-1}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ |
| equation | $\tilde Q=\tilde q\exp(i\tilde\Theta)$, with $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$ |
| uniqueness | $\tilde q$ and $\exp(i\tilde\Theta)$ unique; the equation fixes the pair only up to $(-\tilde q,\tilde\Theta+\pi)$ |
| complex conjugation | $\tilde q$ fixed; the exponent changes sign |
| quaternion conjugation | order reversed; the canonical angle is the conjugate only when $\tilde q_r,\tilde q_i$ commute |
| Hermitian conjugation | order reversed, with exponent $-i\tilde\Theta^{\natural}$ |
| degenerate limits | a non-scalar real quaternion gives the quaternion polar form; a complex scalar gives the complex polar form |
| classical case | the polar decomposition of the ordinary quaternions |

The quaternion pairing groups the scale with the rotor into the real quaternion modulus $\tilde q=\varrho\tilde u_{\mathrm r}$ and the phase with the rotor-conjugated boost into the exponential $\exp(i\tilde\Theta)$. Its first factor is exactly the polar decomposition of the ordinary quaternions. The construction reads the pairing off the parts of the element, $\tan\tilde\Theta=\tilde q_r^{-1}\tilde q_i$ and $\tilde q=\tilde q_r(\cos\tilde\Theta)^{-1}$, and the two readings of the modulus agree.

The construction needs $\tilde q_r$ invertible; the pairing itself needs only $\langle\tilde Q\rangle_{\natural}\neq0$, because it is a regrouping of the four factors, which exist on the whole complement of the N-null cone. This is the difference between the factorisation and the construction. The Hamilton domain and the quaternion construction domain are not nested; the Cartan pairing is the third, total in both senses.

Under the three conjugations complex conjugation fixes the modulus and flips the sign of the exponent, while quaternion and Hermitian conjugation reverse the order of the two factors. In the degenerate limits a non-scalar real quaternion gives a trivial second factor, and a complex scalar with nonzero real part gives the ordinary complex polar form. At the wall the regrouping is unchanged, the modulus is orthogonal to the vector part of the exponent, and the rigidity sits in the scalar part of the rotor.

### At the Wall

| Item | Value |
|---|---|
| equation | $\tilde Q=\tilde q\exp(i\tilde{Ξ})$ |
| modulus | $\tilde q=\varrho\tilde u_{\mathrm r}$, a real quaternion of norm $\varrho$ |
| exponent | $\tilde{Ξ}=\theta_{\mathrm{pha}}+\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}'$, a real quaternion |
| sector inertia | $\vec u_{\mathrm b}'\perp\vec u_{\mathrm r}$, hence $\tilde q\perp\operatorname{Vect}\tilde{Ξ}$ |
| rigidity | $\cosh\frac{\theta_{\mathrm{bst}}}{2}\operatorname{Sc}\tilde u_{\mathrm r}=\varepsilon=\pm1$ on the non-scalar part |
| construction | $\tan\tilde{Ξ}=\tilde q_r^{-1}\tilde q_i$, $\tilde q=\tilde q_r(\cos\tilde{Ξ})^{-1}$ |
| domain | factorisation on $\Sigma_{10}$; construction where $\tilde q_r\neq0$ |

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Q} = \varrho \exp(i\theta_{\mathrm{pha}})\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the complete polar decomposition, four factors |
| $\varrho$, $\exp(i\theta_{\mathrm{pha}})$, $\tilde U_{\mathrm b}$, $\tilde u_{\mathrm r}$ | scale, central phase, Hermitian positive boost, unit real quaternion rotor, with $\tilde u_{\mathrm r}\in\mathrm{Sp}(1)$ |
| $\varrho\exp(i\theta_{\mathrm{pha}}) = \sqrt{\langle\tilde Q\rangle_{\natural}}$ | the complex modulus of the four-factor decomposition, which is the Hamilton modulus |
| $\vec Q = Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ | the vector part of $\tilde{Q}$ |
| $\langle\vec Q,\vec Q\rangle_{\natural} = Q_x^2+Q_y^2+Q_z^2$ | the quaternionic bilinear square of the vector part |
| $\tilde q_r$, $\tilde q_i$ | the real and imaginary quaternion parts of $\tilde{Q}$ |
| $\vec U$, $\Theta$ | Hamilton axis, parallel to $\vec Q$, and complex angle |
| $B = \sqrt{\langle\vec Q,\vec Q\rangle_{\natural}}$ | the length of the vector part, the Hamilton axis being $\vec Q/B$ |
| $\lambda_\pm = Q_t\pm iB = \varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ | the eigenvalues of $\tilde Q$, the coefficients of its eigenvalue decomposition |
| $\tilde q = \varrho\tilde u_{\mathrm r}$ | quaternion modulus, the real quaternion that is the polar decomposition of the ordinary quaternions |
| $\tilde\Theta = \theta_{\mathrm{pha}}+\theta_{\mathrm b}\vec u_{\mathrm b}'$ | quaternion angle, a real quaternion |
| $\theta_{\mathrm b} = \theta_{\mathrm{bst}}/2$, $\vec u_{\mathrm b}'$ | half the boost rapidity, and the rotor-rotated boost axis |
| ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}$ | quaternion, coefficientwise and Hermitian conjugation |

## Further Reading

- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html), §*The Eigenvalues*, for the eigenvalues $\lambda_\pm=\varrho\,e^{i\theta_{\mathrm{pha}}}\exp(\pm i\Theta)$ and the pure unit element $\vec U=\vec Q/B$ of the Hamilton row.
- [Biquaternion Elementary Functions](biquaternion-elementary-functions.html), for the exponential and the logarithm of which the second factor of the pairing is built, and which carry the branch ambiguity of the construction.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the four exponentials and the existence and uniqueness of the word that the pairing regroups.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the four factors, the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}} = \sqrt{\langle\tilde Q\rangle_{\natural}}$, the domain, and §*The Algorithm* of that article for the procedure itself, the factors in the coordinates of $\tilde{Q}$ and the exponents with their positions.
- [The Hamilton Root Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion](the-hamilton-root-pairing-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the Hamilton grouping, its complex modulus and its non-central root of $-1$, the exponential of the element, the non-uniqueness of its parameters, and the reading of the same word at the roots of one.
- [The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion](the-cartan-hermitian-pairing-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the third pairing of the four factors, its Hermitian and anti-Hermitian exponent split, its full domain and its identification with the matrix polar decomposition.
- [The Complete Polar Decomposition of an N-Null Biquaternion](the-complete-polar-decomposition-of-an-n-null-biquaternion.html), for the two-factor Cartan form on the N-null cone, where the construction of this article stops, and for the positive semidefinite factor and partial isometry that replace the Cartan factors there.
- [Modulus–Unit Polar Decomposition of Quaternions](modulus-unit-polar-decomposition-of-quaternions.html) and [Polar Decomposition of Quaternions](polar-decomposition-of-quaternions.html), for the polar decomposition $\tilde q = \varrho\tilde u_{\mathrm r}$ of the ordinary quaternions, which is the first factor of the pairing, for its exponential form $\exp(\ln \varrho)\exp(\mu\tfrac{\theta_{\mathrm{rot}}}{2})$, which the quaternion pairing reproduces on the real quaternions, and for the degenerate limit in which the two-factor form is read on the element itself.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the real, complex and quaternionic coordinate systems and the convention $Q_\mu = q_\mu+iq'_\mu$ used in the derivation above.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the N-null cone, where the four-factor word and the $*$-unitary pairings stop and the generalized pairing of the companion article begins.
- [Polar Decomposition of Complex Numbers](polar-decomposition-of-complex-numbers.html) and [Polar Decomposition of Split-Complex Numbers](polar-decomposition-of-split-complex-numbers.html), for the two-dimensional members of the series and the rule of the exponential $\exp(\nu\theta)$ that the factors of these pairings are built from.
