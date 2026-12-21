# __The Petiau System and the Quantisation of Mass in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The masses of the elementary particles are the one part of the Standard Model that the theory does not explain. The renormalisable Lagrangian carries a Yukawa coupling for every charged fermion, and each of those couplings is a free parameter fixed only by measurement; the theory is consistent for any values, and no principle internal to it selects the ones nature uses. The same is true of the connection masses, which follow from one scalar parameter of the potential. Mass is an input, not an output.

The biquaternion framework does not by itself derive a single mass value — an algebra with no scale cannot. But it carries a specific line of work in which the mass parameter is treated as a **field** and the field equations for the mass are **closed on themselves**. That line runs from Lanczos's 1929 reformulation of Dirac's equation, through Einstein and Mayer's 1933 promotion of the mass to a biquaternion, to Petiau's 1965 closed nonlinear system. The present article states that line, verifies the parts that are pure algebra, and keeps the parts that are speculation labelled as such.

The position is stated at the outset, and the article defends it section by section.

- Established. The algebra carries the whole chain. Lanczos's coupled system $\tilde\nabla_\Phi\tilde Q_1=m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=m\tilde Q_1$ is the massless Maxwell equation with a feedback; promoting the scalar $m$ to a biquaternion $\tilde m_{\mathrm{fld}}$ turns the second-order equations into eigenvalue equations for the mass, whose two eigenvalues are those of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$; the reduction of Petiau's closed system to Lanczos's, for a constant spin-0 field, is exact. These are algebra, and they are checked here.
- Transcribed. Petiau's double-periodic waves, the quartic Hamiltonian $H=C_0\mu^4k^2$, and the quantisation of the amplitude and the proper mass are taken from Petiau through the review of Gsponer and Hurni. They are not re-derived here, and their status is that of the source, not of the framework.
- Empirical. Barut's leptonic mass formula is an external numerical fit. Its agreement with the lepton data is a fact about the formula and the data, not a framework result, and the ratio $7.46$ of the two singular moduli is offered by the source as a plausible numerical coincidence, not as a derivation.
- Not supplied. No mass value is derived from $\mathbb{B}$. The algebra is scale-free, the standard-model article's ledger is unchanged, and the article's contribution is to place the Lanczos–Einstein–Mayer–Petiau construction in the corpus with its verified content and its labelled speculation separated.

The article is organised as follows. The next section sets up the mass as a field, from the Lanczos feedback through the Einstein–Mayer mass biquaternion to the eigenvalues that read as two masses. A section states Petiau's closure of the system and checks its reduction to Lanczos. Two sections give the double-periodic waves and the quartic Hamiltonian. A section gives Barut's empirical formula and the moduli ratio, with its status. A closing section separates what is supplied, transcribed, and missing.

The framework results used here are those of the companion articles:

- Companion article [Reading an Extra Component: The Gürsey Default, the Reversion Test, and the Prior-Art Warning](reading-an-extra-component-the-gursey-default-the-reversion-test-and-the-prior-art-warning.html), which records the Lanczos system, the Einstein–Mayer equation, the isospin interpretation and the legitimacy test; the present article takes the same equations as its starting point and does not repeat the isospin interpretation.
- Companion article *The Dirac Equation in Biquaternionic Form*, for the biquaternionic Dirac equation, its linear mass term that pairs the two values, and the relation of the massive equation to the massless one.
- Companion article *The Free Proca Equation in Biquaternionic Form*, for the massive spin-1 equation that the same feedback produces.
- Companion article *Algebra and Element Conventions*, for the algebra, the conjugations, the metric and the d'Alembertian.
- Companion article *The Square Roots of One in the Biquaternion Algebra and The Idempotents of the Biquaternion Algebra* and *Comparison of the Remarkable Subspaces*, for the idempotents, the zero divisors and the conjugations.
- Companion article *The Number of Generations and the Biquaternion Algebra*, for the corpus's standing position that the algebra accommodates but does not derive the particle spectrum.

## The Mass Term as a Field

### The Lanczos Feedback System

