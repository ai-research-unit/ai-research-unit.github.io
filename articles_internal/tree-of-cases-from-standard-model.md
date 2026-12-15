# __Reducing the Complete Standard Model Density to Its Cases: The Full Expression, the Row Surgery, and the Particular Cases__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


> Internal working note. Not an article: no menu links it and no sitemap lists it. The reduction is performed on the
> five-block decomposition of *Study of the Standard Model Lagrangian: The Five Spin Blocks, Their Alternative
> Writings, and What Each Writing Shows*. The surgical units are the subcomponents of the five blocks, not numbered
> rows. A case is a named selection of subcomponents, together with the field list and the parameter values it keeps.

## 1. The Object

The complete density is one object, written as five blocks:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

The blocks are the spin decomposition. They are not five independent theories and they are not a list of numbered
terms. Each block is a sum of subcomponents, and the subcomponents are what a case keeps or deletes.

| Block | Name | Spin | Subcomponents |
|---|---|---|---|
| $\mathcal L_{1}$ | spin-1 term | $1$ | gluon kinetic and gluon self-interactions; $W$ kinetic and $W$ self-interactions; $B$ kinetic; in the mass basis $G,A,Z,W_\pm$ |
| $\mathcal L_{1/2}$ | spin-1/2 term | $1/2$ | fermion kinetic; QCD vertex; QED vertex; quark charged current; lepton charged current; neutral current |
| $\mathcal L_{0}$ | spin-0 term | $0$ | $h$ kinetic; $h$ mass; $h^3$; $h^4$; $W$ and $Z$ masses; $hVV$; $hhVV$ |
| $\mathcal L_{1/2\otimes0}$ | spin-1/2–spin-0 interaction term | $1/2\otimes0$ | fermion masses; $h\bar ff$ |
| $\mathcal L_{1,\mathrm{top}}$ | spin-1 topological term | $1$ (top) | $\theta_{\mathrm{QCD}}$ |

A case is specified by five decisions: which blocks are kept; which subcomponents of each kept block are kept; which
fields are kept in the flavour sums; which couplings are specialised; and which parameters are set.

## 2. The Full Expression

### 2.1 Unbroken-gauge-basis writing

$$
\begin{aligned}
\mathcal L_{1}
&=-\tfrac14\sum_a\sum_{\mu\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_a\sum_{\mu\nu}W_{a,\mu\nu}W_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}B_{\mu\nu}B_{\mu\nu},\\
\mathcal L_{1/2}
&=\sum_f\sum_\mu\bar\psi_f\,i\mathbf{g}_{\mu} D_\mu\psi_f,\\
\mathcal L_{0}
&=\sum_\mu(D_\mu H)^\dagger(D_\mu H)
-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}
&=-\sum_{u,d,e}\left(y_u\bar Q_L\tilde H u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)
-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde H^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}
&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}.
\end{aligned}
$$

The gauge interactions are inside $D_\mu$; the gauge self-interactions are inside the curvatures; the fermion masses
and $h\bar ff$ are inside the Yukawa block. This is the study's §3.2 unbroken-gauge basis; the study's §3.1
single-curvature compact form is the same blocks with one symbol $F_{a,\mu\nu}$ for all gauge fields.

### 2.2 Mass-basis writing

$$
\begin{aligned}
\mathcal L_{1}
&=-\tfrac14\sum_a\sum_{\mu\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
-\tfrac14\sum_{\mu\nu}Z_{\mu\nu}Z_{\mu\nu}
-\tfrac12\sum_{\mu\nu}W_{+,\mu\nu}W_{-,\mu\nu},\\
\mathcal L_{1/2}
&=\sum_i\sum_\mu\bar\psi_i\,i\mathbf{g}_{\mu} D_\mu\psi_i,\\
\mathcal L_{0}
&=\sum_\mu\tfrac12\partial_\mu h\,\partial_\mu h
+\sum_\mu M_W^2W_{+,\mu} W_{-,\mu}
+\sum_\mu\tfrac12M_Z^2Z_\mu Z_\mu\\
&\quad+\sum_\mu\tfrac{2M_W^2}{v}h\,W_{+,\mu} W_{-,\mu}
+\sum_\mu\tfrac{M_Z^2}{v}h\,Z_\mu Z_\mu
+\sum_\mu\tfrac{M_W^2}{v^2}h^2W_{+,\mu} W_{-,\mu}
+\sum_\mu\tfrac{M_Z^2}{2v^2}h^2Z_\mu Z_\mu\\
&\quad-\tfrac12m_h^2h^2-\tfrac{m_h^2}{2v}h^3-\tfrac{m_h^2}{8v^2}h^4,\\
\mathcal L_{1/2\otimes0}
&=-\sum_f m_f\bar\psi_f\psi_f
-\sum_f\frac{m_f}{v}h\,\bar\psi_f\psi_f,\\
\mathcal L_{1,\mathrm{top}}
&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}.
\end{aligned}
$$

