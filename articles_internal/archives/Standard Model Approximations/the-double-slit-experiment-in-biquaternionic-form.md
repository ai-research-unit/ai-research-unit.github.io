# __The Double-Slit Experiment in Biquaternionic Form__

----> <a href="the-double-slit-experiment-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The double-slit experiment is the minimal experiment in which a quantum amplitude is the **sum of two alternatives**. A particle reaches a screen point by either slit, the two routes contribute two amplitudes, and the intensity at the screen is the squared modulus of their sum. The cross term is the interference pattern; closing one slit removes it. Everything that is strange and everything that is ordinary about quantum amplitudes is visible in this one arrangement.

This article asks what the biquaternion framework $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ says about the double slit, and what it does not. The read list has already settled the three objects the question depends on. *The Path Integral in Biquaternionic Form* identifies the symbol $i$ of the phase $\exp(i\theta_{\mathrm{act}})$ with the **central scalar imaginary**, places the exponent $\frac{2\pi i\,S}{h}$ in the material sector $\mathbb{B}_{\Phi}$, and records that only *relative* phases of paths are observable. *The Schrödinger Equation in Biquaternionic Form* identifies the wave function not with an element of $\mathbb{B}_{\Psi}$ but with a **spinor in a Peirce carrier**, a minimal left ideal here, $\mathbb{B}\tilde\Pi_{\mathrm{id}} \cong \mathbb{C}^2$, and shows that the same central $i$ is the complex structure of that module. *Quantum Physics in Biquaternionic Form* supplies the states, observables, Born rule, and measurement rule for the corresponding qubit. Two further articles of the series carry the geometry the double slit turns out to use: *The Bloch Ball as the Normalised Slice of the Future Light Cone* identifies the state space with a slice of the biquaternion-norm cone, and *Decoherence as Idempotent Projection* describes the destruction of coherence as an algebraic channel. This article assembles these into the canonical interference experiment.

Throughout this article $\theta_{\mathrm{act}}:=\frac{2\pi \mathrm{Re}\,S}{h}$ is the angle of the action: it is real whenever the action is real, and it is the angle the wave form carries. The weight $\kappa_{\mathrm{act}}:=-\frac{2\pi \mathrm{Im}\,S}{h}$ accompanies it, zero for a real action and positive for a decaying amplitude, so that $\exp(i\theta_{\mathrm{act}})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$. A complex action carries both factors; a real action carries the angle alone.

The division between what is established and what is interpretation is stated here and kept explicit.

- Established, and recomputed below. Two route amplitudes add, $K = K_1 + K_2$, and the intensity is $I = a_1^2 + a_2^2 + 2a_1a_2\cos\delta$ with $\delta$ the relative phase; a common phase shift of both routes is unobservable. The which-path degree of freedom is a qubit whose state is an element $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ of $\mathbb{B}_{\Psi}$. The fringe visibility is the length of the equatorial part of its Bloch vector, the path predictability is its polar part, and $V^2 + P^2 = |\vec s_{\Psi}|^2 \le 1$, with equality if and only if $\tilde{Ϛ}_{\Psi}$ is pure — that is, if and only if $\tilde{Ϛ}_{\Psi}$ lies on the zero-divisor cone of $\mathbb{B}_{\Psi}$. A which-path measurement, or full dephasing along the path axis, annihilates the equatorial part and with it the fringes. For spinor-valued routes, $I = I_1 + I_2 + 4\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Ξ}_{1}^{\dagger}\tilde{Ξ}_{2})$, and a spin overlap reduces the visibility.
- Interpretation. Interpreting the fringe pattern as the projection of a rotating equatorial Bloch vector, and reading the two-slit arrangement as the place where a material-sector action is converted through the central phase into an informational-sector state, are geometric and structural interpretations of the algebra. The algebra is consistent with them; it does not force them.
- Gap, left visible. The framework supplies the phase and the state geometry but not the action, the measure, or the space of paths; and it does not select which slit, or which screen point, a given detection realises. The first gap is inherited from the path-integral article, the second from the measurement-problem article; both are restated where they arise and collected in the open questions.

One further finding is reported as a limit on what the double slit demonstrates. For a beam whose two routes carry the same spin state, the *spin-summed* two-path intensity is unchanged when the central root $i$ of the phase is replaced by a fixed non-central root $\vec{u}$; the difference between the two choices appears only under spin analysis, or when the two routes carry different spin states. The spin-summed double-slit pattern therefore does not by itself witness the centrality of the phase; the framework's grounds for the central root lie in the state-vector equation and in the complex structure of the state module, not in this pattern. The computation is in the section on the phase root below, and it is stated against the pull to claim more for the experiment than it shows.

The article is organized as follows. The next section writes the two-route amplitude and its interference. The section after that treats the fringe pattern and its standard geometry. The following section identifies the which-path qubit and its Bloch ball. The next proves the visibility–predictability bound and reads it as the cone condition. A section treats which-path detection and dephasing. A section examines the choice of phase root. A section treats spinor-valued routes and spin-dependent fringes. The article closes with what the algebra supplies, what it does not, and the open questions.