Maxwell's source-free equation in biquaternionic form is $\tilde\nabla_\Phi\tilde{F}=0$, the complex-vector equation of Conway and Silberstein, and its inhomogeneous companion is $\tilde\nabla_\Phi\tilde{F}=-Z\tilde{J}_{\Phi}$ for a four-current $\tilde J_{\Phi}$. Lanczos's observation, in 1929, was that the same two-slot equation with a **feedback** on the right-hand side describes a massive particle of spin $\frac{1}{2}$:

$$
\tilde\nabla_\Phi\tilde Q_1 = m\tilde Q_2,
\qquad
\tilde\nabla_\Phi\tilde Q_2 = m\tilde Q_1,
$$

where $\tilde Q_1$ and $\tilde Q_2$ are two biquaternion fields and $m=2\pi\nu_m$ is the mass in inverse-length units. The equation is Maxwell's with the source replaced by the other field, and this is what "feedback" means: the two fields source each other. Following Lanczos, that self-sourcing is the algebraic mark of a **massive** particle, as against the massless photon, whose field is its own source-free equation.

The system is invariant under $\tilde Q_1\to\tilde Q_1G$, $\tilde Q_2\to\tilde Q_2G$ for a $*$-unitary biquaternion $G$, and its superposition $D=\tilde Q_1\sigma+\tilde Q_2^{*}\bar{\sigma}$, with $\sigma$ an idempotent of the algebra, is **strictly equivalent to Dirac's equation**. That equivalence, the spin axis it makes explicit, and the isospin reading of the doubled solution count are recorded in the standard-model article article and are not repeated here. What matters for the present article is one structural fact: the mass enters as a single scalar parameter $m$ multiplying the other field, and the two fields obey the same second-order equation, obtained by applying the conjugate gradient,

$$
\Box_\Phi\tilde Q_1 = m^2\tilde Q_1,
\qquad
\Box_\Phi\tilde Q_2 = m^2\tilde Q_2.
$$

The mass is a number, the same for both fields, and this is the Standard Model's situation reproduced in the algebra.

### The Einstein–Mayer Mass Biquaternion

Einstein and Mayer, in 1933, took the step that makes the construction a theory of mass rather than a rewriting of Dirac's. The scalar $m$ is promoted to a biquaternion $\tilde m_{\mathrm{fld}}$, the **mass field** — the tilde of an element on the letter of the mass, with no sector letter, because a mass field is a general element and belongs to neither part — and the system becomes

$$
\tilde\nabla_\Phi\tilde Q_1 = \tilde Q_2\tilde m_{\mathrm{fld}}^{*},
\qquad
\tilde\nabla_\Phi\tilde Q_2 = \tilde Q_1\tilde m_{\mathrm{fld}}.
$$

For a constant central $\tilde m_{\mathrm{fld}}=m e_t$ the equations reduce to the Lanczos system above, since a central element commutes with everything: $\tilde Q_2\tilde m_{\mathrm{fld}}^{*}=\tilde Q_2m=m\tilde Q_2$ and $\tilde Q_1\tilde m_{\mathrm{fld}}=m\tilde Q_1$. This reduction is exact and is checked here. So the Einstein–Mayer system is the Lanczos system with a **field-valued** mass, and the mass parameter has become a dynamical object.

The reduction is not the point; the eigenvalue is. Applying the conjugate gradient to the first-order pair, and taking $\tilde m_{\mathrm{fld}}$ constant so that the derivatives do not act on it, gives

$$
\boxed{\;\Box_\Phi\tilde Q_1 = \tilde Q_1\,\bigl(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}\bigr),
\qquad
\Box_\Phi\tilde Q_2 = \tilde Q_2\,\bigl(\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}}\bigr)\;}.
$$

The mass is no longer a number multiplying the field; it is an **operator** acting on the field from the right, and the mass-squareds of the two fields are the eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ (equivalently of $\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}}$, which has the same nonzero spectrum). The mass field $\tilde m_{\mathrm{fld}}$ has become the object that **determines** the masses, and the two masses of a doublet are read off from one biquaternion.

### The Two Masses and the Two-Mode Structure

The two eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ are the two mass-squareds, and everything depends on which kind of biquaternion $\tilde m_{\mathrm{fld}}$ is. Three cases exhaust the structure the corpus uses, and each is checked here on random elements.

