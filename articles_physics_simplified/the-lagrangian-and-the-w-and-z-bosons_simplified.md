# __The Lagrangian and the W and Z Bosons (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-lagrangian-and-the-w-and-z-bosons.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $W$ and $Z$ masses are not parameters of the action but products of a coupling and a vacuum value — $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2=M_W/\cos\theta_W$ — forced by the scalar's covariant kinetic term evaluated at its minimum, with the photon's masslessness the zero eigenvalue of a rank-three mass matrix and the ratio $\rho=M_W^2/(M_Z^2\cos^2\theta_W)=1$ a consequence of one doublet rather than a fit.

**Symbols:** $W_{a,\imath}$ the three $\mathrm{SU}(2)_L$ connections with $a=1,2,3$ and $\imath$ the spacetime index, $B_{\imath}$ the $\mathrm{U}(1)_Y$ hypercharge connection, $W_{a,\imath\jmath}$ and $B_{\imath\jmath}$ their curvatures, $\omicron_{\mathrm{hgs}}$ the Higgs doublet, $\tau_a$ the Pauli generators, $g$ and $g_{\mathrm Y}$ the two couplings, $Y_{\mathrm{hch}}$ the doublet's hypercharge, $v$ the vacuum value, and $\digamma_{\mathrm{qtc}}$ the quartic coupling.

Standing: the electroweak action is standard and imported whole; the corpus contributes the exact $\mathrm{U}(1)$ line, the identification of the Higgs mass formula with the abelian one, and the statement of where the algebra stops.

## The Load-Bearing Ideas

### 1. The action cannot contain the masses, so the scalar supplies them

The connection sector is $\mathcal{L}_{\mathrm{con}}=-\tfrac14\sum_{a,\imath,\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14\sum_{\imath,\jmath}B_{\imath\jmath}B_{\imath\jmath}$, with no mass term: a term $\tfrac12M^2W_{\imath} W_{\imath}$ would break the local symmetry explicitly and make the theory non-renormalizable, so the masses must come from somewhere else.

That somewhere is the scalar sector, $\mathcal{L}_{\mathrm{scalar}}=\sum_{\imath}(D_{\imath}\omicron_{\mathrm{hgs}})^{\dagger}(D_{\imath}\omicron_{\mathrm{hgs}})-\digamma_{\mathrm{qtc}}(\omicron_{\mathrm{hgs}}^{\dagger}\omicron_{\mathrm{hgs}}-\frac{v^2}{2})^2$ with $D_{\imath}=\partial_{\imath}+ig\sum_a\tau_aW_{a,\imath}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath}$: the covariant derivative is where the masses live, because when the doublet is replaced by its vacuum value the product becomes a constant matrix times $W_{\imath} W_{\imath}$.

Writing $\omicron_{\mathrm{hgs}}=\langle\omicron_{\mathrm{hgs}}\rangle+\digamma_{\mathrm{hgs}}$ and keeping quadratic terms,

$$
\sum_{\imath}(D_{\imath}\omicron_{\mathrm{hgs}})^{\dagger}(D_{\imath}\omicron_{\mathrm{hgs}})\supset\frac{v^2}{8}\Bigl[g^2(W_{1,\imath}W_{1,\imath}+W_{2,\imath}W_{2,\imath})+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\Bigr],
$$

a mass matrix for the four connections of rank three: one combination is massless, and that combination is the photon.

The diagonalisation uses $W_{\pm,\imath}=\frac{1}{\sqrt2}(W_{1,\imath}\mp iW_{2,\imath})$, $Z_{\imath}=\cos\theta_WW_{3,\imath}-\sin\theta_WB_{\imath}$, $A_{\imath}=\sin\theta_WW_{3,\imath}+\cos\theta_WB_{\imath}$ with $\tan\theta_W=g_{\mathrm Y}/g$, giving $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2=M_W/\cos\theta_W$ and $M_A=0$. The mixing angle is not a new parameter: it is $\arctan(g_{\mathrm Y}/g)$, fixed by the two couplings the action already carries — and the reason this combination is the right one is that the mass matrix in the $(W_3,B)$ plane is $\frac{v^2}{8}\bigl(\begin{smallmatrix}g^2&-gg_{\mathrm Y}\\-gg_{\mathrm Y}&g_{\mathrm Y}^2\end{smallmatrix}\bigr)$, whose determinant vanishes, so a rank-one $2\times2$ matrix leaves one zero eigenvalue.