## The Two-Path Amplitude

Let $K_j(X)$ be the amplitude for the particle to arrive at the screen point $X$ through slit $j$, $j = 1, 2$. Each is a sum over paths through that slit, and by the path-integral article the single-path phase is a **central** $*$-unitary element of $\mathbb{B}_{C}$ whose exponent lies in $\mathbb{B}_{\Phi}$:

$$
K_j(X) \;=\; \int_{\text{paths via slit }j}\!\mathcal{D}x\; \exp(iS_j[x]\frac{2\pi}{h}), \qquad \exp(i\theta_{\mathrm{act},j}) \in  \mathbb{B}_{C},\frac{2\pi iS_{j}}{h} \in  \mathbb{B}_{C} \cap \mathbb{B}_{\Phi} .
$$

The route angle is $\theta_{\mathrm{act},j}=S_j[x]\frac{2\pi}{h}$, real because the action of a real path is real. Because each phase factor is central and the sum of central elements is central, each $K_j$ is a complex scalar times $e_t$. Writing $a_j(X) = |K_j(X)| \ge 0$ and $\theta_{\mathrm{pha},j}(X) =\frac{2\pi S_{j}\,X}{h}$ for its phase,

$$
K_j(X) = a_j(X)\, \exp(i\theta_{\mathrm{pha},j}(X))\, e_t .
$$

The total amplitude is the **sum of the two alternatives**,

$$
K(X) = \mathrm{Ki}_{1}(X) + K_2(X) = \bigl(a_1 \exp(i\theta_{\mathrm{pha},1}) + a_2 \exp(i\theta_{\mathrm{pha},2})\bigr) e_t ,
$$

which is again central. The additivity is the superposition principle; in the algebra it is the linearity of the complex one-dimensional space $\mathbb{B}_{C}$ over $\mathbb{C}$ (equivalently, the additivity of the path integral, which the path-integral article takes as its starting point). The intensity is the scalar coefficient of the Hermitian norm of the amplitude:

$$
\boxed{\;K(X)K(X)^{*} = I(X)\,e_t, \qquad I(X) = a_1^2 + a_2^2 + 2 a_1 a_2 \cos\delta(X), \qquad \delta(X) := \theta_{\mathrm{pha},1}(X) - \theta_{\mathrm{pha},2}(X)\;}.
$$

Only the relative phase is observable. The substitution $\theta_{\mathrm{pha},j} \mapsto \theta_{\mathrm{pha},j} + c$ with $c$ constant multiplies both amplitudes by the same central element $\exp(ic)$, which cancels in the Hermitian norm $KK^{*}$; and it cancels in any state built from $K$ as well, since $KK^{*} \mapsto \exp(ic)KK^{*} \exp(-ic) = KK^{*}$. This is the path-integral article's statement that the global phase of a path is unobservable and only differences of actions are observable, in its simplest instance. The double slit is the arrangement in which exactly one relative phase, $\delta$, is read off.

Two observations about where the objects live belong here, because later sections use them.

- The relative phase is central. $\delta = \theta_{\mathrm{pha},1} - \theta_{\mathrm{pha},2}$ is a real number, and $i\,\delta \in \mathbb{B}_{C} \cap \mathbb{B}_{\Phi}$ lies along the $i r'_t$ direction, the same axis on which the path-integral article locates the phase exponent and the Feynman-propagator article locates $i\epsilon$. The argument of the complex number $\exp(i\theta_{\mathrm{pha}})$ is supplied by the central imaginary; a non-central root would supply a different kind of argument, and the section on the phase root examines what that changes.
- The scalar amplitude carries no spin. $K$ is a complex scalar times $e_t$; it is not an element of $\mathbb{B}_{\Psi}$ and not a spinor. For a spin-independent beam this is the whole amplitude, and the pattern it produces is a statement about the centre $\mathbb{B}_{C}$. When the two routes can be distinguished by spin, the amplitude is a spinor and the cross term acquires a spin overlap; that is the subject of the later section on spinor-valued routes.

## The Fringe Pattern

The standard idealisation of the experiment is two narrow slits separated by a distance $d$ and a screen at distance $D$, with the point $X$ at transverse coordinate $x$ and the two routes equally illuminated. The path-length difference is $L_1 - L_2 \approx d\sin\theta \approx dx/D$, so the relative phase is

$$
\delta(x) = k\,(L_1 - L_2) \approx \frac{2\pi d}{\lambda D}\, x,
$$

with $2\pi\nu_{\Phi} = 2\pi/\lambda$ the wavenumber. With equal amplitudes $a_1 = a_2 = a$, the intensity is

$$
I(x) = 4a^2\cos^2\!\Big(\frac{\delta(x)}{2}\Big) = 2a^2\bigl(1 + \cos\delta(x)\bigr).
$$

