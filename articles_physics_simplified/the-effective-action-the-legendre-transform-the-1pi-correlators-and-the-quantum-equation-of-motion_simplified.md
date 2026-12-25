# __The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion (simplified)__

----> <a href="../articles_physics/the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connected generating functional $W[\tilde J_{\Phi}]=\log Z[\tilde J_{\Phi}]$ and the effective action $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ as its Legendre transform are, for a free theory, the quadratic forms $\tfrac12\langle\tilde J_{\Phi},W_{\mathrm{kinetic}}^{-1}\tilde J_{\Phi}\rangle$ and $\tfrac12\langle\tilde\Xi_{\mathrm{cl}},W_{\mathrm{kinetic}}\tilde\Xi_{\mathrm{cl}}\rangle$ built from the real form, so the Legendre transform is taken *on the module* with convexity in the real form, and when the kinetic operator is central $\Gamma$ factorizes over the two sectors.

## The Load-Bearing Ideas

### 1. The two functionals, and the two angles in the exponent

With the source-valued integral $Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde\Xi\,e^{i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}}$, where $\theta_{\mathrm{act}}:=2\pi\mathrm{Re}\,S[\tilde\Xi]$ and $\theta_{\mathrm{src}}:=2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle$, the exponent holds two real dimensionless angles, not one, each an action or a bilinear form divided by the same $\frac{1}{2\pi}$ and each real because the action and the form are real. The connected functional is $W[\tilde J_{\Phi}]=-i\tfrac{h}{2\pi}\log Z[\tilde J_{\Phi}]$, its functional derivatives give the connected correlation functions, and because the source is module-valued the derivatives take values in tensor powers of the module. For the Gaussian integral of the free theory the connected functional is exact:

$$
W[\tilde J_{\Phi}]=\tfrac12\bigl\langle\tilde J_{\Phi},W_{\mathrm{kinetic}}^{-1}\tilde J_{\Phi}\bigr\rangle
\quad\text{equivalently}\quad
W[\tilde J_{\Phi}]=\tfrac12\int d^{4}k\,\frac{\langle\tilde J_{\Phi}(-k),\tilde J_{\Phi}(k)\rangle}{\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+4\pi^{2}\nu_{m}^{2}},
$$

with $\tilde P_{\Phi}=iE e_{t}+\vec p$ read in wave-number units and $\nu_{m}=m$ the mass wave number. One sign must be recorded once: the symbol of $-\Box_{\Phi}+4\pi^{2}\nu_{m}^{2}$ is the central mass-shell operator $\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+4\pi^{2}\nu_{m}^{2}$, while the action's operator $W_{\mathrm{kinetic}}=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ has symbol $-\mathcal{M}$, so the kernel of $W_{\mathrm{kinetic}}^{-1}$ is its negative; that fixes the relative sign of the source kernel and of the classical field. Its second derivative is the propagator $D_{F}$.

### 2. The classical field, the Legendre transform, and convexity in the real form

The classical field is the source-derivative of $W$, $\tilde\Xi_{\mathrm{cl}}(x)=\delta W/\delta\tilde J_{\Phi}(x)$, a module-valued function, the one-point function in the presence of the source; the effective action is

$$
\Gamma[\tilde\Xi_{\mathrm{cl}}]=\bigl\langle\tilde J_{\Phi},\tilde\Xi_{\mathrm{cl}}\bigr\rangle-W[\tilde J_{\Phi}]\big|_{\tilde J_{\Phi}=\tilde J_{\Phi}[\tilde\Xi_{\mathrm{cl}}]},
\qquad
\frac{\delta\Gamma}{\delta\tilde\Xi_{\mathrm{cl}}}=\tilde J_{\Phi},
$$

a supremum over $\tilde J_{\Phi}$, finite exactly when $W$ is convex. In this framework convexity is with respect to the real bilinear form: $F[\digamma_{\mathrm{mix}}\tilde\Xi_{\mathrm{cl},1}+(1-\digamma_{\mathrm{mix}})\tilde\Xi_{\mathrm{cl},2}]\le\digamma_{\mathrm{mix}}F[\tilde\Xi_{\mathrm{cl},1}]+(1-\digamma_{\mathrm{mix}})F[\tilde\Xi_{\mathrm{cl},2}]$ for $\digamma_{\mathrm{mix}}\in[0,1]$, with the comparison understood through the positive-definite form — so it is ordinary convexity on the module, the sector signs belonging to the biquaternion norm and not to this form. The two standard identities hold exactly: the inverse-Hessian relation $\Gamma^{(2)}[\tilde\Xi_{\mathrm{cl}}]W^{(2)}[\tilde J_{\Phi}]=I$ and the Legendre identity $W[\tilde J_{\Phi}]+\Gamma[\tilde\Xi_{\mathrm{cl}}]=\langle\tilde J_{\Phi},\tilde\Xi_{\mathrm{cl}}\rangle$ at $\tilde\Xi_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$.

