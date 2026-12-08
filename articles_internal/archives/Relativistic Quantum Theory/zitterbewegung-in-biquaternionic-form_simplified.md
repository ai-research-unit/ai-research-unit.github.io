# __Zitterbewegung in Biquaternionic Form (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="zitterbewegung-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Zitterbewegung is the oscillatory part of the Dirac particle's position, arising as the interference of the positive- and negative-frequency branches with frequency $2\cdot2\pi\nu_t^{\prime}$ (twice the mass rate at rest), and the biquaternion framework derives and numerically confirms it — but the test of whether the two energy branches are the algebra's two sectors fails: the energy sign is fixed by a map that multiplies on the right, the sector by a conjugation of the value, so what survives is a relation of scale and phase, not of identity.

**Symbols:** $\mathbb B$ the biquaternion algebra with $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$, the informational (Hermitian) and material sectors, exchanged by multiplication by the central $i$; $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ the field with its two chirality parts; $\tilde\nabla_\Phi$ the corpus gradient with $(\tilde\nabla_\Phi)^{\natural}$ its conjugate; $\nu_m=m$ the mass wave number, $m$ the mass, $h$ the action quantum, $r_t^{\prime}$ the material temporal coordinate; $\alpha_\imath:\tilde Q\mapsto\vec e_\imath\tilde Q\vec e_z$ and $\beta:\tilde Q\mapsto i\tilde Q\vec e_x$ the Hamiltonian maps; $p_\imath=-i\frac{1}{2\pi}\partial/\partial r_\imath$ the momentum; $H$ the Hamiltonian, $E=\sqrt{\vec p^{2}+m^{2}}$; $\theta_{\mathrm{evo}}$ the evolution angle, $\theta_{\mathrm{rst}}$ the rest-energy angle, $\theta_{\mathrm{pwt}}$ the plane-wave angle; $\flat$ the real structure; $\tilde P_\Phi$ the wave biquaternion, $\tilde R_\Phi$ the position biquaternion; $\omega_Z$ the angular frequency, $f_Z$ the ordinary one, $\nu_t^{\prime}=E $ the energy wave number.

## The Load-Bearing Ideas

### 1. The standard picture, and the exact velocity identity

The dynamics is the parent's pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, read first order in time as $i\frac{1}{2\pi}\frac{\partial\tilde\Xi}{\partial r_t^{\prime}}=H\tilde\Xi$ with $H=\sum_\imath p_\imath\alpha_\imath+\beta m$. The maps satisfy $\{\alpha_j,\alpha_\imath\}=2\delta_{j\imath}\mathrm{id}$, $\{\alpha_\imath,\beta\}=0$, $(\alpha_\imath)^{2}=\mathrm{id}$, so the velocity $\alpha_\imath$ has eigenvalues $\pm1$ and $H$ has $\pm E$; and $\beta$ multiplies on the right only, while no left multiplication by an element of $\mathbb B$ does what it does. Because $\{\alpha_\imath,H\}=2cp_\imath\mathrm{id}$, the Heisenberg velocity is exact: $\alpha_\imath(r_t^{\prime})=\frac{cp_\imath}{H}+\exp(i\theta_{\mathrm{evo}})(\alpha_\imath(0)-\frac{cp_\imath}{H})\exp(-i\theta_{\mathrm{evo}})$, the first term the constant drift velocity, the second the trembling, with $cp_\imath/H$ denoting the operator $cp_\imath H^{-1}=cp_\imath H/E^{2}$ and not a multiple of the identity. On the two energy branches the oscillating factor's eigenvalues are $\exp(\pm2\pi 2iEr_t^{\prime} )$, so integrating gives $r_\imath(r_t^{\prime})=r_\imath(0)+\frac{p_\imath}{H}r_t^{\prime}-\frac{ih}{4\pi H}(\exp(2i\theta_{\mathrm{evo}})-1)A_\imath$. At rest $H=\beta m$ and the oscillating term has frequency $2\,2\pi\nu_m$ and amplitude of order $\frac{1}{4\pi\nu_m}$, half of one radian of the mass phase. The interpretation of the result is contested and the article does not settle it: three positions are in the literature — that the trembling is an artefact of forcing a single-particle interpretation on a theory with both energy signs, since the Foldy–Wouthuysen mean position has no trembling at leading order; that it is not entirely empty, since the same elimination of the negative-frequency part that produces the mean position leaves the Darwin term at the next order in $1$, the two being two faces of the same admixture; and that in quantum field theory the single-particle position operator is not fundamental, so the free-field effect is not directly observable and is reinterpreted, absorbed in some treatments and in others associated with virtual pair creation and annihilation — none of which denies the algebra, they disagree about what it describes.

