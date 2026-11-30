# __The CKM Matrix and CP Violation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-ckm-matrix-and-cp-violation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The CKM matrix is a flavour-factor operator — a $*$-unitary matrix $V=X_u^{\dagger}X_d$ on the generation label, with the algebra factor untouched — and its single CP-violating phase cannot live in the algebra's centre, because the centre acts on every generation alike, so CP violation is located entirely on the flavour factor, where it is measured by the Jarlskog invariant $J=\mathrm{Im}(V_{ud}V_{cs}V_{us}^*V_{cd}^*)$.

**Symbols:** $\tilde{\Xi}_{t,a}$ the field of type $t$ and generation $a$; $V$ the CKM matrix, $V_{ab}$ its entries; $X_u,X_d$ the unitaries diagonalising the up- and down-type mass operators; $H_u=M_u^{\mathcal{F}}M_u^{\mathcal{F}\dagger}$ and $H_d=M_d^{\mathcal{F}}M_d^{\mathcal{F}\dagger}$ the Hermitian products; $M_u^{\mathcal{F}},M_d^{\mathcal{F}}$ the mass operators on the labels; $J$ the Jarlskog invariant; $\delta$ the CP phase; $\digamma_{\mathrm{ckm},12}=\sin\theta_C\simeq0.225$ the Cabibbo angle; $A,\bar\rho,\bar\digamma_{\mathrm{wlf}}$ the Wolfenstein parameters; $N_g$ the number of generations; $\mathcal{F}$ the flavour factor.

## The Load-Bearing Ideas

### 1. The mixing is a basis change on the generation label

The charged-current term reads $\mathcal{L}_W\supset\frac{g}{\sqrt2}W_{+,\imath}\sum_{a,b}V_{ab}\tilde{\Xi}_{\mathrm{u},a}^{\dagger}i(i e_\imath\tilde{\Xi}_{\mathrm{d},b,L}\vec e_{\mathrm{spt}(\imath)})\vec e_x+\text{h.c.}$, where every factor is an element or a product of elements — the two units, the two central $i$'s, the label $L$ and the number $V_{ab}$ — and no array stands behind any of them.

The vertex is a product of two factors that do not mix: the algebra's own generator of the coordinate, $X\mapsto ie_\imath X\vec e_{\mathrm{spt}(\imath)}$ read with the label $L$, which the framework supplies exactly, and the mixing $V$, an arbitrary $*$-unitary operator on $\mathcal{F}$ with the only requirement $V\in\mathrm{U}(N_g)$.

Why it is a basis change and not a new interaction: the connection interactions are the unit on the labels times the algebra's generator, hence generation-universal, and mixing arises only because the mass operators differ between up and down types. The lepton sector has the identical structure with the PMNS matrix in the role of $V$; the values differ because the mass matrices differ, and the two mixings are independent.

### 2. The parameter count, and the phase it leaves

A general $N_g\times N_g$ $*$-unitary matrix has $N_g^2$ real parameters; rephasing the $N_g$ up-type and $N_g$ down-type quarks removes $2N_g$ but one overall phase is unobservable, leaving $(N_g-1)^2$ physical parameters, divided into $\frac{N_g(N_g-1)}{2}$ rotation angles and $\frac{(N_g-1)(N_g-2)}{2}$ CP-violating phases. For $N_g=1$ there is nothing, for $N_g=2$ there is no phase, so $N_g\ge3$ is required for CP violation. The count is a property of $\mathrm{U}(N_g)$, which the framework supplies as the norm-preserving group of the multiplicity factor — the arena, not the values.

### 3. The phase cannot be central — the framework's one structural contribution

The algebra acting on $N_g$ fields is $\mathbb{B}\otimes M_{N_g}(\mathbb{C})\cong M_{2N_g}(\mathbb{C})$, and its centre is $\mathbb{B}_C\otimes I_{N_g}$, which acts on every generation in the same way. A central phase therefore multiplies all generations by a common factor, which is a rephasing and not a mixing. The CKM phase must be an entry of the $*$-unitary matrix on $\mathcal{F}$, and its CP-odd character is a property of that matrix, not of the central structure.

A contrast with the one-generation Dirac phase: there a rotation multiplying the $L$ and $R$ parts by conjugate phases multiplies $m$ by a phase and leaves the kinetic term unchanged, so the phase is unobservable and removable. The definite negative statement follows: CP violation cannot come from the algebra, the centre or the real structure — all generation-blind or generation-diagonal — only from the flavour factor.