### 3. The finite-dimensional check

With $K=\begin{pmatrix}2&0.3&0\\0.3&1.4&0.2\\0&0.2&1.1\end{pmatrix}$ (the matrix of the quadratic form in the real basis, so $A_{\mathrm{cph}}=K$) and source $J=(0.5,-0.4,0.9)$, the classical field is

$$
\xi=A_{\mathrm{cph}}^{-1}J=(0.322647,-0.484316,0.906239),
$$

and

$$
W[J]=\tfrac12J^{T}A_{\mathrm{cph}}^{-1}J=0.58533264=\tfrac12\xi^{T}K\xi=\Gamma[\xi],
\qquad
W+\Gamma=1.17066529=J^{T}\xi,
$$

with $K\cdot A_{\mathrm{cph}}^{-1}=I$ to machine precision — the quadratic case having $W=\Gamma$ and $W+\Gamma=\langle J,\xi\rangle$ exactly as the identities require, and convexity being the positivity of $K$, whose leading principal minors are all positive.

### 4. The loop expansion and the trace on the fibre

$\Gamma$ generates the one-particle-irreducible correlators and expands in powers of $\frac{1}{2\pi}$,

$$
\Gamma[\tilde\Xi_{\mathrm{cl}}]=S[\tilde\Xi_{\mathrm{cl}}]+\frac{1}{2\pi}\Gamma_{1}[\tilde\Xi_{\mathrm{cl}}]+\frac{1}{4\pi^{2}}\Gamma_{2}[\tilde\Xi_{\mathrm{cl}}]+\cdots,
$$

with the tree term the classical action and the one-loop term the functional determinant of the second variation,

$$
\Gamma_{1}[\tilde\Xi_{\mathrm{cl}}]=\tfrac12\,\mathrm{tr}\log S^{(2)}[\tilde\Xi_{\mathrm{cl}}],
$$

evaluated on the module. Two features are the algebra's: $S^{(2)}[\tilde\Xi_{\mathrm{cl}}]$ acts on the field's fibre, so its determinant is taken on four complex dimensions — eight real — per mode, and the trace in $\mathrm{tr}\log$ is the trace of the image on the algebra, namely $4\,\mathrm{Sc}$, the $2\times2$ trace of one minimal left ideal ($2\,\mathrm{Sc}$) doubled by the second ideal; and when $S^{(2)}$ is central the logarithm factorizes over the sectors. Everything else — the loop integral, the regularization, the renormalization — is standard (Weinberg, Peskin–Schroeder, Zinn-Justin) and is not rebuilt; conversely, for a fermionic field the mass is a right multiplication, $S^{(2)}$ is not central, and $\Gamma_{1}$ does mix the values, which is where the anomaly and index structure enters. Expanding $S[\tilde\Xi_{\mathrm{cl}}+\delta\tilde\Xi]=S[\tilde\Xi_{\mathrm{cl}}]+\tfrac12\langle\delta\tilde\Xi,S^{(2)}\delta\tilde\Xi\rangle+O(\delta\tilde\Xi^{3})$ (the linear term vanishing by the equation of motion) gives

$$
\Gamma[\tilde\Xi_{\mathrm{cl}}]=S[\tilde\Xi_{\mathrm{cl}}]-\frac{i}{4\pi}\mathrm{tr}\log S^{(2)}[\tilde\Xi_{\mathrm{cl}}]+O\Bigl(\frac{1}{4\pi^{2}}\Bigr)
\;\xrightarrow[\text{Euclidean}]{}\;
S_{E}[\tilde\Xi_{\mathrm{cl}}]+\frac{1}{4\pi}\mathrm{tr}\log S_{E}^{(2)}[\tilde\Xi_{\mathrm{cl}}]+O\Bigl(\frac{1}{4\pi^{2}}\Bigr),
$$

the last form under the Wick rotation that turns $iS$ into $-S_{E}$.

### 5. Sector factorization, and what breaks it

