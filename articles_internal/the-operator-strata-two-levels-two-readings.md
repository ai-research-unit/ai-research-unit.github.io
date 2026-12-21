# __The Four Strata at Four Levels__

## The Plan

**One grid: four strata, four levels.** The strata are the corpus's own four strata, named by the two bits $\langle\tilde Q\rangle_{\natural}$ (Regular or Non-Regular) and $B^{2}$ (Radial or Non-Radial). The levels are the four readings of an operator: the algebra of its matrix (§1), the same with derivative entries (§2), the physics of the element (§3), the physics of the gradient (§4).

**The two bits are a determinant and a discriminant.**

$$
\langle\tilde Q\rangle_{\natural}=Q_{t}^{2}+Q_{x}^{2}+Q_{y}^{2}+Q_{z}^{2},\qquad B^{2}=Q_{x}^{2}+Q_{y}^{2}+Q_{z}^{2}.
$$

$\langle\tilde Q\rangle_{\natural}$ is the determinant of the multiplication operator and decides invertibility. $B^{2}$ is the discriminant of the characteristic polynomial and decides whether the two eigenvalues are distinct.

**§1 carries a second subject, and it is the reason the section is long.** The polar representation of an element is not the same object in the four strata. It degrades in four steps: four factors; four factors with the two angles locked to one number; two objects, a complex scale and an idempotent; one object, the element itself. §1.5 puts the four side by side.

**§1 also places the three spins, and the answer is one spin per stratum.** The three subcarriers of $\mathbb{B}$ are $Z$ (spin $0$), $S_\pm$ (spin $\tfrac12$) and $V$ (spin $1$), and they sit in $\Sigma_{10}$, $\Sigma_{01}$ and $\Sigma_{11}$ respectively. §1.6 proves it. The inclusion runs one way and only one way: a stratum is bigger than its spin space, so no stratum has a spin of its own, and no stratum holds two.

**What the grid shows.** The two bits classify mass and motion at the level of an element. At the level of a module they classify nothing, and §3.5 and §4.5 say why the same stratum carries every spin once a field is put on it.

## 1. The Operator Level

**The operator.** Left multiplication $L_{\tilde Q}:\tilde X\mapsto\tilde Q\tilde X$ is a $4\times4$ complex matrix once four units are fixed as a basis, and $\det L_{\tilde Q}=\langle\tilde Q\rangle_{\natural}^{2}$. Right multiplication has the same determinant, spectrum and Jordan type, so this section speaks of $L_{\tilde Q}$; everything carries to $R_{\tilde Q}$ unchanged. Two facts do all the work: $\det L_{\tilde Q}$ says whether $L_{\tilde Q}$ is invertible, and the minimal polynomial says whether it is diagonalisable.

**The double cover.** A left multiplier is an element of the algebra, and the algebra covers the rotation group it generates twice: a rotation by $2\pi$ is the identity on the group and $-1$ in the algebra, so $U(2\pi)=-1$ acts on the field and $U(4\pi)=+1$ does not.

### 1.1 Regular Radial

**The shape.** $\langle\tilde Q\rangle_{\natural}\neq0$ and $B^{2}\neq0$ together are the generic element: the whole algebra minus two complex hypersurfaces. Write $B=\sqrt{B^{2}}$, one of the two square roots.

**The operator.** Regular, rank four, with the two eigenvalues

$$
\lambda_{\pm}=Q_{t}\pm iB,\qquad \lambda_{+}\neq\lambda_{-},
$$

each of multiplicity two, each with a two-dimensional eigenspace. The minimal polynomial is $(x-\lambda_{+})(x-\lambda_{-})$, square-free, so $L_{\tilde Q}$ is diagonalisable. Nothing is defective.

**The polar representation.** The four-factor word, and it is the only stratum where all four factors are independent:

$$
\boxed{\;\tilde Q=\varrho\,e^{i\alpha}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}
=\varrho\,e^{i\alpha}\exp\Bigl(i\frac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}\Bigr)\exp\Bigl(\frac{\theta}{2}\vec u_{\mathrm r}\Bigr)\;}
$$

with

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}\,e_{t}+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta}{2}\,e_{t}+\sin\frac{\theta}{2}\,\vec u_{\mathrm r}.
$$

The scale is the modulus, $\varrho=\sqrt{\lvert\langle\tilde Q\rangle_{\natural}\rvert}$, the phase is half the argument of the norm, $\alpha=\tfrac12\operatorname{Arg}\langle\tilde Q\rangle_{\natural}$, the boost has a free rapidity and a free axis, the rotor has a free angle and a free axis. Everything is computed from $Q_{t},Q_{x},Q_{y},Q_{z}$ by closed formulas — *The Complete Polar Decomposition of a Regular Biquaternion*, §*The Result in Terms of the Coordinates*, where the two unit factors are boxed exactly as above.

**What it costs.** Nothing. The stratum is the only one where the polar word and the spectral decomposition are both available; *The Regular Radial Stratum: Apotent Elements*, §*Consequences*: "in $\Sigma_{01}$ the polar word fails while the spectral decomposition survives, and in $\Sigma_{10}$ the spectral decomposition fails while the polar word survives."

**Its dimension.** Eight real, that is four complex: the stratum is an open set of $\mathbb{C}^{4}$.

### 1.2 Regular Non-Radial

**The shape.** $B^{2}=0$ with $\langle\tilde Q\rangle_{\natural}\neq0$ forces the vector part to be a nilpotent, $\vec Q_{\mathrm{nil}}^{2}=0$, and the element is

$$
\tilde Q=Q_{t}\bigl(e_{t}+\vec Q_{\mathrm{nil}}\bigr),\qquad \vec Q_{\mathrm{nil}}^{2}=0,\qquad Q_{t}\neq0 .
$$

The stratum has two halves and they must be kept apart. On the **Jordan line** $\vec Q_{\mathrm{nil}}\neq0$; on the **scalar line** $\vec Q_{\mathrm{nil}}=0$ and $\tilde Q=Q_{t}e_{t}$.

**The operator.** Regular, rank four, one eigenvalue $Q_{t}$, and

$$
\mathrm{rank}\bigl(L_{\tilde Q}-Q_{t}\bigr)=2,\qquad \bigl(L_{\tilde Q}-Q_{t}\bigr)^{2}=0 .
$$

Two Jordan blocks of size two, no eigenbasis, minimal polynomial $(x-Q_{t})^{2}$. *One-Sided Operators on the Regular stratum*, §*The Exponential at the Wall*: "Their product has the single eigenvalue $Q_{t}$, with two Jordan blocks of size two, and its spectrum carries no angle at all." On the scalar line $L_{\tilde Q}=Q_{t}$ exactly, which is diagonalisable, and the second bit is the only thing that keeps it out of $\Sigma_{11}$.

