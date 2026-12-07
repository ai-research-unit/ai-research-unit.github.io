# __Internal Summary of the Biquaternion Universe Gravity and Cosmology__

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Gravity and Cosmology*, the last section of the physics menu. Thirty-eight articles, counted from the anchors of `physics.md` at the time of writing, and about $206\,000$ words. One more sits in another category and is read here: `curved-spacetime-kms-and-modular-flow`. The canonical quantisation of the graviton, `canonical-quantization-of-the-biquaternion-graviton-field`, is demoted to `articles_internal/archives/` and is no longer in the menu. This file gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them.

**What the category does, and what it refuses to do.** It **carries** gravity: the algebra supplies a frame field, hence a metric, hence a spin connection, hence a Dirac operator on a curved background. It **transcribes** the linearised sector, the graviton's polarisation count and the black-hole thermodynamics. It **does not derive** the Einstein field equations, and it **does not produce an action**. Five of the thirty-eight articles are ledgers whose whole content is that separation: the field-equation article, the cosmology article, the quantum-gravity article, the horizon article and the action article. No article in the category is titled an agenda, and none should be read as one: the ledgers report what exists and name the object each gap needs.

**The discipline of the category, stated once.** Every item is classified three ways: *established* (proved inside the corpus), *carried* or *transcribed* (written in the letters, not derived from them), *open* (no construction exists). The gravitational article says it plainly: even the linearised sector has been carried and transcribed rather than derived.

**The nine menu subsections and what each settles.**

| Subsection | Articles | Settles |
|---|---|---|
| The Frame, the Metric and the Connection | 5 | curved spacetime, the Gram matrix as the only metric, the two-sided derivative and its star eigenvalue, the curved Dirac operator, torsion and contorsion |
| The Linearised Field, the Waves and the Exact Sub-class | 4 | linearised gravity, its Lagrangian, gravitational waves, the Kerr–Schild sub-class |
| The Newman–Penrose Formalism | 5 | the equivalence as a change of basis, the formalism in the letters, the twelve spin coefficients, the five Weyl scalars, the gap ledger |
| The Field Equations, the Action and the Quantisation | 7 | the Einstein equations and the non-linear gap, the exact action and its boundary term, extrinsic curvature, power counting, the variation in frame letters, curvature-first, quantum gravity |
| The Source: Matter Into the Frame | 6 | the variation that defines the source, the scalar, Maxwell and Dirac sectors, conservation, the Newtonian limit |
| Horizons and Their Thermodynamics | 2 | horizons without a global structure, black-hole thermodynamics |
| Cosmology | 2 | the carried metric and the missing source, FLRW in the frame route |
| External Constructions | 2 | space from quaternionic spinors, the biquaternion basis of a fibre bundle |
| Twistor Space as the Arena | 5 | the Weyl curvature hypothesis, twistor theory and biquaternions, the instanton monad, congruence twistors, the algebrodynamical programme |

**The one structural fact that makes the category possible.**

$$
\boxed{\;g_{{\imath}{\jmath}}(x)=\bigl\langle\tilde E_{\Phi,{\imath}}(x),\tilde E_{\Phi,{\jmath}}(x)\bigr\rangle_{\natural}\;}
$$

**The non-trivial claim.** A metric is a Gram matrix of a frame of four $\mathbb{B}_\Phi$ elements. So the algebra carries *any* Lorentzian metric, at the price of a frame field: the metric is not produced by the algebra, it is *encoded* in four algebra-valued functions. This is the precise sense in which the framework reaches gravity — as a kinematical carrier, not as a dynamical theory.

**The one-sentence version.** Any Lorentzian metric is carried as the Gram matrix of a frame of four elements, and nothing about that carrying is derived.

**The arithmetic of the reach.** The frame has sixteen components. The local $SU(2)$ is six-dimensional. The invariant form reads ten. So $16=10+6$, and the six are a representative kernel, not physics. Every counting statement downstream — the graviton's two polarisations, the five of the massive spin-two — is this decomposition applied once more.

**The former defect, closed.** An earlier version of this file recorded five articles of the cluster as absent from `physics.md`: *FLRW in the Frame Route*, *The Kerr–Schild Sub-class and the Vacuum Wave*, *Horizons Without a Global Structure*, *The Action Problem* and *The Curved Dirac Operator and Its Square*. All five are now listed, under their own titles `flrw-in-the-frame-route`, `the-kerr-schild-sub-class-and-the-vacuum-wave`, `horizons-without-a-global-structure`, `the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation` and `the-curved-dirac-operator-and-its-square`. The boundary is the menu's thirty-eight and the defect is closed.

## 1. The Kinematical Route

**The frame field and the metric.** Given $\tilde E_{\Phi,{\imath}}$ with $\langle\tilde E_{\Phi,{\imath}},\tilde E_{\Phi,{\jmath}}\rangle_{\natural}=g_{{\imath}{\jmath}}$, the covariant derivative on an algebra-valued field is **two-sided**:

$$
\boxed{\;D_{\imath}\tilde Q=\partial_{\imath}\tilde Q+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*}\;}
$$

with infinitesimal generator $\tfrac12(G\tilde Q+\tilde QG^{*})$, which is the anticommutator form for the boosts. The two-sided derivative is corpus content and not a flaw: the basis elements are acted on from both sides, and the natural commutator abbreviation $[G,\tilde Q]$ fails exactly on the boost generators. This was recomputed.