A real scalar, $\tilde m_{\mathrm{fld}}=s e_t$. Then $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}=s^2 e_t$, a central element, and both eigenvalues equal $s^2$: the doublet is **degenerate**, the two particles have equal mass $|s|$, and the operator $\tilde m_{\mathrm{fld}}$ is a scalar in disguise. This is the case the source reads as the **proton–neutron** doublet, with the equal-mass pair of the isospin multiplet.

A Hermitian idempotent, $\tilde m_{\mathrm{fld}}=\tilde Q_{\mathrm{id}}$. Then $\tilde m_{\mathrm{fld}}^{*}=\tilde m_{\mathrm{fld}}$ and $\tilde m_{\mathrm{fld}}^2=\tilde m_{\mathrm{fld}}$, so $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}=\tilde m_{\mathrm{fld}}$, an idempotent of rank one: its eigenvalues are $1$ and $0$. The doublet is **split**, one mode massive and one massless. This is the case the source reads as the **electron–neutrino** doublet — the charged fermion and its massless partner.

A singular biquaternion, $\langle\tilde m_{\mathrm{fld}}\rangle_{\natural} = \langle\tilde m_{\mathrm{fld}},\tilde m_{\mathrm{fld}}\rangle_{\natural}=0$. Then $\det\mathsf{M}_2(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})=|\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}|^2=0$, so at least one eigenvalue vanishes: a singular mass field always leaves a massless mode, whatever else it does. The identity $\det\mathsf{M}_2(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})=|\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}|^2$ is the determinant of the matrix of the mass operator, and it is verified here; the vanishing of the norm is exactly the condition the idempotent case realises. The corpus's example $\tilde m_{\mathrm{fld}}=\vec e_x+i\vec e_y$ is singular, $\langle \vec e_x+i\vec e_y\rangle_{\natural}=1+i^2=0$, and its two mass-squareds are $4$ and $0$ — one massive mode and the electron–neutrino skeleton, checked directly.

The three cases are collected in one table.

| mass field $\tilde m_{\mathrm{fld}}$ | $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ | mass-squareds | reading |
|---|---|---|---|
| real scalar $s e_t$ | $s^2 e_t$ | $s^2,\ s^2$ | degenerate doublet (proton–neutron) |
| Hermitian idempotent $\tilde Q_{\mathrm{id}}$ | $\tilde Q_{\mathrm{id}}$ | $1,\ 0$ | split doublet (electron–neutrino) |
| singular, $\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}=0$ | rank-deficient | $\eta,\ 0$ | one massless mode |
| general | Hermitian, positive | $m_1^2,\ m_2^2$ | a massive doublet |

The content of the construction, in one sentence: the mass of a spin-$\frac{1}{2}$ doublet is not a number in this framework but a biquaternion, and the two masses of the doublet are the two eigenvalues of $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$. That is a genuine structural statement, and it is the framework's own, not the Standard Model's.

## The Petiau Closure

### The Third Equation

The Einstein–Mayer system has a mass field $\tilde m_{\mathrm{fld}}$ that is put in by hand. Petiau's 1965 step, in the same feedback spirit, is to give $\tilde m_{\mathrm{fld}}$ an equation of its own and so **close** the system. Adding a spin-0 field $\tilde Q_3$, in place of $\tilde m_{\mathrm{fld}}$, gives the closed system

$$
\boxed{\;\begin{aligned}
\tilde\nabla_\Phi\tilde Q_1 &= \tilde Q_2\tilde Q_3,\\
\tilde\nabla_\Phi\tilde Q_2 &= \tilde Q_1\tilde Q_3,\\
\tilde\nabla_\Phi\tilde Q_3 &= \tilde Q_1\tilde Q_2.
\end{aligned}\;}
$$

Here $\tilde Q_1$ and $\tilde Q_2$ are the Lanczos spin-$\frac{1}{2}$ fields and $\tilde Q_3$ is an Einstein–Mayer field of spin 0. The system is **closed** in Petiau's sense: every field on the right-hand side is one of the three, so the equations determine one another with no external parameter left, and the third equation $\tilde\nabla_\Phi\tilde Q_3=\tilde Q_1\tilde Q_2$ is the relation that the first two lacked. The price is that the closed system is **nonlinear** — the right-hand sides are products of two fields — and its solutions are correspondingly more constrained than those of any linear wave equation.