The full expression in the mass basis is the same sum of five blocks. It makes the physical spectrum visible and does
not change the block count.

### 2.3 Subcomponents

| Symbol | Subcomponent |
|---|---|
| $\mathcal L_{1,G}$ | gluon kinetic and gluon self-interactions |
| $\mathcal L_{W,1}$ | $W$ kinetic and $W$ self-interactions |
| $\mathcal L_{B,1}$ | $B$ kinetic |
| $\mathcal L_{1,A}$ | photon kinetic |
| $\mathcal L_{1,Z}$ | $Z$ kinetic |
| $\mathcal L_{1,W_\pm}$ | $W_\pm$ kinetic, including $WW\gamma$ and $WWZ$ |
| $\mathcal L_{1/2,\mathrm{kin}}$ | $\sum_i\bar\psi_i\,i\mathbf{g}_{\mu}\partial_\mu\psi_i$ |
| $\mathcal L_{1/2,\mathrm{QCD}}$ | gluon vertex |
| $\mathcal L_{1/2,\mathrm{QED}}$ | photon vertex |
| $\mathcal L_{1/2,\mathrm{CCq}}$ | quark charged current |
| $\mathcal L_{1/2,\mathrm{CC\ell}}$ | lepton charged current |
| $\mathcal L_{1/2,\mathrm{NC}}$ | neutral current |
| $\mathcal L_{h\mathrm{kin},0}$ | $\tfrac12\partial_\mu h\,\partial_\mu h$ |
| $\mathcal L_{h\mathrm{mass},0}$ | $-\tfrac12m_h^2h^2$ |
| $\mathcal L_{0,h^3}$ | $-\tfrac{m_h^2}{2v}h^3$ |
| $\mathcal L_{0,h^4}$ | $-\tfrac{m_h^2}{8v^2}h^4$ |
| $\mathcal L_{0,VV}$ | $W$ and $Z$ masses |
| $\mathcal L_{0,hVV}$ | $hWW$ and $hZZ$ |
| $\mathcal L_{0,hhVV}$ | $hhWW$ and $hhZZ$ |
| $\mathcal L_{1/2\otimes0,\mathrm{mass}}$ | $-\sum_f m_f\bar\psi_f\psi_f$ |
| $\mathcal L_{1/2\otimes0,hff}$ | $-\sum_f\tfrac{m_f}{v}h\bar\psi_f\psi_f$ |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta_{\mathrm{QCD}}$ term |

The gauge-interaction subcomponents of $\mathcal L_{1/2}$ are not a separate block. They are the gauge-interaction
part of the spin-1/2 block, written separately when the fermion kinetic term uses $\partial_\mu$ instead of $D_\mu$.
The $W$ and $B$ entries and the $A,Z,W_\pm$ entries are alternative bases of $\mathcal L_{1}$; they are not
independent subcomponents. The gauge-vertex entries of $\mathcal L_{1/2}$ are the mass-basis split of that single
rewriting. A case selects one basis.

## 3. The Row Surgery

The title keeps the word *row*, but the surgery is not performed on a numbered row list. It is performed on the
subcomponents of the five blocks. Each subcomponent is kept whole or deleted whole. A field-list restriction keeps
the subcomponent and shortens its flavour sum. A coupling specialisation keeps the subcomponent and sets a coupling
to zero. A parameter-only case changes no subcomponent.

| Operation | Effect | Example |
|---|---|---|
| keep | subcomponent survives | QED keeps the photon kinetic term |
| delete a subcomponent | subcomponent is absent | QED deletes the gluon kinetic term |
| delete a block | whole block is absent | bosonic electroweak deletes $\mathcal L_{1/2}$ |
| delete a field | field removed from every flavour sum | QED keeps the electron only |
| restrict | flavour sum is shortened | one-generation model |
| specialise | coupling set to zero | massless-fermion Standard Model |
| free | coefficient freed | the scalar quartic |
| set parameter | no subcomponent changes | $\theta_{\mathrm{QCD}}=0$ |

