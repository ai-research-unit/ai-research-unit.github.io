# __Relations between the Complete Polar Decomposition and Eigenbasis of an N-Regular Biquaternion__

## Introduction

An N-Regular ($N=\langle\tilde Q\rangle_{\natural}\neq0$) biquaternion $\tilde Q$ carries two decompositions. The **eigenvalue decomposition** splits the element into two idempotents with two eigenvalues. The **complete polar decomposition** splits the unit factor into a boost and a rotor, and multiplies the result by the modulus. The word it writes is the complete polar decomposition. This article states the dictionary between the two, and states what the dictionary becomes on the wall $B^2=0$, where the second eigenvalue disappears.

The two readings depend on the invariant $B^2=Q_x^2+Q_y^2+Q_z^2$ differently. Off the wall the eigenvalues $\lambda_\pm=Q_t\pm iB$ are distinct, the eigenprojections $\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\frac12(e_t-\vec{Ζ})$ exist, and they depend on the element. There the eigenvalues fix the modulus and the phase, and the two eigenvalues of the unit factor; the eigenprojections carry the remaining polar data. On the wall the two eigenvalues coalesce at $Q_t$, the eigenprojections diverge, and no eigenbasis exists. The spectral reading does not vanish; it collapses to a Jordan chain, and the spectrum fixes only two numbers, the scalar part $Q_t$ and the sign $\varepsilon$ of the unit factor.

The dictionary is therefore one dictionary with two shapes. Off the wall it is a two-step map: eigenvalues first, eigenprojections second. On the wall the first step collapses to $Q_t\mapsto(Q_t,\varepsilon)$ and the second step carries everything else. The constant part, across the wall, is the scalar factor $\varrho e^{i\theta_{\mathrm{pha}}}$: it is read from the reduced product in both cases, because $\lambda_+\lambda_-=N$ off the wall and $N=Q_t^2$ on it.

The algebra is that of *The Complete Polar Decomposition of an N-Regular Biquaternion* for the word and the Cartan decomposition, and that of *The Biquaternion Eigenvalue Decomposition* and *The Spectrum of a Biquaternion* for the spectral side. The Jordan chain on the wall is the one of *The Jordan Basis of a Non-Radial Biquaternion*. No proof is repeated from those articles; the Jordan chain is recalled only where the dictionary needs it. The numerical cases are in *Worked Examples of the Complete Polar Decomposition of an N-Regular Biquaternion* and in *Worked Examples of the Complete Polar Decomposition in the Eigenbasis of an N-Regular Biquaternion*.

**The plan.** The two decompositions and their common domain are set out in §*The Two Decompositions*. §*The Dictionary* gives the translation in both directions, with the wall's table as its last subsection. §*The Regimes* lists the six spectral regimes with their polar status, and §*The Defective Reading* replaces the eigenbasis by a Jordan chain on the wall. The exponential and the logarithm are treated in §*The Exponential and the Logarithm*, the two boundaries in §*The Boundary*, and the matrix form in §*The Matrix Picture*. §*A Worked Example at the Wall* computes one defective element in both readings. The summary collects the main results, the dictionary across the three algebras, and what the example shows.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Two Decompositions

### The Eigenvalue Decomposition

For $\tilde Q=Q_te_t+\vec Q$, the spectrum is

$$
\sigma(\tilde Q)=\Bigl\{Q_t+i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2},\
Q_t-i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}\Bigr\}.
$$

The eigenvalues are distinct exactly when $Q_x^2+Q_y^2+Q_z^2\neq0$. In that case

$$
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--},
\qquad
\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+\vec{Ζ}),
\qquad
\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2},
,\qquad 
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--},
\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12(e_t-\vec{Ζ}),
\qquad
\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2},
$$

with $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ primitive, orthogonal and complete, but noncentral. They depend on $\tilde Q$: they are the two idempotents of the pure root $\vec{Ζ}$, and $\vec{Ζ}=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$. These are the statements of *The Spectrum of a Biquaternion*, §*The Spectral Criterion* and §*The Spectral Decomposition*.

| Spectral item | Value |
|---|---|
| Spectrum | $\Bigl\{Q_t+i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2},\ Q_t-i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}\Bigr\}$ |
| Sum | $\lambda_++\lambda_-=2Q_t$ |
| Product | $\lambda_+\lambda_-=Q_t^2+Q_x^2+Q_y^2+Q_z^2$ |
| Distinctness | $\lambda_+\neq\lambda_-\iff Q_x^2+Q_y^2+Q_z^2\neq0$ |
| Eigenprojections | $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$, $\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$ |
| Decomposition | $\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ in the distinct case |

### The Complete Polar Decomposition

Every unit $\tilde Q\in\mathbb{B}^\times=\{Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0\}$ has a writing, unique up to the degeneracies of the axes,

$$
\tilde Q=\varrho\,\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\tilde U_{\mathrm b}=\exp\Bigl(i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr),
\quad
\tilde u_{\mathrm r}=\exp\Bigl(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr),
$$

with

$$
\varrho>0,\quad
\theta_{\mathrm{pha}}\in\Bigl(-\frac{\pi}{2},\frac{\pi}{2}\Bigr],\quad
\theta_{\mathrm{bst}}\ge0,\quad
\theta_{\mathrm{rot}}\in[0,2\pi],\quad
\lvert\vec u_{\mathrm b}\rvert=\lvert\vec u_{\mathrm r}\rvert=1.
$$

The factors are the scale $\varrho$, the central phase $e^{i\theta_{\mathrm{pha}}}$, the boost $\tilde U_{\mathrm b}$ and the rotor $\tilde u_{\mathrm r}$, in this order. The boost and the rotor do not commute in general, and the order matters. These are the statements of *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Four Factors*, §*Existence and Uniqueness* and §*The Cartan Logarithm*.

| Polar item | Value |
|---|---|
| Domain | $\mathbb{B}^\times=\{\tilde Q:Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0\}$ |
| Decomposition | $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ |
| Scalar factor | $\varrho>0$ |
| Phase | $e^{i\theta_{\mathrm{pha}}}$, $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ |
| Boost | $\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b}$, $\theta_{\mathrm{bst}}\ge0$ |
| Rotor | $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}\,e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r}$, $\theta_{\mathrm{rot}}\in[0,2\pi]$ |
| Unit factor | $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}=Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ |
| Parameters | $1+1+(1+2)+(1+2)=8$ real |

### The Common Domain

The spectral decomposition exists in the distinct case $Q_x^2+Q_y^2+Q_z^2\neq0$, and in the scalar case $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q=0$, including the zero element. The polar decomposition exists on all units. The two domains overlap but neither contains the other:

* a **zero divisor** with $Q_x^2+Q_y^2+Q_z^2\neq0$ and $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ has two distinct eigenvalues and a two-term spectral decomposition, but no polar word;
* a **non-scalar element** with $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$ and $Q_t\neq0$ has a repeated eigenvalue and no two-term spectral decomposition, but it is invertible and has a polar word.

The table records the regimes of *The Spectrum of a Biquaternion*, §*The Four Strata*, with the polar status added; the zero element is separated from the scalar regime.

| Regime | Condition | Spectrum | Spectral decomposition | Polar decomposition |
|---|---|---|---|---|
| Distinct | $Q_x^2+Q_y^2+Q_z^2\neq0$, $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ | two distinct nonzero | yes | yes |
| Zero divisor | $Q_x^2+Q_y^2+Q_z^2\neq0$, $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ | two distinct, one zero | yes | no: boundary of the domain |
| Scalar | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q=0$, $Q_t\neq0$ | one repeated nonzero | one-term, $\tilde Q=Q_t e_t$ | yes, with $\theta_{\mathrm{bst}}=0$ and $\theta_{\mathrm{rot}}\in\{0,2\pi\}$ |
| Scaled unipotent | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$, $Q_t\neq0$ | one repeated nonzero | no two-term decomposition | yes |
| Nilpotent | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$, $Q_t=0$ | one eigenvalue $0$ | no | no: not an invertible element |
| Zero | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q=0$, $Q_t=0$ | the eigenvalue $0$ | one-term, $\tilde Q=0$ | no: not an invertible element |

The inclusion of domains is therefore not a chain: the zero divisors and the zero element are spectral but not polar, the non-scalar elements are polar but not spectral, and only the distinct and nonzero scalar cases belong to both.

## The Dictionary

### The Scalar Factor

The reduced product is the product of the eigenvalues:

$$
Q_t^2+Q_x^2+Q_y^2+Q_z^2=\lambda_+\lambda_-.
$$

In the polar writing, the central factor $\varrho e^{i\theta_{\mathrm{pha}}}$ multiplies both eigenvalues, so

$$
\lambda_+\lambda_-=\varrho^2e^{2i\theta_{\mathrm{pha}}}.
$$

Hence

$$
\varrho=\bigl\lvert Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr\rvert^{1/2}=\lvert\lambda_+\lambda_-\rvert^{1/2},
\qquad
\theta_{\mathrm{pha}}=\tfrac12\operatorname{Arg}\bigl(Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr)
=\tfrac12\operatorname{Arg}(\lambda_+\lambda_-),
$$

with $\operatorname{Arg}$ in $(-\pi,\pi]$ and $\theta_{\mathrm{pha}}$ in $(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$. The scale and the phase are therefore determined by the eigenvalue pair alone. This is the common pattern of the three algebras: the product of the eigenvalues is the reduced product, and its modulus and argument give the modulus and the phase; in the split-complex case the argument is the discrete sign.

| Quantity | Spectral formula |
|---|---|
| Reduced product | $Q_t^2+Q_x^2+Q_y^2+Q_z^2=\lambda_+\lambda_-$ |
| Scale | $\varrho=\bigl\lvert Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr\rvert^{1/2}$ |
| Phase | $\theta_{\mathrm{pha}}=\tfrac12\operatorname{Arg}\bigl(Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr)$ |
| Complex modulus | $\varrho e^{i\theta_{\mathrm{pha}}}=\bigl(Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}$ in the branch |

### The Unit Factor

Put

$$
\tilde U=\frac{\tilde Q}{\varrho e^{i\theta_{\mathrm{pha}}}}
=\tilde U_{\mathrm b}\tilde u_{\mathrm r}
=U_te_t+\vec U .
$$

The factor $\tilde U$ has determinant one, so in the matrix model it lies in $SL(2,\mathbb{C})$. Since $\varrho e^{i\theta_{\mathrm{pha}}}$ is central, the eigenprojections of $\tilde Q$ and of $\tilde U$ are the same, and the eigenvalues are scaled:

$$
\boxed{\; \lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}\Bigl(U_t\pm i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr) \;}.
$$

