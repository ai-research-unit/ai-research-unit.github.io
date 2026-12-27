# __The Weak Force in Biquaternionic Form (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-weak-force-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The $V-A$ vertex is a single basis operator in the algebra — $\Gamma_{\imath}(g_V-g_A\xi)$, whose right multiplier is a sum — and its square is $\varepsilon_{\imath}(g_V^2-g_A^2)I_4$, so the vertex is nilpotent exactly when $|g_A|=|g_V|$, which is where maximal parity violation sits, while the neutral current at the measured mixing angle is far from null.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, $\vec e_j\vec e_{\imath}=-\delta_{j\imath}e_t+\sum_l\varepsilon_{j\imath l}\vec e_l$; $L_a$ and $R_b$ the left and right multiplications; $\Gamma_t=iR_{\mathrm{axf},\vec e_x}$ and $\Gamma_{\imath}=iL_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y}$ the vector vertex, $\xi=-iR_{\mathrm{axf},\vec e_z}$ the chirality operator, $\varepsilon_{\imath}$ the metric sign, $g_V$ and $g_A$ the vector and axial weights, $P_{L,R}$ the chiral projectors, and $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$ the two nilpotents of the pair.

Standing: the article treats the process level, not the carriers — the companion $W$/$Z$ article settles the bosons and states plainly that it stops at the chiral coupling. The coefficient $G_{\mathrm F}/\sqrt2=\hat g^2/(8M_W^2)$ is transcribed from the weak-force Lagrangian article, which obtains the contact $\mathcal{L}_{\mathrm{eff}}=-\frac{4G_{\mathrm F}}{\sqrt2}\sum_{\imath}\varepsilon_{\imath} J_{+,\imath}J_{-,\imath}$; with $G_{\mathrm F}=1.0920\times10^{34}$ the contact is accurate to a part per million at low momentum transfer.

## The Load-Bearing Ideas

### 1. The chiral vertex is one basis operator, and its multipliers are named

The vector vertex is one basis operator and so is the axial one, $\Gamma_{\imath}\xi$; the object the weak interaction uses is their difference, and by linearity of the right factor it is a basis operator too:

$$
\Gamma_{\imath}(g_V-g_A\xi)=g_V\Gamma_{\imath}-g_A\Gamma_{\imath}\xi ,
$$

whose two terms share the same left multiplier and differ only in the right one, so the sum is the single basis operator with the summed right multiplier — $g_Vi\vec e_x-g_A\vec e_y$ in the time component and $g_Vi\vec e_y+g_A\vec e_x$ in a spatial one.

Normalising the right multiplier to $\vec\Pi_{\mathrm{nil},+-}$ for the left-handed projector and $\vec\Pi_{\mathrm{nil},-+}$ for the right-handed one, the multiplier table reads: $\Gamma_tP_L=L_{e_t}R_{\vec\Pi_{\mathrm{nil},+-}}$, $\Gamma_xP_L=L_{-i\vec e_x}R_{\vec\Pi_{\mathrm{nil},+-}}$, $\Gamma_yP_L=L_{-i\vec e_y}R_{\vec\Pi_{\mathrm{nil},+-}}$, $\Gamma_zP_L=L_{-i\vec e_z}R_{\vec\Pi_{\mathrm{nil},+-}}$, and the $P_R$ rows the same with the signs of the spatial multipliers flipped and $\vec\Pi_{\mathrm{nil},-+}$ in place of $\vec\Pi_{\mathrm{nil},+-}$. Every left multiplier lies in the informational sector $\mathbb{B}_\Psi=\mathrm{span}_\mathbb{R}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ and every right multiplier is one of the two nilpotents of the pair, which lie on the N-null cone and in neither sector.

The idempotent pair closes: $\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}=i\vec e_x$, $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$, and $\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++}$ with $\tilde\Pi_{\mathrm{id},++}$ Hermitian — the idempotent the informational-sector article uses as the first basis vector of the spinor module.

### 2. The square identity, and nilpotency as a criterion

