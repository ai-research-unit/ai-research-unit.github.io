# __Power Counting on a Frame (simplified)__

----> <a href="../articles_physics/power-counting-on-a-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the frame is dimensionless in the units where the Gram matrix multiplies coordinate differentials carrying length, the operator menu at mass dimension four is finite and enumerable — thirteen entries for the corpus's field content — and the three curvature squares are not independent in four dimensions, the Gauss–Bonnet combination being a total derivative, so only $R^{2}$ and the Ricci square carry dynamics while the coefficients $\Lambda$, $\alpha$ and $\beta$ remain unfixed.

**Symbols:** $\tilde E_{\Phi,\imath}$ the frame legs with Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ (dimensionless in these units), $G_{\imath\jmath}$ its inverse, $\varepsilon_{\imath}$ signature signs, $D_{\imath}$ the frame derivative; $\Xi_{\mathrm{Hig}}$ the Higgs doublet, $\tilde\Xi$ the fermion field, $\mathbf{g}_{\imath}$ the gamma matrices, $F_{\imath\jmath}$ the gauge field strength; $R_{\imath\jmath kl}$ the Riemann tensor, $R_{\imath\jmath}$ the Ricci tensor, $R$ the curvature scalar, $C_{\imath\jmath kl}$ the trace-free part, $\mathrm{GB}$ the Gauss–Bonnet density; $M$ the mass, $L$ the de Sitter length, $f=1-2M/r+r^{2}/L^{2}$, $r,\theta,\theta_{\mathrm{azm}}$ coordinates; $\Lambda$ the cosmological constant, $\alpha,\beta$ curvature-square couplings, $G$ Newton's constant, the light speed, $M_{\mathrm{VR}}$ the corpus's scale above which the local-scale conversion applies, $E$ an energy.

## The Load-Bearing Ideas

### 1. The premise: the frame is dimensionless, so the menu is finite

The Gram matrix is the metric, and the metric is dimensionless in the units where it multiplies $dx_{\imath} dx_{\jmath}$ with the coordinate differentials carrying length; so the frame is dimensionless and an action is a sum of terms of dimension four, each multiplied by a coupling that makes up the difference. With the field content the corpus has — the frame, its connection, one complex scalar doublet, one fermion generation — the menu is short enough to write out.

| Derivatives | Entries | Count |
| --- | --- | --- |
| 0 | $\Lambda$; the scalar mass $\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$; the scalar quartic $\Xi_{\mathrm{Hig}}^{4}$; the fermion quartic $(\bar{\tilde\Xi}\tilde\Xi)^{2}$; the Yukawa $\bar{\tilde\Xi}\tilde\Xi\,\Xi_{\mathrm{Hig}}$ | 5 |
| 1 | the fermion kinetic $\bar{\tilde\Xi}\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} D_{\imath}\tilde\Xi$ | 1 |
| 2 | the scalar kinetic $\sum_{\imath}\varepsilon_{\imath} D_{\imath}\Xi_{\mathrm{Hig}}D_{\imath}\Xi_{\mathrm{Hig}}^{\dagger}$; the gauge kinetic $\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$; the conformal coupling $\xi R\,\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$; $R$ itself | 4 |
| 4 | $R^{2}$; the Ricci square; the Riemann square | 3 |

Thirteen entries in all, from the cosmological constant to the three curvature squares.

### 2. The identity that trims the four-derivative list

Decomposing the curvature into trace-free and trace parts, $R_{\imath\jmath kl}=C_{\imath\jmath kl}+\frac12(g_{\imath k}R_{\jmath l}-g_{\imath l}R_{\jmath k}-g_{\jmath k}R_{\imath l}+g_{\jmath l}R_{\imath k})-\frac{R}{6}(g_{\imath k}g_{\jmath l}-g_{\imath l}g_{\jmath k})$, and squaring gives $C^{2}=R_{\imath\jmath kl}R_{\imath\jmath kl}-2R_{\imath\jmath}R_{\imath\jmath}+\frac{R^{2}}{3}$ and hence $\mathrm{GB}=R_{\imath\jmath kl}R_{\imath\jmath kl}-4R_{\imath\jmath}R_{\imath\jmath}+R^{2}$. Both identities were verified exactly, not to a tolerance, on Schwarzschild–de Sitter, $ds^{2}=-f\,dt^{2}+dr^{2}/f+r^{2}d\theta^{2}+r^{2}\sin^{2}\theta\,d\theta_{\mathrm{azm}}^{2}$ with $f=1-2M/r+r^{2}/L^{2}$, computed symbolically in $M$, $L$, $r$ and $\theta$ so the result holds for every parameter value and not at a point. The four invariants come out in closed form: $R^{2}=144/L^{4}$, the Ricci square $36/L^{4}$, the Riemann square $48M^{2}/r^{6}+24/L^{4}$, and $C^{2}=48M^{2}/r^{6}$; substituting them makes both identities vanish identically — the first because $48M^{2}/r^{6}+24/L^{4}-72/L^{4}+48/L^{4}=48M^{2}/r^{6}$, the second because $-144/L^{4}+144/L^{4}=0$. The two limiting cases are weaker checks made earlier: with $M\to0$ the metric is de Sitter, $C^{2}=0$ because de Sitter is conformally flat; with $L\to\infty$ it is Schwarzschild, $R=0$ and the Ricci square $0$, and the whole Gauss–Bonnet density is the trace-free square $48M^{2}/r^{6}$. Since the Gauss–Bonnet density is a total derivative in four dimensions — the Gauss–Bonnet theorem, quoted, not re-derived here — of the three curvature squares only two combinations carry dynamics, $\{R^{2},\ \text{Ricci}^{2}\}$, with the Riemann square fixed by the total derivative and the Euler density; in five dimensions the third entry returns, and in four, two is the number.