## 4. The Particular Cases

### The case tree

Each branch is one move. The leaf is the case. Indentation is derivation, not containment of one theory in another; the one containment worth drawing on its own is the electromagnetic corner, below.

```
Complete density  L = L1 + L1/2 + L0 + L1/2⊗0 + L1,top
│
├─ specialise to U(1)_em, keep all charged fermions
│  └─ Electrodynamics
│     └─ restrict the fermion list to the electron ........ QED
│
├─ specialise to SU(3), delete U(1)_em and the weak carriers
│  └─ QCD
│
├─ union of QCD and Electrodynamics
│  └─ QCD+QED
│
├─ delete every fermion, keep the gauge and scalar blocks
│  └─ Bosonic electroweak
│
├─ delete the neutral vector and every fermion;
│  keep the photon, the charged vector and the WWγ vertex
│  └─ Charged Proca ...................................... W± coupled to A
│
├─ keep every block, restrict the fermion list
│  ├─ first generation .................................... One-generation SM
│  ├─ first two generations ............................... Two-generation SM
│  └─ leptons only ........................................ Lepton-only electroweak
│
├─ delete the whole Yukawa block .......................... Massless-fermion SM
│
├─ delete every vertex and every scalar self-coupling;
│  keep the kinetic terms and the masses
│  └─ Free layer
│     ├─ photon kinetic only .............................. Maxwell
│     ├─ free W± kinetic and mass ......................... Proca
│     ├─ electron kinetic and mass ........................ Dirac
│     └─ h kinetic and mass ............................... Klein–Gordon
│
├─ delete every other block, keep h kinetic, mass, h3, h4
│  └─ Higgs sector
│
├─ delete every gauge term, keep fermions, h and Yukawa
│  └─ Yukawa sector
│
└─ keep every block, change parameters only
   ├─ V_CKM = 1 .......................................... No-mixing SM
   ├─ δ_CKM = 0 and θ_QCD = 0 ............................ CP-conserving SM
   └─ θ_QCD = 0 .......................................... θ=0 SM
```

### The electromagnetic corner

Maxwell is not a rival of Electrodynamics. It is the photon-kinetic part of it. The three sit in a chain of deletions:

```
Electrodynamics   photon kinetic + all charged fermions + QED vertex + masses
│
├─ keep the photon and the electron only ................. QED
│  └─ keep the photon kinetic only ....................... Maxwell
```

So $\mathrm{Maxwell}\subset\mathrm{QED}\subset\mathrm{Electrodynamics}$ in field content. Maxwell is also the spin-1 component of the free layer; the same subcomponent $\mathcal L_{1,A}$ is reached from two directions, and the two ledgers agree.

### A. Gauge projections

#### Electrodynamics

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,A}$ only;
- $\mathcal L_{1/2}$: charged-fermion kinetic plus $\mathcal L_{1/2,\mathrm{QED}}$;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: charged-fermion masses;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: gluon and weak gauge kinetic terms, all gauge self-interactions, all weak vertices, the Higgs block, the
$h\bar ff$ couplings, and $\theta_{\mathrm{QCD}}$. Here $f$ runs over charged fermions.

$$
\mathcal L_{\mathrm{em}}
=-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
+\sum_{f\in\mathrm{ch}}\bar\psi_f\,i\mathbf{g}_{\mu}\partial_\mu\psi_f
-e\,\sum_{f\in\mathrm{ch}}\bar\psi_f\mathbf{g}_{\mu} A_\mu Q\psi_f
-\sum_{f\in\mathrm{ch}}m_f\bar\psi_f\psi_f.
$$

#### QCD

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,G}$;
- $\mathcal L_{1/2}$: quark kinetic plus $\mathcal L_{1/2,\mathrm{QCD}}$;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: quark masses;
- $\mathcal L_{1,\mathrm{top}}$: $\theta_{\mathrm{QCD}}$.

Deleted: all electroweak gauge kinetic terms, all electroweak vertices, the Higgs block, the $h\bar ff$ couplings, and
all lepton terms.