The square of a basis operator is the basis operator of the squares, $L_aR_bL_aR_b=L_{a^2}R_{b^2}$, so with a nilpotent right multiplier the square is carried by the left factor: $(g_Vi\vec e_x-g_A\vec e_y)^2=-g_V^2\vec e_x^2+g_A^2\vec e_y^2=g_V^2-g_A^2$, the cross term vanishing because distinct quaternion units anticommute — the same value in a spatial component, with the sign difference carried by $\Gamma_{\imath}^2=-I_4$. Hence

$$
\big(\Gamma_{\imath}(g_V-g_A\xi)\big)^2=\varepsilon_{\imath}(g_V^2-g_A^2)I_4 ,
$$

an identity checked to $2.3\times10^{-16}$ for $(g_V,g_A)\in\{(1,0),(1,\tfrac12),(1,1),(1,-1),(1,2),(1,i),(1,0.3+0.4i),(1,2-i)\}$ and $\imath=t,x,y,z$.

Three things follow. First, the chiral vertex is nilpotent and only the chiral one is: the square vanishes if and only if $g_A^2=g_V^2$, that is for $V-A$ and $V+A$ and for no other ratio; for $g_A^2\neq g_V^2$ the operator is not merely non-null but invertible, with determinant $(g_V^2-g_A^2)^2$ in each component. Second, two adjacent vertices annihilate and the index does not matter: since $\xi$ anticommutes with every frame basis operator, $P_L\Gamma_{\jmath}=\Gamma_{\jmath} P_R$, so $\Gamma_{\imath} P_L\Gamma_{\jmath} P_L=\Gamma_{\imath}\Gamma_{\jmath} P_RP_L=0$, verified for all sixteen pairs $(\imath,\jmath)$ and likewise for $P_R$ — what does the work is the value flip, one projector at each vertex, so the prohibition is about adjacency. Third, the identity is Dirac's: it is the statement $\Gamma_{\imath}\xi=-\xi\Gamma_{\imath}$, so that $\Gamma_{\imath}(g_V-g_A\xi)=(g_V+g_A\xi)\Gamma_{\imath}$.

### 3. Two rates show the two faces of the structure

The muon lifetime follows from the contact with the electron mass neglected, $\Gamma=\frac{G_{\mathrm F}^2m_\mu^5}{192\pi^3}$, giving $\tau=1.6186\times10^{37}$ against the measured $1.6257\times10^{37}$, the residual $0.44\%$ being the radiative and electron-mass corrections.

The charged pion rate is $\Gamma(\pi\to l\xi_{\mathrm{neu},l})=\frac{G_{\mathrm F}^2f_\pi^2\,m_\pi\,m_l^2}{8\pi\,}(1-m_l^2/m_\pi^2)^2$ with $f_\pi=4.2545\times10^{-21}$. The factor $m_l^2$ is the whole content of the chiral structure: the pion is spinless and the antineutrino right-handed, so angular momentum forces the charged lepton into the wrong helicity, which the $V-A$ vertex meets with one power of the mass for the one value flip. Hence

$$
\frac{\Gamma(\pi\to e\xi_{\mathrm{neu},e})}{\Gamma(\pi\to\mu\xi_{\mathrm{neu},\imath})}=\frac{m_e^2}{m_\mu^2}\frac{(1-m_e^2/m_\pi^2)^2}{(1-m_\mu^2/m_\pi^2)^2}=1.2833\times10^{-4},
$$

against the measured $1.2300\times10^{-4}$, which is $0.958$ times the tree-level value, the $4.3\%$ being the $O(\alpha)$ radiative correction. Agreement to four percent in a number spanning five orders of magnitude — and zero for a pure $V$ — is the article's empirical anchor.

### 4. The neutral current is not null

The neutral current has the same shape with the weights the theory supplies, $g_V=T_3-2Q\sin^2\theta_W$ and $g_A=T_3$, so the criterion gives a null vertex only at $|g_A/g_V|=|1-4\sin^2\theta_W|^{-1}$ — and at the measured angle the bracket $Q_{W,e}=1-4\sin^2\theta_W$ is a number near a thirteenth, so the ratio is far from one and the vertex is invertible, with determinant $(g_V^2-g_A^2)^2$ at that ratio.

