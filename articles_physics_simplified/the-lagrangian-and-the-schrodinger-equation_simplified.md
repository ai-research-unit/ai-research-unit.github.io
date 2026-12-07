# __The Lagrangian and the Schrödinger Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** One action, $S[\tilde\Xi,\tilde\Xi^{*}]=\int \mathrm{d}r'_t\,\mathrm{Sc}[\frac{i}{4\pi}(\tilde\Xi^{*}\partial_{r'_t}\tilde\Xi-(\partial_{r'_t}\tilde\Xi^{*})\tilde\Xi)-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi]$, has the parent's equation $\frac{i}{2\pi}\,\partial_{r'_t}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ as its Euler–Lagrange equation, and its two symmetries give two currents: the density up to a factor of two and the energy.

**Symbols:** $\tilde\Xi\in\mathbb B$ the field and $\tilde\Xi^{*}$ its star; $\tilde H_\Psi=h_te_t+i\vec h_\Psi\in\mathbb B_\Psi$ the Hamiltonian, Hermitian, $h_t$ and $\vec h_\Psi$ numbers; $r'_t=ct'$ the material time; $\partial=\partial_{r'_t}$; $\mathrm{Sc}$ the scalar part; $N$ the Noether charge; $\rho$ the density; $E$ the energy; $\alpha$ the phase parameter; $\varepsilon$ the time shift.

## The Load-Bearing Ideas

### 1. The action is real, and the pairing is the Hermitian form

The constant multiplying the derivative is $\frac{i}{2\pi}$; the kinetic density $T=\frac{i}{4\pi}(\tilde\Xi^{*}\partial\tilde\Xi-(\partial\tilde\Xi^{*})\tilde\Xi)$ is Hermitian, $T^{*}=T$, and the scalar part of a Hermitian element is real, so $\mathrm{Sc}(T)$ is real. The potential term is Hermitian for $\tilde H_\Psi^{*}=\tilde H_\Psi$, since $(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)^{*}=\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi$; the hypothesis is used here and nowhere else — a non-Hermitian $\tilde H_\Psi$ would make the action non-real. The bilinear is the Hermitian form $\langle X,Y\rangle=\mathrm{Sc}(X^{*}Y)$, conjugate-linear in the first argument and satisfying $\langle X,Y\rangle^{*}=\langle Y,X\rangle$, and an action that reproduces the equation must be built on the form for which the symbol is Hermitian.

### 2. The variation returns the equation, and it is eight real equations

Treating $\tilde\Xi$ and $\tilde\Xi^{*}$ as independent over $\mathbb C$, varying $\tilde\Xi^{*}$ gives $\delta S=\int\mathrm{d}r'_t\,\mathrm{Sc}[\delta\tilde\Xi^{*}(\frac{i}{2\pi}\,\partial\tilde\Xi-\tilde H_\Psi\tilde\Xi)]$, the boundary term vanishing because $\delta\tilde\Xi^{*}$ vanishes at both ends; the bracket must vanish as an element of $\mathbb B$ by non-degeneracy of the pairing $(X,Y)\mapsto\mathrm{Sc}(XY)$, which reproduces the equation. This is eight real equations and not four: $\tilde\Xi$ has four complex coefficients, that is eight real components, and the bracket is an element of a four-complex-dimensional space. Varying $\tilde\Xi$ instead gives the conjugate statement, and the two together give $\delta S=2\,\mathrm{Re}\int\mathrm{d}r'_t\,\mathrm{Sc}[\delta\tilde\Xi^{*}E]$. The kinetic term is antisymmetrised because the symmetric combination is complex: its real part is a total derivative, $\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi^{*}\partial\tilde\Xi)=\frac14\partial\rho$.

### 3. Two settings, and no transfer between them