### The Reduction to Lanczos

The closed system reduces to the Lanczos system when the spin-0 field is a **constant**, $\tilde Q_3=m e_t$. Then the first two equations read $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2(m e_t)=m\tilde Q_2$ and $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1(m e_t)=m\tilde Q_1$, which is Lanczos's pair, and the third reads $\tilde\nabla_\Phi(m e_t)=0$, which is satisfied because $m$ is constant. Conversely the third equation forbids $\tilde Q_3$ being constant in the presence of nontrivial $\tilde Q_1\tilde Q_2$, so a solution of the closed system is **not** an arbitrary solution of the Lanczos system: the closure is a genuine constraint.

The reduction is exact, element by element — a central scalar commutes with a biquaternion, so $\tilde Q_2\tilde Q_3=\tilde Q_3\tilde Q_2=m\tilde Q_2$ — and it is checked here on random $\tilde Q_1$, $\tilde Q_2$. It is the sense in which the Petiau system is "the Lanczos system with the mass promoted to a field and then closed": Lanczos has one scalar mass, Einstein–Mayer has a mass biquaternion, and Petiau lets the mass field be determined by the fields it masses.

### What the Closure Costs

The nonlinearity is not a technicality. In a linear theory the solutions form a vector space and superpositions of solutions are solutions; the closed system has no such structure, and its solutions are isolated or families of a much smaller dimension. The source's observations follow from this: the **amplitude** of a wave is fixed rather than free, the **proper mass** is fixed rather than free, and the waves that solve the system are a different class of functions from the trigonometric waves of the linear theory. The next two sections give those two consequences as the source states them.

## Double-Periodic Waves

### From Trigonometric to Elliptic

The free solutions of the linear wave equation are single-periodic: $\sin(kz)$ and $\cos(kz)$, with one period. Petiau's closed system has solutions that are **double-periodic** — the **Petiau waves** — built from the elliptic functions. Instead of linear combinations of $\sin z$ and $\cos z$ the solutions are superpositions of the Jacobi elliptic functions $\mathrm{sn}(z,k)$, $\mathrm{cn}(z,k)$, $\mathrm{dn}(z,k)$, whose periods are governed by the **modulus** $k\in[0,1]$. The proper mass $\mu$ enters the argument, so that a typical wave reads $\mathrm{sn}\bigl(\mu(Er'_t-\vec p\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)),\,k\bigr)$.

A linear wave has one scale, its frequency, and the amplitude is free. A Petiau wave has two independent periods and a fixed amplitude, and this is the structural difference that the elliptic functions encode.

### The Modulus and the Wave–Particle Interpolation

The modulus $k$ is the parameter that carries the interpolation the source emphasises. At $k=0$ the elliptic functions degenerate to the trigonometric ones and the Petiau wave is a pure **de Broglie** plane wave; at $k=1$ they degenerate to the hyperbolic ones and the wave becomes a localised **soliton**. The intermediate values are the interpolation, and the source reads the two limits as the two faces of wave–particle duality: the same equation has a delocalised periodic solution at one end of its parameter range and a localised solitary solution at the other. This is a property of the closed system's solution class, and it is the petiau-wave counterpart of the free-particle/free-wave dichotomy.

### The Quantised Amplitude and Proper Mass

The closure constrains the constants that a linear equation would leave free. Two are singled out: the **amplitude** of the wave and the **proper mass** $\mu$ appearing in the argument. Both are **quantised** in Petiau's treatment — the nonlinearity turns the free parameters of the linear theory into a discrete set — and the source states this as the system's central output. The quantisation is of the mass itself: the closed system does not merely describe a massive particle, it fixes which masses can occur.

The article records this as the source's result and does not re-derive it. The reason for the caution is that the quantisation of $\mu$ comes from the periodic-orbit structure of the nonlinear system, whose analysis is Petiau's and is not reproduced in the corpus; what the corpus can state without overreach is the **shape** of the result, which the next section gives.