Maxima occur where $d\sin\theta = m\lambda$ and nodes where $d\sin\theta = (m + \tfrac12)\lambda$, with $m \in \mathbb{Z}$; the fringe spacing on the screen is $\lambda D/d$. For $\lambda = 6.00\times10^{-7}\,\mathrm{m}$, $d = 1\times10^{-4}\,\mathrm{m}$, $D = 1\,\mathrm{m}$, the spacing is $6\times10^{-3}\,\mathrm{m}$ and the first node sits at $3\times10^{-3}\,\mathrm{m}$.

Two remarks keep this section honest.

- Finite slit width adds an envelope, which is standard. A slit of finite width has its own diffraction pattern, and the observed intensity is the two-slit interference modulated by the single-slit envelope. Nothing about the biquaternion framework changes this; it is ordinary wave optics, and this article does not develop it.
- The numbers are inputs, not outputs. The wavelength, the separation $d$, the distance $D$, and the action $S_j$ itself are not supplied by the algebra. What the biquaternion interpretation supplies is the *identification* of the $i$ in $\exp(i\theta_{\mathrm{act},j})$ with the central scalar imaginary, the *location* of the exponent $\frac{2\pi iS_{j}}{h}$ in $\mathbb{B}_{\Phi}$, and the *statement* that only $\delta$ is observable. It does not supply the action, the measure, or the geometry; that is the path-integral article's central gap, and it is inherited here without change.

## The Which-Path Qubit and the Bloch Ball

The two slits define a **which-path** degree of freedom with exactly two alternatives. In the framework it is a qubit, and its state is an element of $\mathbb{B}_{\Psi}$. Choose a unit pure real quaternion $\vec{u}$ to name the path axis; the two alternatives are the idempotents

$$
\tilde\Pi_{\mathrm{id},1,2}(\vec{u}) = \tfrac12\bigl(e_t \pm i\vec{u}\bigr),
$$

with $\tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2} = e_t$ and $\tilde\Pi_{\mathrm{id},1} \tilde\Pi_{\mathrm{id},2} = 0$. The which-path state is

$$
\tilde{Ϛ}_{\Psi} = \tfrac12\bigl(e_t + i\vec s_{\Psi}\bigr), \qquad |\vec s_{\Psi}| \le 1,
$$

with **polar** part $s_\parallel = \vec{u}\cdot\vec s_{\Psi}$ and **equatorial** part $\vec s_{\Psi,\perp} = \vec s_{\Psi} - (\vec{u}\cdot\vec s_{\Psi})\,\vec{u}$. The polar part is the population bias between the two paths; the equatorial part is the coherence between them. The state is pure, $\tilde{Ϛ}_{\Psi}^2 = \tilde{Ϛ}_{\Psi}$ and $|\vec s_{\Psi}| = 1$, exactly when it lies on the two-sphere; it is mixed, $|\vec s_{\Psi}| < 1$, otherwise.

The connection with the two route amplitudes is explicit. For a spin-independent beam, write the two amplitudes at the screen point $X$ as $K_j = A_j e_t$ and form the spinor $\tilde{Ξ} = \bigl(A_1, A_2\bigr)$ in the framework's state module $\cong \mathbb{C}^2$. The Schrödinger article's construction gives

$$
\tilde{Ϛ}_{\Psi} = \frac{\tilde{Ξ}\,\tilde{Ξ}^{\dagger}}{2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})},
$$

and the entries are, with $\rho_{j\imath}$ the matrix elements in the path basis,

$$
\rho_{11} = \frac{|A_1|^2}{|A_1|^2 + |A_2|^2}, \qquad
\rho_{22} = \frac{|A_2|^2}{|A_1|^2 + |A_2|^2}, \qquad
\rho_{12} = \frac{A_1 A_2^{*}}{|A_1|^2 + |A_2|^2}.
$$

Three identifications follow, each of which is a translation rather than a new fact.

1. The population bias is the polar component, $s_\parallel = \rho_{11} - \rho_{22} = \dfrac{|A_1|^2 - |A_2|^2}{|A_1|^2 + |A_2|^2}$.
2. The coherence is the equatorial component, with length $|\vec s_{\Psi,\perp}| = 2|\rho_{12}| = \dfrac{2|A_1 A_2|}{|A_1|^2 + |A_2|^2}$.
3. The relative phase is the argument of the off-diagonal element, $\arg \rho_{12} = \arg A_1 - \arg A_2 = \delta(X)$.

So the central phase does double duty. It is the *global* phase of each route, which cancels in the state, and it is the *complex structure* whose argument is the relative phase stored in the off-diagonal element. As the screen point sweeps and $\delta(x)$ varies, the equatorial vector $(r_1, r_2)$ rotates in the equatorial plane of the Bloch sphere. The normalised intensity is exactly the equatorial component along one axis,

$$
\frac{I(x)}{|A_1|^2 + |A_2|^2} = 1 + r_1(x),
$$