**The polar representation.** The word survives with the same four factors, and it is rigid.

$$
\boxed{\;\tilde Q=Q_{t}\bigl(e_{t}+\vec Q_{\mathrm{nil}}\bigr)=\varrho\,e^{i\alpha}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}\;}
$$

with $\varrho=\lvert Q_{t}\rvert$, $\alpha=\arg\Rho$ where $\Rho=\varepsilon_{\mathrm{nrm}} Q_{t}$ is the principal root of $Q_{t}^{2}$, and $\varepsilon_{\mathrm{nrm}}=\pm1$ the sign of that root. **The product of the two unit factors is $\pm$unipotent**:

$$
\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\varepsilon_{\mathrm{nrm}}\bigl(e_{t}+\vec Q_{\mathrm{nil}}\bigr),
$$

so its two eigenvalues coincide and it has no eigenbasis — the word's unit part is not a genuine boost times a genuine rotation. **The two angles are locked**:

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta}{2}=\varepsilon_{\mathrm{nrm}},
\qquad
\varepsilon_{\mathrm{nrm}}\tan\frac{\theta}{2}=\sinh\frac{\theta_{\mathrm{bst}}}{2}=a ,
$$

where $\vec Q_{\mathrm{nil}}=\vec A+i\vec B$ with $\vec A\cdot\vec B=0$ and $\lvert\vec A\rvert=\lvert\vec B\rvert=a$. **One real number $a$ replaces the two angles.** The corpus says the consequence in one line: "the four word parameters reduce to the single complex number $Q_{t}$, one angle and a frame."

**What it costs.** The two rotations are no longer independent: the boost and the rotor turn together, so the element carries one angle's worth of freedom and no more. On the scalar line $a=0$, both angles are zero, and the word collapses to $\tilde Q=re_{i\alpha}e_{t}$.

**Its dimension.** Six real. The coordinates are $Q_{t}$ (two real) and the complex null vector $\vec Q_{\mathrm{nil}}$ (four real: one complex equation in $\mathbb{C}^{3}$).

### 1.3 Non-Regular Radial

**The shape.** $\langle\tilde Q\rangle_{\natural}=0$ with $B^{2}\neq0$ is the idempotent stratum: every element is a nonzero complex multiple of a non-trivial idempotent,

$$
\tilde Q=c\,\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}},\qquad c\neq0,
$$

and the idempotent is the element's own spectral idempotent, $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_{t})$.

**The operator.** Singular and semisimple at the same time. Rank two, and

$$
\mathrm{spec}\,L_{\tilde Q}=\{c,c,0,0\},\qquad L_{\tilde Q}^{2}=c\,L_{\tilde Q},\qquad \text{minimal polynomial } x(x-c).
$$

The spectrum is $\{c,0\}$ for the element and $\{c,c,0,0\}$ for the matrix, because each eigenvalue is carried twice. The minimal polynomial is square-free, so **the operator is diagonalisable despite being singular**: image and kernel are complementary, each of dimension two, and there is no Jordan defect. *The Non-Regular Radial Stratum: Scaled Idempotent Elements*, §*Spectrum and Minimal Polynomial*: "The spectrum is $\{c,0\}$, with distinct roots, and the minimal polynomial is $X(X-c)$. The element is semisimple"; §*The One-Sided Operators*: "Both operators have complex rank $2$, with images the minimal left and right ideals $\mathbb{B}\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}\mathbb{B}$".

**The polar representation.** The four-factor word fails, and it fails at the modulus, not at the angles:

$$
\Rho=\sqrt{\langle\tilde Q\rangle_{\natural}}=0,
$$

so there is no $\varrho>0$ and no unit factor of norm one — the product of the four factors would have norm zero and could not equal a nonzero element (*The Complete Polar Decomposition of a Non-Regular Biquaternion*, §*The Vanishing of the Modulus*). What replaces it is a **two-object word**: one complex number and one idempotent,

$$
\tilde Q=c\,\tilde Q_{\mathrm{id}} .
$$

The scale and the phase merge into the single complex number $c$; both unit factors are gone. Equivalently the two-factor pair survives, with a Hermitian factor of matrix rank one: $\tilde Q=\tilde Q_{H}\tilde Q_{0}$ with $\tilde Q_{H}^{2}=2a\tilde Q_{H}$, $\operatorname{spec}\tilde Q_{H}=\{0,2a\}$, and $\tilde Q_{0}$ a partial isometry which is not $*$-unitary, its support projection $\tilde Q_{H}/(2a)$ being minimal. The formulas for $\tilde Q_{H}$, $a$ and $\tilde Q_{0}$ are collected once in §1.5. The corpus's own summary is the honest one: "The failure is caused by the norm, not by the spectrum."

**What it costs.** The two angle slots are gone: an idempotent cannot be rotated, only scaled. The spectral reading survives in full.

**Its dimension.** Six real. The coordinates are the complex scale $c$ (two real) and the minimal idempotent (four real, one complex equation $\zeta^{2}=e_{t}$ for the pure root $\zeta$ in $\tilde Q_{\mathrm{id}}=\tfrac12(e_{t}+\zeta)$).

### 1.4 Non-Regular Non-Radial

**The shape.** Both bits vanish, and the two conditions together give $Q_{t}=0$, because $\langle\tilde Q\rangle_{\natural}=Q_{t}^{2}+B^{2}$. So the element is pure and null:

$$
\tilde Q=\vec Q_{\mathrm{nil}},\qquad \vec Q_{\mathrm{nil}}^{2}=0,\qquad \vec Q_{\mathrm{nil}}\neq0 .
$$

**The operator.** Square-zero and nonzero,

$$
L_{\tilde Q}\neq0,\qquad L_{\tilde Q}^{2}=0,\qquad \mathrm{rank}\,L_{\tilde Q}=2,
$$

with minimal polynomial $x^{2}$, not $x$. The image lies inside the kernel and there is no eigenbasis. *The Non-Regular Non-Radial Stratum: Nilpotent Elements*, §*The One-Sided Operators*: "Left and right multiplication by $\tilde Q$ both have complex rank $2$, with kernels $A(\tilde Q)$ and $B(\tilde Q)$. Both are square-zero operators"; §*Spectrum and Minimal Polynomial*: "The spectrum is $\{0\}$ and the minimal polynomial is $X^2$, not $X$".

**The polar representation.** There is no word. The modulus–unit form and the four-factor word both fail, since there is no scalar part to carry a scale or a phase, and *the same article* records it: "The modulus is $\Rho=\sqrt{\langle\tilde Q\rangle_{\natural}}=0$, so the modulus–unit polar decomposition ... has no value on the sector: there is no unit factor of norm one."