### 3. Why the algebra is not asked to count

Derivative order is not an algebraic property: no algebra counts derivatives — not the gauge group, not the Clifford algebra, not the tangent space — and the order of a field equation is fixed by power counting, by the demand that the equations be second order, and by renormalisability, none of which is algebraic. What the algebra is asked to do it can do: every entry in the table is a product of frame bilinears and curvature two-forms, and the corpus writes both. So the correct reading of the table is not a list of what is missing but a list of what has to be matched by coefficients once the framework's own action is written — a measurement problem rather than an algebraic one.

### 4. What the coefficients cost

Lovelock's theorem leaves two constants at second order and the two curvature squares at fourth, so the framework's gravitational action is $S=\int d^{4}x\sqrt{|\det G|}[(1/16\pi G)(R-2\Lambda)+\alpha R^{2}+\beta R_{\imath\jmath}R_{\imath\jmath}]$, with three numbers the corpus does not fix: $\Lambda$, $\alpha$ and $\beta$. One is calibrated: the Newtonian limit fixes $16\pi G$ uniquely, and the article that does it records the coefficient as calibrated rather than chosen — the strongest statement the corpus can make about a coefficient. Two are not: $\Lambda$ is measured and enters as an additive number, and $\alpha$ and $\beta$ are either zero by fiat or measured, with no observation in the corpus's own articles constraining them. The consequence for the claim that the action is "Einstein's": if $\alpha=\beta=0$ the action is the Hilbert one, and the corpus's choice is a choice — nothing in the framework selects it.

### 5. Observability, and why the corpus can postpone the choice

The curvature squares are suppressed relative to $R$ by two powers of the ratio of the field's curvature scale to the scale at which the terms are generated, and the corpus has such a scale in $M_{\mathrm{VR}}$, the scale above which the local-scale conversion applies. Any prediction depending on $\alpha$ or $\beta$ is therefore suppressed by $(E/M_{\mathrm{VR}})^{2}$ at energy $E$, so a corpus whose stated domain is below $M_{\mathrm{VR}}$ can set them to zero without contradicting itself. The cost is one observable: a theory with curvature squares predicts a different gravitational-wave dispersion and a different conformal coupling of the scalar sector, and the corpus predicts neither, so it cannot be tested against those. What is open: the count is for the corpus's present field content — adding a right-handed neutrino, an axion or a second doublet lengthens the table mechanically; and the frame-letter form of $R^{2}$ and of the Ricci square has the same defect as the frame-letter form of $R$, since the two-derivative operator is still presupposed and not produced.

## What the Article Does Not Claim

It does not claim the algebra counts derivatives: no algebra does, and the count is fixed by power counting and second-order demand. It does not claim the thirteen entries exhaust all possible field content: adding fields lengthens the table mechanically. It does not claim the three curvature squares are independent: Gauss–Bonnet is a total derivative in four dimensions. It does not claim $R^{2}$ or the Ricci square is derivable in frame letters without presupposing the two-derivative operator. It does not claim $\alpha$ or $\beta$ is determined: they are zero by fiat or measured. It does not claim the corpus predicts a gravitational-wave dispersion deviation: it predicts neither of the two observables the squares would give.

## Five-Sentence Summary

1. A dimensionless frame makes the dimension-four operator menu finite: thirteen entries for the corpus's field content.
2. The trace decomposition plus squaring gives the Gauss–Bonnet identity, verified exactly on Schwarzschild–de Sitter with four closed-form invariants.
3. Because Gauss–Bonnet is a total derivative in four dimensions, only $R^{2}$ and the Ricci square carry dynamics.
4. The algebra can write every entry but counts no derivatives, so the menu is a coefficient-matching problem, and only $16\pi G$ is calibrated.
5. Below $M_{\mathrm{VR}}$ the curvature squares are suppressed by $(E/M_{\mathrm{VR}})^{2}$, so the corpus may set them to zero at the cost of two observables.

## One-Sentence Version

The frame's dimensionless legs make the dimension-four menu thirteen finite entries, of which only $R^{2}$ and the Ricci square are dynamical in four dimensions, and what remains open is the three coefficients and the frame-letter form of the squares.

## What This Simplification Omits

- The full thirteen-row table in its original form; the detailed symbolic computation; the summary and further reading.

Kept: the claim; the symbol list; the dimension-four premise and the count of thirteen; the trace decomposition, both identities with the exact Schwarzschild–de Sitter check and all four closed-form values; the two weaker limits; the trimming and the four-versus-five-dimensional count; the power-counting point; the action with three coefficients and the calibrated one; the $(E/M_{\mathrm{VR}})^{2}$ suppression and the lost observables; the open items; every non-claim.