which was checked on random amplitudes independently of the derivation: the normalised intensity and $1 + r_1$ agreed to machine precision, and the reconstruction $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ from the Bloch components agreed with $\tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ to machine precision.

**Interpretation.** Interpreting the fringe pattern as the projection of a rotating equatorial Bloch vector is a geometric interpretation. The algebra is consistent with it and makes it precise, but the algebra does not require the interpretation; the standard statement in terms of the two amplitudes is complete without it.

## Visibility, Predictability, and the Biquaternion-Norm Bound

Two numbers summarise the pattern and the path information. The **visibility** is the contrast of the fringes,

$$
V = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}} = \frac{2|\rho_{12}|}{\rho_{11} + \rho_{22}} = |\vec s_{\Psi,\perp}|,
$$

and the **path predictability** is the population bias,

$$
P = \frac{|\rho_{11} - \rho_{22}|}{\rho_{11} + \rho_{22}} = |s_\parallel| .
$$

Their squares add to the squared Bloch radius:

$$
V^2 + P^2 = |\vec s_{\Psi,\perp}|^2 + s_\parallel^2 = |\vec s_{\Psi}|^2 \le 1 .
$$

This was checked on random pure and mixed which-path states; the identity held to machine precision, and equality held exactly for the pure states and failed for the mixed ones. The bound has a clean biquaternion interpretation. The biquaternion norm of $\tilde{Ϛ}_{\Psi}$ is

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tilde{Ϛ}_{\Psi}\,\tilde{Ϛ}_{\Psi}^{\natural} = \tfrac14\bigl(1 - |\vec s_{\Psi}|^2\bigr)e_t,
$$

so that $|\vec s_{\Psi}|^2 = 1 - 4\,\mathrm{Sc}\bigl(\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}\bigr)$, and therefore

$$
\boxed{\;V^2 + P^2 = 1 - 4\,\mathrm{Sc}\bigl(\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}\bigr)\;}.
$$

By *The Bloch Ball as the Normalised Slice of the Future Light Cone*, a unit-weight element of $\mathbb{B}_{\Psi}$ is a physical state exactly when it lies in the future light cone of the biquaternion norm, and it is pure exactly when it lies *on* the cone, where it is a zero divisor. Hence

> maximal fringe contrast is the statement that the which-path state lies on the zero-divisor cone of $\mathbb{B}_{\Psi}$; partial contrast is the statement that it lies in the interior.

Half-filled fringes and a mixed which-path state are the same fact, and it is a fact about the biquaternion norm. This is the framework's translation of the standard two-path duality $V^2 + P^2 \le 1$; the algebra does not change the number, it identifies the bound with the cone condition that the framework already uses for purity.

## Which-Path Detection and the Loss of Interference

The framework describes the destruction of the fringes by the same algebraic operations it uses for any measurement.

**Selective detection.** A projective measurement of the path observable — the Hermitian element whose idempotents are $\tilde\Pi_{\mathrm{id},1,2}(\vec{u})$ — has the Born probabilities $p_\pm = \langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=\tfrac12(1 \pm s_\parallel)$, with the trace reading at normalisation and post-measurement states $\tilde{Ϛ}_{\Psi,2} = \tilde\Pi_{\mathrm{id},1,2}(\vec{u})$. The equatorial component is annihilated: $\vec s_{\Psi,2} = \pm\vec u_s$, so $V = 0$. Whether the particle was recorded at slit one or slit two, the interference is gone.

**Non-selective detection.** If the which-path record is not read, the operation is the dephasing channel along $\vec{u}$ of *Decoherence as Idempotent Projection*. At full strength ($p = 1$),

$$
\tilde{Ϛ}_{\Psi} \;\longmapsto\; p_+\,\tilde\Pi_{\mathrm{id},1}(\vec{u}) + p_-\,\tilde\Pi_{\mathrm{id},2}(\vec{u}),
$$

which preserves the populations and destroys the coherence; again $\vec s_{\Psi,\perp} = 0$ and $V = 0$. At partial strength $p \in (0,1)$ the equatorial component is scaled by $1-p$, so

$$
V = (1 - p)\,|\vec s_{\Psi,\perp}^{(0)}|,
$$

a reduced contrast rather than a vanished one. The channel is a contractive, information-losing map, idempotent only at full strength, exactly as the decoherence article establishes.

Two structural points, both inherited and neither resolved here.

- Which direction is measured is an input. The path axis $\vec{u}$ is the pointer direction; the decoherence article records that the framework represents the *consequence* of a system–environment coupling — the channel and its fixed subalgebra — but contains no coupling dynamics from which $\vec{u}$ could be derived. The double slit does not change this: the algebra will kill the coherence along any axis one names, and it does not name the axis.
- Which outcome is realised is not supplied. Full dephasing yields the mixture $p_+\tilde\Pi_{\mathrm{id},1} + p_-\tilde\Pi_{\mathrm{id},2}$; the *measurement-problem article* shows that the mixture and the single outcome are different objects, and that no change of notation makes the outcome a function of the state. The double slit exhibits both facts at once: the fringes disappear when the paths are distinguished, and the formalism says which record was *made* only probabilistically.