**The spinor takes the other derivative, and the difference is load-bearing.** A field that carries the left action, $\tilde\Xi\mapsto\tilde U\tilde\Xi$, differentiates one-sided:

$$
D_{\imath}\tilde\Xi=\partial_{\imath}\tilde\Xi+\vec\Gamma_{\imath}\tilde\Xi,
\qquad
\vec\Gamma_{\imath}\mapsto\tilde U\vec\Gamma_{\imath}\tilde U^{-1}-\bigl(\partial/\partial x_{\imath}\,\tilde U\bigr)\tilde U^{-1}.
$$

So one article carries two derivatives, and the reason is the representation and not a convention: a four-vector is acted on by rotor conjugation, a spinor by left multiplication. The quantum-gravity article reads the same distinction as its central obstruction — the representative connection of every other field theory in the corpus is one-sided, and the gravitational one is not, so the constraint algebra and the BRST complex built for the first do not transfer to the second.

**The curved Dirac operator obeys the Lichnerowicz identity inside the algebra:**

$$
\boxed{\;\bigl(\tilde F_{\imath} D_{\imath}\bigr)^{2}=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric}\;}
$$

$$
\tilde F_{\imath} D_{\imath}\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,\qquad \bigl(\tilde F_{\imath} D_{\imath}\bigr)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R ,
\qquad \tilde F_{\imath}=g_{{\imath}{\jmath}}\tilde E_{\Phi,{\jmath}} .
$$

**The non-trivial claim.** The identity $(\gamma\!\cdot\!D)^2=-\Box+\tfrac14R$ is normally a statement about matrices and a Clifford algebra. Here the square is taken in $\mathbb{B}$, the Laplacian is the Laplace–Beltrami operator of $g$, and the Ricci scalar enters with the same coefficient $\tfrac14$. The mass term $2\pi\nu_m$ is untouched by the curvature. The algebra therefore reproduces the *curvature coupling* of a Dirac field, which is what makes the frame route physically meaningful rather than formal. *The Curved Dirac Operator and Its Square* is the worked verification.

**Torsion and contorsion.**

$$
T_{\lambda{\imath}{\jmath}}=\Gamma_{\lambda{\imath}{\jmath}}-\Gamma_{\lambda{\jmath}{\imath}},\qquad
N_{\mathrm{cont},\lambda{\imath}{\jmath}}=\tfrac12\bigl(T_{\lambda{\imath}{\jmath}}-T_{{\imath}{\jmath}\lambda}+T_{{\jmath}\lambda{\imath}}\bigr),
$$

$$
\boxed{\;\nabla_{\imath} g_{{\jmath}\rho}=-\bigl(g_{{\jmath}\lambda}N_{\mathrm{cont},\lambda{\imath}\rho}+g_{\rho\lambda}N_{\mathrm{cont},\lambda{\imath}{\jmath}}\bigr)\;}
$$

**The non-trivial claim, and the qualifier that holds it together.** In the sector the corpus uses — $T=2N_{\mathrm{cont}}$, the Christoffel symbols the whole symmetric part of the connection — metric compatibility is *exactly* the demand that the contorsion be totally antisymmetric. That single condition cuts the twenty-four components to four. Outside the sector the two demands come apart: every torsion has exactly one metric-compatible connection, and that connection's contorsion carries a symmetric part whenever the torsion is not totally antisymmetric. Both statements are in the article, and a reader who quotes only the first will misreport the corpus. The Weitzenböck connection is the sharp test: exactly zero curvature, non-zero torsion, contorsion antisymmetric in the frame pair and not in the world pair.

**The Newman–Penrose tetrad is the idempotent structure.**

$$
\boxed{\;l=\sqrt2\,i\,\tilde\Pi_{\mathrm{id},1},\qquad n=\sqrt2\,i\,\tilde\Pi_{\mathrm{id},2},\qquad m=\sqrt2\,i\,x,\qquad \bar m=\sqrt2\,i\,y\;}
$$

$$
\tilde\Pi_{\mathrm{id},1}=\tfrac12(e_t+i\vec e_z),\quad \tilde\Pi_{\mathrm{id},2}=\tfrac12(e_t-i\vec e_z),\quad
\vec\Pi_{\mathrm{nil},1}=\tfrac12(i\vec e_x-\vec e_y),\quad \vec\Pi_{\mathrm{nil},2}=\tfrac12(i\vec e_x+\vec e_y).
$$

**The non-trivial claim, and it is the sharpest in the category.** The null tetrad of Newman–Penrose *is* the pair of minimal idempotents plus the pair of nilpotents:

$$
\langle l,n\rangle_{*}=(\sqrt2 i)^{2}\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},1}\bar{\tilde\Pi_{\mathrm{id}}}_2\bigr)=-2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},1}^{2}\bigr)=-1 .
$$

So null directions, the light cone, the vacuum of the quantum category and the tetrad of the classical one are one and the same object. The null and orthogonality relations $l\cdot l=n\cdot n=m\cdot m=0$, $l\cdot n=-1$, $m\cdot\bar m=+1$ are then faces of $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$ and $\vec\Pi_{\mathrm{nil}}^{2}=0$, not independent axioms. The spin coefficients are read off the same tetrad, and the Weyl scalars live in $\mathrm{sym}^{4}S$.

**The local-scale route, and the two readings the corpus leaves open.** The framework's own device is $r'_t=c\,t'$ with $c=1/\sqrt{\epsilon\mu}$. Differentiating it without dropping the differential of $c$ gives