If the classical field splits as $\tilde\Xi_{\mathrm{cl}}=\tilde\Xi_{\mathrm{cl},-}+\tilde\Xi_{\mathrm{cl},+}$ and the action as a sum of sector terms, then $W=W_{-}+W_{+}$ because the logarithm of a product is a sum, and since the Legendre transform of a sum of independent functionals is the sum of the Legendre transforms,

$$
\Gamma[\tilde\Xi_{\mathrm{cl}}]=\Gamma_{-}[\tilde\Xi_{\mathrm{cl},-}]+\Gamma_{+}[\tilde\Xi_{\mathrm{cl},+}],
$$

with the same statement at one loop, $\Gamma_{1,\pm}=\tfrac12\mathrm{tr}\log S_{\pm}^{(2)}$ and $\det S^{(2)}=\det S_{-}^{(2)}\det S_{+}^{(2)}$. For the free scalar the two one-loop terms are equal, because the sectors are isomorphic as real vector spaces under the same central scalar operator — and they are not independent field copies, being related by multiplication by the central $i$ ($\mathbb{B}_{\Phi}=i\mathbb{B}_{\Psi}$), so this is a component count and not a doubling of content. The factorization is broken by anything not sector-diagonal — anything that does not carry each sector into itself — in order of importance: an interaction coupling the sectors, such as one built from $\mathrm{Sc}(\tilde\Xi\tilde\Xi^{\natural}\tilde\Xi\tilde\Xi^{\natural})$ with a non-central contraction; a non-central kinetic operator; and the value-mixing Dirac mass — a central scalar theory factorizing at all loops.

### 6. The effective potential, the vacuum, and the proper-time form

For a constant classical field the effective potential is $V_{\mathrm{eff}}=-\Gamma/\text{vol}$, with $\delta V_{\mathrm{eff}}/\delta\tilde\Xi_{\mathrm{cl}}=0$ the vacuum condition and $\delta^{2}V_{\mathrm{eff}}/\delta\tilde\Xi_{\mathrm{cl}}^{2}\ge0$ the stability condition, the derivatives taken with respect to the module-valued field, so the vacuum condition is a vanishing module-valued gradient and stability is positive semidefiniteness of the Hessian in the real form. At tree level

$$
V(\tilde\Xi_{\mathrm{cl}})=4\pi^{2}\nu_{m}^{2}\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde\Xi_{\mathrm{cl}}^{*}\tilde\Xi_{\mathrm{cl}}\bigr)=\tfrac12\,4\pi^{2}\nu_{m}^{2}\bigl\langle\tilde\Xi_{\mathrm{cl}},\tilde\Xi_{\mathrm{cl}}\bigr\rangle,
$$

whose minimum is $\tilde\Xi_{\mathrm{cl}}=0$ for $4\pi^{2}\nu_{m}^{2}>0$, the symmetric vacuum; and a one-mode truncation is exactly the two-level structure of the vacuum article — the constant mode's energy quadratic in the norm, the number operator multiplication by $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_{t}-i\vec e_{z})$, and the ground state a minimal idempotent of $\mathbb{B}_{\Psi}$ selected by the sign of the quadratic term. The one-loop correction is the standard Coleman–Weinberg form $V_{\mathrm{eff}}=V+\tfrac{h}{4\pi}\int d^{4}k\,\log(k^{2}+\delta^{2}V/\delta\tilde\Xi^{2})+\cdots$, manifestly convex where $\delta^{2}V/\delta\xi^{2}>0$, and where the tree potential is non-convex the Maxwell construction applies, which is exactly the statement that the Legendre transform is the convex envelope of $W$. A finite-dimensional convexity check on $V(\xi)=\tfrac12 4\pi^{2}\nu_{m}^{2}\xi^{2}+\tfrac{\digamma_{\mathrm{qtc}}}{4}\xi^{4}$ with $4\pi^{2}\nu_{m}^{2}=1.3$ and coupling $0.7$ gives curvature values $1.3$, $1.825$, $4.324$ at $\xi=0,0.5,1.2$ — positive at all three, so the tree potential is convex on that range and its Legendre transform is unmodified there. Finally the determinant is traded for a proper-time integral,

$$
\tfrac12\mathrm{tr}\log S^{(2)}=-\tfrac12\int_{0}^{\infty}\frac{ds}{s}\mathrm{tr}\,e^{-sS^{(2)}},
$$