## The Phase Root: Central, or Not

It is natural to ask whether the double slit requires the phase's root to be the central imaginary $i$. The path-integral and Schrödinger articles argue for the central root on grounds of the complex structure of the state module and of norm preservation. The narrower question here is what the two-slit *intensity* can show, and the honest answer is: less than one might expect.

Take a **non-central** root $\vec{u}$ — a unit pure real quaternion, $\vec{u}^2 = -e_t$, lying in $\mathbb{B}_{H} \cap \mathbb{B}_{\Phi}$. The phase factor is

$$
\exp(\frac{2\pi \vec u\,S}{h}) = \cos\!\Big(\frac{2\pi S}{h}\Big)e_t + \sin\!\Big(\frac{2\pi S}{h}\Big)\vec{u},
$$

which is $*$-unitary, $(\exp(\frac{2\pi \vec u\,S}{h}))(\exp(\frac{2\pi \vec u\,S}{h}))^\dagger = e_t$, and whose exponent $\frac{2\pi \vec u\,S}{h}$ also lies in $\mathbb{B}_{\Phi}$. Under the isomorphism $\vec e_{\imath} \mapsto -i\sigma_{\imath}$ with $\vec{u} = \vec e_z$ it maps to

$$
\exp(\frac{2\pi \vec e_{z}\,S}{h}) \;\longmapsto\; \operatorname{diag}\!\bigl(\exp(-i\theta_{\mathrm{act}}),\, \exp(+i\theta_{\mathrm{act}})\bigr),
$$

verified directly in the matrix representation. It is a **relative** phase between the two spin components — a spin rotation — not a global phase shared by both.

Now compute the two-path intensity with this root, for a beam whose two routes carry the same spinor $s$ (normalised, $2\,\mathrm{Sc}(s^\dagger s) = 1$). The total amplitude is $\tilde Q_{\mathrm{amp}}s$ with $\tilde Q_{\mathrm{amp}} = a_1 \exp(\vec{u}\theta_{\mathrm{pha},1}) + a_2 \exp(\vec{u}\theta_{\mathrm{pha},2})$, an element of the plane $\mathrm{span}\{e_t, \vec{u}\}$. Its Hermitian norm is

$$
2\,\mathrm{Sc}\!\bigl((\tilde Q_{\mathrm{amp}}s)^\dagger(\tilde Q_{\mathrm{amp}}s)\bigr) = 2\,\mathrm{Sc}\bigl(s^\dagger \tilde Q_{\mathrm{amp}}^{\natural}\tilde Q_{\mathrm{amp}}s\bigr) = \langle\tilde Q_{\mathrm{amp}}\rangle_{\natural}\,2\,\mathrm{Sc}(s^\dagger s) = \bigl(a_1^2 + a_2^2 + 2a_1a_2\cos\delta\bigr),
$$

because $\tilde Q_{\mathrm{amp}}^{\natural}\tilde Q_{\mathrm{amp}} = \langle\tilde Q_{\mathrm{amp}}\rangle_{\natural}e_t$ is central and $\langle\tilde Q_{\mathrm{amp}}\rangle_{\natural} = \langle\tilde Q_{\mathrm{amp}},\tilde Q_{\mathrm{amp}}\rangle_{\natural} = \bigl(\sum_{\imath} a_{\imath}\cos\theta_{\mathrm{pha},k}\bigr)^2 + \bigl(\sum_{\imath} a_{\imath}\sin\theta_{\mathrm{pha},k}\bigr)^2 = |a_1 \exp(i\theta_{\mathrm{pha},1}) + a_2 \exp(i\theta_{\mathrm{pha},2})|^2$. This is *exactly* the central-phase intensity. The identity was checked numerically on random amplitudes and random spinors: the central and non-central intensities agreed to about $4\times10^{-14}$, the level of floating-point round-off.

So the *spin-summed* two-slit intensity, for a common spin state, is **root-independent**; the double slit, read as an intensity pattern without spin analysis, does not by itself witness the centrality of the phase. What the non-central choice changes is not this number but the *type* of the amplitude and the *action* of the phase:

- the amplitude is a quaternion in a plane that must be chosen, rather than a complex scalar;
- the phase rotates the spin: a spin-resolved intensity *in a basis not aligned with* $\vec{u}$ distinguishes the roots, while the intensity resolved in the $\vec{u}$ eigenbasis does not (the transverse difference is generically of order unity — about $10.9$ on random cases — whereas the $\vec{u}$-resolved difference between the roots agrees with the spin-summed difference to about $4\times10^{-14}$);
- when the two routes carry different spin states the *total* intensity itself differs between the two choices, again generically by an order-unity amount (about $9.5$ on random cases);
- the choice of $\vec{u}$ is extra input that the algebra does not supply, whereas the central $i$ is fixed by $\mathbb{C} \subset \mathbb{B}$.