In the constant setting $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ with fixed numbers, the equation is an ordinary differential equation in $r'_t$ and the action an integral over that one variable. In the operator setting $\tilde H_\Psi=H e_t$ with $H=-\frac{1}{4\pi^{2}}\Delta_\Phi/2m+V$, the equation is the ordinary Schrödinger equation, a partial differential equation, and the action is the same expression with the operator in the potential slot. No transfer: a statement about one setting is not a statement about the other — the conserved energy is a number in the first and a density in the second, and the closed-form propagator of the first has no counterpart in the second.

### 4. Reality is the weakest of four requirements

| Requirement | What it needs of the root $\tilde Z$ of $-e_t$ | What fails without it |
| --- | --- | --- |
| Reality of the action | $\tilde Z$ anti-Hermitian | the density is not real |
| Second writing | $-\tilde Z\tilde H_\Psi$ anti-Hermitian | the generator writing need not exist |
| Unitarity of the flow | the same, for every $\tilde H_\Psi$ | the norm is not preserved |
| Phase symmetry | $\tilde Z$ commutes with every $\tilde H_\Psi$ | the potential term is not invariant |

The hand check: with $\tilde Z=\vec e_z$ and $\tilde H_\Psi=i\vec e_x$, the product $\vec e_z(i\vec e_x)=i\vec e_y$ is Hermitian, so the generator $-2\pi\tilde Z\tilde H_\Psi$ is Hermitian and the flow is not unitary. Reality alone already demands an anti-Hermitian root, and the factor being central is what the other three requirements demand; replacing $i$ by a non-central root of $-e_t$ gives a flow that is not unitary on the same states. Not claimed: no Dirac bracket is built, and the first-order pair is not claimed to be the whole canonical structure — only one primary constraint per part, second class, arising from the one time derivative.

### 5. The two Noether currents, and what is absent

Under $\tilde\Xi\mapsto e^{i\alpha}\tilde\Xi$, $\tilde\Xi^{*}\mapsto e^{-i\alpha}\tilde\Xi^{*}$, the kinetic density is unchanged and the potential term invariant because $i$ is central; the charge is $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$, conserved in one line, $\partial N=2\pi i\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)-2\pi i\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)=0$. $N$ is the parent's density up to a factor of two, $\rho=2\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2\sum_\imath\lvert\Xi_\imath\rvert^{2}=2N\ge0$, the factor being the scalar-part convention $2\mathrm{Sc}(\tilde Q)=2Q_t$ and not a physical normalisation. Under $r'_t\mapsto r'_t+\varepsilon$ with constant $\tilde H_\Psi$ the canonical energy is $E=\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)$, the kinetic pieces cancelling; $\partial E=0$ likewise, and the conservation is a statement about the constant setting only. There is no spin current: the Schrödinger equation has no spin, and the field's rotor is a frame datum carrying no spin density here. What the principle adds is compactness and the variational reading of the two writings; it relabels and predicts nothing new.

## Five-Sentence Summary

1. One real action, built on the Hermitian form $\mathrm{Sc}(X^{*}Y)$, has the parent's equation as its Euler–Lagrange equation.
2. Its variation gives eight real equations, not four, and the antisymmetrised kinetic term is forced by reality.
3. The constant and operator settings are different equations, with no transfer of statements between them.
4. Reality, the second writing, unitarity and phase symmetry form a ladder, each needing more of the root of $-e_t$.
5. The phase rotation gives $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=\rho/2$ and time translation gives $E=\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)$, with no spin current at all.

## One-Sentence Version

The Schrödinger equation follows from one real first-order action whose central $i$ is forced by a ladder of four requirements, and whose symmetries yield density and energy but no spin current.

## What This Simplification Omits

- The introduction's boundaries; the detailed by-parts and boundary-term algebra; the stress tensor of the operator setting; the open question on a vector-part potential; the notation table and further reading.

Kept: the claim; the symbol list; the reality checks and pairing; the variation with the eight-equation count; both settings and the no-transfer rule; the four-requirement ladder with the hand check; and both currents with the factor of two.