Only three coefficients enter: two dimensionless couplings and one mass-dimensioned vacuum value, so the masses' dimensions are right by construction. The potential's coefficients are not independent of them: $\digamma_{\mathrm{qtc}}$ sets the radial mass, $v$ sets the minimum, and $\sqrt{2\digamma_{\mathrm{qtc}}}\,v$ is the Higgs mass — the one number of the sector that the action does not relate to the connection couplings.

### 2. The variation makes the currents the sources, and conservation is a consequence

Varying $W_{a,\imath}$ and integrating by parts gives $\delta S=\int d^4r\,\delta W_{a,\imath}(D_{\jmath} W_{a,\imath\jmath}-j_{a,\imath})$ with $j_{a,\imath}=\frac{g}{2}\omicron_{\mathrm{hgs}}^{\dagger}\tau_a i\!\overleftrightarrow{D_{\imath}}\omicron_{\mathrm{hgs}}+(\text{fermion terms})$, so stationarity is $D_{\jmath} W_{a,\imath\jmath}=j_{a,\imath}$ and analogously for $B_{\imath}$; varying the doublet gives the local Klein–Gordon equation $-D_{\imath} D_{\imath}\omicron_{\mathrm{hgs}}-\partial V/\partial\omicron_{\mathrm{hgs}}^{\dagger}=0$, satisfied identically at the vacuum.

The current must be conserved, $D_{\imath} j_{a,\imath}=0$, or the connection equation is inconsistent because its left side is divergenceless by the Bianchi identity — and the conservation is not assumed, it follows from the scalar's equation combined with the antisymmetry of the curvature.

The check that would catch a factor: at the vacuum $j_{a,\imath}$ vanishes for the unbroken directions and is nonzero for the broken ones, and the equation reduces to a Proca equation whose mass coefficient must be $\frac{\hat g^2v^2}{4}$ and not $\frac{\hat g^2v^2}{8}$.

### 3. Four Gauss laws, one massless mode, and a mode count that balances

Each connection brings a first-class Gauss law $D_jW_{a,0j}=j_{a,0}$, so four constraints act on eight representative components, and the three Goldstones are not removed by the constraints but absorbed as longitudinal modes:

$$
\underbrace{8}_{\text{four massless vectors}}+\underbrace{4}_{\text{four scalars}}=\underbrace{9}_{\text{three massive vectors}}+\underbrace{2}_{\text{photon}}+\underbrace{1}_{\text{radial scalar}}=12,
$$

so no mode is lost and none is added. In particles the same spectrum is five states. The photon's masslessness is the vanishing eigenvalue of the mass matrix and a constraint in the technical sense: the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ generator annihilates the vacuum, so its Gauss law survives and the field stays massless. The count is representative-independent: in the $R_\xi$ representative the Goldstones are kept with $\xi$-dependent masses and the same twelve modes over the same five states appear; in the unitary fixing they are removed and the propagators take their Proca form.

### 4. What the structure does and does not predict

It predicts the ratio $\rho=1$ and the relation $e=g\sin\theta_W$; it does not predict $v$, $g$ or $g_{\mathrm Y}$, which are three measurements written as two couplings and one scale. The two masses differ because the doublet's generators differ: $T_3=\pm\tfrac12$ gives the $W$ its $g/2$, and the neutral combination gives $\sqrt{g^2+g_{\mathrm Y}^2}$ with a factor $\tfrac12$ from the same normalisation — that $\tfrac12$ is the isospin of the scalar, not a property of the connection.

The abelian formula agrees: the corpus's charged-scalar result $M_A=\kappa v$ for a $\mathrm{U}(1)$ charge $\kappa$ reproduces $M_W=\hat g\,v/2$ with $\kappa=g/2$, the doublet component's effective charge — the check that the mass mechanism is one mechanism and not two. Reality of the action buys none of this: no mass without a vacuum, no prediction of $v$ (measured through $G_F$), and no protection of $\rho$ — $\rho=1$ requires the doublet to be a single $\tfrac12$ representation, and a second multiplet would break it, which the action permits.

### 5. The currents, and what the principle adds versus relabels

The global $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ Noether currents are $J_{a,\imath}=\frac{g}{2}\omicron_{\mathrm{hgs}}^{\dagger}\tau_a i\!\overleftrightarrow{D_{\imath}}\omicron_{\mathrm{hgs}}+\bar{\Xi}_{\mathrm{wfn}}\mathbf{g}_{\imath}\tau_a\Xi_{\mathrm{wfn}}$ and $J_{Y,\imath}=g_{\mathrm Y}Y_{\mathrm{hch}}\omicron_{\mathrm{hgs}}^{\dagger}i\!\overleftrightarrow{D_{\imath}}\omicron_{\mathrm{hgs}}+\bar{\Xi}_{\mathrm{wfn}}\mathbf{g}_{\imath} Y\Xi_{\mathrm{wfn}}$ — exactly the sources in the equations of motion, since making a global symmetry local makes its Noether current the connection's source.