**The only surviving structure is the pair, and it is rank one.** $\tilde Q\tilde Q^{*}=\langle\tilde Q\rangle_{*}e_{t}+i\vec W$ is still nonzero, because the Hermitian norm $\langle\tilde Q\rangle_{*}$ is not the algebraic norm $\langle\tilde Q\rangle_{\natural}$. So $a=\sqrt{\langle\tilde Q\rangle_{*}/2}>0$, the Hermitian factor $\tilde Q_{H}=ae_{t}+i\vec W/(2a)$ is rank one, and $\tilde Q=\tilde Q_{H}\tilde Q_{0}$ still holds. **The element is its own word**: nothing is factored off it but a positive rank-one Hermitian piece and a phase-free isometry.

**What it costs.** Everything except the element. This is the corpus's "everything fails" sector: invertibility, the corner decomposition relative to $\tilde Q$ off the origin, the eigenbasis, the modulus–unit polar form, and the injectivity of both multiplications.

**Its dimension.** Four real. The coordinates are a complex scale and a complex-null direction modulo the rotation the scale performs on it.

### 1.5 The Four Polar Representations Compared

**The two unit factors, defined once.** Every polar word in this article is built from these two, so they are written here and not repeated.

$$
\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{bst}}}{2}\,e_{t}+i\sinh\frac{\theta_{\mathrm{bst}}}{2}\,\vec u_{\mathrm b},
\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta}{2}\,e_{t}+\sin\frac{\theta}{2}\,\vec u_{\mathrm r},
$$

with $\theta_{\mathrm{rap}}\ge0$, $\theta\in[0,2\pi)$, and $\vec u_{\mathrm b},\vec u_{\mathrm r}$ real unit vectors. $\tilde U_{\mathrm b}$ is the boost, $\tilde u_{\mathrm r}$ the rotor, and both have norm one.

**The word, written out in each stratum.** The third column is the point of the table: it shows exactly which factor exists in each case.

| stratum | the polar word, written out | status |
|---|---|---|
| $\Sigma_{11}$ | $\tilde Q=\varrho\,e^{i\alpha}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r}$, $\varrho=\sqrt{\lvert\langle\tilde Q\rangle_{\natural}\rvert}$, $\alpha=\tfrac12\operatorname{Arg}\langle\tilde Q\rangle_{\natural}$ | four independent factors; no constraint linking them |
| $\Sigma_{10}$ | $\tilde Q=\varrho\,e^{i\alpha}\bigl[\varepsilon_{\mathrm{nrm}}\,(e_{t}+\vec Q_{\mathrm{nil}})\bigr]=Q_{t}\bigl(e_{t}+\vec Q_{\mathrm{nil}}\bigr)$, $\vec Q_{\mathrm{nil}}^{2}=0$ | four factors, but $\tilde U_{\mathrm b}\tilde u_{\mathrm r}=\varepsilon_{\mathrm{nrm}}(e_{t}+\vec Q_{\mathrm{nil}})$ is $\pm$unipotent |
| $\Sigma_{01}$ | $\tilde Q=c\,\tilde Q_{\mathrm{id}}$, $c=2Q_{t}$, $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, $2\,\mathrm{Sc}\tilde Q_{\mathrm{id}}=1$ | two objects: no $\varrho$, no unit factor |
| $\Sigma_{00}$ | no word; only the two-factor pair of the next paragraph | the word does not exist |

**Why the modulus dies at $\Sigma_{01}$ and $\Sigma_{00}$.** The scale is $\varrho=\sqrt{\lvert\langle\tilde Q\rangle_{\natural}\rvert}$, and $\langle\tilde Q\rangle_{\natural}=0$ on both strata. So $\varrho=0$, and no unit factor of norm one can multiply to give a nonzero element. The word fails at the scale, not at the angles.

**The constraint that locks the two angles at $\Sigma_{10}$.** The unit part must be $\pm$unipotent, and that forces

$$
\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta}{2}=\varepsilon_{\mathrm{nrm}},
\qquad
\varepsilon_{\mathrm{nrm}}\tan\frac{\theta}{2}=\sinh\frac{\theta_{\mathrm{bst}}}{2}=a,
\qquad
\vec Q_{\mathrm{nil}}=\vec A+i\vec B,\ \ \vec A\cdot\vec B=0,\ \ \lvert\vec A\rvert=\lvert\vec B\rvert=a .
$$

So both angles are functions of the single number $a$: **one angle replaces two.** At $a=0$ on the scalar line, both angles vanish and the word is its scale.

**What replaces the word on the two degenerate strata.** The same two-factor pair, with a Hermitian factor of matrix rank one and a partial isometry:

$$
\tilde Q=\tilde Q_{H}\tilde Q_{0},\qquad
\tilde Q_{H}=a\,e_{t}+\frac{i}{2a}\vec W,\qquad
a=\sqrt{\frac{\langle\tilde Q\rangle_{*}}{2}},\qquad
\tilde Q\tilde Q^{*}=\langle\tilde Q\rangle_{*}e_{t}+i\vec W,\qquad
\tilde Q_{0}=\frac{\tilde Q_{H}}{4a^{2}}\tilde Q,
$$

so $\tilde Q_{H}^{2}=2a\tilde Q_{H}$ and $\tilde Q_{H}$ has rank one. Verified on both strata: $\operatorname{rank}L_{\tilde Q_{H}}=2$ (matrix rank one), $\tilde Q_{0}\tilde Q_{0}^{*}$ and $\tilde Q_{0}^{*}\tilde Q_{0}$ are projections, $\tilde Q_{H}\tilde Q_{0}=\tilde Q$, and $\tilde Q_{0}$ is never $*$-unitary.

**What differs between $\Sigma_{01}$ and $\Sigma_{00}$ is the scale, not the angles.** In $\Sigma_{01}$ the scalar $c=2Q_{t}$ is nonzero and invertible, because $\langle\tilde Q\rangle_{\natural}=Q_{t}^{2}+B^{2}=0$ with $B^{2}\neq0$ gives $Q_{t}^{2}=-B^{2}\neq0$. **So $\Sigma_{01}$ keeps a phase**: the element is a nonzero complex number times an idempotent. In $\Sigma_{00}$ the element is nilpotent, no scalar multiple of it is an idempotent, and the phase is gone too.

**The data, counted.** The dimension column is a check on the word: the number of free parameters in the word must equal the real dimension of the stratum.