$$
ds^{2}=-c^{2}dt'{}^{2}-2ct'\,dt'\,dc-t'{}^{2}(dc)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}
=-d{\bigl(ct'\bigr)}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2},
$$

which is **flat** — the pullback of the unit form along a diffeomorphism, with $\det g=-c^{2}$ and no curvature anywhere. Holding $c$ fixed in the differential instead, $d(ir'_t)=i\,c\,dt'$, gives

$$
g_{{\imath}{\jmath}}=\mathrm{diag}\bigl(-c^{2},1,1,1\bigr),\qquad
\mathrm{Ric}_{00}=u\Delta_\Phi u,\quad \mathrm{Ric}_{0i}=0,\quad
\mathrm{Ric}_{ij}=-\frac{\partial^{2}u/\partial x_i\partial x_j}{u},\qquad u=c,
$$

which is **genuinely curved**, with flat spatial slices, no shift and one free function.

**The non-trivial claim, and it is a negative one.** The corpus does not choose between the readings, and it does not need to, because the second reading's class is empty of vacuum geometry: Ricci-flatness forces $u$ affine in the spatial coordinates, and every such metric is flat. So the class contains no Weyl curvature, no gravitational waves and no black-hole exterior. The local scale factor is not the route to general relativity, and $c$ is not the metric: it is the Maxwell speed of a medium, and a dielectric's effective metric is a metric for light and not for free fall.

**Kerr–Schild: the one family where the algebra does more than supply a bilinear form.**

$$
g_{{\imath}{\jmath}}=\delta_{{\imath}{\jmath}}+2h\,\ell_{\imath}\ell_{\jmath},\qquad \sum_{\imath}\ell_{\imath}^{2}=0 .
$$

The class is the orbit of the flat form under a shear along a null direction. The shear's generator is the rank-one operator $N(X)=\tilde{\mathcal L}\langle X,\tilde{\mathcal L}\rangle_{\natural}$, and it is square-zero because the scalar $\langle X,\tilde{\mathcal L}\rangle_{\natural}$ is central and the norm $\langle\tilde{\mathcal L}\rangle_{\natural}$ vanishes. It is *not* left multiplication by $\tilde{\mathcal L}$, which is never nilpotent on $\mathbb{B}_{\Phi}$.

**The non-trivial claim.** Four properties of the class — affinity in $h$, unimodularity $\det g=\det\delta$, the sign-reversed closed-form inverse, and the null direction left fixed and therefore still null — are that one vanishing square read in four places. All four were checked numerically on random null directions to better than $10^{-9}$. The shear fixes the hyperplane orthogonal to $\tilde{\mathcal L}$ pointwise, which in the complexification is where the left and right null planes live; that is why the congruence passes into the curved metric unchanged. With a constant direction and a profile harmonic in the two transverse coordinates, the class is a **plane-fronted vacuum wave**. This is the object the local-scale route cannot carry: the corpus's only exact vacuum solution, and the algebra selects its shape. The profile is still inserted: the algebra supplies the ansatz, not the equation that would fix $h$.

**Two members without a block.** `the-gram-matrix-as-the-only-metric` states the boxed identity of the Introduction as a kinematics and counts what it reconciles — sixteen frame functions, six local rotor parameters, ten metric components — and `the-two-sided-derivative-and-the-star-eigenvalue` forces the derivative on both sides and reads the star eigenvalue as $-1$ on the rotations and $+1$ on the boosts. Both are the section's content stated at length, so they are named here rather than given a second block.

**Source.** `articles_physics/curved-spacetime-and-the-biquaternion-framework.md`, `articles_physics/torsion-contorsion-and-the-spin-connection-in-biquaternionic-form.md`, `articles_physics/the-newman-penrose-formalism-in-biquaternionic-form.md`, `articles_physics/the-kerr-schild-sub-class-and-the-vacuum-wave.md`.

## 2. The Linearised Sector

**The expansion and the representative freedom.**

$$
g_{{\imath}{\jmath}}=\eta_{{\imath}{\jmath}}+h_{{\imath}{\jmath}},\qquad
h_{{\imath}{\jmath}}\mapsto h_{{\imath}{\jmath}}-\partial_{\imath}\zeta_{\jmath}-\partial_{\jmath}\zeta_{\imath},
$$

$$
\bar h_{00}=h_{00}+\tfrac12h,\quad \bar h_{0k}=h_{0k},\quad \bar h_{k l}=h_{k l}-\tfrac12h\,\delta_{k l},\quad \bar h=-\bar h_{00}+\sum_{k\in\{x,y,z\}}\bar h_{kk}=-h .
$$

**The wave equation.**

$$
\boxed{\;\Box_\Phi\bar h_{{\imath}{\jmath}}=-\frac{16\pi G}{c^{4}}T_{{\imath}{\jmath}},\qquad\text{and in vacuum}\qquad \Box_\Phi\bar h_{{\imath}{\jmath}}=0\;}
$$

**The residual redundancy.**

$$
\bar h_{00}\mapsto\bar h_{00}-2\partial_0\zeta_0-D,\qquad \bar D_{\jmath}\mapsto\bar D_{\jmath}-\Box_\Phi\zeta_{\jmath},
\qquad \boxed{\;\Box_\Phi\zeta_{\jmath}=0\;}
$$

**The non-trivial claim.** The harmonic condition does not exhaust the representative freedom: it leaves four functions, one per coordinate direction, each satisfying the same wave equation. So the physical content is a *quotient*: two metrics are the same state when they differ by a harmonic vector. The count is $10\to6\to2$, and each arrow is justified — the first by the four harmonic conditions, the second by the four residual redundancy functions.

**What the count does and does not give.** The count is recomputed inside the framework, and the two surviving components are the transverse-traceless ones. What is *not* framework content is the reading of those components as helicities $\pm2$, the identification of the polarisation content as physics, and the coupling prefactors $8\pi G/c^{4}$ and $G/5c^{5}$. Those are transcribed standard theory, and the articles say so one by one.

**Waves on the frame.** The perturbation of the frame field is

$$
\bar{\delta\tilde E_{\Phi}}_{\imath}=\delta\tilde E_{\Phi,{\imath}}-\tfrac14h\,\varepsilon_{\imath},\qquad
h=2\bigl\langle\varepsilon_{\jmath},\delta\tilde E_{\Phi,{\jmath}}\bigr\rangle_{\natural},\qquad
\Box_\Phi\,\bar{\delta\tilde E_{\Phi}}_{\imath}=0 .
$$

**The non-trivial claim.** The wave equation holds for the *frame* perturbation, not only for the metric perturbation, and the trace part is subtracted in the same way. A gravitational wave is therefore a propagating congruence of frames. The graviton itself is not a material biquaternion: it is not an element of $\mathbb{B}_{\Phi}$, and the natural single-biquaternion packaging $\sum h_{{\imath}{\jmath}}\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural}$ collapses to the trace $h\,e_t$ and annihilates exactly the two amplitudes a graviton would carry.

**The graviton as a symmetric square.** The carrier is the symmetric square of the material vector, $V\odot V$, whose decomposition is $0\oplus2$: $6=1+5$, the trace the spin-zero singlet and the trace-free part the spin-two carrier, the trace being removed with the algebra's bilinear form. The massless representative removes three of the five. On that space the transverse-traceless projector

$$
P_{ij,k l}=\tfrac12\bigl(\Pi_{ik}\Pi_{jl}+\Pi_{il}\Pi_{jk}\bigr)-\tfrac12\Pi_{ij}\Pi_{k l}
$$

is idempotent, has trace two, kills the pure-representative and trace modes, and has a two-dimensional complement whose fixed points are the two polarisations. All of it was verified to machine precision. The canonical quantisation then gives the standard mode expansion, the bosonic commutators, the de Donder condition fixing with vector ghosts and BRST, and the Fierz–Pauli massive theory with five polarisations that shows the van Dam–Veltman–Zakharov discontinuity. The count is the framework's; the coupling to $T_{{\imath}{\jmath}}$, the equivalence principle and Newton's constant are not.

**One member without a block.** `the-lagrangian-and-linearised-gravity` writes the second variation of the Einstein–Hilbert action and the linearised Einstein tensor, and supplies the $10-4-4$ count of the section's polarisations; it is the section's arithmetic in full and adds no claim beyond it.

**Source.** `articles_physics/linearized-gravity-in-biquaternionic-form.md`, `articles_physics/gravitational-waves-in-biquaternionic-form.md`.

## 3. Black Holes

$$
\boxed{\;T=\frac{\kappa}{2\pi},\qquad S=\frac{A}{4G}\;}
$$

$$
dM=\frac{\kappa}{8\pi}dA+\Omega\,dJ+\Xi\,dϘ,\qquad
M=\frac{\kappa A}{4\pi}+2\Omega J+\Xi\,Ϙ,
$$

$$
T_{\mathrm H}=\frac{\kappa}{4\pi^{2}}=\frac{1}{16\pi^{2} M},\qquad
S=\frac{\pi A}{2}.
$$

The area law's quarter is the $1/(2\pi)$ of the quantum in the denominator, so in these units the
entropy is $\pi/2$ times the area and not $A/4$.


Here $Ϙ$ is the charge in the article's own notation — koppa, chosen so as not to collide with the biquaternion $Q$ — and $\Xi$ is its conjugate potential.

**The non-trivial claim.** The first law and the Smarr formula are *the same* equation: Smarr is the Euler relation for a mass homogeneous of degree one in $(A,J,Ϙ)$, with scaling weights $(2,2,1)$ — the weights the area, the angular momentum and the charge have under $g_{{\imath}{\jmath}}\to\lambda^{2}g_{{\imath}{\jmath}}$. The three central-difference combinations and the Smarr residual vanish to better than $10^{-12}$ in a thirty-digit computation. The area law is *forced* by the scaling: a volume law has weight three and no Euler relation would be consistent with it. The factor $\tfrac14$ in the entropy is the one thing no classical argument fixes; the corpus takes it from the Hawking article and does not derive it here.

**The horizon in three layers.** The pointwise layer is reachable: the null normal is a zero divisor, the expansion is a spin coefficient, $\theta=\rho+\bar\rho$, marginality is $\mathrm{Re}\,\rho=0$, and Raychaudhuri's equation holds — for the flat radial congruence $\theta=2/r$ and $d\theta/d\lambda=-2/r^{2}=-\theta^{2}/2$ exactly. The layer of loci and integrals is reachable once a frame is placed on a manifold: the horizon is writable as a locus, its area as a Gram-determinant integral, though the locus is not unique and is not a causal boundary. The global layer — the event horizon, causal structure, singularity theorems, the spin-structure obstruction — is not reachable at any effort, because it quantifies over curves and over the topology of a manifold rather than over one tangent space.

**Surface gravity and the thermal coefficients sit between the layers.** $\kappa$ needs a Killing field, and $T=\kappa/2\pi$, $S=A/4$ need a quantum of action. The framework hosts the surface and the area and transcribes the temperature and the entropy. That is the whole ledger of the horizon article: one and a half layers of three.

**The thermal circle, and the two widths.** On a Killing horizon the KMS condition has two widths, and they must not be conflated. The flow's width is $\beta_H=2\pi c/\kappa$, a single number. The observer's width is $\beta(x)=\beta_H\ell(x)$, the flow's width times the lapse, so $T(x)=T_H/\ell(x)$ — Tolman's law with the lapse in place of the light speed. The lapse vanishes at the horizon, so the observer's circle collapses and the observer's temperature diverges while the flow's width stays finite. The modular parameter is $s=r'_t/\beta_H$: one turn of the modular flow is one turn of the thermal circle, and the KMS periodicity $\sigma_{s+1}=\sigma_s$ is the compactness of the imaginary direction with circumference $\beta_H$. The Euclidean regularity period $8\pi GM/c^{3}$ equals $\beta_H$; with $r_s=1$ both are $4\pi=12.566\,370\,614$. This article is standard relativistic thermodynamics written in the corpus's letters, with no framework interpretation claimed, and it is the reason the quantum-gravity article can offer a horizon temperature without quantising a metric.

**Source.** `articles_physics/black-hole-thermodynamics-in-biquaternionic-form.md`, `articles_physics/hawking-radiation-in-biquaternionic-form.md`, `articles_physics/horizons-without-a-global-structure.md`, `articles_physics/curved-spacetime-kms-and-modular-flow.md`.

## 4. Cosmology

**The frame, written out.** With $\tilde E_{\Phi,0}=iN e_t$ and $\tilde E_{\Phi,i}=a\vec e_i$ the Gram matrix is

$$
\mathrm{diag}\bigl(-N^{2},a^{2},a^{2},a^{2}\bigr),
$$

and the three cross terms vanish with no condition on $N$ or $a$, because the algebra's form makes the time leg orthogonal to the spatial triple once. Checked at $N=1.7$, $a=2.3$: $\mathrm{diag}(-2.89,5.29,5.29,5.29)$. The lapse is pure representative; the scale factor is one free function.

**Constant-curvature slices cost nothing extra.** For $k=\pm1$ take $\gamma_{ij}=a^{2}\bar\gamma_{ij}$ with $\bar\gamma_{ij}=4\delta_{ij}/(1+kr^{2})^{2}$. The form is positive definite, so it has a Cholesky factor $L$ with $LL^{\mathsf T}=a^{2}\bar\gamma$, and the three frame legs are the columns of $L$. The reconstruction is exact, the three-scalar curvature is $6k/a^{2}$, the comoving expansion is $3\dot a/a$, and the shear vanishes. The construction fails only where the chart fails.

**The non-trivial claim, and the pair of negative results around it.** The frame route carries the FLRW metric for $k=0$ and for $k=\pm1$, with the scale factor free. The local-scale route of §1 carries *no expansion at all*: a time-dependent local $c$ gives an identically zero Riemann tensor — checked explicitly on $c(t)=2+\sin t$ — and a spatially varying $c$ curves the metric while leaving the slices flat. Two diagonal forms that look alike are therefore different objects: the frame route's function is a scale on the spatial triple, the local-scale route's is a scale on the time axis, and only the first is a cosmology.

**What is missing is not the metric but the dynamics, and then the source.** The cosmology article records the obstacles as a ledger, each with the object that would close it.

| Obstacle | Status | What would settle it |
|---|---|---|
| Constant-curvature spatial frame, $k=\pm1$ | **Closed** | Cholesky factor of $a^{2}\bar\gamma$; $6k/a^{2}$ verified |
| Friedmann equations | Known route, blocked on the Einstein equations | The action, restricted to the FLRW ansatz |
| Cosmological source in rank-two form | Carried by a frame; no dynamics | The single-element packaging collapses; a frame whose Gram matrix is $T$ carries the trace and the traceless part, and the perfect-fluid frame is written out. Missing: a matter action that fixes it |
| Thermodynamic densities and $p(\rho)$ | No route yet | A trace with a measure, or a $\mathbb{B}_{\Psi}$-valued field with an action |
| Cosmological constant | No route yet | An algebra-built $\Lambda$-term with its trace-shift status fixed |
| Two-sector cosmological coupling | No route yet, and a labelled speculation | An algebra-built coupling whose induced $T_{{\imath}{\jmath}}$ is independent of every existing fluid, or a no-go |

**The central finding, and it is structural rather than dynamical.** The framework's natural packaging of a rank-two source collapses to the trace: a perfect fluid goes to $(-\rho+3p)e_t$ and a radiation source to zero. The two functions $\rho$ and $p$ that close the Friedmann equations are therefore not carried *by that packaging* — the count $10>8$ forbids any single-element carrier — though a frame carries them, one informational time leg and three material space legs giving exactly $\mathrm{diag}(\rho,p,p,p)$. The framework's own thermodynamics is rank-two and bounded by $\log 2$ — the entropy of a two-state system — while a homogeneous cosmology needs extensive densities and an integral over a three-manifold. This is a mismatch of invariant structure, and it sits *before* the missing dynamics in the order of repair.

**Two overclaims the article refuses.** Dark energy and dark matter are not explained by the extra sector; and no scale factor, Hubble rate or equation of state is predicted. The two-sector structure survives pointwise on any background and has no coupling.

**Source.** `articles_physics/cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source.md`, `articles_physics/flrw-in-the-frame-route.md`.

## 5. The Newman–Penrose Formalism

**The four legs are zero divisors.** The primitive object of the formalism is a null vector; the primitive algebraic object of the framework is the zero divisor, and a nonzero element of $\mathbb{B}_{\Phi}$ is a zero divisor exactly when its four-vector is null. So the null tetrad is native rather than constructed:

$$
l = \frac{i}{\sqrt2}e_t - \frac{1}{\sqrt2}\vec e_z, \qquad
n = \frac{i}{\sqrt2}e_t + \frac{1}{\sqrt2}\vec e_z, \qquad
m = -\frac{1}{\sqrt2}\vec e_x - \frac{i}{\sqrt2}\vec e_y, \qquad
\bar m = -\frac{1}{\sqrt2}\vec e_x + \frac{i}{\sqrt2}\vec e_y .
$$

**The non-trivial claim.** Each leg is rank one, the four legs are $\sqrt2\,i$ times the matrix-unit basis, and the two real directions give the two primitive idempotents. The identification is exact at the frame level and nowhere else: the connection, the curvature and the dynamics are transcribed. The ledger article states the split once — the legs, the table, the pairing, the trace criterion, the sphere of idempotents, the dyad and the weights are native; the connection, the curvature and the global structure are not, in increasing order of severity.

**The three bijections.** Ten real Weyl components to five complex through $\mathrm{sym}^4 S$, with the rank of the map computed to be ten over $\mathbb{R}$; twenty-four real connection coefficients to twelve complex, twice over; ten real Ricci to four real and three complex. The bookkeeping closes at $10+9+1=20$. What the equivalence does not cover is the connection, the curvature and the dynamics, so *equivalent* means theory-level, frame-level or representation-level depending on the arrow, and the file keeps the three apart.

*Articles.* `newman-penrose-and-general-relativity-the-equivalence-that-is-a-change-of-basis`, `the-newman-penrose-formalism-in-biquaternionic-form`, `the-twelve-spin-coefficients-in-the-null-tetrad`, `the-five-weyl-scalars-ten-real-components-one-quartic`, `the-gap`.

## 6. The Source of the Frame

**The source is a derivative, not a postulate.** The matter action's variation with respect to the frame is the stress:

$$
\delta S_{\mathrm{matter}}=\int d^{4}x\,\sqrt{|g|}\;\Theta_{\imath\jmath}\,\langle\delta\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural},
\qquad
\Theta_{\imath\jmath}=G_{\imath\jmath}\mathcal L+2\frac{\partial\mathcal L}{\partial g_{\imath\jmath}}=\frac{2}{\sqrt{|g|}}\frac{\delta S_{\mathrm{matter}}}{\delta g_{\imath\jmath}}.
$$

**The non-trivial claim.** The matter side of the balance is written and verified, by finite differences on non-diagonal frames to $10^{-10}$; the antisymmetric part vanishes to $1.4\times10^{-17}$. What is absent is the gravitational side, an action whose variation with respect to the frame is the Einstein tensor. So the source was never missing: the source dictionary is complete and the other half of $\delta S_{\mathrm{grav}}+\delta S_{\mathrm{matter}}=0$ is the gap.

**The Maxwell sector, and the sharpest negative result of the block.** The bigeneral bilinear $\Pi_{\imath\jmath}=\tfrac12\mathrm{Sc}(\tilde F e_{\imath}\tilde F^{*}e_{\jmath})$ is the electromagnetic stress on an orthonormal frame and on no other: the entrywise ratio to the metric stress is exactly $\pm1$ in the flat frame and spreads over $\pm[1.10,1.32]$ on a diagonal frame with leg scales $1.03$ to $1.07$. The reason is that $\Pi$ is homogeneous of degree two in the legs and carries no inverse metric, so the algebraic packaging is correct exactly on the representative where its correctness is a coincidence. The diagnostic is the trace.

**Conservation is a consequence.** No conservation postulate is needed, and the corpus's one identity gives four laws from one Noether statement on the hypothesis of a constant translation — a symmetry of the flat frame and not of a general one. On a frame the two divergences separate: the ordinary one is the force density, the covariant one is the law, and the reconciliation is in Riemann normal coordinates.

**The chain closes at Newton.** $\rho\to\bar h_{00}=4GM/(c^{2}r)\to h_{00}=r_{s}/r\to g_{00}=-(1-r_{s}/r)\to\xi_{\mathrm{grv}}=-GM/r$, with $r_{s}=2GM/c^{2}$. The trace reversal is one operation applied once, and it gives $\gamma=1$ for free: the framework reproduces the static weak field identically to general relativity, and the post-Newtonian parameter is not posited.

*Articles.* `matter-into-the-frame-the-variation-that-defines-the-source`, `the-scalar-sector-on-a-frame`, `the-maxwell-sector-on-a-frame`, `the-dirac-sector-on-a-frame`, `conservation-as-a-consequence`, `the-newtonian-limit-closing-the-chain`.

## 7. The Arena: Twistor Space

**Twistor space has no product.** It has the vector space and not the algebra: no product $T\times T\to T$ is defined or used, and there is no unit. So the biquaternion algebra is not a twistor algebra, and the match is on the module and on the Weyl spinor, not on the multiplication. The two spaces are needed for two different reasons — parity, which requires $S\oplus\bar S$ only for a Dirac field, and incidence, which requires a spinor and a co-spinor because $\omega$ is a transverse position and $\pi$ a null momentum.

**The null quadric is the zero-divisor cone.** The incidence relation is a point-is-a-line correspondence, and the null quadric of twistor space is the algebra's zero-divisor cone, checked on a hundred Hermitian coordinate matrices. The multivaluedness is Bézout's count of a line against a surface, and the singular locus is the tangency set.

**The Weyl curvature hypothesis is empty on the scale-factor route.** Every Friedmann–Lemaître metric has all $256$ components of the Weyl tensor identically zero while its Ricci part is $-3\ddot a/a$, so on the scale-factor route the hypothesis is true by construction and therefore carries nothing. Schwarzschild has $C_{abcd}C^{abcd}=48M^{2}/r^{6}$, so the arrow of time is a property of the frame route or of nothing.

*Articles.* `the-weyl-curvature-hypothesis-and-twistor-space-as-the-arena`, `twistor-theory-and-biquaternions`, `the-instanton-monad-the-euclidean-route-and-the-passages-moved-here`, `congruence-twistors-and-the-fields-they-generate`, `the-algebrodynamical-programme-nonlinear-cauchy-riemann-conditions-self-quantized-charge-and-induced-causal-geometry`.

## 8. The Three Boundaries

**The field-equation article.** Its question is whether the framework reproduces the Einstein equations. Its answer is a separation: the kinematical route is established, the linearised sector is carried and transcribed, the non-linear equations are **open**. The sharper finding is that even the linearised equation has been transcribed rather than derived, so the question is open more strongly than a missing proof: what is absent is the object that would make either equation a consequence.

**The cosmology article.** Its question is what it would take to carry FLRW, the Friedmann equations, the equation of state and the growth of structure. Its answer is the same three-way classification, applied construction by construction, and its sharper finding is the rank-two source mismatch of §4: the carrier exists, the source does not, and the dynamics is third in line.

**The quantum-gravity article.** Its question is downstream: quantisation presupposes a classical theory with an action, a conjugate momentum and a constraint structure, and the category supplies none of the three. Its finding is an ordering one, and it is sharper than "gravity is not quantised": the absences are of different kinds. *Established*: the kinematical fibre, the two-sided covariant derivative, the one-sided representative connection as the contrast, the finite-dimensional modular operator and wedge Hamiltonian, and the capacity of $\mathbb{B}$ for one fermionic mode and no bosonic mode. *Known route, blocked on inputs*: the canonical analysis of a linearised frame action, a fixing functional for the local Lorentz freedom, a bosonic Fock space for the frame perturbation, the modular-flow identification at a horizon. *No route yet*: a perturbative expansion, a representation of diffeomorphism invariance and the gravitational constraint algebra, a non-perturbative measure, a microstate count, a type III algebra with an outer modular flow, empirical content. Two structural facts organise it: the gravitational connection is two-sided while every other representative connection in the corpus is one-sided, so the BRST machinery does not transfer; and the modular operator is finite-dimensional, so a horizon temperature is available without a quantised metric.

**The two external-source articles.** *An External Construction of Space from Quaternionic Spinors* and *The Biquaternion Basis of a Unified-Field Fibre Bundle* record the two ways the algebra has been used to *build* spacetime rather than to live on it. Both are recorded, tested and not endorsed: the first is checked line by line and fails at the printed gamma map, the trace normalisation, the completeness relation, the Fierz coefficient, the composite tetrad and the contorsion sign; the second is checked for its dictionary, its conjugation convention, its Majorana transformation and its printed slips. They are constructions, not derivations, and their errors are part of the record. The two are `an-external-construction-of-space-from-quaternionic-spinors` and `the-biquaternion-basis-of-a-unified-field-fibre-bundle`.

**Four members without a block.** The field-equations subsection carries `extrinsic-curvature-on-a-frame`, `power-counting-on-a-frame`, `the-variation-in-frame-letters` and `gravitation-as-curvature`: the first two write the second fundamental form and the derivative counting of the frame, the third the variation in the letters the action needs, and the fourth the negative comparison with the curvature-first programme. They supply the vocabulary of §9 and are listed here rather than blocked.

## 9. The Action Problem

**One question, one reason it is open.** What functional of the frame and the connection has the Einstein equation as its variation? The answer offered is a single structural fact: **the algebra has no derivative, so it cannot count derivatives, and gravity is a two-derivative theory.** The algebra supplies every ingredient of an action — a scalar part, a Gram determinant as the volume element, a $\mathbb{B}$-valued connection, a curvature two-form — and supplies no principle that selects a derivative order. That is why the quadratic functional it most naturally suggests is Yang–Mills and not Einstein.

**Two routes survive.** The scalar curvature can be written as the trace of the squared Dirac operator plus the connection Laplacian,

$$
R=\mathrm{tr}\bigl[(\tilde FD)^{2}+\Box\bigr],
$$

which makes the Hilbert action algebra-writable at the cost of presupposing the connection it uses. And the source can be carried as the Gram matrix of its own frame: the single-element packaging fails only because ten components do not fit in eight, while a frame carries any nondegenerate symmetric $T$. For a perfect fluid the frame is explicit — one **informational** time leg, $\mathfrak U_0=-\sqrt\rho\,e_t$, and three material space legs, $\mathfrak U_k=\sqrt p\,\vec e_k$ — and its Gram matrix is exactly $\mathrm{diag}(\rho,p,p,p)$. The sector assignment is forced: a material time leg has norm $-\rho$, negative energy. What remains open is therefore not the carrier but the matter action whose variation fixes the frame.

**What an action would not fix.** The conformal factor and the measure. Even a solved action would leave both open. The article's own ordering: this is the corpus's single hardest open object, its reason fits in one sentence, and the negative route — a no-go for the traceless source — is the cheaper of the two attacks.

## Summary

**The category in eleven formulas.**

$$
g_{{\imath}{\jmath}}=\bigl\langle\tilde E_{\Phi,{\imath}},\tilde E_{\Phi,{\jmath}}\bigr\rangle_{\natural},\qquad
\bigl(\tilde F_{\imath} D_{\imath}\bigr)^{2}=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric},\qquad
g_{{\imath}{\jmath}}=\delta_{{\imath}{\jmath}}+2h\ell_{\imath}\ell_{\jmath},
$$