The two eigenvalues of the unit factor are reciprocal. Their product is the reduced product of $\tilde U$,

$$
\Bigl(U_t+i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)
\Bigl(U_t-i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)
=U_t^2+\vec U\cdot\vec U=1,
$$

because $\tilde U\tilde U^{\natural}=e_t$. In the distinct case, the unit factor has the spectral decomposition

$$
\tilde U=\Bigl(U_t+i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)\tilde\Pi_{\mathrm{id},++}
+\Bigl(U_t-i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)\tilde\Pi_{\mathrm{id},--},
$$

with

$$
\tilde\Pi_{\mathrm{id},++}=
\frac{\tilde U-\bigl(U_t- i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}
{+2i\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
,\qquad 
\tilde\Pi_{\mathrm{id},--}=
\frac{\tilde U-\bigl(U_t+ i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}
{-2i\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
$$

by the Lagrange–Sylvester formula of *The Lagrange–Sylvester Eigenprojector Formula*, applied to $\tilde U$. The formula is the one of the eigenvalue article with $\tilde U$ in place of $\tilde Q$; it is not a new identity. The eigenvalues of $\tilde U$ are reciprocal, as they must be for unit norm.

The table records the two levels.

| Object | Eigenvalue decomposition | Polar reading |
|---|---|---|
| $\tilde Q$ | $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ | $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ |
| $\tilde U=\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ | $\bigl(U_t+i(\vec U\cdot\vec U)^{1/2}\bigr)\tilde\Pi_{\mathrm{id},++}+\bigl(U_t-i(\vec U\cdot\vec U)^{1/2}\bigr)\tilde\Pi_{\mathrm{id},--}$ | $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ |
| Eigenvalues | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}\bigl(U_t\pm i(\vec U\cdot\vec U)^{1/2}\bigr)$ | from the boost and the rotor |
| Eigenprojections | $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the spectral data of $\tilde U$ |
| Sum | $\lambda_++\lambda_-=2\varrho e^{i\theta_{\mathrm{pha}}}\operatorname{Sc}\tilde U$ | $2\varrho e^{i\theta_{\mathrm{pha}}}\operatorname{Sc}\tilde U$ |

### The Scalar Part of the Unit Factor

**Proposition (the scalar-part formula).** With $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$,

$$
\boxed{\; \operatorname{Sc}\tilde U
=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},
\qquad
\lambda_++\lambda_-=2\varrho e^{i\theta_{\mathrm{pha}}}\operatorname{Sc}\tilde U \;}.
$$

*Proof.* The scalar part of a product of two biquaternions is $\operatorname{Sc}(XY)=X_0Y_0-\vec X\cdot\vec Y$. For

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},
$$

the scalar part is

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-\Bigl(i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr)\cdot
\Bigl(\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr)
=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}.
$$

The trace of the matrix model is twice the scalar part, and the trace is the sum of the eigenvalues; the second identity follows.

The formula is the exact obstruction to reading the complete polar decomposition from the eigenvalues. The right-hand side depends on the three real numbers $\theta_{\mathrm{bst}}/2\ge0$, $\theta_{\mathrm{rot}}/2\in[0,\pi]$ and $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}\in[-1,1]$, but only through their two real combinations $\cosh(\theta_{\mathrm{bst}}/2)\cos(\theta_{\mathrm{rot}}/2)$ and $(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh(\theta_{\mathrm{bst}}/2)\sin(\theta_{\mathrm{rot}}/2)$. One real degree of freedom among the three is invisible to $\operatorname{Sc}\tilde U$, and therefore to the eigenvalues. The two axes are invisible to $\operatorname{Sc}\tilde U$ as well; the eigenprojections carry the complex line of $\vec U$, four real parameters, which encodes both the missing degree and the directions.

| Quantity | Depends on | Determined by $\lambda_\pm$? |
|---|---|---|
| $\varrho,\theta_{\mathrm{pha}}$ | $\lambda_+\lambda_-$ | yes |
| $U_t=\operatorname{Sc}\tilde U$ | $\theta_{\mathrm{bst}}/2$, $\theta_{\mathrm{rot}}/2$, $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ | yes: $U_t=(\lambda_++\lambda_-)/(2\varrho e^{i\theta_{\mathrm{pha}}})$ |
| $\vec U\cdot\vec U=1-U_t^2$ | the same | yes |
| $\theta_{\mathrm{bst}}/2$, $\theta_{\mathrm{rot}}/2$, $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ separately | the unit factor | no: one real degree of freedom |
| $\vec u_{\mathrm b},\vec u_{\mathrm r}$ | the unit factor | no: the directions are not in $\operatorname{Sc}\tilde U$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | $\vec U$ | no: independent spectral data |

### The Eigenprojections

The eigenprojections of $\tilde Q$ are those of the unit factor:

$$
\tilde\Pi_{\mathrm{id},++}
=\frac{\tilde U-\bigl(U_t- i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}
{+2i\bigl(\vec U\cdot\vec U\bigr)^{1/2}}
=\frac12(e_t+\vec{Ζ}),
\qquad
\vec{Ζ}=-i\frac{\vec Q}{\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}}
=-i\frac{\vec U}{\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
,\qquad 
\tilde\Pi_{\mathrm{id},--}
=\frac{\tilde U-\bigl(U_t+ i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}
{-2i\bigl(\vec U\cdot\vec U\bigr)^{1/2}}
=\frac12(e_t-\vec{Ζ}),
\qquad
\vec{Ζ}=-i\frac{\vec Q}{\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}}
=-i\frac{\vec U}{\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
$$

where $U_x,U_y,U_z$ are the vector coefficients of $\tilde U$. The formula requires $\vec U\cdot\vec U\neq0$; when the denominator vanishes there is no eigenprojection. The eigenprojections depend only on $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$, not on the scalar factor $\varrho e^{i\theta_{\mathrm{pha}}}$. In the polar word they are therefore functions of $(\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r})$, and at the boundary they become the idempotents of the pure root $\vec{Ζ}$.

The two decompositions see the unit factor in two different ways:

* the **eigenvalue decomposition** sees it through the two eigenvalues $U_t\pm i(\vec U\cdot\vec U)^{1/2}$ and the two eigenprojections $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$; the eigenvalues give $U_t$ and $D=(\vec U\cdot\vec U)^{1/2}$, and the eigenprojections give the eigendirections;
* the **Cartan decomposition** sees it through the rapidity $\theta_{\mathrm{bst}}$, the angle $\theta_{\mathrm{rot}}$ and the two axes $\vec u_{\mathrm b},\vec u_{\mathrm r}$.

Both are six real parameters: the two eigenvalues of $\tilde U$ are two complex numbers of product one, hence two real; an eigenprojection is four real; and $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ with two unit vectors are six real. The dictionary between them is nonlinear and is the content of the scalar-part formula and of the eigenprojector formula. The next subsections record its two directions in full; the two extreme cases follow.

### The Polar Factors from the Spectral Data

The spectral data are the two eigenvalues $\lambda_\pm$ and the two eigenprojections $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$. The polar word is recovered in five steps.

**Step 1: the scalar factor.** The product of the eigenvalues fixes the principal square root:

$$
\varrho e^{i\theta_{\mathrm{pha}}}=\bigl(\lambda_+\lambda_-\bigr)^{1/2},
\qquad
\varrho=\bigl\lvert\lambda_+\lambda_-\bigr\rvert^{1/2},
\qquad
\theta_{\mathrm{pha}}=\tfrac12\operatorname{Arg}\bigl(\lambda_+\lambda_-\bigr),
$$

with the square root in the branch $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$.

**Step 2: the unit factor.** With $\tilde U=U_te_t+\vec U$,

$$
\tilde U=\frac{\tilde Q}{\varrho e^{i\theta_{\mathrm{pha}}}}
=\frac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++}
+\frac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}
=\Bigl(U_t+i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)\tilde\Pi_{\mathrm{id},++}
+\Bigl(U_t-i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr)\tilde\Pi_{\mathrm{id},--} .
$$

The middle expression is the definition scaled by the central factor; the last is the spectral decomposition of $\tilde U$. The eigenprojections are those of $\tilde Q$, so the two spectral data determine $\tilde U$ completely.

**Step 3: the boost and the rotor.** The Cartan decomposition of $\tilde U$ is recovered by

$$
\tilde U_{\mathrm b}=\bigl(\tilde U\tilde U^*\bigr)^{1/2},
\qquad
\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U .
$$

The square root is the unique positive Hermitian square root. Since $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^*=e_t$, one has

$$
\tilde U\tilde U^*=\tilde U_{\mathrm b}\tilde u_{\mathrm r}\tilde u_{\mathrm r}^*\tilde U_{\mathrm b}^*=\tilde U_{\mathrm b}^2
=\cosh\theta_{\mathrm{bst}}\,e_t+i\sinh\theta_{\mathrm{bst}}\,\vec u_{\mathrm b},
$$

so the formula returns the boost $\cosh\frac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$, and $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ is $*$-unitary of unit norm. This is the Cartan decomposition $SL(2,\mathbb{C})=P\cdot K$ read algebraically.

**Step 4: the two angles and the two axes.** From the closed forms

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},
$$

the scalar and vector parts read