The framework's grounds for the central root therefore lie where the Schrödinger and path-integral articles put them — in the complex structure of the state module and in the unitarity of the state-vector equation, which fail for a non-central generator unless the Hamiltonian commutes with it — and not in the scalar two-slit pattern. This section is written against the temptation to overstate what the experiment shows.

## Spinor-Valued Routes and Spin-Dependent Fringes

When the two routes can be distinguished by an internal state, the amplitudes are spinors $\tilde{Ξ}_{1}, \tilde{Ξ}_{2} \in \mathbb{B}\tilde\Pi_{\mathrm{id}}$ and the total amplitude is their sum, $\tilde{Ξ} = \tilde{Ξ}_{1} + \tilde{Ξ}_{2}$. The Schrödinger article's Hermitian norm gives

$$
I = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ}) = 2\,\mathrm{Sc}(\tilde{Ξ}_{1}^{\dagger}\tilde{Ξ}_{1}) + 2\,\mathrm{Sc}(\tilde{Ξ}_{2}^{\dagger}\tilde{Ξ}_{2}) + 4\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Ξ}_{1}^{\dagger}\tilde{Ξ}_{2}),
$$

which was checked on random spinor pairs to machine precision. Write $\tilde{Ξ}_{j} = a_j \exp(i\theta_{\mathrm{pha},j})s_j$ with $s_j$ normalised spinors. Then $2\,\mathrm{Sc}(\tilde{Ξ}_{j}^{\dagger}\tilde{Ξ}_{j}) = a_j^2$ and the cross term is

$$
4\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Ξ}_{1}^{\dagger}\tilde{Ξ}_{2}) = 2a_1a_2\,\bigl|\langle s_1, s_2\rangle_{*}\bigr|\,\cos\!\bigl(\delta - \arg\langle s_1,s_2\rangle\bigr),
$$

where $\langle s_1,s_2\rangle := 2\,\mathrm{Sc}(s_1^\dagger s_2)$ is the module inner product, of modulus at most one on normalised spinors. The visibility is therefore

$$
\boxed{\;V = \frac{2a_1a_2\,|\langle s_1,s_2\rangle|}{a_1^2 + a_2^2}\;},
$$

maximal when the two route spinors are parallel (the scalar case) and vanishing when they are orthogonal, whatever the relative phase. Here the route label $j$ is the index of the two terms, not a second factor of the module; describing a path and a spin together as two qubits would require the tensor-product extension that *Quantum Physics in Biquaternionic Form* leaves open. This is the **spin-dependent double slit** in the framework's language, and it makes two things visible at once.

- The central phase cannot itself produce spin dependence, because it multiplies both components of the spinor equally; a spin-dependent pattern requires the two routes to differ in their spin part (or a non-central phase, as the preceding section discusses).
- Which-path and which-spin are complementary. Any measurement that reveals which route was taken — including one performed on the spin, if the two routes carry orthogonal spin states — supplies the which-path information and removes the cross term. In the algebra this is the loss of the off-diagonal element of $\tilde{Ϛ}_{\Psi}$, and it is the same operation as in the preceding two sections, applied to the spin label instead of the path label.

## What the Algebra Supplies and What It Merely Transcribes

**Standard quantum physics, transcribed.**

- The sum of two route amplitudes, the relative-phase interference formula, the nodes and maxima, the fringe geometry, and the diffraction envelope are all standard. None is new, and none depends on the biquaternion structure beyond the identification of the phase's imaginary unit.

What the biquaternion notation provides.

- A canonical complex structure. The $i$ of the phase and of the relative phase is the central scalar imaginary, fixed by the algebra rather than chosen; the amplitude is a complex scalar, and the relative phase is the argument of the off-diagonal element of $\tilde{Ϛ}_{\Psi}$.
- A home for the amplitude. Each route amplitude is a central element of $\mathbb{B}_{C}$, and the exponent $\frac{2\pi iS_{j}}{h}$ lies in the material sector $\mathbb{B}_{\Phi}$ along $i r'_t$, as the path-integral article establishes.
- A state geometry for the which-path degree of freedom. The which-path state is an element $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ of $\mathbb{B}_{\Psi}$; visibility and predictability are its equatorial and polar components; and the duality bound $V^2 + P^2 \le 1$ is exactly the unit-weight-slice-of-the-cone condition of the Bloch-ball article, with equality on the zero-divisor cone.
- Measurement and dephasing as algebraic operations. The projective two-sided operator and the dephasing channel are the same operations the framework uses elsewhere; the double slit is an application, not a new mechanism.
- The sector chain, restated. A material-sector quantity (the action along a route in $\mathbb{B}_{\Phi}$) is converted, through the central complex structure, into a central phase, and the state it produces, $\tilde{Ϛ}_{\Psi} = \tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$, lies in the informational sector $\mathbb{B}_{\Psi}$.

**What is interpretation.**