## The Hamiltonian and the Fourth Power

### The Hamiltonian

Taking one of the fields as fundamental — the source takes $\tilde Q_1$ — and constructing the Hamiltonian of the closed system from its first integrals, Petiau obtained the remarkably simple form

$$
\boxed{\;H = C_0\,\mu^4 k^2\;},
$$

where $k$ is the modulus of the elliptic function, $\mu$ the proper mass, and $C_0$ a constant. The Hamiltonian is quartic in the proper mass and quadratic in the modulus. Both dependences are significant: the $k^2$ is what the empirical formula of the next section will compare with, and the $\mu^4$ is the striking part.

### What the Fourth Power Means

For a single particle the total energy of the field is its **effective mass**, so the relation says that the effective mass scales as the **fourth power of the proper mass**. That is not the linear or quadratic dependence a free theory would give, and it is the source's reason for taking the construction seriously as a theory of the mass spectrum: a quartic dependence means that a small change in the mass parameter produces a large change in the observed mass, which is the kind of amplification a spectrum of very different masses would need. The source's own interpretation is that the fourth power is the point of contact between the closed system and the observed mass ratios — and, as the next section shows, it is at exactly this point that the argument passes from algebra to numerical coincidence.

## The Empirical Mass Formula

### Barut's Formula

The fourth-power scaling suggests a comparison with a mass formula, and the one the source uses is **Barut's leptonic formula** (1979). It is external: it is not derived from any of the systems above, it is an empirical fit, and it has the form

$$
M(N) = M_e\left(1 + \tfrac{3}{2}\,\alpha_u^{-1}\sum_{n=0}^{N} n^4\right),
$$

where $2\pi\alpha_u$ is the fine-structure constant, $M_e$ the electron mass, and $N=0,1,2,\dots$ a new quantum number counting the leptons of the chain $e,\mu,\tau,\dots$. The increment from one lepton to the next is a quantised self-energy of magnitude $\tfrac{3}{2}\alpha_u^{-1}M_e  N^4$, proportional to the **fourth power** of the quantum number — the same fourth power that the Petiau Hamiltonian carries. Read against the data, the formula gives the following.

| $N$ | lepton | Barut's formula | measured |
|---|---|---|---|
| 0 | $e$ | $9.109\times10^{-31}$ | $9.109\times10^{-31}$ |
| 1 | $\mu$ | $1.882\times10^{-28}$ | $1.884\times10^{-28}$ |
| 2 | $\tau$ | $3.184\times10^{-27}$ | $3.180\times10^{-27}$ |
| 3 | — | $1.835\times10^{-26}$ | — |
| 4 | — | $6.629\times10^{-26}$ | — |

The agreement for $\mu$ and $\tau$ is at the level of a few parts in $10^3$, which for a one-parameter formula is striking. The formula predicts a fourth charged lepton at about $3.3654\times10^{-19}$ and a fifth near $1.209\times10^{-18}$, neither of which exists in the observed spectrum — the electron, muon and tau exhaust the charged leptons, and a fourth is excluded by the $Z$-boson width. The formula is a fit to the three known leptons and does not extrapolate to a correct fourth.

### The Quark Extension and the Moduli Ratio

The same formula extends to the quarks by taking a different lightest mass, $M_u = M_e/7.47$; the source then obtains the quark masses $u,d,s,c,b,t$, with the heavier ones again in good numerical agreement with the ranges then quoted. The ratio

$$
\frac{M_e}{M_u} = \left[\frac{\sin(\pi/4)}{\sin(\pi/12)}\right]^2 = 7.464
$$

is the source's attempt to **explain** the number $7.47$ rather than fit it. The two values $\sin(\pi/4)$ and $\sin(\pi/12)$ are the two exceptional moduli of the elliptic functions — the **harmonic** (lemniscatic) case $k=\sin(\pi/4)=1/\sqrt2$ and the **equianharmonic** case $k=\sin(\pi/12)$ — whose poles in the complex plane have the $\pi/2$ and $\pi/3$ symmetries. Since the Petiau mass goes as $k^2$ from the Hamiltonian $H=C_0\mu^4k^2$, associating the harmonic case with the leptons and the equianharmonic case with the quarks gives the mass ratio $[\sin(\pi/4)/\sin(\pi/12)]^2$, which evaluates to $7.464$ and matches the $7.47$ the fit required. The source's own note is that this is a plausible numerical coincidence, not a derivation, and the article keeps the label: the source calls the whole comparison "very close to pure speculation".