### 4. The mass matrices, and the absence of a dynamics

A mass term multiplies the field by a central number, and with generations that number becomes a matrix on the labels: $\tilde{\Xi}_{\mathrm{u},b}\mapsto\sum_a M_{u,ab}^{\mathcal{F}}\tilde{\Xi}_{\mathrm{u},a}$ and likewise for the down type, with the algebra factor common to both. Each matrix factorises as $M^{\mathcal{F}}=XDY^{\dagger}$ with $X,Y$ unitary and $D$ diagonal and positive, so $H_u=X_uD_u^2X_u^{\dagger}$, $H_d=X_dD_d^2X_d^{\dagger}$ and $V=X_u^{\dagger}X_d$, with $D_u=\mathrm{diag}(m_u,m_c,m_t)$ and $D_d=\mathrm{diag}(m_d,m_s,m_b)$. The right-handed unitaries $Y_u,Y_d$ drop out of $V$, which is why two sets of masses and one relative rotation carry all the information.

The framework has no equation from which $M_u^{\mathcal{F}}$ or $M_d^{\mathcal{F}}$ follows: no flavour dynamics, no symmetry and its breaking, no radiative mechanism, no higher-dimensional construction. The values are empirical.

### 5. The Jarlskog invariant, as a number and as a commutator

CP violation is measured by rephasing-invariant combinations, the simplest being $J=\mathrm{Im}(V_{ud}V_{cs}V_{us}^*V_{cd}^*)=c_{12}c_{23}c_{13}^2s_{12}s_{23}s_{13}\sin\delta$, which vanishes if and only if the theory is CP-conserving with three generations. Equivalent form: $J=\frac{\mathrm{Im}\det([H_u,H_d])}{2\prod_{i<j}(m_{ui}^2-m_{uj}^2)(m_{di}^2-m_{dj}^2)}$ with $[H_u,H_d]=H_uH_d-H_dH_u$ — the commutator is the algebraic statement that CP violation requires two non-commuting mass matrices with a complex phase, and determinant and product change sign together under relabelling so the ratio is invariant.

Recomputed with $\digamma_{\mathrm{ckm},12}=0.22500$, $A=0.826$, $\bar\rho=0.159$ and $\bar\digamma_{\mathrm{wlf}}=0.348$, the reconstructed matrix satisfies $\max|VV^{\dagger}-I_3|=2.2\times10^{-16}$ and $J=3.00\times10^{-5}$, agreeing with the quoted $J\simeq3.1\times10^{-5}$ to the rounding of the four inputs; the magnitudes come out $|V_{ud}|\simeq0.974$, $|V_{us}|\simeq0.225$, $|V_{ub}|\simeq0.004$, $|V_{cb}|\simeq0.042$, $|V_{td}|\simeq0.009$.

### 6. Wolfenstein, the six triangles, and what the values are

To order $\digamma_{\mathrm{ckm},12}^3$ the entries are $V_{ud},V_{cs}=1-\tfrac12\digamma_{\mathrm{ckm},12}^2$; $V_{tb}=1$; $V_{us}=\digamma_{\mathrm{ckm},12}$; $V_{cd}=-\digamma_{\mathrm{ckm},12}$; $V_{cb}=A\digamma_{\mathrm{ckm},12}^2$; $V_{ts}=-A\digamma_{\mathrm{ckm},12}^2$; $V_{ub}=A\digamma_{\mathrm{ckm},12}^3(\bar\rho-i\bar\digamma_{\mathrm{wlf}})$; $V_{td}=A\digamma_{\mathrm{ckm},12}^3(1-\bar\rho-i\bar\digamma_{\mathrm{wlf}})$, the imaginary part $\bar\digamma_{\mathrm{wlf}}$ being the CP-violating parameter.

Unitarity gives six orthogonality relations — three from columns, three from rows — hence six triangles, each of area $\tfrac12|J|=1.499\times10^{-5}$, and the recomputation confirmed that the relation $V_{ud}V_{ub}^*+V_{cd}V_{cb}^*+V_{td}V_{tb}^*=0$ holds to machine precision and the area identity holds for all six. The number of triangles is not the number of CP phases: $\binom{N_g}{2}$ column pairs give as many triangles, and for $N_g=3$ there are six triangles but one phase.