whose integrand is the one-loop heat kernel $K(s)$ on the module with small-$s$ expansion $K(s)\sim(4\pi s)^{-d/2}\sum_{n\ge0}a_{n}s^{n}$; the coefficient $a_{d/2}$ controls the ultraviolet divergence and its trace part is anomalous in the conformal-anomaly article, the framework's contribution being that the kernel is taken on the module and its coefficients carry the module's dimension.

### 7. The two Legendre transforms

The transform is the mechanical one one level up. With $p=\partial\mathrm{Lag}/\partial(dq/dt)$ and $H=p\,dq/dt-\mathrm{Lag}$ on the one side, and $\tilde\Xi_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$ and $\Gamma=\langle\tilde J_{\Phi},\tilde\Xi_{\mathrm{cl}}\rangle-W$ on the other, the correspondence is $\mathrm{Lag}\leftrightarrow W$ and $H\leftrightarrow\Gamma$. It is not $S\leftrightarrow\mathrm{Lag}$: $S$ is the tree term of $\Gamma$ and the transform of $W$'s tree term, so it is the skeleton beneath both and a member of neither. The analogy holds in what it says about what is manifest — energy and phase space in $H$, 1PI correlators, the quantum equation of motion, the true vacuum and the anomaly in $\Gamma$ — and it stops in three places. Both quantum objects carry $\frac{1}{2\pi}$ and both classical ones do not, the step that inserts it being the functional integral. The loop terms of $\Gamma$ are non-local through the inverse of $S^{(2)}$, while $H$ is local. And the anomaly, the failure of a symmetry of $S$ in the regulated determinant, has no classical-mechanical analogue, because $\mathrm{Lag}$ and $H$ share their symmetries. One row of the standard table does not carry over: the Hamiltonian is where $\{q,p\}=1$ becomes a commutator, and no pair inside $\mathbb{B}$ has a nonzero central commutator, so the effective action supplies no canonical algebra.

## What the Article Does Not Claim

- It does not rebuild the loop expansion, the 1PI identification, the loop integral, or the renormalization: these are standard and transcribed.
- It does not claim the mechanical analogy is a new computation: it compares two structures and reads which classical symbol is the counterpart of which quantum one.
- It does not claim the effective action factorizes in general: any non-sector-diagonal term breaks it, and the factorization is a property of a central kinetic operator.
- It does not claim the two sectors are independent fields: they are related by the central $i$, so the factorized one-loop sum is a component count.
- It does not claim the one-loop effective potential is convex everywhere: where the tree potential is non-convex the Maxwell construction is required.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The logarithm of the generating functional gives the connected correlators, and its Legendre transform on the module gives the one-particle-irreducible ones.
2. For a free theory both are quadratic forms in the inverse and the kinetic operator, satisfying the inverse-Hessian and Legendre identities exactly.
3. Convexity is convexity in the real bilinear form, so the transform is ordinary convexity on the module.
4. The one-loop term is $\tfrac12\mathrm{tr}\log S^{(2)}$ with the trace equal to $4\,\mathrm{Sc}$ on the fibre, and it factorizes whenever the operator is central.
5. The vacuum is the minimum of the effective potential, which at tree level is the symmetric vacuum and in one mode a minimal idempotent selected by the sign of the quadratic term.

## One-Sentence Version

Because the source, the classical field and the fluctuations all live in the same module, the effective action is the Legendre transform taken on the module with convexity in the real form, quadratic and factorizing for a central free theory, with the one-loop correction the logarithm of a determinant on the field's four complex dimensions.

## What This Simplification Omits

- The introduction's summary of findings, the extended remark on why no privileged matrix basis is needed, the section separating established results from interpretation, the summary, the summary of notation, and the further reading.

Kept: both angles in the exponent and $W$'s definition; the free quadratic forms with the sign convention for $\mathcal{M}$ and $W_{\mathrm{kinetic}}$; the classical field, the Legendre transform, the convexity definition, and both identities; the numerical check ($0.322647$, $-0.484316$, $0.906239$, $0.58533264$, $1.17066529$); the loop expansion with $\Gamma_{1}$, the $4\,\mathrm{Sc}$ trace count and the Euclidean form; the factorization with the three breaking terms; the effective potential with the tree form, the one-mode vacuum reading, the Coleman–Weinberg form and the curvature values $1.3$, $1.825$, $4.324$; the proper-time heat kernel with $a_{d/2}$; and the comparison of the two Legendre transforms with the correspondence $\mathrm{Lag}\leftrightarrow W$, $H\leftrightarrow\Gamma$.

Added here: §7, which is new to the article and not a simplification of an earlier passage.