### The Empirical Status

The three parts of this section have three different statuses, and the article keeps them apart.

- Barut's formula is an external empirical fit, checked against the lepton and quark data of its time. It is not derived from $\mathbb{B}$ and no framework result depends on it.
- The fourth-power contact between the Petiau Hamiltonian $H=C_0\mu^4k^2$ and Barut's $n^4$ increment is a numerical resemblance. Both are quartic, and the source proposes that this is not a coincidence; the corpus records the proposal and not a proof.
- The moduli ratio $7.464$ is arithmetic — the value is exact for the two stated moduli — but the assignment of the harmonic case to leptons and the equianharmonic case to quarks is a choice, and the match with the fitted $7.47$ is the observation the source itself flags as speculation.

What none of the three does is derive a mass from the algebra. The formula's input masses $M_e$ and $M_u$ are measured; the framework supplies the $n^4$ shape only by analogy with a quartic Hamiltonian whose constant $C_0$ it does not fix.

## What the Framework Supplies, Transcribes, and Does Not Supply

The article's accounting, collected.

Supplied by the algebra, and verified here. The Lanczos feedback system and its equivalence to a massive spin-$\frac{1}{2}$ equation; the promotion of the scalar mass to a biquaternion $\tilde m_{\mathrm{fld}}$ and the consequent eigenvalue equation $\Box_\Phi\tilde Q_1=\tilde Q_1(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})$, $\Box_\Phi\tilde Q_2=\tilde Q_2(\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}})$, whose two eigenvalues are the two masses of the doublet; the identity $\det\mathsf{M}_2(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})=|\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}|^2$, so that a singular mass field always leaves a massless mode; and the exact reduction of the closed Petiau system to Lanczos for a constant spin-0 field. These are statements about $\mathbb{B}$ and its modules, they are independent of any empirical input, and each was checked on random elements.

**Transcribed from the source.** The nonlinear character of the closed system; the double-periodic Petiau waves, their interpolation between de Broglie waves at $k=0$ and solitons at $k=1$, and the quantisation of the amplitude and the proper mass; and the Hamiltonian $H=C_0\mu^4k^2$. These are Petiau's results, reached in his non-linear wave mechanics, and the corpus records them with their provenance and without re-derivation.

Empirical, and not a framework result. Barut's leptonic formula and its quark extension, and the moduli ratio $7.464$ that the source proposes as their explanation. The formula fits the three known charged leptons well and extrapolates to a fourth that does not exist; the ratio is exact arithmetic offered as a plausible coincidence.

**Not supplied.** The framework derives no mass value. The algebra is scale-free — the companion article *Physics Units and Common Elements Conventions* records in §*The Physics Dimensions* that it fixes no scale — so a construction built on $\mathbb{B}$ cannot by itself produce the electron mass or any other. The construction's value is structural: it shows that the algebra can carry a mass that is a field with its own equation, whose eigenvalues are the masses of a doublet, and it makes the mass spectrum a question about a nonlinear system rather than about free Yukawa couplings. That reframing is the article's result; the mass values remain outside the framework, exactly as the standard-model article's ledger has it.

## Open Questions

1. The second-order form of the closed system. The eigenvalued form $\Box_\Phi\tilde Q_1=\tilde Q_1(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})$ is the constant-$\tilde m_{\mathrm{fld}}$ reduction. For a field-valued $\tilde m_{\mathrm{fld}}$ or $\tilde Q_3$ the derivatives act on the mass field as well, and the second-order system acquires terms the corpus has not written. The two-sided derivative the closed system needs is the subject of the companion articles on the covariant derivative and on the curvature; whether one biquaternion equation can carry it is open.