The surviving combination is $J_{\mathrm{em},\imath}=J_{3,\imath}+J_{Y,\imath}$ with $Q=T_3+Y$, exactly conserved because the unbroken generator annihilates the vacuum; the charged current $J_{\pm,\imath}=J_{1,\imath}\mp iJ_{2,\imath}$ is conserved as an equation of motion but not as a symmetry of the vacuum — which is why the $W$ is massive and the photon is not. The sign is convention: $D_{\imath}=\partial_{\imath}+ig\tau_aW_{a,\imath}$ fixes it, and the opposite-sign convention would reverse every current without changing the physics. The energy–momentum trace is nonzero in the broken phase because the mass terms are not conformally invariant.

What the action adds: the masses' origin in one place; the identity of the Noether current and the equation's source; and a reason for the photon's masslessness readable off the quadratic form. What it relabels: the "Higgs mechanism" is not a mechanism added to the connection theory but what the scalar's kinetic term does when the scalar is not zero, and the action contains no separate Higgs sector; the mixing angle is not a parameter but $\arctan(g_{\mathrm Y}/g)$; the mass matrix is not diagonalised by choice, its rank being fixed by the representation content. The distinction that matters: the action is symmetric and the vacuum is not, and everything structural follows from that one sentence.

### 6. The group is the algebra's; the representation is imported

The algebra carries $\mathrm{U}(1)$ exactly and $\mathrm{SU}(2)$ exactly as well, since the compact factor is the spin group $\mathrm{Spin}(3)=S^3$; what it cannot supply is the doublet, a representation chosen independently of the spin, nor the chiral split on one letter.

## Five-Sentence Summary

1. The action forbids its own mass terms, so the masses arise when the scalar's covariant kinetic term is evaluated at the vacuum value, giving a rank-three mass matrix with one massless eigenvector.
2. The diagonalisation gives $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2=M_W/\cos\theta_W$ with $\tan\theta_W=g_{\mathrm Y}/g$, so the mixing angle is not a new parameter and $\rho=1$ follows from the single doublet.
3. The variation makes the Noether currents the sources of the connections, and their conservation follows from the scalar equation rather than being assumed, with the coefficient check fixing $\frac{\hat g^2v^2}{4}$.
4. Four Gauss laws act on eight components while the three Goldstones become longitudinal modes, so $8+4=9+2+1=12$ balances and the mode count is representative-independent.
5. The action predicts $\rho=1$ and $e=g\sin\theta_W$ but not $v$, $g$ or $g_{\mathrm Y}$, the algebra supplies $\mathrm{U}(1)$ and $\mathrm{SU}(2)$ but not the doublet, and the "Higgs mechanism" is a relabelling of what the scalar's kinetic term does.

## One-Sentence Version

The $W$ and $Z$ masses are the scalar's covariant kinetic term read at the vacuum — $gv/2$ and $\sqrt{g^2+g_{\mathrm Y}^2}\,v/2$ from one doublet, with the photon the zero eigenvalue and the mixing angle merely $\arctan(g_{\mathrm Y}/g)$ — so the action needs no mass term and forbids one, while $v$, $g$, $g_{\mathrm Y}$ and the doublet itself are imported.

## What This Simplification Omits

- The introduction's placing of the article in the electroweak sector, the conventions section, the discussion of why the scalar needs a dagger and the connections do not, the selection-rule paragraph on what local invariance forbids, the baryon- and lepton-number remark, the open question on why one doublet, the summary, the notation table and the further reading.

Kept: the claim with both masses, $\rho$, and the rank-three matrix; the symbol list; the standing; the two curvatures with no mass term and the non-renormalizability reason; the scalar Lagrangian, the covariant derivative and the vacuum expansion with $v^2/8$; the full diagonalisation and $M_A=0$; the mixing-angle and determinant arguments; the three coefficients and the Higgs mass $\sqrt{2\digamma_{\mathrm{qtc}}}\,v$; both variations, the current, the required conservation and the $\frac{\hat g^2v^2}{4}$ check; the Gauss laws and the exact $8+4=9+2+1=12$ count with the $R_\xi$ remark; the $\rho=1$ condition on one doublet; the $T_3$ and $e=g\sin\theta_W$ statements; the abelian $\kappa v$ agreement; both Noether currents, $J_{\mathrm{em}}$, the charged current's status and the sign convention; the trace remark; the adds-and-relabels ledger; the symmetric-action/asymmetric-vacuum sentence; and the $\mathrm{Spin}(3)=S^3$ limit.