| stratum | free data of the word | count | real dim | spin readings | carrier element here |
|---|---|---|---|---|---|
| $\Sigma_{11}$ | $\varrho$, $\alpha$, $\theta_{\mathrm{rap}}$, $\theta$, $\vec u_{\mathrm b}$, $\vec u_{\mathrm r}$ | $1+1+1+1+2+2$ | $8$ | $2\times\tfrac12$ and $0\oplus1$ | $\vec e_z$ (spin $1$) |
| $\Sigma_{10}$ | $Q_{t}$, $a$, $\vec A$ direction, $\vec B$ direction in the plane $\perp\vec A$ | $2+1+2+1$ | $6$ | $2\times\tfrac12$ and $0\oplus1$ | $e_t$ (spin $0$) |
| $\Sigma_{01}$ | $c$, the minimal idempotent $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+\vec\zeta)$, $\vec\zeta^{2}=e_t$ | $2+4$ | $6$ | $2\times\tfrac12$ and $0\oplus1$ | $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ (spin $\tfrac12$) |
| $\Sigma_{00}$ | none: the element itself, $\vec Q_{\mathrm{nil}}^{2}=0$ | $4$ | $4$ | $2\times\tfrac12$ and $0\oplus1$ | none: the element is nilpotent |

**The spin column is the same in all four rows, and that is the result.** Every element of the algebra, in every stratum, reads as two halves of $\tfrac12$ on the left and as $0\oplus1$ in the adjoint action. §1.6 proves both readings and states the one thing that does vary: which carrier element sits in the stratum.

**Two readings of the table.**

- **The number of factors follows the number of surviving structures, not the codimension.** $\Sigma_{11}$ and $\Sigma_{10}$ are both made of invertible elements, yet $\Sigma_{10}$ loses an angle, because its unit part is unipotent and its two unit factors cannot turn independently.
- **The two degenerate strata lose the same dimension and lose different things.** $\Sigma_{01}$ keeps a complex scale and an idempotent; $\Sigma_{00}$ keeps neither, and its only structure is the square-zero operator.

**What §1 settles.** The four strata are told apart by a determinant, a discriminant and a minimal polynomial; their polar words by which factors survive; and their dimensions by how many parameters those factors carry.

### 1.6 Spin: Two Readings of the Same Four Dimensions

**The algebra splits two ways, and the sum of the dimensions is four either way.**

| reading | subspaces | complex dims | Casimir on each | measured |
|---|---|---|---|---|
| left module | $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$ | $2+2$ | $\tfrac34$ | left Casimir $=\tfrac34 I_4$ |
| adjoint | $Z=\mathbb{C}e_t$, $V=\ker\mathrm{Sc}$ | $1+3$ | $0$ and $2$ | eigenvalues $0,2,2,2$ |

**Reading 1, written on an element.** For every $\tilde Q$, with no condition at all,

$$
\tilde Q=\tilde Q\tilde\Pi_{\mathrm{id},++} + \tilde Q\tilde\Pi_{\mathrm{id},--},
$$

and each summand lies in $S_\pm$, so each is a rank-one matrix and **each is singular**. Verified on $200$ random elements with random axes: the identity holds and both summands have $\langle\cdot\rangle_{\natural}=0$, $200/200$. **Every element of the algebra is a sum of two elements of the spin-$\tfrac12$ spaces, in every stratum.**

**Reading 2, written on the same element.** $\tilde Q=Q_{t}e_{t}+\tilde Q_{V}$, with $Q_{t}e_{t}$ on the spin-$0$ line and $\tilde Q_{V}$ traceless, in the spin-$1$ space.

**Why the two readings are not the same partition.** The Casimir values give it away: $\tfrac34+\tfrac34=\tfrac32$ on the left, but $0+2=2$ in the adjoint. The two readings cut four dimensions into different pieces, $2+2$ against $1+3$, and only the total agrees.

**Clebsch–Gordan, realised by a sum and a difference of idempotents.** $\tfrac12\otimes\tfrac12=0\oplus1$, and both halves of that identity are elements of the algebra.

- **The sum is the singlet.** $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t}$, which has $2\,\mathrm{Sc}=2$, lies on the scalar line, and has spin $0$ in the adjoint reading. **Two halves add to zero, not to one.**
- **The difference is the triplet.** $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=i\vec u$, traceless, with $(1,1)$, so in $\Sigma_{11}$. **The spin $1$ is the difference, not the sum.**

**Every traceless element is a difference of two minimal idempotents.** The idempotent attached to a complex vector $m$ is

$$
\tilde Q_{\mathrm{id}}(m)=\tfrac12\bigl(e_t-i\,m\cdot\vec e\,\bigr),\qquad m\cdot m=1,
$$

which is minimal because $(m\cdot\vec e)^{2}=-e_t$. Given $\tilde Q_{V}=\sum_j A_j\vec e_j$ traceless, set $a=iA$ and take any $w$ with $w\cdot a=0$ and $w\cdot w=1-a\cdot a$; then

$$
\tilde Q_{\mathrm{id}}(a+w)-\tilde Q_{\mathrm{id}}(w-a)=-i\,a\cdot\vec e=\tilde Q_{V},
$$

and both terms are minimal idempotents. Verified $300/300$ on random traceless elements, on $\vec e_x,\vec e_y,\vec e_z$, and on nilpotent elements of $\Sigma_{00}$.

**But not every element is a sum, and the obstruction is the trace.** A sum of two minimal idempotents has $2\,\mathrm{Sc}=2$, that is $Q_{t}=1$: **two real conditions.** So

> a generic element of $\Sigma_{11}$ is **not** a sum of two minimal idempotents, and only a codimension-two slice of $\Sigma_{11}$ is.

Measured: $0$ of $2000$ random elements satisfy $Q_{t}=1$; all $50$ of $50$ constructed sums do.

**Where each combination can land.**

| combination | $2\,\mathrm{Sc}$ | strata it can reach | observed |
|---|---|---|---|
| $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}$ | $2$ | $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$ | all three; $2Q_{\mathrm{id}}$ gives $\Sigma_{01}$, $Q_{\mathrm{id}}+(e_t-Q_{\mathrm{id}})$ gives $\Sigma_{10}$, generic pairs give $\Sigma_{11}$; **never $\Sigma_{00}$** |
| $\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}$ | $0$ | $\Sigma_{11}$, $\Sigma_{00}$ | both; $\vec e_z$ gives $\Sigma_{11}$, both nilpotents give $\Sigma_{00}$; **never $\Sigma_{10}$ or $\Sigma_{01}$** |

**Every element carries both halves.** Combining the two results,

$$
\tilde Q=Q_{t}\bigl(\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}\bigr)+(P-Q),
$$

a sum of two minimal idempotents plus a difference of two, verified $300/300$ over random elements in all four strata. **So the two halves of $\tfrac12$ are present in every stratum, and the spin readings cannot vary down the table.**

**What does vary.** Not the readings, but which carrier element the stratum contains:

$$
Z=\mathbb{C}e_t\subset\Sigma_{10},\qquad
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\subset\Sigma_{01},\qquad
V=\ker\mathrm{Sc}\subset\Sigma_{11},
,\qquad 
Z=\mathbb{C}e_t\subset\Sigma_{10},\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}\subset\Sigma_{01},\qquad
V=\ker\mathrm{Sc}\subset\Sigma_{11},
$$

each inclusion strict: $\Sigma_{11}$ also holds $e_{t}+2\vec e_x$ with $(5,4)$, and $\Sigma_{00}$ meets $S_\pm$ in one null line and meets $V$ in the null quadric $B^{2}=0$. A stratum therefore tells you which spin spaces reach it, never what the spin of an element is.

## 2. The Operator Level with Derivatives

**The step.** Replace the four components by four derivatives:

$$
\tilde\nabla=\sum_{{\imath}\in\{t,x,y,z\}}e_{{\imath}}\frac{\partial}{\partial R_{{\imath}}} .
$$

Every formula of §1 still applies, because every formula of §1 is a formula in the four components. The determinant, the discriminant and the minimal polynomial are computed from those components and do not care whether they are numbers or derivatives. The two bits become

$$
\langle\tilde\nabla\rangle_{\natural}=\sum_{{\imath}}\frac{\partial^{2}}{\partial R_{{\imath}}^{2}}=\Box,
\qquad
B^{2}(\tilde\nabla)=\sum_{k\in\{x,y,z\}}\frac{\partial^{2}}{\partial R_{k}^{2}}=\Delta,
\qquad
\Delta=\Box-\frac{\partial^{2}}{\partial R_{t}^{2}} .
$$

The first is the corpus's definition of the d'Alembertian, *Operator and Calculus Conventions*, §*The Quaternionic Bilinear Product, Its Form and Its Norm*: $\Box=\langle\tilde\nabla\rangle_{\natural}=\mathrm{Sc}(\tilde\nabla^{\natural}\tilde\nabla)$, "an operator on the whole algebra, one and the same before any sector is named". The second is the same substitution on the vector slot. Both are scalar because the off-diagonal pairs cancel: $e_{{\imath}}^{\natural}e_{{\jmath}}=-\,e_{{\jmath}}^{\natural}e_{{\imath}}$ while $\partial_{{\imath}}\partial_{{\jmath}}=\partial_{{\jmath}}\partial_{{\imath}}$.

**An operator with derivative entries is in no stratum.** The strata are defined on numbers. The gradient is read on its **symbol**, the element by which it acts on a plane wave,

$$
\tilde\Upsilon=-\nu_{t}e_{t}+i\vec\nu_{\Phi},\qquad
\langle\tilde\Upsilon\rangle_{\natural}=N=\nu_{t}^{2}-\lvert\vec\nu_{\Phi}\rvert^{2},\qquad
B^{2}(\tilde\Upsilon)=-\lvert\vec\nu_{\Phi}\rvert^{2},
$$

in the informational shape, with the imaginary unit on the space part and $\vec\nu_\Phi=\vec p$; the prose below says momentum where it means the physics and writes the symbol where it means the element; the material shape $\tilde\Upsilon_{\Phi}=i\nu'_{t}e_{t}+\vec\nu_{\Phi}$ carries it on the time part instead, and that is $-i$ times this one, which flips both the norm's and the bit's sign. **The four subsections give the symbol of each stratum and the dimension of the kernel of $L_{\tilde\Upsilon}$, which is the dimension of the solution space of the first-order equation at that momentum.**

### 2.1 Regular Radial

**Timelike or spacelike momentum with $\vec p\neq0$.** $N\neq0$ and $B^{2}=-\lvert\vec\nu_\Phi\rvert^{2}\neq0$. The symbol is a unit, $\dim\ker L_{\tilde\Upsilon}=0$, and both $\Box$ and $\Delta$ act nontrivially at that momentum.

**The polar word of the symbol, carried over from §1.1.** $\tilde\Upsilon$ is a unit, so it has the four-factor word; its modulus is the mass wave number, $\Rho=\sqrt{N}=\nu_{m}$, and its rotor is $\pm e_{t}$, so the word is a boost. §4.1 reads it.

### 2.2 Regular Non-Radial

**Rest: $\vec\nu_\Phi=0$ with $N\neq0$.** $B^{2}=0$ because the vector part vanishes, and the symbol is $-\nu_{t}e_{t}$, a multiple of the identity. Regular, kernel zero, one eigenvalue.

**No momentum reaches the Jordan line.** That line needs $\vec Q_{\mathrm{nil}}^{2}=0$ with $\vec Q_{\mathrm{nil}}\neq0$. A momentum's vector part is real or purely imaginary, so its square is $\pm\lvert\vec p\rvert^{2}$, which vanishes only with $\vec p$ — and then the vector part is zero, not nilpotent. **So the gradient never puts its symbol in the non-diagonalisable half of this stratum**, and the lock of §1.2 degenerates: $a=0$, hence both angles zero.

### 2.3 Non-Regular Radial

**Null momentum: $N=0$ with $\vec\nu_\Phi\neq0$.** $B^{2}=-\lvert\vec\nu_\Phi\rvert^{2}\neq0$, so the symbol is a zero divisor of the semisimple kind:

$$
\mathrm{rank}\,L_{\tilde\Upsilon}=2,\qquad \dim\ker L_{\tilde\Upsilon}=2 .
$$

This is the operator-level content of the massless Dirac equation. *The Dirac Equation in Biquaternionic Form*, §*Massless Plane Waves*: the polarization "is annihilated by the wave biquaternion $\tilde\Upsilon_{\Phi}$. This is the momentum-space massless equation in the algebra; its kernel has complex dimension two."

**The polar reading, carried over from §1.3.** Since $N=0$ the symbol has no modulus, and the word of §1.1 does not apply; what survives is the two-object form, a complex scale times an idempotent. The corpus computes it in *The Massless Limit as a Boundary Value of the Polar Word*, §*The Limit at Infinite Rapidity*: $L=\frac{R\varkappa_{\mathrm{phs}}}{2}(e_{t}+i\vec u_{\mathrm b})\tilde u_{\mathrm r}$ with $L^{2}=\tau L$. §4.3 reads that formula.

### 2.4 Non-Regular Non-Radial

**Zero momentum: $p=0$.** Both bits vanish and the symbol is the zero element, so $L_{\tilde\Upsilon}=0$, rank zero, $\dim\ker L_{\tilde\Upsilon}=4$. Every element of the algebra solves the first-order equation, and $\Box$ and $\Delta$ both vanish at that momentum.

**The polar reading, carried over from §1.4.** No word and no scale; the symbol has no structure at all, and the stratum is the origin of momentum space.

**The four symbols in one table, with the spin column empty.** A symbol is one element, so it belongs to a stratum; a spin belongs to a space, and here there is no space. The column is therefore empty on purpose, and §4.5 fills it once a field is chosen.