Nullness would need $4\sin^2\theta_W=0$ or $4\sin^2\theta_W=2$. This is not a defect of the framework but a statement about the theory with a measured face: $1-4\sin^2\theta_W$ is the electron's weak charge that the parity-violating asymmetry is proportional to, and the asymmetry is small because the vector coupling is small. A vertex is null when its two chiral halves carry equal weight: the charged current is null, the neutral current is not, and the difference between them is the mixing angle — which the framework does not derive but imports.

### 5. Parity, the mass, and what nilpotency forbids

Parity is the internal factor $\varsigma_{\mathrm{pty}}=iR_{\vec e_x}$, satisfying $\varsigma_{\mathrm{pty}}P_R=P_L\varsigma_{\mathrm{pty}}$, and it reverses the axial weight: $\varsigma_{\mathrm{pty}}\Gamma_t(g_V-g_A\xi)\varsigma_{\mathrm{pty}}=\Gamma_t(g_V+g_A\xi)$ and $\varsigma_{\mathrm{pty}}\Gamma_{\imath}(g_V-g_A\xi)\varsigma_{\mathrm{pty}}=-\Gamma_{\imath}(g_V+g_A\xi)$, both verified exactly. So parity does not annihilate a chiral vertex, it exchanges $V-A$ with $V+A$; a parity-invariant theory needs $g_A=0$, the pure vector of Fermi's original coupling, and maximal violation is $|g_A|=|g_V|$.

The Dirac mass bilinear is value-odd: $\tilde{\Xi}_L^{\dagger}iR_{\vec e_x}\tilde{\Xi}_L=\tilde{\Xi}^{\dagger}P_LiR_{\vec e_x}P_L\tilde{\Xi}=\tilde{\Xi}^{\dagger}iR_{\vec e_x}P_RP_L\tilde{\Xi}=0$ — a mass term with nothing to pair, so a field of definite value is massless and its weak vertex is null, both read off one basis operator.

What nilpotency forbids, separated from what it does not: it does not forbid a box diagram, whose vertices are not adjacent; it does not forbid the weak interaction to act twice on one line, since a propagator or a mass between the two vertices removes the prohibition; it says exactly what the projectors say.

### 6. The asymmetry, written out

For a longitudinally polarised beam on an unpolarised target, $A_{\mathrm{PV}}=(\sigma_L-\sigma_R)/(\sigma_L+\sigma_R)$. It is linear in the axial coupling, because the whole effect is the interference of the $Z$ with the photon: one power of $G_{\mathrm F}$ from the collapsed propagator, one factor $1/\alpha$ from the two photon vertices, and the product $g_{V,e}g_{A,e}=\tfrac14Q_{W,e}$.

$$
A_{\mathrm{PV}} = -\,m_eE_{\mathrm{beam}}\,\frac{G_{\mathrm F}}{\sqrt2\,\pi\alpha}\,
\frac{4\sin^2\theta}{\left(3+\cos^2\theta\right)^2}\,Q_{W,e},
\qquad Q_{W,e}=1-4\sin^2\theta_{\mathrm W}.
$$

$E_{\mathrm{beam}}$ is the **laboratory** energy, $\theta$ the centre-of-mass angle; the $Q^2=2m_eE_{\mathrm{beam}}y$ factor is where both enter. Since $A_{\mathrm{PV}}\propto Q_{W,e}$, the asymmetry vanishes at $\sin^2\theta_{\mathrm W}=\tfrac14$ where the vertex is purely axial — **not** where the vertex is null. Two different zeros.

Of order $10^{-7}$: SLAC E158 measured $-131\pm14\pm10$ ppb; MOLLER at Jefferson Laboratory, $E_{\mathrm{beam}}=3.5944\times10^{-19}$, targets $-4\times10^{-8}$. The framework supplies the criterion (the interference is odd under the chirality operator) and imports $G_{\mathrm F}$, $M_Z$ and $\sin^2\theta_{\mathrm W}$: the asymmetry tests the imported mixing angle, not the algebra.

### 7. What is supplied and what is imported