$$
\mathcal L_{\mathrm{QCD}}
=-\tfrac14\sum_a\sum_{\mu\nu}G_{a,\mu\nu}G_{a,\mu\nu}
+\sum_q\bar q\,i\mathbf{g}_{\mu}\partial_\mu q
-g_s\,\sum_q\bar q\mathbf{g}_{\mu}\sum_aG_{a,\mu}T_aq
-\sum_qm_q\bar qq
+\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}.
$$
The $\theta$ term is a total derivative; the block $\mathcal L_{1,\mathrm{top}}$ is kept here as in the study.

#### QCD+QED

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,G}+\mathcal L_{1,A}$;
- $\mathcal L_{1/2}$: quark and charged-fermion kinetic plus QCD and QED vertices;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: fermion masses;
- $\mathcal L_{1,\mathrm{top}}$: $\theta_{\mathrm{QCD}}$.

Deleted: weak gauge kinetic terms, weak vertices, the Higgs block, the $h\bar ff$ couplings, and all weak currents.
Here $f$ runs over quarks and charged leptons.

$$
\mathcal L_{\mathrm{QCD+QED}}
=-\tfrac14\sum_a\sum_{\mu\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
+\sum_{f\in q,\ell_{\mathrm{ch}}}\bar f\,i\mathbf{g}_{\mu}\partial_\mu f
-g_s\,\sum_q\bar q\mathbf{g}_{\mu}\sum_aG_{a,\mu}T_aq
-e\,\sum_{f\in q,\ell_{\mathrm{ch}}}\bar f\mathbf{g}_{\mu} A_\mu Qf
-\sum_{f\in q,\ell_{\mathrm{ch}}}m_f\bar ff
+\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\mu\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}.
$$

#### Bosonic electroweak

Kept:

- $\mathcal L_{1}$: $A,Z,W_\pm$ kinetic terms and their self-interactions (mass basis);
- $\mathcal L_{1/2}$: none;
- $\mathcal L_{0}$: the whole block;
- $\mathcal L_{1/2\otimes0}$: none;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: gluon kinetic term, all fermion kinetic terms, all fermion gauge vertices, all fermion masses and $h\bar ff$
couplings, and $\theta_{\mathrm{QCD}}$. The $WW\gamma$ and $WWZ$ structures inside the $W_\pm$ kinetic term are kept.

$$
\mathcal L_{\mathrm{bos}}
=-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
-\tfrac14\sum_{\mu\nu}Z_{\mu\nu}Z_{\mu\nu}
-\tfrac12\sum_{\mu\nu}W_{+,\mu\nu}W_{-,\mu\nu}
+\mathcal L_{0}.
$$

#### Charged Proca

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,A}$ and $\mathcal L_{1,W_\pm}$;
- $\mathcal L_{1/2}$: none;
- $\mathcal L_{0}$: the $W$ mass;
- $\mathcal L_{1/2\otimes0}$: none;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: the gluon kinetic term and its self-interactions; the $Z$ kinetic term; the whole scalar block; every
fermion kinetic term, gauge vertex and mass; every $h\bar ff$ coupling; the $WWZ$ vertex; $\theta_{\mathrm{QCD}}$.

$$
\mathcal L_{\mathrm{chProca}}
=-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
-\tfrac12\sum_{\mu\nu}W_{+,\mu\nu}W_{-,\mu\nu}
+M_W^2W_{+,\mu} W_{-,\mu},
$$

with $W_{\pm,\mu\nu}=D_\mu W_{\pm,\nu}-D_\nu W_{\pm,\mu}$ and $D_\mu=\partial_\mu\mp ieA_\mu$. The $WW\gamma$ vertex is
inside the covariant curl; the $WWZ$ vertex is gone with $Z$.

This is the real-life charged massive vector: the $W_{\pm}$ with its electromagnetic coupling. It differs from the case
called *Proca* below in one place: that case keeps $W_{\pm}$ but deletes $A$, so it is the free charged Proca and has no
$WW\gamma$. It differs from *Electrodynamics* in the opposite direction: Electrodynamics admits no $A_\mu A_\mu$ row
and no charged vector.

### B. Fermion restrictions

#### QED

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,A}$;
- $\mathcal L_{1/2}$: electron kinetic plus the QED vertex;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: electron mass;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: every other fermion, the gluon and weak gauge blocks, the Higgs block, all other Yukawa terms, and
$\theta_{\mathrm{QCD}}$.

$$
\mathcal L_{\mathrm{QED}}
=-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
+\bar\psi_e\,i\mathbf{g}_{\mu}\partial_\mu\psi_e
-e\,\bar\psi_e\mathbf{g}_{\mu} A_\mu Q\psi_e
-m_e\bar\psi_e\psi_e.
$$

