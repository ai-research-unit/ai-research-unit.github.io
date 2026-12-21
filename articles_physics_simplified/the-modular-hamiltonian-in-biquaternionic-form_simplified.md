# __The Modular Hamiltonian in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-modular-hamiltonian-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The modular Hamiltonian $\tilde H_{\Psi,\mathrm{modular}}:=-\log\mathcal{M}_{\mathrm{mod}}$ (with $\mathcal{M}_{\mathrm{mod}}$ the modular operator) is the operator whose Hamiltonian evolution *is* the modular flow, and the KMS state is its unit-temperature Gibbs state: in the biquaternion algebra it is $\tilde H_{\Psi,\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ (with $\tilde{Ϛ}_{\Psi}$ the density), differing from the physical $\beta\tilde H_{\Psi,\mathrm{ham}}$ by the additive scalar $\log Z$ (with $Z$ the partition function), and it is local only in the exceptional geometric cases — the wedge, where it is $2\pi G_1=2\pi i\vec e_x$ — while generically it is nonlocal.

## The Load-Bearing Ideas

### 1. Definition, from the modular operator, with the sign fixed

Let $M$ be a von Neumann algebra with cyclic and separating vector $\Omega$ ($\Omega$ cyclic: $M\Omega$ dense; separating: $A\Omega=0$ forces $A=0$), and $S=J\mathcal{M}_{\mathrm{mod}}^{1/2}$ the polar decomposition of the Tomita operator, so $\mathcal{M}_{\mathrm{mod}}=S^{*}S$ is self-adjoint and $\ge0$. Then

$$
\tilde H_{\Psi,\mathrm{modular}}:=-\log\mathcal{M}_{\mathrm{mod}},\qquad \mathcal{M}_{\mathrm{mod}}=\exp(-\tilde H_{\Psi,\mathrm{modular}}),
$$

defined by the spectral theorem on the positive operator, self-adjoint, and the generator in the precise sense

$$
\mathcal{M}_{\mathrm{mod}}^{ir'_t}=\exp(-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}}),\qquad \sigma_{r'_t}(\tilde Q_3)=\exp(-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}})\tilde Q_3\exp(i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}}),\qquad \frac{d}{dr'_t}\sigma_{r'_t}(\tilde Q_3)\Big|_{r'_t=0}=-i[\tilde H_{\Psi,\mathrm{modular}},\tilde Q_3],
$$

with $\theta_{\mathrm{evo}}:=r'_t$ the elapsed coordinate time, real, so the generator is Hermitian with real spectrum. The flow is trivial, $\sigma_{r'_t}=\mathrm{id}$, exactly when $\mathcal{M}_{\mathrm{mod}}=1$, i.e. when $\tilde H_{\Psi,\mathrm{modular}}$ is central — in the model, the tracial state.

The sign convention is a convention, and the two choices are inequivalent. This article holds $\mathcal{M}_{\mathrm{mod}}=\exp(-\tilde H_{\Psi,\mathrm{modular}})$; the opposite choice, $\mathcal{M}_{\mathrm{mod}}=\exp(+\tilde H_{\Psi,\mathrm{modular}})$ with $\mathcal{M}_{\mathrm{mod}}^{ir'_t}=\exp(+i\theta_{\mathrm{mod}}\tilde H_{\Psi,\mathrm{modular}})$, is the same equation with $\tilde H_{\Psi,\mathrm{modular}}\mapsto-\tilde H_{\Psi,\mathrm{modular}}$ — not a relabelling, because Takesaki–Winnink says the faithful normal state satisfies KMS with respect to $\sigma_{-r'_t}$, not $\sigma_{r'_t}$, so reversing the sign reverses the flow and exchanges the two. And a formula writing $\mathcal{M}_{\mathrm{mod}}^{ir'_t}=\exp(+i\theta_{\mathrm{mod}}\tilde H_{\Psi,\mathrm{modular}})$ together with $\tilde H_{\Psi,\mathrm{modular}}=-\log\mathcal{M}_{\mathrm{mod}}$ is internally inconsistent — it gives $\mathcal{M}_{\mathrm{mod}}^{ir'_t}=\mathcal{M}_{\mathrm{mod}}^{-ir'_t}$; the sign is fixed once and held.

