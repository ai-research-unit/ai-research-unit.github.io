# __The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Quantum chromodynamics is one Lagrangian with four pieces and four vertices:

$$
\mathcal{L}_{\mathrm{QCD}}=-\frac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}+\sum_f\bar{\Xi}_{\mathrm{wfn},f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}-m_f\Bigr)\Xi_{\mathrm{wfn},f}+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}},
$$

with the quark $\Xi_{\mathrm{wfn},f}$ a triplet, one per flavour $f$; the gluon $G_{a,\imath}$ an octet; and the vertices the quark–gluon, the three-gluon, the four-gluon and the ghost–gluon, which exhaust the tree-level content. The $\theta$ term is a fifth piece, a total derivative in perturbation theory, named here and left to its own article.

The standing of the article: everything below is standard theory written in the corpus's coordinates, standard input and not a framework result — the strong group is the sharpest boundary in the corpus, since the compact subalgebra of the biquaternions does not contain $\mathfrak{su}(3)$.

## The Load-Bearing Ideas

### 1. Four pieces, four vertices, one coupling

The four pieces are the connection kinetic term; the quark term, one per flavour, with the covariant derivative $D_{\imath}=\partial/\partial R_{\imath}-ig_sG_{a,\imath}T_a$ carrying the strong connection in the triplet; the fixing term with parameter $\zeta$ ($\zeta=1$ the Feynman condition); and the ghost kinetic and ghost–gluon terms. The list is complete for perturbation theory; the $\theta$ term, $\theta_{\mathrm{QCD}}\frac{g_s^2}{32\pi^2}\sum G\tilde{G}$, is a total derivative and contributes nothing to any perturbative amplitude.

Fixing and ghosts are not optional: the quadratic kernel of the connection alone is not invertible, because the orbit is a flat direction of $-\frac14\sum GG$; the fixing term lifts it and gives the propagator a $\zeta$-dependent longitudinal part, and the ghost term restores the local invariance the fixing broke.

One coupling fixes every vertex: because the field strength is a commutator, the three-gluon rule carries $g_s$ and the four-gluon rule $g_s^2$, and a separate self-coupling would make the theory something else.

The four vertex rules, with momenta incoming and the coupling entering through the covariant derivative: the quark–gluon vertex is $-ig_s\varepsilon_{\imath}\mathbf{g}_{\imath}T_{a,ij}$; the three-gluon vertex is $g_sf_{abc}\bigl[(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}\bigr]$; the four-gluon vertex is $-ig_s^2$ times $f_{abe}f_{cde}(\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho})$ with the two permutations of the legs; and the ghost–gluon vertex is $-g_sf_{abc}\,p_{\imath}$, with $p$ the momentum of the incoming antighost.

Why the three-gluon rule has no explicit $i$ and the four-gluon rule has one: the cubic term carries one derivative, and in momentum space a derivative brings a factor $-i$, cancelling the $i$ every vertex receives; the quartic term carries no derivative and keeps it.

### 2. The number three is not in the Lagrangian

Nothing in the algebra or in the Lagrangian's structure fixes $N_c=3$: the number is measured, four independent ways.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| Measurement | Dependence on $N_c$ | What is seen |
|---|---|---|
| $R=\sigma(e_{+}e_{-}\to\text{hadrons})/\sigma(e_{+}e_{-}\to\mu_{+}\mu_{-})$ | $N_c\sum_fQ_f^2$ | $11/3$ above the bottom threshold, against $3.9$ measured |
| $\Gamma(\pi\to\gamma\gamma)$ | $N_c^2$ | $2.451\times10^{-28}$ measured, against $2.451\times10^{-28}$ predicted for $N_c=3$ |
| $\Gamma(Z\to\text{hadrons})/\Gamma(Z\to\ell_{+}\ell_{-})$ | $N_c$ | $20.77$, the factor three times the coupling ratio |
| Existence of $\mathcal{B}^{++}$ and $\Omega_{-}$ | rank of the antisymmetric invariant | three quarks in a totally antisymmetric triplet state |

The $R$ staircase is $R=N_c\sum_fQ_f^2$, so $2$ below charm, $10/3$ below bottom, $11/3$ below top and $5$ above it, with a residual excess of order $\alpha_s/\pi$: the parton-model $11/3=3.67$ becomes $3.8$ at first order, against $3.9$ measured.

The first three measurements count triplet states and would each move if the count were four — $R$ would be $4\sum_fQ_f^2$ and the $Z$ hadronic width larger by a third, both excluded; the fourth does something different, since a baryon is a singlet and the only invariant tensor available to build one from $N_c$ triplets is the totally antisymmetric $\epsilon$ of rank $N_c$. So $N_c=3$ is measured, and no argument in this corpus produces the number — it is recorded as a *no route yet* item, not a derivation with a missing step.

### 3. Representations and group factors

The representations are the triplet, the antitriplet and the octet, and the octet is forced twice over: a gluon carries a triplet index and an antitriplet index without a trace, and its field is real. Three decompositions carry the spectrum: $\mathbf{3}\otimes\bar{\mathbf{3}}=\mathbf{1}\oplus\mathbf{8}$ for mesons, and $\mathbf{3}\otimes\mathbf{3}\otimes\mathbf{3}=\mathbf{1}\oplus\mathbf{8}\oplus\mathbf{8}\oplus\mathbf{10}$ for baryons.