### 2. The biquaternionic setting and the recomputation

The field is one element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ of $\mathbb B$; the plane-wave solutions are $\tilde\Xi=\tilde\Xi_0\exp(i\operatorname{S}(\tilde P_\Phi\tilde R_\Phi^{\natural})2\pi)$ with $\tilde P_\Phi=ie_tE+\vec\nu_\Phi$ and $\tilde R_\Phi=e_t(ir_t^{\prime})+\vec r$, subject to the single mass-shell condition $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^{2}$. Its two roots are $\tilde\Xi^{(+)}=\tilde\Xi_0^{(+)}\exp(-i2\pi E r_t^{\prime}-\vec p\cdot\vec r)$ and $\tilde\Xi^{(-)}=\tilde\Xi_0^{(-)}\exp(+i2\pi E r_t^{\prime}-\vec p\cdot\vec r)$, with $E=+\sqrt{\vec p^{2}+m^{2}}$. The real structure is diagonal on the sectors: $\flat$ acts as $-1$ on $\mathbb B_\Psi$ and $+1$ on $\mathbb B_\Phi$, preserving each. The generators in basis operators satisfy $(iR_{\mathrm{axf},\vec e_x})^{2}=\mathrm{id}$, $(iL_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y})^{2}=-\mathrm{id}$ and their anticommutator vanishes, giving the frame's sign pattern $\varepsilon=(1,-1,-1,-1)$; the product of the time map with a spatial map reproduces the $\alpha_\imath$ of the standard picture. The identity was checked by direct computation on a case chosen independently of the rest case, momentum $\vec p/m=(0.3,0.2,-0.1)$ so $|\vec p|=0.374\,m$. The frequency is $2\cdot2\pi\nu_t^{\prime}$ on general grounds: for the electron, with $m_e=1.6697\times10^{-23}$ and $h=6.62607015\times10^{-34}$, the rest value is $\omega_{Z,\mathrm{rest}}=2\cdot2\pi\nu_{m_e}=2.098\times10^{-22}$ and $f_Z=3.3393\times10^{-23}$, the standard value; and on a relativistic case with Lorentz factor $2$, so $E=2m$, the formula gives $4\cdot2\pi\nu_m=4.196\times10^{-22}$. This derivation uses the map $\beta$ that multiplies on the right, and no left multiplication does what it does.

### 3. The one genuinely algebraic statement: scale and phase

The rest-energy phase rotates the sectors into one another: factoring out the rest energy gives $\exp(-i\theta_{\mathrm{rst}})=\cos(\,2\pi\nu_mr_t^{\prime})e_t-\sin(\,2\pi\nu_mr_t^{\prime})(ie_t)$, whose two terms lie in different sectors, $e_t\in\mathbb B_\Psi$ and $ie_t\in\mathbb B_\Phi$ (an imaginary scalar being anti-Hermitian); with $\theta_{\mathrm{rst}}=r_t^{\prime}2\pi\nu_m$ the phase is a rotation between $\mathbb B_\Psi$ and $\mathbb B_\Phi$ at the rate $\nu_m$. The Zitterbewegung frequency is exactly twice this rate, an algebraic relation and not an arithmetic coincidence: the oscillating factor of the velocity identity is $\exp(2i\theta_{\mathrm{evo}})=(\exp(i\theta_{\mathrm{evo}}))^{2}$; the rest-frame eigenvalues of the free-evolution phase are $\exp(\pm2\pi ir_t^{\prime}\nu_m)$, one of which is the sector rotation above. So the mass sets both the sector-rotation rate and the gap whose interference is the trembling — a relation of scale and phase.