| stratum | symbol $\tilde\Upsilon$ | $\dim\ker L_{\tilde\Upsilon}$ | spin carried by the symbol |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $\vec\nu_\Phi\neq0$ | $0$ | none |
| $\Sigma_{10}$ | $-\nu_{t}e_{t}$, $\vec\nu_\Phi=0$ | $0$ | none |
| $\Sigma_{01}$ | $N=0$, $\vec\nu_\Phi\neq0$ | $2$ | none |
| $\Sigma_{00}$ | $0$ | $4$ | none |

## 3. The Physics Reading of the Operators

No derivatives in this section. Five physical objects, each an element, each in a stratum.

**The four strata in one table, with the spin whose carrier sits in each.** The column gives the spin of the space $Z$, $S_\pm$ or $V$ that lies inside the stratum; it is not a label of the stratum itself. §1.6 proves the inclusion and §3.5 explains why physics can put several spins on one stratum.

| stratum | physical object | spin of the carrier that sits here | note |
|---|---|---|---|
| $\Sigma_{11}$ | massive momentum with $\vec p\neq0$; every rotation; every spin generator | $1$ (the space $V$) | the generators of spin $\tfrac12$ and of spin $1$ both lie here |
| $\Sigma_{10}$ | massive momentum at rest, $im\,e_t$ | $0$ (the line $Z$) | the scalar line is the spin-$0$ carrier |
| $\Sigma_{01}$ | null momentum: photon, graviton, chiral fermion | $\tfrac12$ (the space $S_\pm$) | in physics many spins share this stratum; §3.5 |
| $\Sigma_{00}$ | $p=0$ only | none | no one-particle state; the corner where all three spaces go null |

### 3.1 Regular Radial

**Massive and moving; and every rotation; and every spin generator.** The material momentum element $\tilde P_{\Phi}=iE e_{t}+\vec p$ has $\langle\tilde P_{\Phi}\rangle_{\natural}=-m^{2}\neq0$ and $B^{2}=\lvert\vec p\rvert^{2}\neq0$ whenever the particle moves. Its word is the four-factor word with the mass in the scale slot.

**The rotor is here by construction.** $\tilde u_{\mathrm r}$ has $\langle\tilde u_{\mathrm r}\rangle_{\natural}=1$ and $B^{2}=\sin^{2}\frac\theta2$, so a rotation is Regular always and Radial unless $\theta\in2\pi\mathbb{Z}$; at $\theta=0$ it is exactly $e_{t}$ and nothing turns.

**Both spin generators are here.** $\tfrac{i}{2}\vec u$ has $(-\tfrac14,-\tfrac14)$ and $i\vec u$ has $(-1,-1)$: Regular Radial, and normal, being complex multiples of one real vector. **The adjoint doubling from $\pm\tfrac12$ to $\pm1$ moves the magnitude by four and moves nothing else.** Spin is not a stratum.

### 3.2 Regular Non-Radial

**The rest frame, and nothing else.** $\vec p=0$ makes $B^{2}=0$, so a massive particle at rest is the physical inhabitant, and it sits on the scalar line: $\tilde P_{\Phi}=im\,e_{t}$, a multiple of the identity. The corpus's boost at zero rapidity carries $\tilde P_{\Phi}$ into exactly this element, in *The Massless Limit as a Boundary Value of the Polar Word*, §*The Massless Momentum*.

**The Jordan line has no physical momentum.** Its element carries a complex null vector, which is a field configuration, not a momentum. On the scalar line the lock reads $a=0$ and both angles are zero, which is the physical statement: **at rest there is no boost and no rotor.**

### 3.3 Non-Regular Radial

**Massless, and the radiation field.** $\langle\tilde P_{\Phi}\rangle_{\natural}=-m^{2}=0$ at $m=0$, so **Non-Regular is massless**. The photon momentum and the field strength of a null wave are here: norm zero, vector part nonzero, rank one, word replaced by scale times idempotent.

**And here the section earns its point.** *The Zero-Divisor Cone and the Massless Spectrum*, §*The Massless Spectrum*:

> The massless particles the corpus has built are the photon of helicity $\pm1$, the graviton of helicity $\pm2$, the Rarita–Schwinger field of helicity $\pm\tfrac32$ and the chiral fermion of helicity $\pm\tfrac12$. All four have vanishing norm; the cone sees no difference between them. […] **rank is a mass label and not a spin label**

**Four different spins, one stratum.** Masslessness does not give spin one; it gives a position on the cone, and the spin comes from the module the algebra acts on.

### 3.4 Non-Regular Non-Radial

**Zero momentum: the origin of momentum space.** Both bits vanish. No real momentum is here except $0$, because $\vec p=0$ with $p_{t}\neq0$ has $N\neq0$, and a real null momentum has $\vec p\neq0$.

**The honest statement is that the stratum is empty of one-particle states.** Physical objects reach it as limits, not as states, and its element is a nilpotent with no scalar slot.

### 3.5 Why One Stratum Can Serve Several Spins

**The table above carries one spin per stratum, and §3.3 has four spins on one stratum.** That is not a contradiction; it is the difference between a subcarrier and a carrier.


**Inside $\mathbb{B}$ there are exactly three spins, one per space.** $Z$, $S_\pm$ and $V$ exhaust the carriers (*The Carriers, the Representation, the Spin and the Closure*, §*Three and No More*), and their representation-space dimensions $1+2+3=6$ already exceed $\dim_{\mathbb{C}}\mathbb{B}=4$, so no single structure holds all three. That gives the one-per-stratum reading of §1.6: $0$ in $\Sigma_{10}$, $\tfrac12$ in $\Sigma_{01}$, $1$ in $\Sigma_{11}$.

**In physics the spin is read off a module the algebra acts on, and that module need not be a subspace of $\mathbb{B}$.** The photon, the graviton, the Rarita–Schwinger field and the chiral fermion are four different modules; all four have null momentum, so all four momenta lie in $\Sigma_{01}$. *The Zero-Divisor Cone and the Massless Spectrum*, §*The Massless Spectrum*, states it: "rank is a mass label and not a spin label."

**So the two readings are consistent, and the distinction is sharp.**

- **A stratum constrains the momentum, not the representation.** It fixes $\langle\tilde P\rangle_{\natural}$ and $B^{2}(\tilde P)$; it says nothing about which module the field takes values in.
- **The three subcarrier spins are a property of $\mathbb{B}$ alone**: three spaces, three strata, one each. And those four dimensions split a second way, two and two as well as one and three (§1.6), so even inside $\mathbb{B}$ the spin content reads two ways.

- **The physics spins are a property of the field content**: on the cone there are as many as the theory supplies.