$$
\mathrm{diag}\bigl(-N^{2},a^{2},a^{2},a^{2}\bigr),\qquad
\frac{6k}{a^{2}},\qquad
\Box_\Phi\bar h_{{\imath}{\jmath}}=-\frac{16\pi G}{c^{4}}T_{{\imath}{\jmath}},
$$

$$
10\to6\to2,\qquad
l=\sqrt2 i\,\tilde\Pi_{\mathrm{id},1},\qquad
T=\frac{\kappa}{2\pi},\qquad
S=\frac{A}{4G},\qquad
R=\mathrm{tr}\bigl[(\tilde FD)^{2}+\Box\bigr].
$$

**Six results to keep.** The metric is the Gram matrix of a frame, so the algebra carries any Lorentzian geometry. The curved Dirac operator satisfies Lichnerowicz inside the algebra, with the $\tfrac14$ coefficient, and the spinor's derivative is the one-sided one while the four-vector's is two-sided. The Newman–Penrose null tetrad is exactly the two idempotents and the two nilpotents. The Kerr–Schild class is the orbit of the flat form under a square-zero shear, and its four properties are that one vanishing. The linearised equations are carried, the count $10\to6\to2$ is recomputed, and the polarisation reading and the prefactors are transcribed. Black-hole thermodynamics is transcribed, the area law is forced by the scaling, and the $\tfrac14$ is not derived.