The group factors are $C_F=4/3$, $C_A=3$ and $T_R=1/2$ (the Casimirs of the fundamental and adjoint representations and the trace normalisation), computed from the explicit Gell-Mann matrices, with every identity closing at machine precision; per flavour the gluon's $11C_A/3$ outweighs the quark's $4T_R/3$ by $16.5$, and that is the margin by which antiscreening beats screening and the reason the coupling falls.

### 4. What the variation gives, and what it does not

Varying $G_{a,\imath}$ gives $D_{\jmath}G_{a,\imath\jmath}=g_s\sum_f\bar{\Xi}_{\mathrm{wfn},f}(\varepsilon_{\imath}\mathbf{g}_{\imath}T_a)\Xi_{\mathrm{wfn},f}$ — the covariant divergence on the left because the field strength is a commutator, and the source the adjoint current; varying the quark gives the covariant Dirac equation and its conjugate.

The fourth variation returns no equation: because $G_{a,\imath\jmath}$ is a commutator it satisfies $D_{[\imath}G_{a,\jmath\rho]}=0$ identically, on shell or off — the Bianchi identity, which constrains nothing and stands to the field equation as $\mathrm{d}F=0$ stands to the inhomogeneous Maxwell equation.

And the variation does not give the fixing term or the ghost term: those are added so that the quadratic kernel inverts, their own variation is the BRST doublet that leaves the physical content unchanged, and the price of adding them is a parameter and eight ghosts. The adjoint current is covariantly conserved and not ordinarily conserved, so no strong charge exists; the stress tensor's trace is the anomaly, which is where the strong sector's mass scale comes from.

### 5. The ledger: imported against derived

| Item | Status |
|---|---|
| the group $\mathrm{SU}(3)$ and the triplet | imported — not available in the biquaternions |
| the value $N_c=3$ | imported — measured four ways, no derivation here |
| the Gell-Mann matrices and the tensors $f_{abc}$, $d_{abc}$ | imported, and computed explicitly as a check |
| the Lagrangian and its four pieces | imported — standard theory transcribed |
| the covariant derivative and the curvature identity | imported, and verified as a matrix identity |
| the Feynman rules and their signs | derived from the Lagrangian in this article |
| the group factors $4/3$, $3$, $1/2$ | derived from $N_c=3$ and the trace normalisation |
| the Ward identity of the three-gluon vertex | imported, and verified |
| the sign rule $\sum_{\imath}X_{\imath}Y_{\imath}=-X\cdot Y$ | derived in the algebra |
| transversality of the gluon propagator | derived in the algebra |

What the algebra can host is precise: the projector structure of the propagator, the sign rule and the reality conditions are biquaternionic objects, the octet is not — it lives in $M_2(\mathbb{B})\cong M_4(\mathbb{C})$, where a three-dimensional subspace can be found. And what the article does not do: it does not derive $N_c$, does not confine, does not compute a cross section, and does not run the coupling.

## Five-Sentence Summary

1. QCD is one Lagrangian with four pieces — connection kinetic, quark, fixing and ghost — and four vertices, all fixed by the single coupling $g_s$ because the field strength is a commutator.
2. The fixing and ghost terms are not optional, since the quadratic kernel is otherwise uninvertible, and the $\theta$ term is a total derivative with no perturbative effect.
3. The number of colours is not in the Lagrangian: $N_c=3$ is measured by the $R$ ratio reaching $11/3$ against $3.9$, by the $\pi\to\gamma\gamma$ width scaling as $N_c^2$, by the $Z$ hadronic ratio $20.77$, and by the existence of a baryon built from the antisymmetric $\epsilon$.
4. The representations are the triplet, antitriplet and octet, with $C_F=4/3$, $C_A=3$, $T_R=1/2$, and the gluon's $11C_A/3$ beating the quark's $4T_R/3$ by $16.5$ is why the coupling falls.
5. The framework supplies only the sign rule and the projectors; the group, the number three, the matrices and the Lagrangian are imported, and the Feynman rules are the part derived here.

## One-Sentence Version

QCD is one Lagrangian whose four pieces and four vertices follow from a single coupling, whose colour number three is imported from four measurements rather than derived, and whose only framework contribution is the sign rule and the projectors.

## What This Simplification Omits

- The introduction, conventions, the element-form derivation, the generator and covariant-derivative sections, the eight Gauss laws and orbit discussion, the derivation of each vertex, the group-factor algebra verified, the checks section, the summary, the notation table and the further reading.

Kept: the claim with the full Lagrangian and every symbol glossed; the standing caveat and the $\mathfrak{su}(3)$ boundary; the four pieces and the $\theta$ term; the fixing-and-ghost necessity with $\zeta$ and the propagator; the one-coupling statement; the four-vertex table with group factors and Lorentz structures; the $i$-cancellation explanation; the two $\mathrm{U}(1)$-like caveats on $N_c$; the four-measurement table with $11/3$, $3.9$, $2.451\times10^{-28}$, $20.77$; the $R$ staircase; the counting-versus-structure argument; the representations and decompositions; $C_F$, $C_A$, $T_R$ and $16.5$; the variation's two equations, the Bianchi identity and the absent fixing/ghost; the covariant-versus-ordinary conservation and the anomaly; the full imported/derived ledger; and the four things the article does not do.