Rescaled by $V_{cd}V_{cb}^*$, the standard triangle has vertices $(0,0)$, $(1,0)$, $(\bar\rho,\bar\digamma_{\mathrm{wlf}})$ and angles measured by $B$-decay asymmetries, with $\sin2\beta=\frac{2(1-\bar\rho)\bar\digamma_{\mathrm{wlf}}}{(1-\bar\rho)^2+\bar\digamma_{\mathrm{wlf}}^2}$ and $\gamma=\arctan\frac{\bar\digamma_{\mathrm{wlf}}}{\bar\rho}$; the recomputation gives $\sin2\beta=0.707$, $\beta\simeq22.5^\circ$, $\gamma\simeq65.4^\circ$ and $\alpha=180^\circ-\beta-\gamma\simeq92^\circ$. The closure is a consequence of unitarity — the statement that the mixing matrix is a point of $\mathrm{U}(3)$ — and its numerical success is a property of the measured values, not a framework prediction.

The leptonic analogue is $J_{\mathrm{CP}}=\mathrm{Im}(X_{e1}X_{\imath2}X_{e2}^*X_{\imath1}^*)=c_{12}c_{23}c_{13}^2s_{12}s_{23}s_{13}\sin\delta_{\mathrm{CP}}$, an independent input; if the neutrinos are Majorana the mass matrix is symmetric, diagonalised by a single unitary $M_\jmath=U^*DU^{\dagger}$, and two additional rephasing-invariant Majorana phases appear. The CKM parameters run with the renormalisation scale like the quark masses, with standard anomalous dimensions. And $J\simeq3\times10^{-5}$ is far too small to generate the observed baryon asymmetry through electroweak baryogenesis, so any mechanism would need phases the framework does not have.

## Five-Sentence Summary

1. The CKM matrix is a $*$-unitary operator on the generation label, multiplied against the algebra's own coordinate generator, so the mixing is a basis change in flavour space and the connection stays generation-universal.
2. A general $*$-unitary matrix has $N_g^2$ parameters reduced to $(N_g-1)^2$ physical ones — $\frac{N_g(N_g-1)}{2}$ angles and $\frac{(N_g-1)(N_g-2)}{2}$ phases — so three generations are needed for any CP violation.
3. The phase must be a flavour-factor entry, because the centre $\mathbb{B}_C\otimes I_{N_g}$ acts identically on every generation and a central phase is a removable rephasing.
4. The mixing comes from $V=X_u^{\dagger}X_d$ with $H_u=X_uD_u^2X_u^{\dagger}$ and $H_d=X_dD_d^2X_d^{\dagger}$, and the framework has no dynamics to produce those mass matrices.
5. The invariant is $J=\mathrm{Im}(V_{ud}V_{cs}V_{us}^*V_{cd}^*)=\frac{\mathrm{Im}\det([H_u,H_d])}{2\prod(m_{ui}^2-m_{uj}^2)(m_{di}^2-m_{dj}^2)}$, recomputed as $3.00\times10^{-5}$ with unitarity at $2.2\times10^{-16}$, six triangles each of area $1.499\times10^{-5}$, and the values themselves empirical.

## One-Sentence Version

The CKM matrix is a flavour-factor operator whose single CP phase is forced off the algebra's centre because the centre is generation-blind, leaving CP violation entirely on the generation label where the Jarlskog invariant measures it — a structure the framework supplies, with the angles, the phase and the mass matrices transcribed as empirical inputs.

## What This Simplification Omits

- The introduction's division into established, transcribed and gap items, the reading order, the companion-article list, the CP-odd observables discussion, the rescaled-triangle derivation in full, the running details, the baryogenesis section beyond one sentence, the legacy Pauli–gamma section, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the charged-current term; the generator and the two factors; the basis-change argument and the lepton parallel; the full parameter count; the non-centrality argument with the algebra's centre and the Dirac-phase contrast; the negative statement; the label-space mass operators, the factorisation and the drop-out of the right-handed unitaries; the absence of dynamics; both forms of $J$ with the commutator reading; the recomputed $2.2\times10^{-16}$, $3.00\times10^{-5}$ and the quoted $3.1\times10^{-5}$; the five magnitudes; the full Wolfenstein table as text; the six triangles and the area $1.499\times10^{-5}$; the triangle angles and vertices; the unitarity-closure remark; the leptonic analogue with Majorana phases; the running statement; and the baryon-asymmetry shortfall.