### 2. The hypotheses are inherited, not assumed afresh — and positivity is spectral faithfulness

Cyclic and separating is inherited from the construction of $\mathcal{M}_{\mathrm{mod}}$; without both, the polar decomposition — hence $\mathcal{M}_{\mathrm{mod}}$, hence $\tilde H_{\Psi,\mathrm{modular}}$ — does not exist. In the GNS representation this is equivalent to the state being faithful.

Positivity is the same hypothesis read spectrally: $\mathcal{M}_{\mathrm{mod}}=S^{*}S\ge0$ is automatic, but $-\log\mathcal{M}_{\mathrm{mod}}$ exists only if

$$
\mathcal{M}_{\mathrm{mod}}>0\quad\Longleftrightarrow\quad\ker\mathcal{M}_{\mathrm{mod}}=\{0\},
$$

and $\ker\mathcal{M}_{\mathrm{mod}}=\ker S$, so a non-faithful state gives $\mathcal{M}_{\mathrm{mod}}$ a zero eigenvalue at which the logarithm diverges. This is not a technicality. Because $\mathcal{M}_{\mathrm{mod}}>0$, the spectral theorem gives a self-adjoint $\log\mathcal{M}_{\mathrm{mod}}$, the group $\exp(-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}})=\mathcal{M}_{\mathrm{mod}}^{ir'_t}$ is $*$-unitary for all real $r'_t$, and $\sigma_{r'_t}$ is a one-parameter group of $*$-automorphisms.

### 3. The state is Gibbs with respect to the modular Hamiltonian, at unit temperature

In the finite-dimensional model, with $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ positive definite and $2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1$ (twice the scalar part),

$$
\omega(\tilde Q_3)=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}),\qquad \tilde{Ϛ}_{\Psi}=\exp(-\tilde H_{\Psi,\mathrm{modular}}),\qquad \tilde H_{\Psi,\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi},
$$

so the given state is the Gibbs state of $\tilde H_{\Psi,\mathrm{modular}}$ at unit temperature. The physical Hamiltonian comes back by rescaling: for a Gibbs state at inverse temperature $\beta$,

$$
\tilde H_{\Psi,\mathrm{modular}}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t,\qquad Z=2\,\mathrm{Sc}\bigl(\exp(-\beta H)\bigr),
$$

so the modular Hamiltonian is not the physical Hamiltonian: it is the operator whose unit-temperature Gibbs state is the given state, and the normalisation $\log Z$ — hence the free energy $F=-\beta^{-1}\log Z$ — sits in its scalar part.

### 4. The Cartan amplitude is the modular square root

A faithful state has trivial Cartan pairing, $\tilde{Ϛ}_{\Psi}=\tilde{Ϛ}_{\Psi}e_t$ with amplitude $\tilde{Ϛ}_{\Psi}$ and phase $e_t$; the amplitude carrying the modular information is its square root:

$$
\tilde{Ϛ}_{\Psi}=\tilde Q_{\mathrm n}^{2},\qquad \tilde Q_{\mathrm n}=\tilde{Ϛ}_{\Psi}^{1/2}>0,\qquad \langle\tilde Q_{\mathrm n},\tilde Q_{\mathrm n}\rangle_{*}=\tfrac12,
$$

then $\tilde H_{\Psi,\mathrm{modular}}=-2\log\tilde Q_{\mathrm n}$ exactly, with no additive constant; for an unnormalised $\tilde Q_H$ one has $\tilde H_{\Psi,\mathrm{modular}}=-2\log\tilde Q_H+\log(2\langle\tilde Q_H,\tilde Q_H\rangle_{*})e_t$. The eigenvalues are $-\log\eta_{\pm}$ for state eigenvalues $\eta_{\pm}$ — the amplitude's eigenvalues are the square roots of the Boltzmann weights, the modular Hamiltonian's their logarithms, the factor $2$ being the exponent in $\tilde{Ϛ}_{\Psi}=\tilde Q_{\mathrm n}^{2}$. The flow is generated by the amplitude alone, $\mathcal{M}_{\mathrm{mod}}^{ir'_t}=\tilde Q_{\mathrm n}^{2ir'_t}$, the state having no Cartan phase. The reading needs $\tilde{Ϛ}_{\Psi}>0$: at a pure state $\eta_{-}=0$, $\tilde Q_{\mathrm n}$ is rank one and not invertible, $\log\tilde Q_{\mathrm n}$ diverges, and $\tilde H_{\Psi,\mathrm{modular}}$ does not exist — the amplitude is still defined, its logarithm is not. The modular conjugation is anti-unitary and is not the Cartan phase; the two must not be identified.