#### One-generation Standard Model

Kept:

- $\mathcal L_{1}$: all gauge kinetic terms and gauge self-interactions;
- $\mathcal L_{1/2}$: kinetic and gauge interactions for $u,d,e,\nu_e$;
- $\mathcal L_{0}$: the whole block;
- $\mathcal L_{1/2\otimes0}$: masses and $h\bar ff$ for $u,d,e$;
- $\mathcal L_{1,\mathrm{top}}$: $\theta_{\mathrm{QCD}}$.

Deleted: the second and third generations.

$$
\mathcal L_{\mathrm{1gen}}
=\mathcal L\big|_{\{u,d,e,\nu_e\}}.
$$

#### Two-generation Standard Model

Kept:

- $\mathcal L_{1}$: all gauge kinetic terms and gauge self-interactions;
- $\mathcal L_{1/2}$: kinetic and gauge interactions for $u,c,d,s,e,\mu,\nu_e,\nu_\mu$;
- $\mathcal L_{0}$: the whole block;
- $\mathcal L_{1/2\otimes0}$: masses and $h\bar ff$ for $u,c,d,s,e,\mu$;
- $\mathcal L_{1,\mathrm{top}}$: $\theta_{\mathrm{QCD}}$.

Deleted: the third generation.

$$
\mathcal L_{\mathrm{2gen}}
=\mathcal L\big|_{\{u,c,d,s,e,\mu,\nu_e,\nu_\mu\}}.
$$

#### Massless-fermion Standard Model

Kept:

- $\mathcal L_{1}$: all gauge kinetic terms and gauge self-interactions;
- $\mathcal L_{1/2}$: all fermion kinetic terms and all gauge vertices;
- $\mathcal L_{0}$: the whole block;
- $\mathcal L_{1/2\otimes0}$: none;
- $\mathcal L_{1,\mathrm{top}}$: $\theta_{\mathrm{QCD}}$.

Deleted: the whole Yukawa block.

$$
\mathcal L_{\mathrm{massless}}
=\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1,\mathrm{top}}.
$$

The CKM matrix remains in the charged-current writing, but with all fermion masses zero it can be removed by
flavour rotations. The fermion masses and the $h\bar ff$ couplings are gone.

#### Lepton-only electroweak

Kept:

- $\mathcal L_{1}$: $W$ and $B$ kinetic terms, or the mass-basis $A,Z,W_\pm$ kinetic terms; no gluon;
- $\mathcal L_{1/2}$: lepton kinetic plus QED, lepton charged current, and neutral current;
- $\mathcal L_{0}$: the whole block;
- $\mathcal L_{1/2\otimes0}$: charged-lepton masses and $h\bar ff$;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: the gluon block, all quark kinetic terms, the QCD vertex, the quark charged current, and $\theta_{\mathrm{QCD}}$.

$$
\mathcal L_{\mathrm{lep}}
=\mathcal L\big|_{\text{no quarks, no colour}}.
$$

### C. The free layer and its components

#### Free layer

Kept:

- $\mathcal L_{1}$: all gauge kinetic terms, with the self-interactions deleted;
- $\mathcal L_{1/2}$: all fermion kinetic terms, with the gauge vertices removed;
- $\mathcal L_{0}$: $h$ kinetic, $h$ mass, and the $W$ and $Z$ masses;
- $\mathcal L_{1/2\otimes0}$: fermion masses, with the $h\bar ff$ couplings removed;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: all gauge vertices, all $hVV$, $hhVV$, $h^3$, $h^4$ terms, all $h\bar ff$ couplings, and $\theta_{\mathrm{QCD}}$.

$$
\mathcal L_{\mathrm{free}}
=-\tfrac14\sum_{a=1}^{8}\sum_{\mu\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}
-\tfrac14\sum_{\mu\nu}Z_{\mu\nu}Z_{\mu\nu}
-\tfrac12\sum_{\mu\nu}W_{+,\mu\nu}W_{-,\mu\nu}
+\tfrac12\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2
+\sum_f\bar\psi_f\left(i\mathbf{g}_{\mu}\partial_\mu-m_f\right)\psi_f
+M_W^2W_{+,\mu} W_{-,\mu}+\tfrac12M_Z^2Z_\mu Z_\mu.
$$

