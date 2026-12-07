# __The Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The biquaternionic Schrödinger equation $i\frac{1}{2\pi}\,\partial_{r'_t}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ with $\tilde H_\Psi=h_te_t+i\vec h_\Psi\in\mathbb B_\Psi$ and $\tilde\Xi\in\mathbb B$ has two writings — one naming the observable, one naming the generator — and only the central $i$ keeps both available at once, because it is the one root of $-e_t$ that is the complex structure of the carrier rather than a rotation axis.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternions; $e_t=1$, $\vec e_x,\vec e_y,\vec e_z$ the quaternion units with $\vec e_\imath^{2}=-e_t$; $i$ the central scalar imaginary; $\mathbb B_\Psi$ the Hermitian sector, $\mathbb B_\Phi$ the anti-Hermitian one; $\tilde H_\Psi$ the observable; $h_t$ its scalar part and $\vec h_\Psi$ its vector part; $r'_t=ct'$; $\tilde Q$ the propagator; $\theta$ the rotation angle; $\vec u_\Psi=\vec h_\Psi/\lvert\vec h_\Psi\rvert$; $\rho_{\mathrm{num}}$ the density; $\tilde\varsigma_\Psi$ the unit-trace state; $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. Two writings of one equation, related by one multiplication

Multiplying by $-i$ over the real scale $\frac{1}{2\pi}$ gives $\partial_{r'_t}\tilde\Xi=2\pi(-i\tilde H_\Psi)\tilde\Xi$ with $-i\tilde H_\Psi=-ih_te_t+\vec h_\Psi\in\mathbb B_\Phi$. The division is always possible because $i\frac{1}{2\pi}$ is a central unit; $(i\tilde H_\Psi)^{*}=\tilde H_\Psi^{*}i^{*}=\tilde H_\Psi(-i)=-i\tilde H_\Psi$, so $-i\tilde H_\Psi$ is anti-Hermitian and the map $\tilde H_\Psi\mapsto-i\tilde H_\Psi$ is a real-linear isomorphism $\mathbb B_\Psi\to\mathbb B_\Phi$ with inverse $\tilde Q\mapsto i\tilde Q$, sent from the fixed-point subspace of one conjugation to the other. The first writing names the observable — the dynamics as left multiplication by the Hermitian $\tilde H_\Psi$, where it reads as an energy; the second names the generator, and its anti-Hermiticity is the general reason the exponential is $*$-unitary.

### 2. Three objects square to minus one, and their roles are different

The central elements are exactly the complex scalars, $\mathbb B_C=\{Q_te_t:Q_t\in\mathbb C\}$, and within them the roots of $-1$ are exactly $\pm i$: the scalar imaginary is not one root among many but the central one. Each quaternion unit satisfies $\vec e_\imath^{2}=-e_t$ yet does not commute, $\vec e_x\vec e_y=\vec e_z=-\vec e_y\vec e_x$: non-central roots.

| Object | Where it lives | Central? | Role |
| --- | --- | --- | --- |
| Scalar imaginary $i$ | the centre $\mathbb B_C$ | yes | complex structure of the carrier; the $i$ of the equation |
| Quaternion units $\vec e_\imath$ | purely real part | no | rotation generators, rotor axes |
| Non-central roots $\vec u$ | unit sphere of that part | no | rotation axes of the rotor |

The polar word $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ is where the conflation happens: the $i$ in $e^{i\theta_{\mathrm{pha}}}$ is the central scalar imaginary and $\theta_{\mathrm{pha}}$ a number, while the rotor is built from a non-central root.

### 3. The field is one element, and the carrier is the whole algebra

The field is one element of $\mathbb B$ with four complex coefficients, that is eight real numbers; the equation is left multiplication by $\tilde H_\Psi$, and $\mathbb B$ being an algebra makes a product an element — so nothing stands behind the field: no column, no ideal, no projector, no idempotent, no declared axis. The equation is complex-linear because $i$ is central, $L_{\tilde H_\Psi}(i\tilde X)=iL_{\tilde H_\Psi}\tilde X$, and its symbol is Hermitian for the form $\langle\tilde X,\tilde Y\rangle_{*}=\mathrm{Sc}(\tilde X\tilde Y^{*})$. The state $\tilde\varsigma_\Psi\in\mathbb B_\Psi$ cannot be the field: every element splits as $\tilde Q=\frac12(\tilde Q+\tilde Q^{*})+\frac12(\tilde Q-\tilde Q^{*})$ and the second part is $-i$ times a Hermitian element, so closure under $\mathbb B_\Psi$ is closure under all of $\mathbb B$. A central field $\tilde\Xi=\Xi_te_t$ reduces to the ordinary one-component equation exactly when $\vec h_\Psi=0$; the other six real parameters are the rotor and boost. The vanishing locus is algebraic and larger than a point: the field is a zero divisor exactly on $\langle\tilde\Xi\rangle_{\natural}=\tilde\Xi\tilde\Xi^{\natural}=0$, and the flow keeps a generic element off it.

### 4. The solution, the density, and the von Neumann form

Since the scalar and vector parts commute, $\tilde Q(r'_t)=\exp(-2\pi i\tilde H_\Psi r'_t)=\exp(-i\theta_{\mathrm{evo}})(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi)$ with $\theta=2\pi\lvert\vec h_\Psi\rvert r'_t$, and $\tilde\Xi(r'_t)=\tilde Q(r'_t)\tilde\Xi(0)$. $\tilde Q$ is $*$-unitary, $\tilde Q\tilde Q^{*}=e_t$: the central phase cancels and the real factor has unit norm, so $2\mathrm{Sc}(\tilde\Xi(r'_t)^{*}\tilde\Xi(r'_t))=2\mathrm{Sc}(\tilde\Xi(0)^{*}\tilde\Xi(0))$. The density is the Hermitian norm $\rho_{\mathrm{num}}=2\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2\mathrm{Sc}(\tilde\Xi\tilde\Xi^{*})\ge0$, and $\tilde\varsigma_\Psi=\tilde\Xi\tilde\Xi^{*}/\rho_{\mathrm{num}}$ is Hermitian, positive and of unit trace — the field and that state are not the same object. The state obeys $\partial_{r'_t}\tilde\varsigma_\Psi=-2\pi i[\tilde H_\Psi,\tilde\varsigma_\Psi]$, the companion's von Neumann equation, the normalisation passing through the derivative, and the mean $\langle\tilde H_\Psi\rangle_{\tilde\Xi}=\mathrm{Sc}(\tilde H_\Psi\tilde\varsigma_\Psi)$ is real. Case checked: for $\tilde H_\Psi=i\vec e_x$, $\tilde Q=\cos(2\pi r'_t)e_t+\sin(2\pi r'_t)\vec e_x$, $*$-unitary.

### 5. Why the unit must be central — the counterexample

With a root $\tilde Z$ in place of $i$, the generator is $-2\pi\tilde Z\tilde H_\Psi$; the first writing needs no condition, but the second needs $(\tilde Z\tilde H_\Psi)^{*}=-\tilde Z\tilde H_\Psi$, which forces $\tilde Z^{*}=-\tilde Z$ (take $\tilde H_\Psi=e_t$) and then $\tilde H_\Psi\tilde Z=\tilde Z\tilde H_\Psi$ for every Hermitian $\tilde H_\Psi$ — commutativity. Take $\tilde Z=\vec e_z$ and $\tilde H_\Psi=i\vec e_x$: $\vec e_z(i\vec e_x)=i\vec e_y$ is Hermitian, so the generator is Hermitian, not anti-Hermitian, and $\tilde Q^{*}\tilde Q=\exp(-i\pi\vec e_y)=\cosh(\pi)e_t-i\sinh(\pi)\vec e_y\ne e_t$ — the norm is not preserved. A second defect: $\vec e_z\vec e_x=\vec e_y$ while $\vec e_x\vec e_z=-\vec e_y$, so left and right multiplication differ and "the generator" has no unique reading. The honest caveat: a non-central root is not always inadmissible — if a particular $\tilde H_\Psi$ commutes with $\tilde Z$ then the flow is $*$-unitary on that sector; what fails is the uniform statement for every Hamiltonian. What the article does not show: the equation carries no spatial derivative, so it is not four-dimensional, and no Lorentz action is applied.

## Five-Sentence Summary

1. One equation has two writings, the second obtained by the canonical multiplication by $-i$ that maps $\mathbb B_\Psi$ onto $\mathbb B_\Phi$.
2. The three roots of $-1$ have different roles: the central $i$ is the complex structure, the quaternion units are rotation axes.
3. The field is one element of the algebra and needs nothing behind it, while the state is derived from it as $\tilde\Xi\tilde\Xi^{*}/\rho_{\mathrm{num}}$.
4. The propagator is $\exp(-2\pi i\tilde H_\Psi r'_t)$, $*$-unitary, preserving the Hermitian norm and yielding the von Neumann equation for the state.
5. A non-central root makes the generator Hermitian and the propagator non-unitary, as the $\vec e_z$ with $i\vec e_x$ counterexample shows to $\cosh(\pi)$.

## One-Sentence Version

The biquaternionic Schrödinger equation is one equation with an observable reading and a generator reading, joined by the central $i$, whose centrality is exactly what unitarity requires.

## What This Simplification Omits

- The introduction's roadmap; the intertwiner algebra in full; the discussion of the mass wave number; the relabelling ledger's details; the open questions on local complex structure and many fields; the notation table and further reading.

Kept: the claim; the symbol list; both writings; the roots table; the carrier argument and central field; the closed-form solution with the density and von Neumann form; and the centrality proof with its counterexample, numerical value and caveat.