### 4. The sector split does not do this work

| claim | status |
| --- | --- |
| trembling is interference of $\pm$-frequency branches, frequency $2\cdot2\pi\nu_t^{\prime}$ | established, standard result recomputed |
| rest-frame frequency $2\,2\pi\nu_m$, amplitude $\frac{1}{4\pi\nu_m}$ | established, checked numerically |
| $\flat$ acts with opposite signs on the two sectors | established |
| rest-energy phase rotates sectors at $\nu_m$ | established, with $\theta_{\mathrm{rst}}=r_t^{\prime}2\pi\nu_m$ |
| Zitterbewegung phase is the square of the free-evolution phase | established, hence the doubled frequency |
| $\pm$-energy parts are the two sectors | false as an identity |
| the split does work beyond relabelling the Hermitian decomposition | not established |

The test fails for structural reasons. They are splits of different objects: the energy sign separates two terms of a solution by their dependence on $r_t^{\prime}$, the sector split separates parts of the algebra by an involution. The energy sign is fixed by a multiplication on the right, namely $\beta$, the sector by a conjugation of the value. The sector split is momentum-independent, since whether an element is Hermitian is a property of the element and not of any wave it carries, while the energy sign is momentum-dependent. And the natural dictionary the corpus supplies points the other way: the parent's state construction reads an amplitude as the pure state $\frac12(e_t+i\vec u)\in\mathbb B_\Psi$. The honest conclusion: the $\mathbb B_\Psi/\mathbb B_\Phi$ split renames the Hermitian decomposition and not the $\pm$-energy decomposition of the field; the interference is between energy branches, which are not the sectors.

## Five-Sentence Summary

1. The standard picture's maps satisfy the Clifford relations, which makes the Heisenberg velocity exact as a constant drift plus a trembling term at frequency $2\cdot2\pi\nu_t^{\prime}$ and rest amplitude $\frac{1}{4\pi\nu_m}$.
2. The biquaternion plane-wave solutions obey the single mass-shell condition and split into the two frequency branches, and the recomputation reproduces the standard numerical values $2.098\times10^{-22}$ and $3.3393\times10^{-23}$.
3. The genuine algebraic result is that the rest-energy phase rotates $\mathbb B_\Psi$ into $\mathbb B_\Phi$ at the rate $\nu_m$, and the trembling frequency is its square, so the mass sets both.
4. The claim that the energy branches are the sectors fails, because the energy sign is a right multiplication and momentum-dependent while the sector is a conjugation and momentum-independent.
5. What survives is a relation of scale and phase, not of identity, and the contested interpretation of the trembling is left unsettled.

## One-Sentence Version

The Zitterbewegung is exactly derivable and numerically confirmed in the biquaternion algebra — frequency $2\cdot2\pi\nu_t^{\prime}$, rest amplitude $\frac{1}{4\pi\nu_m}$ — and the mass that sets its gap also rotates the two sectors at $\nu_m$, but the trembling is an interference of energy branches and not of the $\mathbb B_\Psi/\mathbb B_\Phi$ sectors, so the split supplies a relation of scale, not an identity.

## What This Simplification Omits

- The three contested readings in full, the composition rules for the basis maps, the derivation of the rest-energy factorisation, the electron section's cross-references, the legacy Pauli gamma section, the notation table and the further-reading list.

Kept: the claim; the symbol list; the exact velocity and position identities with their qualifications; the setting, the sign pattern and all the numerical values including the independent test momentum; the sector-rotation relation with the doubled frequency; and the seven-row verdict table with the four structural reasons for the failure.