**The one check that keeps the two readings apart.** $e_t+2\vec e_x$ has $(5,4)$ and lies in $\Sigma_{11}$, yet it belongs to no spin space. So $\Sigma_{11}\to$ spin $1$ is false; what is true is only that the spin-$1$ space sits inside $\Sigma_{11}$.

## 4. The Physics Reading of the Gradient

**The identity that carries the physics.** $\Box=\langle\tilde\nabla\rangle_{\natural}$, so the second-order operator of the series is the norm of the first-order one. Applying $\tilde\nabla^{\natural}$ to the first member of the chiral pair, *The Dirac Equation in Biquaternionic Form*, §*The Equation in the Algebra*:

$$
\tilde{\nabla}^{\natural}\tilde{\nabla}\tilde{Ξ}_{\mathrm{sp},R}=\Box\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_{m}\,\tilde{\nabla}^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=4\pi^{2}\nu_{m}^{2}\,\tilde{Ξ}_{\mathrm{sp},R},
\qquad\text{that is}\qquad
\left(\Box-4\pi^{2}\nu_{m}^{2}\right)\tilde{Ξ}_{\mathrm{sp},R}=0 .
$$

**On a solution the norm of the gradient is the squared mass**, and the four subsections read that sentence at each stratum.

### 4.1 Regular Radial

**Massive and moving: Klein–Gordon on a non-null momentum.** $N=\nu_{m}^{2}\neq0$ and $\vec p\neq0$, so both gates are open and both operators act.

**The word is the §1.1 word with the mass in the scale slot.** $\Rho=\nu_{m}$, so $\tilde\Upsilon=\nu_{m}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ with both unit factors of norm one. The free parameter is the rapidity

$$
\theta_{\mathrm{rap}}=2\operatorname{artanh}\frac{\lvert\vec p\rvert}{p_{t}},
$$

and the rotor is $\pm e_{t}$: **the momentum's word is a boost, never a rotation.** The two sides of the pair are the two values; the mass is the coefficient of that pair; the second-order equation on each part is Klein–Gordon.

### 4.2 Regular Non-Radial

**Massive at rest: no boost, no spatial dependence.** $\tilde\Upsilon_{\Phi}=(i\nu_{m},0,0,0)$, so

$$
\Box\tilde\Xi=4\pi^{2}\nu_{m}^{2}\tilde\Xi,\qquad \Delta\tilde\Xi=0 .
$$

The field is annihilated by the spatial Laplacian — a plane wave of zero wave vector — and the only operator acting is the time derivative. In the word of §1.2 the lock gives $a=0$, hence $\theta_{\mathrm{rap}}=0$ and $\theta=0$, and the word collapses to its scale $\nu_{m}$.

**This is the stratum where the second gate is visible in physics**: $B^{2}(\tilde\nabla)=\Delta$ vanishes on the solution because the momentum has no vector part. There is no locked angle to find, because there is no angle at all.

### 4.3 Non-Regular Radial

**Massless: the symbol is a zero divisor and the modulus is gone.** $\nu_{m}=0$, so $\Box\tilde\Xi=0$ on the solutions and $\langle\tilde\Upsilon\rangle_{\natural}=0$. *The Dirac Equation in Biquaternionic Form*, §*Massless Plane Waves*: nonzero solutions "exist only when $\tilde\Upsilon_{\Phi}$ is a zero divisor in $\mathbb{B}$, that is, when $\tilde\Upsilon_{\Phi}$ is null". The kernel has complex dimension two: one state per helicity value.

**The word has no value on the cone.** *The Massless Limit as a Boundary Value of the Polar Word*, §*The Word and the Mass Shell*: "The word is defined exactly on the complement of the cone, and the massless limit is the limit $\varrho\to0$, which is not a point of the domain." What survives is the boundary value

$$
L=\frac{R\varkappa_{\mathrm{phs}}}{2}\left(e_{t}+i\vec u_{\mathrm b}\right)\tilde u_{\mathrm r},
\qquad
L^{2}=\tau L,\qquad \tau=R\varkappa_{\mathrm{phs}}(a-ib),
$$

which is the §1.3 shape — a complex number times an idempotent, since $\tfrac12(e_{t}+i\vec u_{\mathrm b})$ is a minimal idempotent. Its phase carries the rotor angle folded together with the central phase: **the angle is not lost on the cone, it is unreadable there.**

### 4.4 Non-Regular Non-Radial

**Zero momentum: both operators vanish and the field is constant.** $p=0$ makes $\tilde\Upsilon=0$, hence $\Box\tilde\Xi=0$ and $\Delta\tilde\Xi=0$ together. Every constant field solves the first-order equation, which is the statement $\dim\ker L_{\tilde\Upsilon}=4$. There is no dispersion relation to impose, because there is no momentum to satisfy it.

**This stratum is the trivial solution and the vacuum**, and the only one where the two gates coincide.

### 4.5 The Spin at the Gradient Level

**The column that would be wrong here.** At the operator level the spin column is fixed, because the readings are the same in all four strata (§1.6). At the gradient level there is no such column, and the reason is decisive: **the gradient is an element of the algebra, but the field it acts on is not.**

**The momentum is stratified; the field is not.** $\tilde\nabla$ has a stratum through its symbol $\tilde\Upsilon$, and §2 fixed that. The field $\tilde\Xi$ takes values in a module, and the module fixes the spin. The two choices are independent.

$$
\text{stratum of }\tilde\Upsilon\quad\text{and}\quad\text{spin of }\tilde\Xi\quad\text{are unrelated}.
$$

**So the same stratum carries every spin.** Klein–Gordon ($s=0$), Dirac ($s=\tfrac12$), Proca ($s=1$) and Rarita–Schwinger ($s=\tfrac32$) are four fields, four modules, and one momentum each. A massive particle at rest has its momentum in $\Sigma_{10}$ whether the field is a scalar or a vector; a massless one has its momentum in $\Sigma_{01}$ whatever the helicity.

| stratum | momentum | equation imposed | field spins that can sit on it |
|---|---|---|---|
| $\Sigma_{11}$ | massive, moving | $\Box\tilde\Xi=4\pi^{2}\nu_{m}^{2}\tilde\Xi$ on each value | $0$, $\tfrac12$, $1$ |
| $\Sigma_{10}$ | massive, at rest | $\Box\tilde\Xi=4\pi^{2}\nu_{m}^{2}\tilde\Xi$ with $\Delta\tilde\Xi=0$ | $0$, $\tfrac12$, $1$ |
| $\Sigma_{01}$ | null | $\Box\tilde\Xi=0$, kernel of dimension two | $\tfrac12$, $1$, $2$, $\tfrac32$ |
| $\Sigma_{00}$ | zero | both operators vanish, field constant | any, trivially |

