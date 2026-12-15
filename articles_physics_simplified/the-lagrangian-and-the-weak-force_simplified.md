# __The Lagrangian and the Weak Force (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-lagrangian-and-the-weak-force.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The four-fermion contact is not a model but what the charged-current action becomes when the $W$ is solved for: the Gaussian elimination is exact, and only the momentum expansion is an approximation, giving $S_{\mathrm{eff}}=-\frac{G_F}{\sqrt2}\int d^4r\sum_{\imath} J_{+,\imath}J_{-,\imath}$ with $\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}$.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Symbols:** $W_{\pm,\imath}$ the complex massive vector fields with mass $M_W=2.6265\times10^{-18}$, $W_{+,\imath\jmath}=\partial_{\imath} W_{+,\jmath}-\partial_{\jmath} W_{+,\imath}$ its curvature, $J_{+,\imath}=\bar{\tilde{\Xi}}_{\mathrm{u}}\,\mathbf{g}_{\imath}(1-\mathsf{V}_{\mathrm{vol}})\tilde{\Xi}_{\mathrm{d}}$ the charged current with $\mathrm{u}$ and $\mathrm{d}$ the upper and lower members of a doublet and $J_{-,\imath}=J_{+,\imath}^{\dagger}$, $g$ the coupling, and $G_F=1.0920\times10^{34}$ the Fermi constant.

The action is

$$
S=\int d^4r\Bigl[-\tfrac12\sum_{\imath,\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}+M_W^2\sum_{\imath} W_{+,\imath}W_{-,\imath}-\frac{\hat g}{2\sqrt2}\sum_{\imath}(W_{+,\imath}J_{+,\imath}+W_{-,\imath}J_{-,\imath})\Bigr],
$$

whose stationarity conditions are the $W$'s own equations and whose third term is the vertex.

Standing: the current, its $V-A$ form and every rate are standard; the corpus contributes the identification of the projection with the algebra's chirality operator and the exactness statement for the contact.

## The Load-Bearing Ideas

### 1. Solving for $W$ gives the contact, exactly up to the expansion

In the unitary fixing condition the $W$'s equation is algebraic in momentum space, $(-k^2+M_W^2)W_{+,\imath}(k)=\frac{\hat g}{2\sqrt2}J_{+,\imath}(k)$ — with $k$ the momentum — so $W_{+,\imath}(k)=\frac{\hat g}{2\sqrt2}J_{+,\imath}(k)/(M_W^2-k^2)$.