$$
\frac{\theta_{\mathrm{bst}}}{2}=\operatorname{arcosh}\bigl(\operatorname{Sc}\tilde U_{\mathrm b}\bigr),
\qquad
\vec u_{\mathrm b}=\frac{\operatorname{Vect}\tilde U_{\mathrm b}}{i\sinh(\theta_{\mathrm{bst}}/2)},
$$

$$
\frac{\theta_{\mathrm{rot}}}{2}=\arccos\bigl(\operatorname{Sc}\tilde u_{\mathrm r}\bigr),
\qquad
\vec u_{\mathrm r}=\frac{\operatorname{Vect}\tilde u_{\mathrm r}}{\sin(\theta_{\mathrm{rot}}/2)}.
$$

Equivalently, without introducing the half-angles,

$$
\vec u_{\mathrm b}=
\frac{\operatorname{Vect}\tilde U_{\mathrm b}}
{i\bigl((\operatorname{Sc}\tilde U_{\mathrm b})^2-1\bigr)^{1/2}},
\qquad
\vec u_{\mathrm r}=
\frac{\operatorname{Vect}\tilde u_{\mathrm r}}
{\bigl(1-(\operatorname{Sc}\tilde u_{\mathrm r})^2\bigr)^{1/2}},
$$

with the square-root branches chosen so that the two vectors are real and of unit length. The first radicand is real because $\operatorname{Sc}\tilde U_{\mathrm b}=\cosh(\theta_{\mathrm{bst}}/2)\ge1$; the second is real because $\operatorname{Sc}\tilde u_{\mathrm r}=\cos(\theta_{\mathrm{rot}}/2)\in[-1,1]$ and $\theta_{\mathrm{rot}}/2\in[0,\pi]$.

**Step 5: what can fail.** The denominators $\sinh(\theta_{\mathrm{bst}}/2)$, $\sin(\theta_{\mathrm{rot}}/2)$ and $(\vec U\cdot\vec U)^{1/2}$ must be nonzero. When $\theta_{\mathrm{bst}}=0$, the boost is the identity and $\vec u_{\mathrm b}$ is undefined. When $\theta_{\mathrm{rot}}\in\{0,2\pi\}$, the rotor is $\pm e_t$ and $\vec u_{\mathrm r}$ is undefined. When $\vec U\cdot\vec U=0$, the eigenprojection formula fails, the two eigenvalues of $\tilde U$ coincide, and $\tilde U$ is a non-scalar element. In each case the corresponding axis or eigendirection is undefined, while the other factors and the scalar factor remain defined.

| Step | Input | Formula | Output |
|---|---|---|---|
| 1 | $\lambda_\pm$ | $\varrho e^{i\theta_{\mathrm{pha}}}=(\lambda_+\lambda_-)^{1/2}$ | scale and phase |
| 2 | $\lambda_+,\tilde\Pi_{\mathrm{id},++},\quad \lambda_-,\tilde\Pi_{\mathrm{id},--}$ | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++} +\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}$ | unit factor |
| 3 | $\tilde U$ | $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ | boost and rotor |
| 4 | $\tilde U_{\mathrm b}$ | $\theta_{\mathrm{bst}}=2\operatorname{arcosh}(\operatorname{Sc}\tilde U_{\mathrm b})$, $\vec u_{\mathrm b}=\operatorname{Vect}\tilde U_{\mathrm b}/(i\sinh(\theta_{\mathrm{bst}}/2))$ | rapidity and boost axis |
| 5 | $\tilde u_{\mathrm r}$ | $\theta_{\mathrm{rot}}=2\arccos(\operatorname{Sc}\tilde u_{\mathrm r})$, $\vec u_{\mathrm r}=\operatorname{Vect}\tilde u_{\mathrm r}/\sin(\theta_{\mathrm{rot}}/2)$ | rotor angle and rotor axis |
| 6 | all | $\tilde Q=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | the element |

**The factors one by one.** Each polar factor has its own spectral decomposition, with idempotents built on its own axis. Since $(i\vec u_{\mathrm b})^2=e_t$ and $(i\vec u_{\mathrm r})^2=e_t$,

$$
\tilde U_{\mathrm b}
=e^{\theta_{\mathrm{bst}}/2}\frac{e_t+i\vec u_{\mathrm b}}{2}
+e^{-\theta_{\mathrm{bst}}/2}\frac{e_t-i\vec u_{\mathrm b}}{2},
\qquad
\tilde u_{\mathrm r}
=e^{-i\theta_{\mathrm{rot}}/2}\frac{e_t+i\vec u_{\mathrm r}}{2}
+e^{i\theta_{\mathrm{rot}}/2}\frac{e_t-i\vec u_{\mathrm r}}{2}.
$$

The first line exhibits the boost on the idempotents $\tfrac12(e_t\pm i\vec u_{\mathrm b})$, with eigenvalues $e^{\pm\theta_{\mathrm{bst}}/2}$; the second exhibits the rotor on the idempotents $\tfrac12(e_t\pm i\vec u_{\mathrm r})$, with eigenvalues $e^{\mp i\theta_{\mathrm{rot}}/2}$. The table collects the chain.

| Factor | Factorisation | Spectral decomposition | Eigenvalues |
|---|---|---|---|
| $\tilde U_{\mathrm b}$ | $\exp\bigl(i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\bigr)$ | $e^{\theta_{\mathrm{bst}}/2}\frac{e_t+i\vec u_{\mathrm b}}{2}+e^{-\theta_{\mathrm{bst}}/2}\frac{e_t-i\vec u_{\mathrm b}}{2}$ | $e^{\theta_{\mathrm{bst}}/2},e^{-\theta_{\mathrm{bst}}/2}$ |
| $\tilde u_{\mathrm r}$ | $\exp\bigl(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\bigr)$ | $e^{-i\theta_{\mathrm{rot}}/2}\frac{e_t+i\vec u_{\mathrm r}}{2}+e^{i\theta_{\mathrm{rot}}/2}\frac{e_t-i\vec u_{\mathrm r}}{2}$ | $e^{-i\theta_{\mathrm{rot}}/2},e^{i\theta_{\mathrm{rot}}/2}$ |
| $\tilde U$ | $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ | $\bigl(U_t+iD\bigr)\tilde\Pi_{\mathrm{id},++}+\bigl(U_t-iD\bigr)\tilde\Pi_{\mathrm{id},--}$ | $U_t\pm iD$ |
| $\tilde Q$ | $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U$ | $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ | $\lambda_\pm$ |

where $D=(\vec U\cdot\vec U)^{1/2}$. The unit factor is not generally the exponential of the sum of the two exponents: the product of the two exponentials is the exponential of the sum only when the axes commute or one of the angles vanishes. This is the spectral reason the four factors do not merge.

### The Spectral Data from the Polar Factors

Given $\varrho,\theta_{\mathrm{pha}}$ and the four polar data $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r}$, form

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},
\qquad
\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}.
$$

Write $\tilde U=U_te_t+\vec U$. The scalar part and the vector part are those of the product:

$$
U_t=\operatorname{Sc}\tilde U
=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},
$$

$$
\vec U=\operatorname{Vect}\tilde U
=i\sinh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm b}
+\cosh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}
+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm b}\times\vec u_{\mathrm r}.
$$

Then

$$
\lambda_+=\varrho e^{i\theta_{\mathrm{pha}}}\Bigl(U_t+ i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr),
\qquad
\vec{Ζ}=-i\frac{\vec U}{\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
\qquad
\tilde\Pi_{\mathrm{id},++}=\frac12\bigl(e_t+\vec{Ζ}\bigr),
,\qquad 
\lambda_-=\varrho e^{i\theta_{\mathrm{pha}}}\Bigl(U_t- i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr),
\qquad
\vec{Ζ}=-i\frac{\vec U}{\bigl(\vec U\cdot\vec U\bigr)^{1/2}},
\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12\bigl(e_t-\vec{Ζ}\bigr),
$$

and

$$
\tilde Q=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U
=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--} .
$$

This is the inverse of the chain of the preceding subsection. The consistency check is the product:

$$
\lambda_+\lambda_-
=\varrho^2e^{2i\theta_{\mathrm{pha}}}\Bigl(U_t^2+\vec U\cdot\vec U\Bigr)
=\varrho^2e^{2i\theta_{\mathrm{pha}}},
$$

because $U_t^2+\vec U\cdot\vec U=\tilde U\tilde U^{\natural}=1$. The sum gives the scalar-part formula:

$$
\lambda_++\lambda_-=2\varrho e^{i\theta_{\mathrm{pha}}}U_t.
$$

The denominator $(\vec U\cdot\vec U)^{1/2}$ is the only obstruction: when it vanishes, the two eigenvalues coincide at $\varrho e^{i\theta_{\mathrm{pha}}}U_t$ and there is no eigendirection, hence no two-term spectral decomposition. The polar word still exists.

### What Each Side Carries

| Spectral datum | What it fixes | Formula | What it leaves free |
|---|---|---|---|
| $\lambda_+\lambda_-$ | scale and phase | $\varrho e^{i\theta_{\mathrm{pha}}}=(\lambda_+\lambda_-)^{1/2}$ | — |
| $\lambda_\pm/(\varrho e^{i\theta_{\mathrm{pha}}})$ | the two eigenvalues of $\tilde U$ | $U_t\pm i(\vec U\cdot\vec U)^{1/2}$ | one real degree in $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ and three in the pair of axes |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, equivalently $\vec{Ζ}$ | the eigendirections of $\tilde U$ | $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$ | the two axis directions separately |
| $\lambda_\pm$ and $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the whole unit factor | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++} +\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}$ | — |
| $\tilde U$ | boost and rotor | $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ | — |
| $\tilde U_{\mathrm b}$ | rapidity and boost axis | $\theta_{\mathrm{bst}}=2\operatorname{arcosh}(\operatorname{Sc}\tilde U_{\mathrm b})$, $\vec u_{\mathrm b}=\operatorname{Vect}\tilde U_{\mathrm b}/(i\sinh(\theta_{\mathrm{bst}}/2))$ | axis if $\theta_{\mathrm{bst}}=0$ |
| $\tilde u_{\mathrm r}$ | rotor angle and rotor axis | $\theta_{\mathrm{rot}}=2\arccos(\operatorname{Sc}\tilde u_{\mathrm r})$, $\vec u_{\mathrm r}=\operatorname{Vect}\tilde u_{\mathrm r}/\sin(\theta_{\mathrm{rot}}/2)$ | axis if $\theta_{\mathrm{rot}}\in\{0,2\pi\}$ |
| $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r}$ | the eigenvalues and eigenprojections | the formulas of §*The Spectral Data from the Polar Factors* | — |