The vector masses $M_W,M_Z$ are kept as parameters. This is a de-gauging, not the literal limit
$g,g_{\mathrm Y}\to0$: in the study's counting $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, so that limit
would remove them. The free layer treats them as independent masses after the vertices are deleted.

#### Maxwell

Kept:

- $\mathcal L_{1}$: $\mathcal L_{1,A}$;
- $\mathcal L_{1/2}$: none;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: none;
- $\mathcal L_{1,\mathrm{top}}$: none.

$$
\mathcal L_{\mathrm{Maxwell}}
=-\tfrac14\sum_{\mu\nu}F_{\mu\nu}F_{\mu\nu}.
$$

#### Proca

Kept:

- $\mathcal L_{1}$: free $W_\pm$ kinetic only;
- $\mathcal L_{1/2}$: none;
- $\mathcal L_{0}$: the $W$ mass;
- $\mathcal L_{1/2\otimes0}$: none;
- $\mathcal L_{1,\mathrm{top}}$: none.

$$
\mathcal L_{\mathrm{Proca}}
=-\tfrac12\sum_{\mu\nu}W_{+,\mu\nu}W_{-,\mu\nu}
+M_W^2W_{+,\mu} W_{-,\mu}.
$$
Here $W_{\pm,\mu\nu}=\partial_\mu W_{\pm,\nu}-\partial_\nu W_{\pm,\mu}$; no $A,Z$ is kept, so there is no $WW\gamma$ or
$WWZ$ vertex.

#### Dirac

Kept:

- $\mathcal L_{1}$: none;
- $\mathcal L_{1/2}$: electron kinetic;
- $\mathcal L_{0}$: none;
- $\mathcal L_{1/2\otimes0}$: electron mass;
- $\mathcal L_{1,\mathrm{top}}$: none.

$$
\mathcal L_{\mathrm{Dirac}}
=\bar\psi_e\left(i\mathbf{g}_{\mu}\partial_\mu-m_e\right)\psi_e.
$$

#### Klein–Gordon

Kept:

- $\mathcal L_{0}$: $h$ kinetic and $h$ mass;
- every other block: none.

$$
\mathcal L_{\mathrm{KG}}
=\tfrac12\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2.
$$

### D. The scalar sector

#### Higgs sector

Kept:

- $\mathcal L_{0}$: $h$ kinetic, $h$ mass, $h^3$, $h^4$;
- every other block: none.

Deleted: the gauge kinetic terms, the vector masses, $hVV$, $hhVV$, all fermions, and all Yukawa terms.

$$
\mathcal L_{\mathrm{Higgs}}
=\tfrac12\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2
-\tfrac{m_h^2}{2v}h^3-\tfrac{m_h^2}{8v^2}h^4.
$$

### E. The matter sector

#### Yukawa sector

Kept:

- $\mathcal L_{1}$: none;
- $\mathcal L_{1/2}$: all fermion kinetic terms;
- $\mathcal L_{0}$: $h$ kinetic, $h$ mass, $h^3$, $h^4$;
- $\mathcal L_{1/2\otimes0}$: all fermion masses and all $h\bar ff$ couplings;
- $\mathcal L_{1,\mathrm{top}}$: none.

Deleted: all gauge kinetic terms, all gauge vertices, the vector masses, $hVV$, $hhVV$, and $\theta_{\mathrm{QCD}}$.

$$
\mathcal L_{\mathrm{Yukawa}}
=\mathcal L_{h\mathrm{kin},0}+\mathcal L_{h\mathrm{mass},0}+\mathcal L_{0,h^3}+\mathcal L_{0,h^4}
+\mathcal L_{1/2,\mathrm{kin}}
+\mathcal L_{1/2\otimes0,\mathrm{mass}}+\mathcal L_{1/2\otimes0,hff}.
$$

### F. Parameter-only cases

#### No-mixing Standard Model

Kept: all five blocks and all subcomponents. Set $V_{\mathrm{CKM}}=1$.

$$
\mathcal L=\mathcal L\big|_{V_{\mathrm{CKM}}=1}.
$$

#### CP-conserving Standard Model

Kept: $\mathcal L_{1}$, $\mathcal L_{1/2}$, $\mathcal L_{0}$ and $\mathcal L_{1/2\otimes0}$; $\mathcal L_{1,\mathrm{top}}=0$. Set the CKM phase to zero.

$$
\mathcal L=\mathcal L\big|_{\delta_{\mathrm{CKM}}=0,\ \theta_{\mathrm{QCD}}=0}.
$$