2. The quantisation of $\mu$. Petiau's quantisation of the proper mass comes from the periodic-orbit structure of the nonlinear system. Whether that structure can be stated inside $\mathbb{B}$ — as a condition on the elliptic modulus, on an idempotent, or on a topological invariant of the solution — is not settled, and the corpus records only the shape of the result.

3. The $n^4$ contact. Whether the fourth-power scaling of the Petiau Hamiltonian and the fourth-power increment of Barut's formula are two faces of one mechanism, or two unrelated quartics, is the source's speculation and remains a speculation. A derivation would have to produce the increment coefficient $\tfrac{3}{2}\alpha_u^{-1}$ from the closed system, which nothing in the corpus does.

4. The moduli assignment. The assignment of the harmonic and equianharmonic moduli to leptons and quarks is a choice. Whether the closed system selects the exceptional moduli — rather than admitting them among many — would be the test, and it is not made.

5. The fourth lepton. Barut's formula predicts a charged lepton near $3.3654\times10^{-19}$, excluded by the $Z$ width. Any interpretation of the formula as a framework prediction has to explain the absence, and the source does not; the article records the formula as a fit with a wrong extrapolation.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the mass is a field of the algebra, and the display reads the two values it couples.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector, and they are the coordinates in which this article's objects are printed. The two values are the two eigenspaces of $-iR_{\vec u_{\mathrm r}}$, and the mass field is what moves between them.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The biquaternion framework carries a definite line of work on mass, and this article states it with its parts separated. The **Lanczos** system $\tilde\nabla_\Phi\tilde Q_1=m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=m\tilde Q_1$ is Maxwell's equation with a feedback, and it is strictly equivalent to a massive spin-$\frac{1}{2}$ equation; the **Einstein–Mayer** system $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde m_{\mathrm{fld}}^{*}$, $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde m_{\mathrm{fld}}$ promotes the scalar mass to a biquaternion $\tilde m_{\mathrm{fld}}$, so that the second-order equations become eigenvalue equations for the mass, with mass-squared operators $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ for $\tilde Q_1$ and $\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}}$ for $\tilde Q_2$; the two eigenvalues are the two masses of a doublet, equal when $\tilde m_{\mathrm{fld}}$ is a real scalar (the proton–neutron case), split with one massless mode when $\tilde m_{\mathrm{fld}}$ is a Hermitian idempotent or, more generally, a singular biquaternion (the electron–neutrino skeleton), the general case being controlled by $\det\mathsf{M}_2(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})=|\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}|^2$. The **Petiau** system $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_3=\tilde Q_1\tilde Q_2$ closes the system by giving the mass field its own equation, at the cost of nonlinearity, and reduces exactly to Lanczos when $\tilde Q_3$ is constant. Its solutions are the **double-periodic Petiau waves**, built from elliptic functions, interpolating between de Broglie waves at modulus $k=0$ and solitons at $k=1$, with quantised amplitude and proper mass and with the quartic Hamiltonian $H=C_0\mu^4k^2$.