Substituting back gives the non-local effective action $S_{\mathrm{eff}}=-\frac{\hat g^2}{8}\int d^4r\,d^4r'\sum_{\imath} J_{+,\imath}(r)G(r-r')J_{-,\imath}(r')$ with $G(k)=1/(M_W^2-k^2)$: the Gaussian integration is exact, and no approximation has entered.

The approximation is the momentum expansion. For $|k^2|\ll M_W^2$, $G(k)=M_W^{-2}(1+k^2/M_W^2+\cdots)$, and the leading term gives the contact with a correction $O(\partial^2/M_W^2)$ suppressed by $k^2/M_W^2$. At a momentum transfer of $3.2644\times10^{-21}$ that ratio is $1.55\times10^{-6}$, so the contact is accurate to a part per million for nuclear beta decay — which is why the $W$ is never seen as a propagating degree of freedom there.

The coefficient is counted, not remembered: the interaction carries $\frac{\hat g}{2\sqrt2}$, squaring gives $\frac{\hat g^2}{8}$, the eliminated mass supplies $M_W^{-2}$, so the contact is $-\frac{\hat g^2}{8M_W^2}J_+J_-$ and that coefficient is $\frac{G_F}{\sqrt2}$ with no further factor.

### 2. The contact is a limit with a scale, and that scale is a mass

The expansion parameter $k^2/M_W^2$ sets a scale below which the contact may be used, and the scale is not a convention: it is the mass of the field that was eliminated, and every process has a momentum transfer comparable with it.

The contact amplitude grows with energy and eventually violates unitarity, at $\sqrt{s}\lesssim4\pi\,M_W/g$ — the scale at which the $W$ must be restored, a consequence of the contact's dimension and the technical statement of the theory's upper limit. The bound sits below the Planck scale and above the weak scale, and that wide window, from nuclear momenta to the $W$ mass, is why the four-fermion theory was a complete description for forty years.

In the unitary fixing condition the $W$'s three polarizations are all physical and its constraint removed the fourth, so the eliminated field carried no constraint into the contact; in a covariant fixing condition the Goldstone would appear in the contact's corrections.

### 3. The vertex is chiral, the coefficient is a ratio of two numbers

The interaction's structure is fixed by the algebra's projection onto one value — the right multiplication by $\vec e_z$, whose component form is $(1-\mathsf{V}_{\mathrm{vol}})$ — and its strength by the ratio $\hat g^2/M_W^2$; neither is a new parameter.

This is the one place where a weak-interaction statement is exact in the algebra and not transcribed: the projection is an algebraic operation and the current an algebra bilinear, so the vertex is carried, while the mass and the coupling are not — the article's status is therefore mixed.

What the structure predicts: $\Gamma(\pi\to e\xi_{\mathrm{neu}})/\Gamma(\pi\to\mu\xi_{\mathrm{neu}})=m_e^2/m_\mu^2$ at leading order, the $(1-m_l^2/m_\pi^2)^2$ phase space, and the $m_\mu^5$ scaling of the muon rate — all three consequences of the $V-A$ vertex and the contact, all three confirmed to a few per cent. What it does not predict: the value of $G_F$, the value of $M_W$, and the existence of the neutral current.

### 4. The charged current is the ladder current, and the weak isospin current is not conserved by the vacuum

Before breaking, the fermion sector is invariant under global $\mathrm{SU}(2)_L$ with Noether currents $J_{a,\imath}=\bar{\tilde{\Xi}}\mathbf{g}_{\imath}\tau_a\tilde{\Xi}$; the ladder combinations $J_{\pm,\imath}=J_{1,\imath}\mp iJ_{2,\imath}$ are the charged currents, and the $W$'s interaction term is what making the symmetry local does to them.

The charged current is conserved in the massless limit and fails to be conserved when the fermions have mass, because a mass term couples the two values and the current is one of them; the divergence is proportional to the mass. The axial current's divergence contains the triangle anomaly, which cancels between the doublet's members in the Standard Model. Translation invariance gives $T_{\imath\jmath}$ with fermion and $W$ contributions, nonzero trace because of the mass. And no conserved charge survives the breaking except the electric charge: the weak isospin current is not conserved by the vacuum, which is the same statement as the $W$'s mass.

### 5. What the principle adds and what it relabels

Adds: the elimination as a variation — the contact is what the action becomes when one field is solved for, the derivation being one line and exact up to the momentum expansion; the coefficient's origin, $G_F$ being $\hat g^2/(8M_W^2)$ and not a fundamental constant; and the natural cut-off, visible as the eliminated mass. Relabels: Fermi's theory is not a separate theory but the low-energy limit of the charged-current action; the $V-A$ vertex is not an empirical rule but the algebra's projection onto one value; the unitarity bound is not a failure of the model but the statement of where the eliminated field must return. The distinction that matters: the action is local and the effective action is not.

## Five-Sentence Summary

1. The $W$'s Proca action plus the charged-current vertex yields, on solving for $W$, a non-local effective action whose Gaussian integration is exact.
2. Expanding the propagator $1/(M_W^2-k^2)$ for $|k^2|\ll M_W^2$ gives the four-fermion contact with $\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}$, the correction being suppressed by $k^2/M_W^2$ — $1.55\times10^{-6}$ at $3.2644\times10^{-21}$.
3. The contact is valid only below the $W$ mass and violates unitarity at $\sqrt{s}\lesssim4\pi\,M_W/g$, a window from nuclear momenta to the weak scale that explains forty years of the four-fermion description.
4. The $V-A$ structure is the algebra's projection onto one value and is exact, while $M_W$, $g$ and therefore $G_F$ are transcribed from the electroweak sector.
5. The predicted ratios $m_e^2/m_\mu^2$, the $(1-m_l^2/m_\pi^2)^2$ phase space and the $m_\mu^5$ scaling follow, whereas $G_F$, $M_W$ and the neutral current do not.

## One-Sentence Version

Eliminating the $W$ from its own charged-current action is an exact Gaussian integration that becomes the four-fermion contact $-\frac{G_F}{\sqrt2}J_+J_-$ with $G_F/\sqrt2=\hat g^2/(8M_W^2)$ once momenta are small against the $W$ mass, and the vertex is exact in the algebra while its strength and the mass are imported.

## What This Simplification Omits

- The introduction's placing of the article in the electroweak sector, the conventions section, the open question on whether the $(1-\mathsf{V}_{\mathrm{vol}})$ projection is derivable, the summary, the notation table and the further reading.

Kept: the claim and the full action with every symbol and both constants; the standing; the momentum-space equation and its solution; the exact non-local action with the propagator; the expansion, the $O(\partial^2/M_W^2)$ correction and the $1.55\times10^{-6}$ at $3.2644\times10^{-21}$; the coefficient counting; the scale and unitarity bound $4\pi\,M_W/g$ with the forty years; the unitary-versus-covariant fixing remark; the chiral vertex as the algebra's projection with the mixed-status statement; all three predicted ratios; the three non-predictions; the $\mathrm{SU}(2)_L$ currents, the ladder combinations and the mass-proportional divergence; the anomaly cancellation and the trace remark; the non-conservation of weak isospin by the vacuum; and the adds-and-relabels ledger.