### 5. The spectral form, and the divergence at unfaithfulness

With a faithful state in Bloch form $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi}\cdot\mathbf{e})$, $\lvert\vec s_{\Psi}\rvert<1$, $\eta_{\pm}=\tfrac12(1\pm\lvert\vec s_{\Psi}\rvert)>0$ and $\vec u_s=\vec s_{\Psi}/\lvert\vec s_{\Psi}\rvert$:

$$
\tilde H_{\Psi,\mathrm{modular}}=a_0e_t+i\vec a\cdot\mathbf{e},\qquad a_0=-\tfrac12\log\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=-\tfrac12\log\Bigl(\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})\Bigr),\qquad \vec a=-\tfrac12\log\frac{\eta_{+}}{\eta_{-}}\vec u_s,
$$

a real scalar part fixed by the state's determinant and an imaginary vector part along the Bloch vector whose magnitude is the logarithm of the eigenvalue ratio. Two limits: the tracial state $\vec s_{\Psi}=0$ gives $\eta_{+}=\eta_{-}$ and

$$
\tilde H_{\Psi,\mathrm{modular}}=(\log 2)e_t,\qquad \mathcal{M}_{\mathrm{mod}}=1,\qquad \sigma_{r'_t}=\mathrm{id},
$$

the trivial flow; a pure state $\lvert\vec s_{\Psi}\rvert\to1$ gives $\eta_{-}\to0$, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}\to0$ and $\lvert\vec a\rvert\to\infty$ — the divergence is the positivity hypothesis appearing in the formula. The spectrum of $\mathcal{M}_{\mathrm{mod}}$ on the algebra is the ratios of state eigenvalues,

$$
\operatorname{spec}\mathcal{M}_{\mathrm{mod}}=\Bigl\{1,\ \frac{\eta_{+}}{\eta_{-}},\ \frac{\eta_{-}}{\eta_{+}}\Bigr\},
$$

all strictly positive — the concrete form of $\mathcal{M}_{\mathrm{mod}}>0$.

### 6. The constructed operator is the generating operator, and the numbers that show it