The empirical side is kept separate: **Barut's** formula $M(N)=M_e\bigl(1+\tfrac{3}{2}\alpha_u^{-1}\sum_{n=0}^{N}n^4\bigr)$ fits the lepton data to a few parts in $10^3$, matches the quartically-scaling Petiau Hamiltonian in shape, and is explained by the source as a moduli ratio $[\sin(\pi/4)/\sin(\pi/12)]^2=7.464$ between the harmonic and equianharmonic elliptic cases — a speculation the source itself labels as such, and one that predicts a fourth lepton the data exclude. The framework derives no mass value; what it supplies is a structure in which the mass is a field with an equation, the masses of a doublet are the eigenvalues of a biquaternion, and the spectrum problem becomes a nonlinear one. That is the article's result, and the mass values remain, as before, outside the algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$, $\dim_{\mathbb{R}}=8$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x \vec e_y=\vec e_z$ cyclic |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\tilde\nabla_\Phi,\ (\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient and its quaternion conjugate |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ | d'Alembertian, $\partial^2/\partial R_t^2+\Delta_\Phi$ (series convention) |
| $\tilde Q_1,\ \tilde Q_2$ | Lanczos spin-$\frac{1}{2}$ fields |
| $m=2\pi\nu_m$ | Scalar mass parameter, inverse-length units |
| $\tilde m_{\mathrm{fld}}$ | Einstein–Mayer mass biquaternion |
| $\tilde Q_3$ | Petiau spin-0 field, closing the system |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\sum_{\imath} Q_{\imath}^2$ | Biquaternion norm; $N=0$ defines the singular elements |
| $\tilde{Q}^{*}=\overline{\tilde{Q}^{\natural}}$ | Hermitian conjugation (the source's biconjugation) |
| $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*},\ \tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}}$ | Mass-squared operators of $\tilde Q_1$ and $\tilde Q_2$ |
| $\det\mathsf{M}_2(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})=\lvert\langle\tilde m_{\mathrm{fld}}\rangle_{\natural}\rvert^2$ | Determinant identity; vanishing forces a massless mode |
| $\sigma=\tfrac12(e_t+i\vec u_{\jmath})$ | Idempotent (nullquat), $\sigma^2=\sigma$, $\langle \sigma\rangle_{\natural}=0$ |
| $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t- i\vec u)$ | Hermitian idempotents; mass eigenvalues $1,0$ |
| $\vec e_x+i\vec e_y$ | Singular mass field; mass-squareds $4,0$ |
| $\mathrm{sn}(z,k),\ \mathrm{cn}(z,k)$ | Jacobi elliptic functions of modulus $k$ |
| $k\in[0,1]$ | Modulus; $k=0$ de Broglie, $k=1$ soliton |
| $\mu$ | Proper mass of the Petiau field |
| $H=C_0\mu^4k^2$ | Petiau Hamiltonian (source) |
| $M(N)=M_e(1+\tfrac{3}{2}\alpha_u^{-1}\sum_{n=0}^{N}n^4)$ | Barut's empirical leptonic formula |
| $\alpha_u\approx1/861.023$ | Fine-structure constant |
| $[\sin(\pi/4)/\sin(\pi/12)]^2=7.464$ | Harmonic-to-equianharmonic moduli ratio (source) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- C. Lanczos, "Die tensoranalytischen Beziehungen der Diracschen Gleichung," *Zeitschrift für Physik* 57 (1929) 447–473, 474–483, 484–493, for the coupled biquaternion system from which Dirac's equation is derived.
- A. Einstein and W. Mayer, "Die Diracgleichung für Semivektoren," *Proceedings of the Royal Academy of Amsterdam* 36 (1933) 497–516, 615–619, for the promotion of the mass to a biquaternionic parameter.
- G. Petiau, "Sur les théories quantiques des champs associés à des modèles simples d'équations d'ondes non linéaires," *Il Nuovo Cimento* 40 (1965) 84–101, for the closed nonlinear system, the elliptic waves and the Hamiltonian.
- G. Petiau, "Sur une généralisation non linéaire de la mécanique ondulatoire et sur les propriétés des fonctions d'ondes correspondantes," *Il Nuovo Cimento* 9 (1958) 542–568, for the double-periodic waves.
- A. Gsponer and J.-P. Hurni, "Lanczos–Einstein–Petiau: From Dirac's equation to non-linear wave mechanics," in *Proceedings of the Cornelius Lanczos International Centenary Conference* (SIAM, 1994) 509–512, e-print arXiv:physics/0508036, the review from which the biquaternion form of the closed system is taken.
- A. Gsponer and J.-P. Hurni, "A non-linear field theory for the mass of the electrons and quarks," *Hadronic Journal* 19 (1996) 367–373, e-print arXiv:hep-ph/0201193, for the extension to quarks and the moduli ratio.
- A. O. Barut, "Lepton mass formula," *Physical Review Letters* 42 (1979) 1251, for the empirical formula compared here.
- Particle Data Group, *Review of Particle Properties*, *Physical Review D* 45 (1992), and later editions, for the lepton and quark mass data.
- D. F. Lawden, *Elliptic Functions and Applications* (Springer, 1989), for the Jacobi elliptic functions, the modulus and the exceptional (harmonic and equianharmonic) cases.
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for the wider programme in which the algebra is asked to carry physical structure beyond reformulation.