Read down the table for the direction spectral to polar and up for the direction polar to spectral. The eigenvalues carry the scalar factor and the two eigenvalues of the unit factor; the eigenprojections carry the eigendirections. The angles and axes are a second coordinate system on the same six real dimensions: $U_t$ (two real) and $\vec{Ζ}$ (four real) on one side, $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ and two unit vectors (six real) on the other. The nonlinear dictionary is the content of the scalar-part formula and of the Cartan square root.

### The Parallel-Axis Case

When the axes are parallel or antiparallel, the boost and the rotor commute and the four factors amalgamate into one exponential (*The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Normal Case*). The eigenvalues then determine the rapidity and the angle; the common axis remains the spectral datum of the eigenprojection, and the dictionary closes once that axis is read.

For $\vec u_{\mathrm b}=\vec u_{\mathrm r}=\vec u$,

$$
\tilde U=\exp\Bigl(\bigl(\frac{\theta_{\mathrm{rot}}}{2}+i\frac{\theta_{\mathrm{bst}}}{2}\bigr)\vec u\Bigr),
\qquad
\lambda_+=\varrho e^{i\theta_{\mathrm{pha}}}e^{i\theta_{\mathrm{rot}}/2-\theta_{\mathrm{bst}}/2},
\qquad
\lambda_-=\varrho e^{i\theta_{\mathrm{pha}}}e^{-i\theta_{\mathrm{rot}}/2+\theta_{\mathrm{bst}}/2},
$$

so the eigenvalues determine $\theta_{\mathrm{bst}}$ and $\theta_{\mathrm{rot}}$:

$$
\theta_{\mathrm{bst}}=2\ln\Bigl\lvert\frac{\varrho e^{i\theta_{\mathrm{pha}}}}{\lambda_+}\Bigr\rvert
=2\ln\Bigl\lvert\frac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\Bigr\rvert,
\qquad
\theta_{\mathrm{rot}}=2\operatorname{Arg}\Bigl(\frac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\Bigr),
$$

with the branch of $\theta_{\mathrm{rot}}$ fixed by $[0,2\pi]$; for antiparallel axes the argument is $-\theta_{\mathrm{rot}}/2$, and the sign of the formula for $\theta_{\mathrm{rot}}$ is reversed. For $\vec u_{\mathrm b}=-\vec u_{\mathrm r}$ ($\vec u_{\mathrm b}=\vec u$, $\vec u_{\mathrm r}=-\vec u$),

$$
\tilde U=\exp\Bigl(\bigl(-\frac{\theta_{\mathrm{rot}}}{2}+i\frac{\theta_{\mathrm{bst}}}{2}\bigr)\vec u\Bigr),
\qquad
\lambda_+=\varrho e^{i\theta_{\mathrm{pha}}}e^{-i\theta_{\mathrm{rot}}/2-\theta_{\mathrm{bst}}/2},
\qquad
\lambda_-=\varrho e^{i\theta_{\mathrm{pha}}}e^{i\theta_{\mathrm{rot}}/2+\theta_{\mathrm{bst}}/2},
$$

and the signs of $\theta_{\mathrm{rot}}$ are exchanged in the two eigenvalues, while those of $\theta_{\mathrm{bst}}$ are not. The table collects the two alignments.

| Alignment | $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ | $\tilde U$ | $\lambda_+$ | $\lambda_-$ |
|---|---|---|---|---|
| $\vec u_{\mathrm b}=\vec u_{\mathrm r}$ | $1$ | $\exp\bigl((\frac{\theta_{\mathrm{rot}}}{2}+i\frac{\theta_{\mathrm{bst}}}{2})\vec u\bigr)$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{i\theta_{\mathrm{rot}}/2-\theta_{\mathrm{bst}}/2}$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{-i\theta_{\mathrm{rot}}/2+\theta_{\mathrm{bst}}/2}$ |
| $\vec u_{\mathrm b}=-\vec u_{\mathrm r}$ | $-1$ | $\exp\bigl((-\frac{\theta_{\mathrm{rot}}}{2}+i\frac{\theta_{\mathrm{bst}}}{2})\vec u\bigr)$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{-i\theta_{\mathrm{rot}}/2-\theta_{\mathrm{bst}}/2}$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{i\theta_{\mathrm{rot}}/2+\theta_{\mathrm{bst}}/2}$ |

In both rows the eigenvalues determine $\theta_{\mathrm{bst}}$ and $\theta_{\mathrm{rot}}$: the modulus of $\lambda_+/(\varrho e^{i\theta_{\mathrm{pha}}})$ is $e^{-\theta_{\mathrm{bst}}/2}$, and its argument is $+\theta_{\mathrm{rot}}/2$ for parallel axes and $-\theta_{\mathrm{rot}}/2$ for antiparallel axes. The common axis is not determined by the eigenvalues: it is the remaining spectral datum, read from the eigenprojection.

### The General Case and the One-Parameter Family

When $0<\lvert\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}\rvert<1$, the scalar-part formula is one complex equation for $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$, and it leaves a one-parameter family. A clean exact family is obtained by fixing $\theta_{\mathrm{bst}}$ and $\theta_{\mathrm{rot}}$ and taking the rotor axis perpendicular to the boost axis, $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}=0$. Then

$$
\operatorname{Sc}\tilde U=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
$$

is independent of the azimuth of $\vec u_{\mathrm r}$ around $\vec u_{\mathrm b}$. Rotating $\vec u_{\mathrm r}$ in the plane perpendicular to $\vec u_{\mathrm b}$ therefore changes $\tilde U$, and with it the eigenprojections and the polar word, while $\operatorname{Sc}\tilde U$ and the eigenvalues $\lambda_\pm$ stay fixed.

**Proposition (the eigenvalues do not determine the word).** For $\theta_{\mathrm{bst}}>0$, $\theta_{\mathrm{rot}}\notin\{0,2\pi\}$ and $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}=0$, the family

$$
\boxed{\; \tilde U(\digamma_{\mathrm{map}})=\exp\Bigl(i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr)
\exp\Bigl(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}(\digamma_{\mathrm{map}})\Bigr),
\qquad
\vec u_{\mathrm r}(\digamma_{\mathrm{map}})\perp\vec u_{\mathrm b} \;},
$$

has constant eigenvalues $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}(U_t\pm i(\vec U\cdot\vec U)^{1/2})$, but the eigenprojections and the polar axes vary with $\digamma_{\mathrm{map}}$.

*Proof.* The scalar part is $\operatorname{Sc}\tilde U=\cosh(\theta_{\mathrm{bst}}/2)\cos(\theta_{\mathrm{rot}}/2)$, independent of $\digamma_{\mathrm{map}}$, and the determinant is one; hence $U_t$ and $U_t^2+\vec U\cdot\vec U=1$ are constant, and the two eigenvalues are constant. The vector part of $\tilde U(\digamma_{\mathrm{map}})$ is

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r}(\digamma_{\mathrm{map}})
+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm b}
+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm b}\times\vec u_{\mathrm r}(\digamma_{\mathrm{map}}),
$$

which depends on $\digamma_{\mathrm{map}}$; hence the eigenprojection depends on $\digamma_{\mathrm{map}}$. The polar axis $\vec u_{\mathrm r}(\digamma_{\mathrm{map}})$ is the variable itself.

This is the structural difference from the split-complex and reduced biquaternion articles: there the eigenprojections are fixed, and the eigenvalues determine the polar parameters. Here the eigenvalues determine the scalar factor and the two eigenvalues of the unit factor, and the eigenprojections determine the rest.

### The Dictionary at the Wall

The spectral data and the polar data carry different real information.

| Object | Spectral / Jordan reading | Polar reading |
|---|---|---|
| domain | $N\neq0$, $B^2=0$ | the same |
| decomposition of | the element $\tilde Q$ | the unit factor $\tilde U$ |
| factors | $Q_te_t+\vec Q_{\mathrm{nil}}$, a scalar and a nilpotent | $\tilde U_{\mathrm b}\tilde u_{\mathrm r}$, positive times $*$-unitary |
| eigenvalues | $Q_t$, double | $\varepsilon$, double for $\tilde U$; $e^{\pm\theta_{\mathrm{bst}}/2}$ and $e^{\pm i\theta_{\mathrm{rot}}/2}$ for the factors |
| basis | a Jordan chain, not unique | an orthogonal frame $\vec u_{\mathrm b}\perp\vec u_{\mathrm r}$, up to degeneracies |
| real data | $Q_t$ (2) and $\vec Q_{\mathrm{nil}}$ (4) | $\varrho,\theta_{\mathrm{pha}}$ (2), $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ (2), frame (2), relation (1) |
| what the spectrum fixes | $Q_t$ and $\varepsilon$ | $\varrho,\theta_{\mathrm{pha}},\varepsilon$ |
| survives $B^2\to0$ | the Jordan chain does | the word does |

The spectrum fixes only the scalar $Q_t$ and the sign $\varepsilon$. It does not fix the rapidity, the rotor angle or the two axes. The nilpotent $\vec Q_{\mathrm{nil}}$ fixes the word, because the element is fixed and the word is unique up to the axis degeneracies; but the passage from $\vec Q_{\mathrm{nil}}$ to $(\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r})$ is nonlinear. The Jordan chain and the polar frame are two different bases of the same two-dimensional complex space, and neither is determined by the other without extra choices.

## The Regimes

The spectral regimes and the polar status fit together as follows.