The two displays are equal, not analogous: from $\tilde{Ϛ}_{\Psi}=\exp(-\tilde H_{\Psi,\mathrm{modular}})$ one gets $\mathcal{M}_{\mathrm{mod}}^{ir'_t}(\tilde Q_3)=\exp(-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}})\tilde Q_3\exp(i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{modular}})$, and differentiating at $r'_t=0$ gives $-i\tilde H_{\Psi,\mathrm{modular}}\tilde Q_3+i\tilde Q_3\tilde H_{\Psi,\mathrm{modular}}=-i[\tilde H_{\Psi,\mathrm{modular}},\tilde Q_3]$ — a recomputation, not a quotation.

Recomputed symbolically and numerically with $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$, on the generic faithful state $\vec s_{\Psi}=(\tfrac{3}{10},\tfrac{2}{5},-\tfrac15)$, $\lvert\vec s_{\Psi}\rvert^{2}=\tfrac{29}{100}$, $\eta_{\pm}=\tfrac12\pm\frac{\sqrt{29}}{20}$:

| Check | Result |
|---|---|
| $\mathcal{M}_{\mathrm{mod}}$ eigenvalues $\eta_{+}/\eta_{-}$, $\eta_{-}/\eta_{+}$ | $3.333849$, $0.299954$, both $>0$ |
| $\tilde H_{\Psi,\mathrm{modular}}$ Hermitian, components real | $a_0=0.864392$, $\vec a=(-0.335401,-0.447202,0.223601)$ |
| $a_0=-\tfrac12\log\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$, $\vec a=-\tfrac12\log(\eta_{+}/\eta_{-})\vec u_s$ | agreement to $10^{-15}$ |
| Flow equality on 12 random $(\tilde Q_3,r'_t)$ | max error $0$ |
| Generator identity, central difference $h=10^{-6}$ | max error $2.4\times10^{-13}$ |
| $2\,\mathrm{Sc}(\exp(-\tilde H_{\Psi,\mathrm{modular}}))=1$ | $1.0$ to $10^{-39}$ |

The second, physical state is the single-mode thermal state $\tilde H_{\Psi,\mathrm{ham}}=\omega\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ at the mode's own axis, $\omega=0.9$, $\beta=1.2$, with

$$
\tilde H_{\Psi,\mathrm{modular}}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t,\qquad Z=1+\exp(-\beta\omega)=1.339596,\qquad \log Z=0.292368,
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

and on independent data $h_t=0.7$, $\vec h_{\Psi}=(0.3,-0.5,0.8)$, $\beta=1.2$ the same identity was checked with $Z=2\exp(-\beta h_t)\cosh(\beta\lvert\vec h_{\Psi}\rvert)=1.547753$, the difference vanishing to $4\times10^{-39}$.

The failure when positivity is dropped: with $\tilde{Ϛ}_{\Psi}=\mathrm{diag}(1,0)$, $\Omega=e_t$ is not separating — a nonzero $\tilde Q_3$ has $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}\tilde Q_3)=0$, hence $\tilde Q_3\Omega=0$ — the Tomita rule is not single-valued, $\mathcal{M}_{\mathrm{mod}}$ has a kernel, $-\log\mathcal{M}_{\mathrm{mod}}$ diverges along that direction, and no modular Hamiltonian exists; the GNS inner product is degenerate and the closed form is not even available.

### 7. The Gibbs form is a scalar extraction

The needed identity is the reduction of the Hermitian form on the sector, $2\langle\tilde H_{\Psi,1},\tilde H_{\Psi,2}\rangle_{*}=2\,\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2}^{*})=2\,\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2})$ (the second equality because $\tilde H_{\Psi,2}^{*}=\tilde H_{\Psi,2}$ in $\mathbb{B}_{\Psi}$). Since $\tilde H_{\Psi,\mathrm{modular}}\in\mathbb{B}_{\Psi}$, so is $\exp(-\tilde H_{\Psi,\mathrm{modular}})=\tilde{Ϛ}_{\Psi}$, with $2\,\mathrm{Sc}(\exp(-\tilde H_{\Psi,\mathrm{modular}}))=1$; hence

$$
\omega(\tilde Q_3)=\frac{2\,\mathrm{Sc}(\exp(-\tilde H_{\Psi,\mathrm{modular}})\tilde Q_3)}{2\,\mathrm{Sc}(\exp(-\tilde H_{\Psi,\mathrm{modular}}))}=2\,\mathrm{Sc}\bigl(\exp(-\tilde H_{\Psi,\mathrm{modular}})\tilde Q_3\bigr):
$$

no diagonalisation, only the doubled scalar part of a biquaternion product. The physical Gibbs form follows by the shift, with $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_{\Psi}$,

$$
Z=2\,\mathrm{Sc}(\exp(-\beta H))=2\exp(-\beta h_t)\cosh(\beta\lvert\vec h_{\Psi}\rvert),\qquad \mathrm{Sc}(\tilde H_{\Psi,\mathrm{modular}})=\beta h_t+\log Z,\qquad \vec a=\beta\vec h_{\Psi},
$$

the scalar part carrying $\log Z=-\beta F$ and the imaginary vector part the thermal polarization. One feature separates from the modular Hamiltonian: the doubled scalar part keeps only the scalar part of $\exp(-\beta H)$ and discards the coherence; the modular Hamiltonian does not — both parts are needed, the scalar for normalisation and the vector $\vec a=\beta\vec h_{\Psi}$ to generate the flow, the partition function blind to the thermal polarization, the modular flow what moves it.

### 8. Locality: nonlocal generically, geometric in the exceptions