| Item | Status |
|---|---|
| The vector vertex as a basis operator | Supplied: $\Gamma_{\imath}$, the corpus's frame basis operator |
| The axial vertex as a basis operator | Supplied: $\Gamma_{\imath}\xi$, with a non-nilpotent multiplier |
| The chiral vertex as a single basis operator | Supplied: the multiplier table, verified exactly |
| Nilpotency of the chiral vertex | Supplied: $(g_V^2-g_A^2)\Gamma_{\imath}^2$, zero at $\lvert g_A\rvert=\lvert g_V\rvert$ only |
| The idempotent pair as the right multipliers | Supplied: $\vec\Pi_{\mathrm{nil},+-}$ for $L$, $\vec\Pi_{\mathrm{nil},-+}$ for $R$ |
| Maximal parity violation | Supplied: the null condition is $\lvert g_A\rvert=\lvert g_V\rvert$ |
| The contact coefficient $G_{\mathrm F}/\sqrt2=\hat g^2/(8M_W^2)$ | Transcribed: standard input |
| The muon lifetime and the pion ratio | Transcribed and recomputed: $1.6186\times10^{37}$ and $1.2833\times10^{-4}$ |
| The coupling $g$ and the $W$ mass | Imported: the framework has no scale |
| The choice that only $L$ couples | Not supplied: an input, not a consequence |
| A chiral connection action | Gap: the framework's own group is central and therefore vector-like |
| Generations, mixing, CP, $V_{ud}$ and mixing-matrix unitarity | Outside: no mechanism in the algebra |

The rows from the coupling downward decide the verdict: the framework's account is an account of the shape of the vertex, and it is exact; what it does not have is the scale, the selection of $L$, and a non-central action — the obstruction being that a central element acts as a scalar.

## Five-Sentence Summary

1. The vector and axial vertices are each a basis operator, and their difference is one basis operator whose right multiplier is the sum $g_Vi\vec e_x-g_A\vec e_y$.
2. Its square is $\varepsilon_{\imath}(g_V^2-g_A^2)I_4$, checked to $2.3\times10^{-16}$, so it is nilpotent exactly at $|g_A|=|g_V|$ and invertible otherwise, while adjacent vertices annihilate for all sixteen index pairs because each carries a value flip.
3. The two rates — $\tau=1.6186\times10^{37}$ against $1.6257\times10^{37}$, and the pion ratio $1.2833\times10^{-4}$ against $1.2300\times10^{-4}$ — test the normalisation and the single value flip of that structure.
4. The neutral current is not null, because its weights make the ratio $1/|1-4\sin^2\theta_W|$ and the electron's weak charge is near a thirteenth, so the asymmetry is small but nonzero.
5. Parity reverses the axial weight rather than annihilating the vertex, the mass bilinear is odd under the chirality operator, and what the framework lacks is the scale, the choice that only $L$ couples, and a non-central action.

## One-Sentence Version

In the algebra the $V-A$ vertex is a single basis operator with a nilpotent right multiplier, nilpotent exactly when the axial and vector weights are equal — which is maximal parity violation — and this shape reproduces the muon and pion rates to a few percent while leaving the scale, the left-handedness and a chiral action to be imported.

## What This Simplification Omits

- The introduction's framing and its bullets, the explicit current $J_{+,\imath}=\tilde{\Xi}_{\mathrm{u}}^{\dagger}iR_{\vec e_x}\mathbf{g}_{\imath}(1-\mathsf{V}_{\mathrm{vol}})\tilde{\Xi}_{\mathrm{d}}$ and the derivation of the $\sqrt2$ from the ladder, the normalisation-non-uniqueness remark, the summary, the notation table and the further reading.

Kept: the claim; the symbol list and algebra relations; the standing statement including the transcribed coefficient and $G_{\mathrm F}$; the contact formula; the chiral vertex decomposition; the full multiplier table in words with both sectors and the null-cone remark; the Peirce closure with all three products; the square-of-basis-operators rule and both component computations; the identity with the $2.3\times10^{-16}$ check over all eight weight pairs; the three consequences including invertibility, determinant, the sixteen-pair annihilation and Dirac's anticommutation; both rates with $f_\pi$ and the $0.44\%$ and $4.3\%$ residuals; the neutral current's weights, ratio, weak charge and the "not a defect" reading; the parity identities and the $g_A=0$ condition; the mass bilinear's vanishing; the three things nilpotency does not forbid; and the full status table.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the weak isospin, and the projection read is the value of the doublet.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