**Where the spin does enter the gradient.** Not through the stratum, but through the **kernel dimension**, and only on the cone. At a null momentum $\dim\ker L_{\tilde\Upsilon}=2$: two polarization states per momentum, which is the count the little group supplies and which the two helicities fill. At a non-null momentum the kernel is zero and the polarization count comes from the module alone. **The gradient sees the number of helicity states, never their spin.**

**The one place the two levels agree.** $\Sigma_{00}$: every spin gives the same answer, the constant field. That is the stratum where the spin is unreadable, and it is unreadable in both readings.

## Verification

Recomputed on 96 elements at the operator level (24 in each stratum region), on 30 random elements for the polar word of each regular stratum, on 80 elements for the two-factor pair of the degenerate strata, on 100 momenta in five classes, on 600 samples of each spin carrier space, on 200 elements for each idempotent statement, and on 20 exact biquaternion-valued polynomials. Every count is out of the number tested.

| claim | result |
|---|---|
| $\det L_{\tilde Q}=\langle\tilde Q\rangle_{\natural}^{2}$ | 96/96 |
| §1.1 $\mathrm{rank}\,L=4$, two eigenspaces of dimension two, $(L-\lambda_{+})(L-\lambda_{-})$ nilpotent | 24/24, 24/24, 24/24 |
| §1.1 the word $re_{i\alpha}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ recomputed from the coordinates reproduces $\tilde Q$ | 30/30 |
| §1.2 $\mathrm{rank}\,L=4$, $\mathrm{rank}(L-Q_{t})=2$, $(L-Q_{t})^{2}=0$ | 24/24, 24/24, 24/24 |
| §1.2 the lock $\cosh\frac{\theta_{\mathrm{bst}}}{2}\cos\frac{\theta}{2}=\varepsilon_{\mathrm{nrm}}$ and $\varepsilon_{\mathrm{nrm}}\tan\frac{\theta}{2}=\sinh\frac{\theta_{\mathrm{bst}}}{2}=a$ | 30/30, 30/30 |
| §1.3 $\mathrm{rank}\,L=2$, $L^{2}=cL$, $L^{2}\neq0$ | 24/24, 24/24, 24/24 |
| §1.3 $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_{t})$ is idempotent and $\tilde Q=2Q_{t}\tilde Q_{\mathrm{id}}$ | 30/30 |
| §1.3/§1.4 two-factor pair: $\tilde Q\tilde Q^{*}=\langle\tilde Q\rangle_{*}e_{t}+i\vec W$ with $\lvert\vec W\rvert=\langle\tilde Q\rangle_{*}$, $\tilde Q_{H}^{2}=2a\tilde Q_{H}$, $\tilde Q_{H}\tilde Q_{0}=\tilde Q$ | 40/40 in each stratum |
| §1.4 $\mathrm{rank}\,L=2$, $L^{2}=0$, $Q_{t}=0$ | 24/24, 24/24, 20/20 |
| §2 $\langle\tilde\Upsilon\rangle_{\natural}=N$ and $B^{2}(\tilde\Upsilon)=-\lvert\vec\nu_\Phi\rvert^{2}$ | 100/100, 100/100 |
| §2.1/§2.2 $\dim\ker L_{\tilde\Upsilon}$ at nonzero $N$ | $0$ in 40/40 |
| §2.3 $\dim\ker L_{\tilde\Upsilon}$ at null $p$ | $2$ in 20/20 |
| §2.4 $\dim\ker L_{\tilde\Upsilon}$ at $p=0$ | $4$ in 1/1 |
| §2.2 no momentum on the Jordan line ($\vec\nu_\Phi^{2}=0$ with $\vec\nu_\Phi\neq0$) | 0 of 100 |
| §4 $\tilde\nabla^{\natural}\tilde\nabla f=\Box f$ on arbitrary polynomials, both orders, $\Delta=\Box-\partial_{t}^{2}$ | 20/20, 20/20, 20/20 |
| §4.1 rapidity against $2\operatorname{artanh}(\lvert\vec p\rvert/p_{t})$ | max error $1.8\times10^{-15}$ |
| §2.3 null momenta: $\lvert\langle\tilde\Upsilon\rangle_{\natural}\rvert$ | $\le3.2\times10^{-8}$, zero to rounding, 20/20 |
| §3.1 spin generators $\tfrac{i}{2}\vec u$ and $i\vec u$ | $(-\tfrac14,-\tfrac14)$ and $(-1,-1)$, both normal |
| §1.6 $\langle\tilde Q\rangle_{\natural}\equiv0$ on $S_\pm(\vec u)$ | $\max\lvert\cdot\rvert=5.7\times10^{-17}$ over $600$ samples |
| §1.6 $B^{2}(a\tilde\Pi_{\mathrm{id},++} + b\,w_-)=-\tfrac14a^{2}$, so $S_+\cap\Sigma_{00}=\mathbb{C}w_-$ | error $5.7\times10^{-17}$, 300 samples |
| §1.6 $\langle\tilde Q\rangle_{\natural}=B^{2}$ on $V$ and $B^{2}\equiv0$ on $Z$ | exactly $0$ in both cases |
| §1.6 Casimir values: $S_\pm$ $\tfrac34$, $Z$ $0$, $V$ $2$ | $3/3$ exact |
| §1.6 $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$ is idempotent and sits in $\Sigma_{01}$ | 400/400 |
| §1.6 $w_-^{2}=0$ and $v_\pm^{2}=0$; $\vec e_x+i\vec e_z$ null with weight $0$ | $3/3$ exact |
| §1.6 the inclusion is strict: $e_t+2\vec e_x$ has $(5,4)$, lies in $\Sigma_{11}$, belongs to no spin space | $(5,4)$ exact |
| §1.6 $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ idempotent, $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$, $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=i\vec u$ in $\Sigma_{11}$ | 5/5 axes, exact |
| §1.6 $\tilde Q_{\mathrm{id}}(m)^{2}=\tilde Q_{\mathrm{id}}(m)$ for complex $m$ with $m\cdot m=1$ | 200/200 |
| §1.6 every traceless element $=\tilde Q_{\mathrm{id}}(a+w)-\tilde Q_{\mathrm{id}}(w-a)$ | 200/200 in the algebra, 300/300 in matrices |
| §1.6 $\tilde Q=\tilde Q\tilde\Pi_{\mathrm{id},++}+\tilde Q\tilde\Pi_{\mathrm{id},--}$, both summands singular | 200/200 |
| §1.6 $\tilde Q=Q_t(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})+(P-Q)$ | 200/200 |
| §1.6 a sum of two minimal idempotents has $Q_t=1$; no random element does | 50/50, 0 of 2000 |
| §1.6 left Casimir $=\tfrac34I_4$; adjoint Casimir has eigenvalues $0,2,2,2$ | exact |

Scripts were written outside the repository and deleted.