| Regime | Condition | Spectral data | Polar data |
|---|---|---|---|
| Distinct interior | $Q_x^2+Q_y^2+Q_z^2\neq0$, $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ | $\lambda_\pm$ distinct, nonzero; $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ variable | $\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$, axes; unique up to degeneracies |
| Zero divisor | $Q_x^2+Q_y^2+Q_z^2\neq0$, $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ | $\lambda_\pm$ distinct, one zero; rank one | none: boundary of the polar domain |
| Scalar | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q=0$, $Q_t\neq0$ | $\lambda_\pm=Q_t$; one-term decomposition | $\varrho=\lvert Q_t\rvert$, $\theta_{\mathrm{bst}}=0$, $\theta_{\mathrm{rot}}\in\{0,2\pi\}$, $\theta_{\mathrm{pha}}$ from the branch; axes undefined |
| Scaled unipotent | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$, $Q_t\neq0$ | $\lambda_\pm=Q_t$; no two-term decomposition | exists; $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ and axes from the Cartan decomposition |
| Nilpotent | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$, $Q_t=0$ | $\lambda_\pm=0$; no decomposition | none: not an invertible element |
| Zero | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q=0$, $Q_t=0$ | $\lambda_\pm=0$; the zero element | none: not an invertible element |

### The Zero-Divisor Regime

For $Q_x^2+Q_y^2+Q_z^2\neq0$ and $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$, the eigenvalues are distinct and one of them vanishes. The eigenprojections are well defined, and

$$
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}
\qquad\text{or}\qquad
\tilde Q=\lambda_-\tilde\Pi_{\mathrm{id},--},
$$

a nonzero complex multiple of a minimal idempotent. The spectral decomposition exists and is rank one. The polar decomposition does not: the modulus vanishes, $\varrho=0$, and the rapidity diverges. The zero-divisor set is the boundary of the polar domain, and its two components are read in §*The Boundary*.

### The Scalar Regime

For $\tilde Q=Q_te_t$ with $Q_t\neq0$, the two eigenvalues coincide at $Q_t$ and the element is central. The polar data are $\varrho=\lvert Q_t\rvert$, $\theta_{\mathrm{bst}}=0$, and $\theta_{\mathrm{rot}}=0$ or $2\pi$; the phase $\theta_{\mathrm{pha}}$ and the rotor are the two factors of the principal square root branch $\varrho e^{i\theta_{\mathrm{pha}}}$, with the sign ambiguity absorbed by the rotor as in *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*Existence and Uniqueness*. The boost is the identity and the axes are undefined, as at every degenerate point of polar coordinates.

### The Scaled Unipotent Regime

For $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$ and $Q_t\neq0$, the vector part is nilpotent, $\vec Q^2=0$, and

$$
\tilde Q=Q_te_t+\vec Q
=Q_t\Bigl(e_t+\frac{\vec Q}{Q_t}\Bigr),
\qquad
\Bigl(\frac{\vec Q}{Q_t}\Bigr)^2=0.
$$

The matrix model is a Jordan block with the repeated eigenvalue $Q_t$, and there is no two-term idempotent decomposition: the eigenprojection is not defined. The element is nevertheless an invertible element, and it has a polar word. Its unit factor is unipotent,

$$
\tilde U=e_t+\frac{\vec Q}{Q_t},
\qquad
\operatorname{Sc}\tilde U=1,
\qquad
\operatorname{Vect}\tilde U\cdot\operatorname{Vect}\tilde U=0.
$$

Both eigenvalues of $\tilde U$ are $1$, and the scalar-part formula reads

$$
1=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},
$$

which determines a relation among $\theta_{\mathrm{bst}}$, $\theta_{\mathrm{rot}}$ and $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$, not the three separately. The polar word exists and is unique, while the spectral decomposition does not exist. This is the exact mirror of the zero-divisor case.

### The Nilpotent Regime

For $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$ and $Q_t=0$, the element is a nonzero nilpotent and $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$. It has the single eigenvalue $0$, no two-term spectral decomposition, and no polar word. It is the second stratum of the zero-divisor boundary.

### The Fibre Is Discrete

In the distinct case, the fibre of the exponential is a copy of $\mathbb{Z}^2$, one integer for each eigenprojection. In the scaled unipotent case, the two eigenvalues coincide, the eigenprojection is undefined, and the fibre is discrete: the logarithm is the scalar logarithm of $Q_t$ plus the nilpotent term $\vec Q/Q_t$, with the single ambiguity $2\pi i\mathbb{Z}$. The polar word does not remove this ambiguity: the polar parameters are a section of the word map, not of the exponential. §*The Exponential and the Logarithm* states the distinction.

## The Defective Reading

On the wall the two eigenvalues coalesce and the eigenprojections diverge. What replaces the eigenbasis is a Jordan chain, and what replaces the eigenprojections is a flag that the unit factor preserves and the two polar factors do not. The three subsections state the replacement, prove it, and read the polar word against it.

### The Spectral Problem at the Wall

**Proposition (one eigenvalue, no eigenbasis).** Let $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^2=0$ and $\vec Q_{\mathrm{nil}}\neq0$. Then $\tilde Q$ has the single eigenvalue $Q_t$, and it has no eigenbasis.

*Proof.* The characteristic polynomial of $\tilde Q$ is $(X-Q_t)^2$, because $\vec Q_{\mathrm{nil}}$ is nilpotent. If a basis of eigenvectors existed, the matrix of $\tilde Q$ in that basis would be the scalar matrix $Q_tI$, so $\tilde Q=Q_te_t$ and $\vec Q_{\mathrm{nil}}=0$.

The eigenvalue is $Q_t$, of algebraic multiplicity two and geometric multiplicity one. In the matrix model

$$
\mathsf M(\tilde Q)=Q_t\bigl(I+N\bigr),
\qquad
N=\mathsf M(\vec Q_{\mathrm{nil}}),
\qquad
N^2=0,
\qquad
N\neq0,
$$

the matrix is $Q_t$ times a single unipotent Jordan block. The eigenline is $\ker N$; it is one complex line, not a basis.

The scalar line $\vec Q_{\mathrm{nil}}=0$ is the exception. There $\tilde Q=Q_te_t$ is central, every basis is an eigenbasis, and the polar word is central. The rest of the article concerns the non-scalar part $\vec Q_{\mathrm{nil}}\neq0$.

### The Jordan Basis

**Proposition (the Jordan chain).** Let $\vec Q_{\mathrm{nil}}\neq0$ with $\vec Q_{\mathrm{nil}}^2=0$. There are elements $\zeta,\eta$ with

$$
\vec Q_{\mathrm{nil}}\zeta=0,
\qquad
\vec Q_{\mathrm{nil}}\eta=\zeta,
$$

and $(\zeta,\eta)$ is a basis. In that basis the matrix of $\tilde Q$ is

$$
\mathsf M_{(\zeta,\eta)}(\tilde Q)
=
Q_t
\begin{pmatrix}
1 & 1\\
0 & 1
\end{pmatrix}.
$$

*Proof.* In the matrix model choose $v\in\operatorname{im}N$ with $v\neq0$. Since $N^2=0$, $v\in\ker N$. Choose $w$ with $Nw=v$. Then $v\neq0$ and $w\notin\ker N$, so $(v,w)$ is a basis. The matrix of $N$ in that basis has first column $0$ and second column $v$, which is the nilpotent Jordan block.

The chain is not unique for the product alone. The vector $\zeta$ is determined up to a nonzero scalar, and $\eta$ is determined up to $\eta\mapsto\eta+c\zeta$. The Jordan basis is therefore a spectral object of the element, but not a canonical one from the product alone; the definite Hermitian form selects one chain, with $\zeta=\vec Q$ and $\eta=\tilde\Pi_{\mathrm{id},--}=\vec Q^*\vec Q/(2\langle\vec Q\rangle_*)$, in *The Jordan Basis of a Non-Radial Biquaternion*. It is a basis of the generalized eigenspace, not a polar frame.

### The Polar Word and the Null Flag

The unit factor is a polynomial in $\tilde Q$,

$$
\tilde U=\varepsilon\bigl(e_t+\vec Q_{\mathrm{nil}}\bigr)=\frac{\tilde Q}{Q_t},
$$

so it preserves the Jordan flag $\mathbb{C}\zeta\subset\mathbb{C}^2$. In the Jordan basis its matrix is the unipotent block

$$
\mathsf M_{(\zeta,\eta)}(\tilde U)
=
\varepsilon
\begin{pmatrix}
1 & 1\\
0 & 1
\end{pmatrix}.
$$

The polar factors do not preserve the flag in general.

**Proposition (the factors leave the flag).** On the non-scalar part, the positive factor $\tilde U_{\mathrm b}$ and the rotor $\tilde u_{\mathrm r}$ do not preserve the eigenline $\mathbb{C}\zeta$ unless the element lies on the scalar line. Their product $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ does preserve it.

*Proof.* The product is $\tilde U$, which is upper triangular in the Jordan basis. If both factors preserved the flag, both would be upper triangular in that basis. The worked example below shows that they are not; the general statement follows because the polar factors are functions of $\tilde U$ and $\tilde U^{*}$, and $\tilde U^{*}$ does not preserve the flag of $\tilde U$ on the non-scalar part.

The eigenvalues of the factors are not degenerate. The positive factor has eigenvalues $e^{\theta_{\mathrm{bst}}/2}$ and $e^{-\theta_{\mathrm{bst}}/2}$, and the rotor has eigenvalues $e^{i\theta_{\mathrm{rot}}/2}$ and $e^{-i\theta_{\mathrm{rot}}/2}$. Their product has the double eigenvalue $\varepsilon$. The polar decomposition therefore splits a defective element into two diagonalizable factors whose product is defective. The defect is carried by the off-diagonal entries, not by the spectrum.

This is the precise sense in which the Jordan reading and the polar reading are transverse. The Jordan basis triangularizes the element and the unit factor. The polar word diagonalizes neither the element nor the unit factor; it separates the element into a positive and a $*$-unitary factor, and only their product is unipotent.