The question has no content in $\mathbb{B}\cong M_2(\mathbb{C})$ — no spacetime, no region, no support — and becomes meaningful only when the algebra is attached to regions, $V\mapsto\mathcal{A}(V)$, as in QFT, asking about $\tilde H_{\Psi,\mathrm{modular},V}$ of the vacuum restricted to $V$.

Generic answer: nonlocal. For a general region the vacuum modular Hamiltonian is not local — not expressible as $\int_V f(x)\mathcal{O}(x)\,d^{3}r$ for a local operator $\mathcal{O}$ and weight $f$ (for a free field it contains bilocal terms, and the obstruction to removing them is physical, not technical) — and, invariantly, the modular flow does not map $\mathcal{A}(V)$ to itself, so an operator localised in $V$ is spread outside it. The nonlocality is why the theory is not a tool for computing a local energy: the content is generally as complicated as the state's entanglement across the boundary.

The exceptions are known: Bisognano–Wichmann for wedges and half-spaces, where $\mathcal{M}_{\mathrm{mod}}=\exp(-2\pi G)$ with $G$ the wedge-preserving boost generator, so the modular flow is the boost by rapidity $2\pi s$ and $\tilde H_{\Psi,\mathrm{modular},V}=2\pi G$; the conformal (Hislop–Longo) extension for balls, a combination of dilation and special conformal transformation — which the framework cannot house, because the special conformal generators are not elements of $\mathbb{B}$, only the Lorentz generators $\vec e_{\imath}$, $B_{\mathrm{boost},k}=i\vec e_{\imath}$ and the non-invertible dilation being so; and intervals in two dimensions, an integral of the stress tensor against a weight vanishing at the endpoints. So $\tilde H_{\Psi,\mathrm{modular}}$ is local exactly when the modular flow is geometric.

### 9. The wedge in biquaternion form, and the commutator warning

The boost flow of the right Rindler wedge is generated by the Hermitian element

$$
G_1=i\vec e_x\in\mathbb{B}_{\Psi},\qquad G_1^{2}=e_t,\qquad G_1^{\dagger}=G_1,
$$

with rotor $\tilde U_{\Psi,\mathrm{b}}(\theta_{\mathrm{rap}})=\exp(\tfrac{\theta_{\mathrm{rap}}}{2}G_1)=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec e_x$ ($\theta_{\mathrm{rap}}$ the rapidity) acting on the material sector by conjugation, $\tilde R_{\Phi}\mapsto\tilde U_{\Psi,\mathrm{b}}\tilde R_{\Phi}\tilde U_{\Psi,\mathrm{b}}$. Since Bisognano–Wichmann gives $\mathcal{M}_{\mathrm{mod}}=\exp(-2\pi G_1)$,

$$
\tilde H_{\Psi,\mathrm{modular},W}=2\pi G_1=2\pi i\vec e_x,
$$

and the two wedges have opposite orientation: the generator whose flow is future-directed on the right is past-directed on the left, so $\tilde H_{\Psi,\mathrm{modular},L}=-\tilde H_{\Psi,\mathrm{modular},R}$ and "the wedge modular Hamiltonian" is wedge-dependent, while the norm entering the temperature is the same.

Three checks, recomputed symbolically: the rotor is the boost, $r'_t\mapsto r'_t\cosh\theta_{\mathrm{rap}}-r_x\sinh\theta_{\mathrm{rap}}$, $r_x\mapsto r_x\cosh\theta_{\mathrm{rap}}-r'_t\sinh\theta_{\mathrm{rap}}$, with $\langle\tilde U_{\Psi,\mathrm{b}}\tilde R_{\Phi}\tilde U_{\Psi,\mathrm{b}}\rangle_{\natural}=\langle\tilde R_{\Phi}\rangle_{\natural}$; the generator is $G_1$ through the anticommutator, $\frac{d}{d\theta_{\mathrm{rap}}}(\cdot)|_{0}=\tfrac12\{G_1,\tilde R_{\Phi}\}$, whose exponentiation reproduces the rotor action with $\delta_{G_1}=\tfrac12\{G_1,\cdot\}$; and the commutator $[G_1,\tilde R_{\Phi}]$ is *not* the boost — it vanishes on the boost plane $r_y=r_z=0$ and in general generates a rotation in the orthogonal plane,