- The interpretation of the fringes as the projection of a rotating equatorial Bloch vector, and the interpretation of the arrangement as a conversion from the material to the informational sector, are structural and geometric interpretations. The algebra is consistent with them; it does not require them, and the standard amplitude language states the same results without them.

**What remains open.**

- The action, the measure, and the space of paths. The algebra supplies the phase and its imaginary unit; it does not supply $S$, $\mathcal{D}x$, or the (infinite-dimensional) domain of integration. This is the path-integral article's gap, unchanged.
- The preferred direction and the selected outcome. The framework represents the effect of a which-path coupling, not the coupling; and it yields the mixture, not the realised record. These are the decoherence article's and the measurement-problem article's gaps, unchanged.
- Empirical content. For a two-path system the framework reproduces the standard predictions exactly. It supplies no deviation here.

## Open Questions

1. The measure and the action. Can the algebra supply a distinguished measure or action for the paths, or is the double-slit pattern irreducibly an analytic construction laid on biquaternion-valued fibres? (Inherited from *The Path Integral in Biquaternionic Form*.)

2. The which-path coupling. The dephasing channel is the consequence of a system–environment coupling that the framework does not contain. Can a biquaternion field equation produce the coupling, and with it the pointer direction $\vec{u}$? (*Decoherence as Idempotent Projection* leaves this open.)

3. Spin-dependent routes from first principles. The spin-dependent fringe formula above is standard once the route spinors differ. Does the framework produce the spin-path coupling of its own accord — for instance through a non-central phase generated by a spinor field equation — or must the route spinors be put in by hand? (Compare *The Path Integral in Biquaternionic Form*, open question 2.)

4. Does the cone interpretation add content? The identity $V^2 + P^2 = 1 - 4\,\mathrm{Sc}(\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural})$ identifies the duality bound with the biquaternion-norm cone. Is that identification merely a restatement, or does the cone's Lorentzian geometry constrain interference in ways the standard inequality does not?

5. More than two paths. The which-path state of a two-slit experiment is a qubit, and its state space is the Bloch ball. A three-slit experiment is a three-state system, whose framework state space would require the tensor or module extension that *Quantum Physics in Biquaternionic Form* leaves open. Does the cone picture survive, and in what dimension?

6. The local complex structure. The series makes the complex structure local through $c = 1/\sqrt{\epsilon\mu}$, hence a medium-dependent wavelength $\lambda = c/f_{\mathrm{frq}}$; but the $i$ of the phase is a global central element. The relation between the local frame and the global phase is unresolved here, as in the Schrödinger and path-integral articles.

7. Empirical content. As everywhere in the framework, the unresolved question is whether any of this yields a prediction distinguishing it from standard quantum physics. The double slit, on the evidence of this article, does not.

## Summary

The double-slit experiment in biquaternionic form is the statement that two route amplitudes, each a **central** complex phase $a_j \exp(i\theta_{\mathrm{act},j})$, add, and that the intensity is their squared modulus:

$$
\boxed{\;I = a_1^2 + a_2^2 + 2a_1a_2\cos\delta, \qquad \delta =\frac{2\pi S_1 - S_2}{h}\;}.
$$

A common phase shift is unobservable, so only the relative phase $\delta$ — a central element whose exponent lies in $\mathbb{B}_{\Phi}$ along $i r'_t$ — is read off. The standard geometry (nodes where $d\sin\theta = (m+\tfrac12)\lambda$, spacing $\lambda D/d$) is unchanged and is an input, not an output, of the algebra.

The which-path degree of freedom is a qubit with state $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi}) \in \mathbb{B}_{\Psi}$. Its equatorial component is the coherence, and its length is the fringe **visibility** $V = |\vec s_{\Psi,\perp}| = 2|\rho_{12}|$; its polar component is the path **predictability** $P = |s_\parallel| = |\rho_{11}-\rho_{22}|$. They satisfy

$$
V^2 + P^2 = |\vec s_{\Psi}|^2 = 1 - 4\,\mathrm{Sc}\bigl(\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}\bigr) \le 1,
$$

with equality if and only if $\tilde{Ϛ}_{\Psi}$ is pure — that is, if and only if the which-path state lies on the zero-divisor cone of $\mathbb{B}_{\Psi}$. Partial fringe contrast and an interior (mixed) which-path state are the same fact. The normalised intensity is the equatorial component, $I/(|A_1|^2+|A_2|^2) = 1 + r_1$.

A which-path measurement, whether selective (projective) or non-selective (full dephasing along the path axis), annihilates the equatorial component and the fringes; partial dephasing scales the visibility by $1-p$. The preferred direction and the realised outcome are not supplied by the algebra.

