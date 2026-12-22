# __The Field Equations of the Yukawa-Free Standard Model: Yang-Mills, Massless Dirac and Klein-Gordon__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-field-equations-of-the-yukawa-free-standard-model-yang-mills-massless-dirac-and-klein-gordon.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The equations are Yang–Mills for gluons and weak bosons, Maxwell/Proca for neutral vectors, massless Dirac for all fermions and gauged Klein–Gordon for the doublet, with no Yukawa source.

## The Load-Bearing Ideas

1. **Gauge equations.** $D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath}$, $D_{\imath} W_{a,\imath\jmath}=gj_{a,\jmath}$, $\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}j_{Y,\jmath}$.
2. **Fermion equation.** $\mathbf D\psi_f=0$ for every Weyl component; no mass term.
3. **Scalar equation.** $D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0$; around vacuum $(\partial^2+m_h^2)h=0$.
4. **Broken vectors.** Proca equations with $M_W,M_Z$; photon obeys Maxwell.
5. **Currents.** Non-abelian currents covariantly conserved; hypercharge current ordinarily conserved.
6. **Constraints.** Gauss laws preserved by current conservation.

## Preserved Numbers and Qualifications

No scalar–fermion source exists because the Yukawa coupling is zero. The scalar current is quadratic in $H$ and enters weak and hypercharge equations.

## The Main Equation

$$
\boxed{\;
D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath},\quad
D_{\imath} W_{a,\imath\jmath}=gj_{a,\jmath},\quad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}j_{Y,\jmath},\quad
\mathbf D\psi_f=0,\quad
D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0.\;}
$$

## Additional Review Points

- The Yang–Mills equation is $D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath}$ with $D_{\imath} G_{A,\imath\jmath}=\partial_{\imath} G_{A,\imath\jmath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$.
- The massless Dirac equation is $i\gamma_{\imath} D_{\imath}\psi_f=0$ with $D_{\imath}$ in the appropriate colour, weak and hypercharge representation; there is no mass term.
- The scalar equation is $D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0$; the vacuum satisfies $H^\dagger H=v^2/2$ with $v^2=\mu^2/\lambda$.
- In the broken phase the equations are Maxwell for $A_{\imath}$, Proca for $Z_{\imath}$ and $W_{\pm,\imath}$, and Yang–Mills for the massless gluons.
- The absence of Yukawa terms means there is no fermion mass source in the Dirac equation and no $h\bar ff$ source in the scalar equation.

## Key Checks and Limits

**Derivation snapshot.** Vary the action with respect to $G_{A,\imath}$ to obtain $D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath}$ with colour current $j_{A,\jmath}=\bar q\mathbf (g^{-1})_{\jmath} T_{A}q$; the covariant divergence includes the $f_{ABC}$ term. Vary with respect to $W_{a,\imath}$ and $B_{\imath}$ to obtain the weak and hypercharge equations; in the broken phase the neutral system reduces to Maxwell for the photon and Proca for the $Z$. Vary with respect to the fermion fields to obtain the massless Dirac equation $\mathbf D\psi_f=0$, with the covariant derivative in the appropriate representation and no mass term. Vary with respect to $H^\dagger$ to obtain $D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0$; in the broken phase the radial mode obeys $(\partial^2+m_h^2)h=0$. Check the Bianchi identities $D_{\imath}\tilde G_{A,\imath\jmath}=0$ and the weak counterpart, which follow from the curvature definitions. Check current conservation: colour and electromagnetic currents are covariantly conserved and the total energy-momentum tensor is conserved.

**Counting check.** The field equations involve $g_s,g,g_{\mathrm Y},\mu^2,\lambda$ (or $g_s,g,g_{\mathrm Y},v,m_h$ in the broken phase); no fermion mass term and no theta term appears. The fields are twelve gauge bosons, $45$ massless Weyl components and one complex scalar doublet; all Yukawa matrices vanish.

**Limit check.** Restoring the Yukawa matrices adds $m_f$ to the Dirac equation and $h\bar ff$ terms to the scalar equation; the gauge equations are unchanged in structure. Deleting the weak and scalar fields leaves the QCD+QED equations: Yang–Mills with colour current, Maxwell with electric current, and massless Dirac for quarks and charged leptons. Setting all couplings to zero leaves the free equations $\partial_{\imath} F_{\imath\jmath}=0$, $\partial^2H=0$ and $i\partial\!\!\!/\psi=0$.

**Consistency check.** Verify the covariant divergence: $D_{\imath} G_{A,\imath\jmath}$ includes the $g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$ term required for gauge covariance. Verify the scalar equation sign: varying $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ gives $-\mu^2H+2\lambda(H^\dagger H)H$, so the vacuum has $v^2=\mu^2/\lambda$. Verify that the fermion equation is massless: the operator has one derivative and no constant-term mass matrix; the propagator is $i k\!\!\!/(k^2+i\epsilon)$. Verify the Bianchi identity $D_{\imath}\tilde G_{A,\imath\jmath}=0$, which holds identically for the defined curvature.

**Place in the category.** This simplified account keeps the claim, the main equation, the load-bearing facts and the limits; the full article supplies the detailed derivation, the consistency audit, the internal links and the convention notes.

## Why This Article Is Longer Than a Bare Definition

The full article defines every symbol, writes the expanded equations and vertices, separates the classical density from the promoted quantum action where relevant, and states the parameter ledger, the sign conventions and the limits that connect this slot to the parent Standard Model and to the neighbouring categories. The simplified version keeps those load-bearing facts and compresses the derivation; it does not introduce a different convention.

**Parent and neighbour check.** Field equations: gauge, fermion and scalar sectors — Yang–Mills with colour current, Maxwell/Proca for neutral vectors, massless Dirac and gauged Klein–Gordon. Sources: fermion current and scalar potential — no fermion mass source and no Yukawa source; scalar source is $\mu^2H-2\lambda(H^\dagger H)H$. Restoring Yukawa couplings gives the Standard Model parent with massive fermions; deleting fields or interactions gives the QCD+QED, Bosonic Electroweak, Yukawa-free Electroweak or Free Layer boundary described above. The massless chiral fermions remain unless explicitly deleted, so the gauge beta functions keep their fermion-loop contributions whenever the corresponding gauge group and matter are present.

## Five-Sentence Summary

The gauge equations are Yang–Mills with fermion and scalar currents. The fermion equations have no mass term. The scalar obeys a gauged Klein–Gordon equation. In the broken phase $W$ and $Z$ obey Proca equations. No Yukawa source appears.

## One-Sentence Version

Standard Model field equations with massless chiral fermions, a gauged scalar doublet and no Yukawa coupling.

## What This Simplification Omits

The explicit current definitions and constraint analysis.

The full article derives each equation by variation, writes the covariant divergences and Bianchi identities, and discusses the broken-phase Proca and Klein–Gordon limits.