#### $\theta=0$ Standard Model

Kept: all five blocks except $\mathcal L_{1,\mathrm{top}}$.

$$
\mathcal L=\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}.
$$

## 5. What Changes No Theory

**Gauge choice.** Unitary gauge removes the Goldstones; Landau, $R_\xi$ or Feynman gauge returns the Goldstones and
ghosts. None of these changes a block or a subcomponent; they change the writing of $\mathcal L_{0}$. The $\theta$
term is gauge-invariant and is not changed by the gauge choice.

**The frame.** $\mathrm d^4x\to\mathrm d^4x\sqrt{|g|}$ changes the measure, and $\partial\to\nabla$ changes the
density. Gravity is therefore a change of frame, not a sixth block.

**The $\theta$ line.** The term is $\frac{\theta g_s^2}{32\pi^2}G\tilde G$ in every gauge. It is a total derivative, so
it can be dropped from the density; it is kept as its own block $\mathcal L_{1,\mathrm{top}}$, as in the study's
§3.5. It is the one addition to the dimension-four expression.

## 6. Master Table

| Case | $\mathcal L_{1}$ | $\mathcal L_{1/2}$ | $\mathcal L_{0}$ | $\mathcal L_{1/2\otimes0}$ | $\mathcal L_{1,\mathrm{top}}$ |
|---|---|---|---|---|---|
| Electrodynamics | photon kinetic | charged kinetic + QED | none | charged masses | none |
| QCD | gluon kinetic + self-interactions | quark kinetic + QCD | none | quark masses | $\theta_{\mathrm{QCD}}$ |
| QCD+QED | gluon + photon | quark/charged kinetic + QCD/QED | none | fermion masses | $\theta_{\mathrm{QCD}}$ |
| Bosonic electroweak | $A,Z,W_\pm$ kinetic | none | full | none | none |
| Charged Proca | photon + charged $W_\pm$ kinetic | none | $W$ mass | none | none |
| QED | photon kinetic | electron kinetic + QED | none | electron mass | none |
| One-generation SM | full | first generation | full | first generation ($u,d,e$) | $\theta_{\mathrm{QCD}}$ |
| Two-generation SM | full | first two generations | full | first two generations ($u,c,d,s,e,\mu$) | $\theta_{\mathrm{QCD}}$ |
| Massless-fermion SM | full | full | full | none | $\theta_{\mathrm{QCD}}$ |
| Lepton-only electroweak | $W,B$ kinetic | lepton kinetic + EW vertices | full | charged-lepton masses + $h\bar ff$ | none |
| Free layer | all kinetic | all kinetic | $h$ kinetic, $h$ mass, $VV$ | masses only | none |
| Maxwell | photon kinetic | none | none | none | none |
| Proca | free $W_\pm$ kinetic | none | $W$ mass | none | none |
| Dirac | none | electron kinetic | none | electron mass | none |
| Klein–Gordon | none | none | $h$ kinetic + $h$ mass | none | none |
| Higgs | none | none | $h$ kinetic, mass, $h^3$, $h^4$ | none | none |
| Yukawa | none | all kinetic | $h$ kinetic, mass, $h^3$, $h^4$ | full | none |
| No-mixing SM | full | full | full | full | $\theta_{\mathrm{QCD}}$ |
| CP-conserving SM | full | full | full | full | none |
| $\theta=0$ SM | full | full | full | full | none |

## 7. Summary

The complete density is one object with five blocks:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

A particular case is not a rewriting of the complete density; it is a truncation of it. It keeps a named set
of subcomponents, a named field list, and a named set of couplings or parameters. A case that deletes fields or
blocks is a different model in the sense of §5 of the study; it is still read off the complete density.

The complete Lagrangian is always the reference. A case says exactly which of its five blocks and which of their
subcomponents survive.

## Further Reading

- [Study of the Standard Model Lagrangian: The Five Spin Blocks, Their Alternative Writings, and What Each Writing Shows](study-SM-Lagrangian.html). The decomposition used here.
- [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The older row census, retained only as a historical reference.
- [The Complete Action of the Standard Model](../articles_physics/the-complete-action-of-the-standard-model-the-integral-of-the-density.html). The integral of the density.
- [The Electromagnetic Projection](../articles_physics/the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). The electrodynamics case.
- [De-Gauging: Nineteen to Ten](../articles_physics/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html). The free-layer case.