## The Exponential and the Logarithm

### The Kernel and the Fibre

The exponential of $\mathbb{B}$ is not injective. Its kernel is the set of exponents that exponentiate to the identity; by *Biquaternion Elementary Functions*, §*The Exponential*, it consists of the diagonalisable elements whose eigenvalues lie in $2\pi i\mathbb{Z}$, and it is not a subgroup. In spectral terms:

* in the distinct case, the logarithms of an invertible element are $\operatorname{Log}\tilde Q+2\pi i(m\tilde\Pi_{\mathrm{id},++}+n\tilde\Pi_{\mathrm{id},--})$, a copy of $\mathbb{Z}^2$;
* in the scalar case, the logarithms are the translate $\operatorname{Log}Q_t\,e_t+\ker\exp$ of the whole kernel by the scalar logarithm, because every kernel element may be added;
* in the scaled unipotent case, the logarithm is discrete, one point for each choice of the scalar logarithm;
* on the zero-divisor and nilpotent boundary there is no logarithm.

These are the statements of *Biquaternion Elementary Functions*, §*The Logarithm* and §*The Domain and the Fibre*, with the eigenprojections of *The Biquaternion Eigenvalue Decomposition*, §*The Eigenprojectors*.

### The Polar Word Is Not a Logarithm

The four exponents sum to the **formal exponent**

$$
\tilde Q_{\log}=\ln \varrho+i\theta_{\mathrm{pha}}+i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}+\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}.
$$

Its exponential is not $\tilde Q$ unless the axes are parallel or antiparallel, or one of $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ vanishes. The defect is the Baker–Campbell–Hausdorff correction, whose first term is

$$
\tfrac12\Bigl[i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b},\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr]
=\frac{i\theta_{\mathrm{bst}}\theta_{\mathrm{rot}}}{4}\vec u_{\mathrm b}\times\vec u_{\mathrm r},
$$

again a boost. In spectral terms, in the generic case the eigenvalues of the formal exponent are not $\log\lambda_\pm$; the commutator changes the exponent inside $\mathfrak{sl}(2,\mathbb{C})$, and hence the eigenvalues of its exponential, while leaving the determinant fixed. The polar word is a **section of the word map**

$$
(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r})
\longmapsto
\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r},
$$

not a section of the exponential. It cuts the fibre of the word map to one point, up to the degeneracies of the axes, while the fibre of the exponential remains the lattice or the discrete family above. This is the exact sense in which the polar decomposition is canonical while a logarithm is multivalued.

## The Boundary

The polar domain is the complement of the N-null cone $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$. In spectral coordinates the cone is the union $\lambda_+=0$ or $\lambda_-=0$. It has two strata, distinguished by whether $Q_x^2+Q_y^2+Q_z^2$ vanishes.

| Stratum | Condition | Spectral data | Form | Polar limit |
|---|---|---|---|---|
| Idempotent | $Q_x^2+Q_y^2+Q_z^2\neq0$, $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ | $\lambda_+\neq\lambda_-$, one zero | $\tilde Q=\lambda_\sigma\tilde\Pi_{\mathrm{id},\sigma}$, a complex multiple of a minimal idempotent | $\varrho\to0$, $\theta_{\mathrm{bst}}\to\infty$, $\varrho e^{\theta_{\mathrm{bst}}/2}\to R$ |
| Nilpotent | $Q_x^2+Q_y^2+Q_z^2=0$, $\vec Q\neq0$, $Q_t=0$ | $\lambda_+=\lambda_-=0$, no eigenprojection | $\tilde Q=\vec Q$, $\vec Q^2=0$ | the same limit with the rotor anticommuting with the boost axis |

For the idempotent stratum, the eigenprojection is well defined, and the element is a nonzero complex multiple of $\tilde\Pi_{\mathrm{id},\sigma}=\tfrac12(e_t+\sigma\vec{Ζ})$; the other eigenvalue is zero. For the nilpotent stratum, $Q_x^2+Q_y^2+Q_z^2=0$ and the eigenprojection formula fails, because the inverse square root $\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$ is undefined; the element is a pure nilpotent. The classification of the minimal idempotents and the Peirce decomposition are those of *The Square Roots of One in the Biquaternion Algebra and The Two Idempotents of a Root of One* and *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions*; they are not repeated here.

The polar word reaches the boundary with $\varrho\to0$ and $\theta_{\mathrm{bst}}\to\infty$ at the rate $\varrho e^{\theta_{\mathrm{bst}}/2}\to R$ with $0<R<\infty$. The limit is

$$
\frac{R\,e^{i\theta_{\mathrm{pha}}}}{2}\bigl(e_t+i\vec u_{\mathrm b}\bigr)\tilde u_{\mathrm r},
$$

which is a nonzero complex multiple of a minimal idempotent when $\tilde u_{\mathrm r}$ does not anticommute with $\vec u_{\mathrm b}$, and a nilpotent when it does. This is the boundary form of the two strata: the eigenprojection survives in the first case and disappears in the second. The detailed boundary limits and the two strata are in *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Two Strata* and §*The Two Walls*; the classification of the minimal idempotents is in *The Square Roots of One in the Biquaternion Algebra and The Two Idempotents of a Root of One*. The present article records only their spectral reading.

### Across the Wall

Seen from the apotent stratum $\Sigma_{11}$, the locus $B^2=0$ is the wall at which the two eigenvalues $\lambda_\pm=Q_t\pm iB$ coalesce. The eigenprojectors

$$
\tilde\Pi_{\mathrm{id},++}=\frac12\bigl(e_t- i\vec Q/B\bigr)
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac12\bigl(e_t+ i\vec Q/B\bigr)
$$

diverge as $B\to0$, because $\vec Q/B$ diverges. Their sum is $e_t$, which remains finite. The eigenbasis has no limit. The polar word has a limit, and the limit is the word of this article; this is the convergence of §*The Boundary* above, and it is proved in *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Two Walls*.

The Jordan chain is the limit of a rescaled eigenbasis. If $\zeta_\pm$ are normalized eigenvectors of $\tilde Q$ with eigenvalues $\lambda_\pm$, then $\zeta_+\to\zeta$ and $(\zeta_+-\zeta_-)/(\lambda_+-\lambda_-)\to\eta$ after a choice of normalization. The chain records the rate at which the two eigenlines merge. It is a spectral remnant of the regular basis, not a polar object.

## The Matrix Picture

Under the matrix model $\mathsf M_2$, the eigenvalue decomposition is the diagonal form

$$
\mathsf M_2(\tilde Q)\sim\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}
$$

in the distinct case. The complete polar decomposition is the matrix product

$$
\mathsf M_2(\tilde Q)
=\varrho e^{i\theta_{\mathrm{pha}}}\,\mathsf M_2(\tilde U_{\mathrm b})\,\mathsf M_2(\tilde u_{\mathrm r}),
$$

with

$$
\mathsf M_2(\tilde U_{\mathrm b})=\cosh\frac{\theta_{\mathrm{bst}}}{2}\,I+\sinh\frac{\theta_{\mathrm{bst}}}{2}\,\boldsymbol\sigma\cdot\vec u_{\mathrm b},
\qquad
\mathsf M_2(\tilde u_{\mathrm r})=\cos\frac{\theta_{\mathrm{rot}}}{2}\,I-i\sin\frac{\theta_{\mathrm{rot}}}{2}\,\boldsymbol\sigma\cdot\vec u_{\mathrm r}.
$$

The first factor is Hermitian positive with eigenvalues $e^{\pm\theta_{\mathrm{bst}}/2}$; the second is $*$-unitary with eigenvalues $e^{\mp i\theta_{\mathrm{rot}}/2}$; the product has determinant one and trace

$$
2\Bigl(\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\Bigr).
$$

Its eigenvalues are $\operatorname{Sc}\tilde U\pm i(\vec U\cdot\vec U)^{1/2}$, and those of $\tilde Q$ are $\varrho e^{i\theta_{\mathrm{pha}}}$ times them, namely $\lambda_\pm$.

| Matrix | Eigenvalues | Spectral role |
|---|---|---|
| $\mathsf M_2(\tilde Q)$ | $\lambda_+,\lambda_-$ | the element |
| $\mathsf M_2(\tilde U_{\mathrm b})$ | $e^{\pm\theta_{\mathrm{bst}}/2}$ | the boost |
| $\mathsf M_2(\tilde u_{\mathrm r})$ | $e^{\mp i\theta_{\mathrm{rot}}/2}$ | the rotor |
| $\mathsf M_2(\tilde U)$ | $\operatorname{Sc}\tilde U\pm i(\vec U\cdot\vec U)^{1/2}$ | the unit factor |
| diagonal form | $\lambda_+,\lambda_-$ | the spectral decomposition |

The matrix picture makes the dimension count explicit: the diagonal form of the unit factor $\tilde U$ has one complex eigenvalue (two real) and one eigenprojection (four real), while the Cartan product has two real angles and two real axes (six real). The equality $2+4=6$ holds on both sides: the two eigenvalues of $\tilde U$ and the eigenprojection on one side, the two angles and the two axes on the other.

The full case-by-case computation is in *Worked Examples of the Complete Polar Decomposition of an N-Regular Biquaternion*; the examples here isolate the dictionary.

### A Pure Boost and a Pure Rotor

The two aligned cases are exact and illustrate the parallel-axis dictionary.

| Element | $\lambda_+$ | $\lambda_-$ | $\varrho$ | $\theta_{\mathrm{pha}}$ | $\theta_{\mathrm{bst}}$ | $\theta_{\mathrm{rot}}$ | Axes |
|---|---|---|---|---|---|---|---|
| $\tfrac54+\tfrac34 i\vec e_z$ | $\tfrac12$ | $2$ | $1$ | $0$ | $2\ln2$ | $0$ | $\vec u_{\mathrm b}=\vec e_z$, $\vec u_{\mathrm r}$ arbitrary |
| $\tfrac{\sqrt3}{2}+\tfrac12\vec e_z$ | $e^{i\pi/6}$ | $e^{-i\pi/6}$ | $1$ | $0$ | $0$ | $\pi/3$ | $\vec u_{\mathrm b}$ arbitrary, $\vec u_{\mathrm r}=\vec e_z$ |