**Four refusals.** The category does not derive the Einstein equations. It does not produce an action for the metric, and it states why in one sentence. It does not carry a cosmological source *as one biquaternion*, and that obstruction is rank-two and structural; a frame carries the source, and what it lacks is a matter action to fix the frame. It does not quantise gravity, and it states the ordering reason and separates the three kinds of absence.

**Three traps for an agent reading this category.** A single-backslash row separator inside a display environment renders as one row and raises no error; the separator section of `repair-formulas.md` gives the detector. A quotation of "metric compatibility is total antisymmetry" without the sector qualifier misreports the torsion article. And the local-scale route's curved reading has no vacuum member, so quoting $\mathrm{Ric}_{00}=u\Delta_\Phi u$ without the Ricci-flatness-forces-flatness result overstates it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde E_{\Phi,{\imath}}$ | frame field; its Gram matrix is the metric |
| $\vec\Gamma_{\imath}$ | spin connection, valued in the six-dimensional scalar-free subspace |
| $D_{\imath}$ | two-sided on algebra-valued fields, one-sided on the spinor |
| $\tilde F_{\imath}=g_{{\imath}{\jmath}}\tilde E_{\Phi,{\jmath}}$ | dual frame; the Dirac operator is $\tilde F_{\imath} D_{\imath}$ |
| $N_{\mathrm{cont}}$ | contorsion; $\tfrac12T$ only in the total-antisymmetry case |
| $h_{{\imath}{\jmath}}$, $\bar h_{{\imath}{\jmath}}$ | metric perturbation and its trace reverse |
| $P_{ij,k l}$ | transverse-traceless projector on $V\odot V$ |
| $\kappa$ | surface gravity |
| $Ϙ$ | charge, in koppa to avoid the biquaternion $Q$ |
| $\beta_H$, $\ell(x)$ | flow width $2\pi c/\kappa$ and lapse; the observer's width is their product |
| $\tilde\Pi_{\mathrm{id},1,2}$, $x$, $y$ | NP tetrad in the letters |

## Further Reading

Core: `curved-spacetime-and-the-biquaternion-framework`, `the-newman-penrose-formalism-in-biquaternionic-form`, `linearized-gravity-in-biquaternionic-form`, `the-kerr-schild-sub-class-and-the-vacuum-wave`, `flrw-in-the-frame-route`, `black-hole-thermodynamics-in-biquaternionic-form`. Ledgers, which must be read as ledgers and never as results: `the-einstein-field-equations-in-the-biquaternion-framework-the-linearised-dictionary-and-the-non-linear-gap`, `cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source`, `quantum-gravity-in-the-biquaternion-framework-the-two-sided-obstruction-and-the-modular-temperature`, `horizons-without-a-global-structure`, `the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation`. The listing gap: those last two, plus `the-kerr-schild-sub-class-and-the-vacuum-wave`, `flrw-in-the-frame-route` and `the-curved-dirac-operator-and-its-square`, are absent from `physics.md`.