The **spin-summed** two-slit intensity is **root-independent** for a beam with a common spin state: replacing the central $i$ by a fixed non-central root leaves it unchanged. Read without spin analysis, the double slit therefore does not witness the centrality of the phase; that centrality is required by the complex structure of the state module and by the unitarity of the state-vector equation, not by this pattern. The difference between the roots reappears under spin analysis in a basis not aligned with $\vec{u}$, and the total intensity differs when the two routes carry different spinors — when it acquires a spin overlap $\langle s_1,s_2\rangle_{*}$ that reduces the visibility (the spin-dependent double slit). The scalar case is the parallel-spinor case.

The algebra supplies the phase's imaginary unit, the sector of its exponent, a state geometry for the which-path qubit, and algebraic accounts of measurement and dephasing. It does not supply the action, the measure, the space of paths, the preferred direction, or the selection of an outcome; and it makes no prediction here that standard quantum physics does not.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, central, $i^2 = -e_t$ |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre; home of the path phase |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $K_j = a_j \exp(i\theta_{\mathrm{pha},j}) e_t$ | Route amplitude through slit $j$; central |
| $\theta_{\mathrm{pha},j} =\frac{2\pi S_{j}}{h}$, $\delta = \theta_{\mathrm{pha},1} - \theta_{\mathrm{pha},2}$ | Route phase; relative phase |
| $I = a_1^2 + a_2^2 + 2a_1a_2\cos\delta$ | Two-path intensity |
| $d, D, \lambda, 2\pi\nu_{\Phi} = 2\pi/\lambda$ | Slit separation, screen distance, wavelength, wavenumber |
| $\vec{u}$ | Unit pure real quaternion; path (pointer) axis |
| $\tilde\Pi_{\mathrm{id},1,2}(\vec{u}) = \tfrac12(e_t \pm i\vec{u})$ | Which-path idempotents |
| $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ | Which-path state |
| $s_\parallel = \vec{u}\cdot\vec s_{\Psi}$, $\vec s_{\Psi,\perp}$ | Polar (predictability) and equatorial (coherence) parts |
| $V = |\vec s_{\Psi,\perp}| = 2|\rho_{12}|$ | Fringe visibility |
| $P = |s_\parallel| = |\rho_{11}-\rho_{22}|$ | Path predictability |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm; $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14(1-|\vec s_{\Psi}|^2)e_t$ |
| $V^2 + P^2 = |\vec s_{\Psi}|^2 \le 1$ | Visibility–predictability (duality) bound = cone condition |
| $\tilde{Ξ} = \tilde{Ξ}_{1} + \tilde{Ξ}_{2} \in \mathbb{B}\tilde\Pi_{\mathrm{id}} \cong \mathbb{C}^2$ | Spinor-valued two-route amplitude |
| $s$, $2\,\mathrm{Sc}(s^\dagger s)=1$ | Normalised spinor; the phase of the amplitude |
| $\langle s_1,s_2\rangle_{*} = 2\,\mathrm{Sc}(s_1^\dagger s_2)$ | Module inner product; spin overlap |
| $\exp(\frac{2\pi \vec u\,S}{h})$ | Non-central phase; a spin rotation |
| $2\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*})$ | Born weight at normalisation |
| $i\,\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$ | The scalar imaginary exchanges the sectors |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- [Introduction to the Biquaternion Universe](../../../articles_physics/introduction-to-the-biquaternion-universe.html) — the algebra, its two sectors, and the local complex structure.
- [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html) — the anti-Hermitian sector and the four-vectors.
- [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html) — the Hermitian sector, its idempotents, and the pairing formula.
- [Quantum Physics in Biquaternionic Form](../../../articles_physics/states-observables-and-the-born-weight.html) — states, observables, the Born rule, and the measurement update.
- [The Schrödinger Equation in Biquaternionic Form](../../../articles_physics/the-schrodinger-equation-in-biquaternionic-form.html) — the wave function as a spinor in a Peirce carrier, a minimal left ideal here, and the central imaginary as the complex structure.
- [The Path Integral in Biquaternionic Form](../../../articles_physics/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html) — the phase $\exp(i\theta_{\mathrm{act}})$ as a central $*$-unitary, its exponent in $\mathbb{B}_{\Phi}$, and the measure/paths gap.
- [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html) — the state space as a slice of the biquaternion-norm cone.
- [Decoherence as Idempotent Projection](../../../articles_physics/decoherence-as-idempotent-projection.html) — the dephasing channel and the destruction of coherence.
- [The Measurement Problem in Algebraic Form](../../../articles_physics/decoherence-as-idempotent-projection.html) — the mixture versus the realised outcome.
- [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html) — the pairing formula and its comparison with the standard postulate.
- [Angular Momentum and Spin in Biquaternionic Form](../../../articles_physics/addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form.html) — the spin degree of freedom used in the spinor-valued routes.
- [The Feynman Propagator in Biquaternionic Form](../../../articles_physics/the-feynman-propagator-in-biquaternionic-form.html) — the $i\epsilon$ direction shared with the phase exponent.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](../../../articles_physics/interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html) — the transfer $\mathbb{B}_{\Phi} \to \mathbb{B}_{H}$ that turns the phase into a decaying weight.