In the first row the element is the boost $\exp(i\ln2\,\vec e_z)=\cosh\ln2+i\sinh\ln2\,\vec e_z$; its eigenvalues are $e^{\pm\ln2}=2,1/2$, labelled by the branch $\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}=i\sinh\ln2$; the other choice of the square root exchanges the two columns. In the second row the element is the rotor $\exp(\tfrac{\pi}{6}\vec e_z)=\cos\tfrac{\pi}{6}+\sin\tfrac{\pi}{6}\vec e_z$; its eigenvalues are $e^{\pm i\pi/6}$. In both rows the axes are parallel or one of the angles vanishes, so the four factors amalgamate into one exponential; the eigenvalues determine the angles, and the axis is the remaining datum.

### The Generic Scaled Unipotent Element

Take the element of *Worked Examples of the Complete Polar Decomposition of an N-Regular Biquaternion*, §*Case 8*,

$$
\tilde Q=(1+i)e_t+\vec e_x+i\vec e_y.
$$

Its vector part is null, $Q_x^2+Q_y^2+Q_z^2=1+i^2=0$, so the eigenvalues coincide:

$$
\lambda_+=\lambda_-=1+i.
$$

The element is a Jordan block, and the two-term spectral decomposition does not exist. Its reduced product is $\tilde Q\tilde Q^{\natural}=(1+i)^2=2i$, so the scalar factor is

$$
\varrho=\sqrt2,
\qquad
\theta_{\mathrm{pha}}=\frac{\pi}{4},
\qquad
\varrho e^{i\theta_{\mathrm{pha}}}=1+i.
$$

The unit factor is unipotent,

$$
\tilde U=e_t+\frac{1-i}{2}\vec e_x+\frac{1+i}{2}\vec e_y,
\qquad
\operatorname{Sc}\tilde U=1,
\qquad
\operatorname{Vect}\tilde U\cdot\operatorname{Vect}\tilde U=0.
$$

The polar data of *The Complete Polar Decomposition of an N-Regular Biquaternion* are

$$
\theta_{\mathrm{bst}}=\operatorname{arcosh}2=1.3169578969,
\qquad
\vec u_{\mathrm b}=\frac{-\vec e_x+\vec e_y+\vec e_z}{\sqrt3},
$$

$$
\theta_{\mathrm{rot}}=\arccos\frac13=1.2309594173,
\qquad
\vec u_{\mathrm r}=\frac{\vec e_x+\vec e_y}{\sqrt2},
$$

and the axes are perpendicular, $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}=0$. The scalar-part formula gives $1=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}$, which is consistent with $\operatorname{Sc}\tilde U=1$. The eigenvalues $\lambda_\pm=1+i$ determine $\varrho,\theta_{\mathrm{pha}}$ and $\operatorname{Sc}\tilde U$, but not $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}}$ or the axes: with the eigenprojection absent, they determine almost nothing of the polar word. The polar word itself is unique, because the element is fixed.

| Quantity | Value |
|---|---|
| $\lambda_+=\lambda_-$ | $1+i$ |
| $\varrho$ | $\sqrt2$ |
| $\theta_{\mathrm{pha}}$ | $\pi/4$ |
| $\operatorname{Sc}\tilde U$ | $1$ |
| $\operatorname{Vect}\tilde U\cdot\operatorname{Vect}\tilde U$ | $0$ |
| $\theta_{\mathrm{bst}}$ | $\operatorname{arcosh}2=1.3169578969$ |
| $\theta_{\mathrm{rot}}$ | $\arccos(1/3)=1.2309594173$ |
| $\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ | $0$ |
| Spectral decomposition | none: Jordan block |
| Polar decomposition | exists and is unique |

The example is the simplest case in which the two decompositions have different domains: the polar word exists, the two-term spectral decomposition does not, and the eigenvalues are repeated.

## A Worked Example at the Wall

Take

$$
\tilde Q=e_t+\vec e_x+i\vec e_y.
$$

Then $Q_t=1$, $\vec Q_{\mathrm{nil}}=\vec e_x+i\vec e_y$, $\vec Q_{\mathrm{nil}}^2=0$, $N=1$, $\varrho\,e^{i\theta_{\mathrm{pha}}}=1$, $\varrho=1$, $\theta_{\mathrm{pha}}=0$ and $\varepsilon=1$. The word is

$$
\theta_{\mathrm{bst}}=2\operatorname{arcosh}\sqrt2,
\qquad
\theta_{\mathrm{rot}}=\frac{\pi}{2},
\qquad
\vec u_{\mathrm b}=\frac{\vec e_y+\vec e_z}{\sqrt2},
\qquad
\vec u_{\mathrm r}=\frac{e_t+\vec e_x}{\sqrt2},
$$

and the polar factors are

$$
\tilde U_{\mathrm b}=\sqrt2\,e_t+i\frac{\vec e_y+\vec e_z}{\sqrt2},
\qquad
\tilde u_{\mathrm r}=\frac{e_t+\vec e_x}{\sqrt2}.
$$

In the matrix model,

$$
N=\mathsf M(\vec Q_{\mathrm{nil}})=
\begin{pmatrix}
0 & -2i\\
0 & 0
\end{pmatrix}.
$$

A Jordan chain is $\zeta=(2i,0)$ and $\eta=(0,-1)$; then $\zeta=(2i,0)$ is the eigenvector and $N\eta=\zeta$. In the basis $(\zeta,\eta)$,

$$
\mathsf M_{(\zeta,\eta)}(\tilde Q)
=
\begin{pmatrix}
1 & 1\\
0 & 1
\end{pmatrix},
\qquad
\mathsf M_{(\zeta,\eta)}(\tilde U_{\mathrm b})
=
\frac{1}{\sqrt2}
\begin{pmatrix}
3 & \tfrac12\\
2 & 1
\end{pmatrix},
\qquad
\mathsf M_{(\zeta,\eta)}(\tilde u_{\mathrm r})
=
\frac{1}{\sqrt2}
\begin{pmatrix}
1 & \tfrac12\\
-2 & 1
\end{pmatrix}.
$$

The two factor matrices are not triangular, and neither preserves the eigenline $\mathbb{C}(1,0)$. Their product is

$$
\frac12
\begin{pmatrix}
3 & \tfrac12\\
2 & 1
\end{pmatrix}
\begin{pmatrix}
1 & \tfrac12\\
-2 & 1
\end{pmatrix}
=
\begin{pmatrix}
1 & 1\\
0 & 1
\end{pmatrix},
$$

which is the unipotent block. The example shows the two readings side by side: the Jordan basis gives the element a triangular form, and the polar word gives it a positive and a $*$-unitary factor, neither of which is triangular in that basis.

## Summary

For a biquaternion unit $\tilde Q=Q_te_t+\vec Q$ with distinct eigenvalues, the eigenvalue decomposition and the complete polar decomposition are related by

$$
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}
=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r},
\qquad
\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}\Bigl(U_t\pm i\bigl(\vec U\cdot\vec U\bigr)^{1/2}\Bigr),
$$

with

$$
Q_t^2+Q_x^2+Q_y^2+Q_z^2=\lambda_+\lambda_-=\varrho^2e^{2i\theta_{\mathrm{pha}}},
$$

$$
\lambda_++\lambda_-=2\varrho e^{i\theta_{\mathrm{pha}}}\operatorname{Sc}\tilde U
=2\varrho e^{i\theta_{\mathrm{pha}}}\Bigl(\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}\Bigr).
$$

The eigenvalues determine the scalar factor $\varrho e^{i\theta_{\mathrm{pha}}}$ and the two eigenvalues $U_t\pm i(\vec U\cdot\vec U)^{1/2}$ of the unit factor, equivalently its scalar part $\operatorname{Sc}\tilde U$ and $D=(\vec U\cdot\vec U)^{1/2}$. They do not determine the individual values of $\theta_{\mathrm{bst}}$, $\theta_{\mathrm{rot}}$ and the angle between the axes that produce $\operatorname{Sc}\tilde U$, nor the two axes; the eigenprojections, equivalently the Cartan decomposition of the unit factor, carry the remaining data. In the parallel-axis case the eigenvalues determine the rapidity and the angle, and the common axis remains free; in the general case they leave a four-real-dimensional family, one real degree of freedom in the triple $(\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})$ and three in the pair of axes.

### Main Results