$$
[G_1,\tilde R_{\Phi}]=(0,0,-2ir_z,2ir_y).
$$

So the action here is two-sided, not an inner commutator: writing $\tilde H_{\Psi,\mathrm{modular},W}=2\pi G_1$ identifies the algebra element, and the flow it generates on $\mathbb{B}_{\Phi}$ is the rotor conjugation — a reader who generates it by $-i[\tilde H_{\Psi,\mathrm{modular},W},\cdot]$ obtains a rotation about $\vec e_x$, not the boost.

Why the wedge differs structurally: the wedge algebra is type III and its modular flow outer — no algebra element implements it, no trace, hence no density matrix, exists — while $\mathbb{B}$ is type I$_2$, semifinite, its flow inner by $\tilde{Ϛ}_{\Psi}^{ir'_t}$, which is why $-\log\tilde{Ϛ}_{\Psi}$ generates by a commutator there. Both statements "$\tilde H_{\Psi,\mathrm{modular}}\in\mathbb{B}_{\Psi}$" and "it generates the flow" hold in both cases, but the mechanisms differ: inner commutator in the finite-dimensional model, geometric outer flow in the wedge — exactly the parent's type gap.

## What the Article Does Not Claim

- It does not claim a sign freedom: the convention is fixed because the opposite one reverses which flow is KMS, and the mixed formula is internally inconsistent.
- It does not claim the modular Hamiltonian is the physical Hamiltonian: it differs by the additive scalar $\log Z$, which carries the free energy.
- It does not claim locality in general: the vacuum modular Hamiltonian of a general region is nonlocal, its content as complicated as the state's entanglement across the boundary.
- It does not claim the ball case: the special conformal generators are not elements of $\mathbb{B}$, so the wedge is the only geometric modular Hamiltonian the algebra realises completely.
- It does not claim the finite-dimensional flow is the wedge flow: one is inner on a type I$_2$ factor, the other outer on a type III algebra.
- It derives no empirical consequence.

## Five-Sentence Summary

1. The modular Hamiltonian is $-\log\mathcal{M}_{\mathrm{mod}}$, defined by the spectral theorem on a strictly positive modular operator, and it generates the modular flow as Hamiltonian evolution.
2. Its hypotheses are inherited — cyclic and separating, equivalently faithfulness — with positivity the same condition read spectrally, a zero eigenvalue making the logarithm diverge.
3. The KMS state is its unit-temperature Gibbs state, and for a thermal state $\tilde H_{\Psi,\mathrm{modular}}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$; in $\mathbb{B}$ it is $-\log\tilde{Ϛ}_{\Psi}$, with $a_0=-\tfrac12\log\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$ and $\vec a=-\tfrac12\log(\eta_{+}/\eta_{-})\vec u_s$, verified to $10^{-15}$.
4. The Gibbs weight is a scalar extraction through the reduction formula, with $\mathrm{Sc}(\tilde H_{\Psi,\mathrm{modular}})=\beta h_t+\log Z$ and $\vec a=\beta\vec h_{\Psi}$, while the modular flow, not the partition function, carries the thermal polarization.
5. It is nonlocal for a generic region and local only where the flow is geometric — the wedge, $\tilde H_{\Psi,\mathrm{modular},W}=2\pi G_1$ with $G_1=i\vec e_x$ generated by an anticommutator, not a commutator, and the ball, which the algebra cannot express.

## One-Sentence Version

The modular Hamiltonian is minus the logarithm of the modular operator, is the operator whose unit-temperature Gibbs state is the given state, differs from the physical Hamiltonian by the additive $\log Z$, and is local only in the geometric wedge case $2\pi i\vec e_x$.

## What This Simplification Omits

- The introduction's framing and parentage, the full locality survey, and the summary, notation table and further reading.

Kept: the definition with the sign convention and its inconsistency warning; the inherited hypotheses and the spectral positivity condition; the Gibbs relation with the $\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$ shift; the Cartan-amplitude reading with its boundary; the spectral form and its two limits; the verification table with every number and the unfaithfulness failure; the reduction formula and the coherence remark; the locality answer with Bisognano–Wichmann, Hislop–Longo and the intervals; the wedge construction with its three checks and the commutator warning; and the established/gap ledger.