| Result | Expression |
|---|---|
| Eigenvalues from polar data | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}\bigl(U_t\pm i(\vec U\cdot\vec U)^{1/2}\bigr)$ |
| Scalar factor | $\varrho=\sqrt{\lvert\lambda_+\lambda_-\rvert}$, $\theta_{\mathrm{pha}}=\tfrac12\operatorname{Arg}(\lambda_+\lambda_-)$ |
| Unit factor eigenvalues | $U_t\pm i(\vec U\cdot\vec U)^{1/2}=\lambda_\pm/(\varrho e^{i\theta_{\mathrm{pha}}})$ |
| Scalar part | $\operatorname{Sc}\tilde U=\dfrac{\lambda_++\lambda_-}{2\varrho e^{i\theta_{\mathrm{pha}}}}=\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}-i(\vec u_{\mathrm b}\cdot\vec u_{\mathrm r})\sinh\frac{\theta_{\mathrm{bst}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2}$ |
| Product | $\lambda_+\lambda_-=Q_t^2+Q_x^2+Q_y^2+Q_z^2=\varrho^2e^{2i\theta_{\mathrm{pha}}}$ |
| Sum | $\lambda_++\lambda_-=2\varrho e^{i\theta_{\mathrm{pha}}}\operatorname{Sc}\tilde U$ |
| Eigenprojections | $\tilde\Pi_{\mathrm{id},++}=\dfrac{\tilde U-\bigl(U_t- i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}{+2i(\vec U\cdot\vec U)^{1/2}},\quad \tilde\Pi_{\mathrm{id},--}=\dfrac{\tilde U-\bigl(U_t+ i(\vec U\cdot\vec U)^{1/2}\bigr)e_t}{-2i(\vec U\cdot\vec U)^{1/2}}$ |
| Polar factors from spectrum | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++}+\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}$, then $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ |
| Formal exponent | $\tilde Q_{\log}=\ln \varrho+i\theta_{\mathrm{pha}}+i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}+\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$; its exponential is $\tilde Q$ only when the axes commute or one angle vanishes |
| Parallel axes | $\lambda_\pm=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm i\theta_{\mathrm{rot}}/2\mp\theta_{\mathrm{bst}}/2}$ for $\vec u_{\mathrm b}=\vec u_{\mathrm r}$; the signs of $\theta_{\mathrm{rot}}$ are exchanged for $\vec u_{\mathrm b}=-\vec u_{\mathrm r}$ |
| General axes | one real degree of freedom in $\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}$ beyond $\lambda_\pm$; the axes carry the rest |
| Domain | polar on all units; spectral only when $Q_x^2+Q_y^2+Q_z^2\neq0$, or $\vec Q=0$ |
| Kernel of $\exp$ | diagonalisable elements with eigenvalues in $2\pi i\mathbb{Z}$; not a subgroup |
| Fibre of $\exp$ | $\mathbb{Z}^2$ in the distinct case; a translate of the kernel in the scalar case; discrete in the scaled unipotent case |
| Zero divisors | spectral, not polar |
| Zero element | spectral, not polar |
| non-scalar elements | polar, not spectral |
| Nilpotent elements | no polar word, no spectrum |
| Exponential on eigenprojections | a true logarithm acts by $\lambda_+\tilde\Pi_{\mathrm{id},++},\quad \lambda_-\tilde\Pi_{\mathrm{id},--}$; the polar exponent does so when the axes commute or one angle vanishes |
| Polar word | a section of the word map, not of the exponential |
| spectrum, wall | one eigenvalue $Q_t$, algebraic multiplicity two, geometric multiplicity one |
| eigenbasis, wall | none on the non-scalar part; every basis on the scalar line |
| replacement | a Jordan chain $\zeta,\eta$ with $\vec Q_{\mathrm{nil}}\zeta=0$ and $\vec Q_{\mathrm{nil}}\eta=\zeta$ |
| matrix form, wall | $Q_t\begin{pmatrix}1&1\\0&1\end{pmatrix}$ in the chain |
| polar factors, wall | $\tilde U_{\mathrm b}$ and $\tilde u_{\mathrm r}$ do not preserve the chain in general |
| factor eigenvalues | $e^{\pm\theta_{\mathrm{bst}}/2}$ and $e^{\pm i\theta_{\mathrm{rot}}/2}$; the product has the double eigenvalue $\varepsilon$ |
| data carried by the spectrum, wall | only $Q_t$ and $\varepsilon$ |
| data carried by the word, wall | the two angles and the orthogonal frame, with the rigidity relation |

The first block translates the two readings off the wall; the second block records the wall, where the eigenbasis is replaced by a Jordan chain.

### The Dictionary Across the Three Algebras

The table compares the three relation articles; in the split-complex column, $\sigma_\pm=\operatorname{sgn}\lambda_\pm$; in the biquaternion column, $\tilde U=U_te_t+\vec U=\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ is the unit factor and $\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$.

| Feature | Split-complex | Reduced biquaternion | Biquaternion |
|---|---|---|---|
| Eigenvalues | $\lambda_\pm=q\pm q'$ | $\lambda_{\pm} = Q_t \mp iQ_r$ | $\lambda_\pm=Q_t\pm i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}$ |
| Eigenprojections | fixed $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | fixed $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | variable $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ |
| Polar parameters | $\varrho,\theta_{\mathrm{bst}},\epsilon$ | $\varrho,\theta_{\mathrm{bst}},\theta_{\mathrm{pha}},\theta_{\mathrm{phb}}$ | $\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{bst}},\theta_{\mathrm{rot}},\vec u_{\mathrm b},\vec u_{\mathrm r}$ |
| Eigenvalues from polar data | $\sigma_\pm \varrho e^{\pm\theta_{\mathrm{bst}}}$ | $\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm(\theta_{\mathrm{bst}}+i\theta_{\mathrm{phb}})}$ | $\varrho e^{i\theta_{\mathrm{pha}}}\bigl(U_t\pm i(\vec U\cdot\vec U)^{1/2}\bigr)$ |
| Polar factors from spectrum | $\varrho$, $\epsilon=\sigma_+\Pi_{\mathrm{id},++}+\sigma_-\Pi_{\mathrm{id},--}$, $e^{\theta_{\mathrm{bst}} j}=e^{\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},++}+e^{-\theta_{\mathrm{bst}}}\Pi_{\mathrm{id},--}$ | $\breve M_{\mathrm{mod}}=\varrho_+\Pi_{\mathrm{id},++}+\varrho_-\Pi_{\mathrm{id},--}$, $u=e^{i\theta_+}\Pi_{\mathrm{id},++}+e^{i\theta_-}\Pi_{\mathrm{id},--}$ | $\tilde U=\dfrac{\lambda_+}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},++}+\dfrac{\lambda_-}{\varrho e^{i\theta_{\mathrm{pha}}}}\tilde\Pi_{\mathrm{id},--}$, $\tilde U_{\mathrm b}=(\tilde U\tilde U^*)^{1/2}$, $\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U$ |
| Discrete data | $\epsilon\in(\mathbb{Z}/2)^2$ | lattice $\Lambda$ in $(\theta_{\mathrm{pha}},\theta_{\mathrm{phb}})$ | none |
| Polar domain | $q^2-q'{}^2\neq0$ | $Q_t^{2} + Q_r^{2} \neq 0$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ |
| Spectral domain | all $Q$ | all $\breve Q$ | $Q_x^2+Q_y^2+Q_z^2\neq0$, or $\vec Q=0$ |
| Zero divisors | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| Zero element | spectral, no polar word | spectral, no polar word | spectral, no polar word |
| non-scalar elements | absent | absent | polar word, no two-term spectrum |
| Nilpotent elements | absent | absent | no polar word, no spectrum |

Read down a column for one algebra and across a row for one concept. The first three rows are the common pattern: two eigenvalues, two eigenprojections, a polar word. The fourth and fifth rows are the dictionary: explicit in the two commutative cases, and obstructed here by the variable eigenprojections and the scalar-part formula. The last rows record the domain and the degeneracies; the biquaternion column is the only one in which the spectral and polar domains are not nested.

### What the Example Shows

- The Jordan chain exists and is explicit, but it is not unique.
- The polar factors are full matrices in the chain, not diagonal or triangular ones.
- The product of the two factor matrices is the unipotent block, so the defect of the element is invisible in the spectrum but visible in the off-diagonal entries of the factors.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion |
| $Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $\lambda_\pm=Q_t\pm i\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{1/2}$ | the eigenvalues |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$ | the eigenprojections |
| $\vec{Ζ}=-i\vec Q\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)^{-1/2}$ | the pure root of $+1$ |
| $Q_t^2+Q_x^2+Q_y^2+Q_z^2=\lambda_+\lambda_-$ | the reduced product |
| $\varrho=\bigl\lvert Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr\rvert^{1/2}$ | the scale |
| $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ | the phase |
| $\theta_{\mathrm{bst}}\ge0$ | the rapidity |
| $\theta_{\mathrm{rot}}\in[0,2\pi]$ | the rotor angle |
| $\vec u_{\mathrm b},\vec u_{\mathrm r}$ | the boost and rotor axes |
| $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}})$ | the unit factor |
| $\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$ | the boost |
| $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | the rotor |
| $U_t=\operatorname{Sc}\tilde U$, $\vec U=\operatorname{Vect}\tilde U$ | its scalar and vector parts |
| $\operatorname{Sc}$, $\operatorname{Vect}$ | scalar part, vector part |
| $\operatorname{Arg}$ | the principal argument in $(-\pi,\pi]$ |
| $\Sigma_{10}$ | the N-Regular Non-Radial Stratum, the scaled unipotent stratum |
| $\vec Q_{\mathrm{nil}}=\vec Q/Q_t$ | the null vector of the normal form, $\vec Q_{\mathrm{nil}}^2=0$ |
| $\varepsilon=Q_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})=\pm1$ | the sign of the scalar part of the unit factor |
| $\zeta,\eta$ | a Jordan chain, $\vec Q_{\mathrm{nil}}\zeta=0$, $\vec Q_{\mathrm{nil}}\eta=\zeta$ |

## Further Reading

- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word, the Cartan decomposition, existence and uniqueness, the group law, and the exact logarithm on the wall.
- [Worked Examples of the Complete Polar Decomposition of an N-Regular Biquaternion](worked-examples-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the numerical cases of the word, off the wall and on it.
- [Worked Examples of the Complete Polar Decomposition in the Eigenbasis of an N-Regular Biquaternion](worked-examples-of-the-complete-polar-decomposition-in-the-eigenbasis-of-an-n-regular-biquaternion.html), for the same cases read in the eigenbasis and in the Jordan chain.
- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html), §*The Eigenvalues* and §*The Eigenprojectors*, for the spectrum and the eigenprojections.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the four strata, the discriminants, and the degenerate cone.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the chain selected by the Hermitian form.
- [Biquaternion Elementary Functions](biquaternion-elementary-functions.html), for the exponential, the logarithm, the kernel and the principal branch.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the modulus and the unit factor.
- [Relations between Polar Decomposition and Eigenbasis of a Split-Complex Number](relations-between-polar-decomposition-and-eigenbasis-of-a-split-complex-number.html), for the real two-dimensional analogue.
- [Relations between Polar Decomposition and Eigenbasis of a Reduced Biquaternion](relations-between-polar-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the commutative four-dimensional analogue.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the notation.
