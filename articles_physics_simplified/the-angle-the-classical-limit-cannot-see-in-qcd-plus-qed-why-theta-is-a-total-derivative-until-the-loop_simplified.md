# __The Angle the Classical Limit Cannot See in QCD+QED: Why $\theta$ Is a Total Derivative Until the Loop (simplified)__

----> <a href="../articles_physics/the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The QCD theta term $\theta_{\mathrm{QCD}}g_s^2\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}/(32\pi^2)$ is a total derivative $\theta\sum_{\imath}\partial_{\imath} K_{\imath}$ and integrates to $\theta Q_{\mathrm{top}}\in 2\pi\mathbb Z$-valued topological charge; it is invisible classically and perturbatively in the trivial sector, becoming physical through instantons and the one-loop axial anomaly, while there is no electromagnetic theta angle and no weak CKM phase.

## The Load-Bearing Ideas

### 1. Total derivative
$$
\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=2\sum_{\imath}\partial_{\imath} K_{\imath},
\qquad
\mathcal L_\theta=\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath},
\qquad
Q_{\mathrm{top}}=\frac{g_s^2}{32\pi^2}\int d^4x\,\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}\in\mathbb Z.
$$
The variation is a boundary term, so the classical equations of motion ($\sum_{\jmath} D_{\jmath} G_{a,\jmath\imath}=g_sJ_{a,\imath}$, $\sum_{\jmath}\partial_{\jmath} F_{\jmath\imath}=eJ_{\mathrm{em},\imath}$, Dirac equations) do not depend on $\theta_{\mathrm{QCD}}$. The theta vertex is a total derivative and gives no on-shell perturbative amplitude in the trivial topological sector; the classical limit cannot see $\theta$.

### 2. Instantons and theta vacuum
Finite-action Euclidean instantons have integer $Q_{\mathrm{top}}$ and action
$$
S_I=\frac{8\pi^2}{g_s^2}.
$$
The theta vacuum is
$$
|\theta\rangle=\sum_{Q\in\mathbb Z}e^{i\theta Q}|Q\rangle,
\qquad
Z(\theta)=\sum_Q\int\mathcal D\Phi_Q\,e^{-S}e^{i\theta Q},
$$
so $\theta_{\mathrm{QCD}}$ weights topological sectors and becomes physical. Instantons are non-perturbative ($e^{-8\pi^2/g_s^2}$), invisible to perturbation theory; the topological susceptibility is nonzero.

### 3. The one-loop axial anomaly
The Adler–Bell–Jackiw anomaly:
$$
\sum_{\imath}\partial_{\imath} J_{5,\imath}
=\frac{g_s^2N_f}{16\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
+\alpha_u/2\sum_fN_cQ_f^2\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}
+2im_q\bar q\mathsf{V}_{\mathrm{vol}}q+\cdots.
$$
It comes from the one-loop triangle diagram. A chiral rotation $q\to e^{i2\pi\alpha_u\mathsf{V}_{\mathrm{vol}}}q$ shifts $\theta_{\mathrm{QCD}}$ through the non-invariant fermion measure, and the invariant physical combination is
$$
\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q
=\theta_{\mathrm{QCD}}\quad(\text{real positive masses}).
$$
With no weak sector there is no CKM phase; $\bar\theta$ is the only strong CP-odd parameter. Consequences of the anomaly include $\pi_{0}\to\gamma\gamma$, the $\eta'$ mass, and the Wess–Zumino–Witten term.

### 4. No electromagnetic theta
$\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}=2\sum_{\imath}\partial_{\imath}(\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma)$ is also a total derivative, but $\pi_3(\mathrm{U}(1))=0$: no finite-action instantons and no integer topological sectors, so no theta vacuum and no physical $\theta_{\mathrm{em}}$. The electromagnetic anomaly term exists in $\sum_{\imath}\partial_{\imath} J_{5,\imath}$ but does not define a separate parameter. QCD+QED has exactly one theta angle, $\theta_{\mathrm{QCD}}$; the QED case has none.

### 5. Checks
Total derivative identity and instanton action $8\pi^2/g_s^2$; classical equations independent of $\theta$; perturbative amplitudes in the trivial sector vanish; colour anomaly coefficient $N_f$, electromagnetic coefficient $\sum_fN_cQ_f^2=5$ (quark part; leptons add if included); $\bar\theta$ invariant; no electromagnetic theta, weak phase, CKM, axion or scalar.


### 6. Additional review points
- The theta term is a total derivative $\theta\,\sum_{\imath}\partial_{\imath} K_{\imath}$, so it does not affect the local classical equations of motion.
- Perturbatively around the trivial vacuum it gives no on-shell amplitude because the epsilon-tensor vertex cannot transfer momentum.
- Quantum mechanically it is physical through integer instanton charge, weighting sectors by $e^{i\theta Q}$, and through the one-loop axial anomaly.
- A chiral rotation shifts theta and the anomaly supplies the compensating term from the non-invariant fermion measure.
- There is no electromagnetic theta angle because the abelian group has no instanton number, and no CKM phase because the weak mixing matrix is deleted.

### Why this article is longer than a bare definition

The full article proves the total-derivative property, explains the perturbative vanishing, derives the instanton weighting and theta vacuum, connects theta to the one-loop chiral anomaly, and contrasts the absent electromagnetic theta and weak CP phase.


### 7. Key checks and limits

**Derivation snapshot.** The theta term is $\mathcal L_\theta=\theta_{\mathrm{QCD}}g_s^2\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}/(32\pi^2)=\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath}$, with $K_{\imath}$ the Chern–Simons current. In the classical equations of motion it contributes only a surface term, so it does not change local solutions; in perturbation theory around the trivial vacuum, the vertex carries the epsilon tensor and on-shell amplitudes vanish because the total derivative cannot transfer momentum.

**Counting check.** The theta term is proportional to $\sum_{\imath}\partial_{\imath} K_{\imath}$ and has no effect on local classical equations. Its quantum effects enter through integer instanton charge in $e^{i\theta Q}$ and through the one-loop axial anomaly. There is no $\theta_{\mathrm{em}}$ and no CKM phase.

**Limit check.** Set $\theta_{\mathrm{QCD}}=0$: the CP-odd topological source is removed but the axial anomaly remains. Set $g_s=0$: the colour topological term disappears, leaving only the electromagnetic $F\tilde F$ total derivative with no theta parameter. The anomaly's electromagnetic term remains even without theta.


**Place in the category.** The article connects The Gauge Identity and Anomaly, The Solutions of QCD+QED, and The Counterterms. The theta-zero case is in The Quenched and Theta-Zero Cases. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The QCD theta term is a total derivative $\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath}$ integrating to $\theta_{\mathrm{QCD}}Q_{\mathrm{top}}$, so the classical equations and trivial-sector perturbation theory do not see it. Instantons with action $8\pi^2/g_s^2$ and the theta vacuum $|\theta\rangle=\sum_Qe^{i\theta Q}|Q\rangle$ make it physical non-perturbatively. The one-loop axial anomaly breaks the classical axial symmetry, shifts $\theta$ under chiral rotations, and makes $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$ the invariant CP-odd parameter. There is no electromagnetic theta angle because $\mathrm{U}(1)$ has no instantons and $F\tilde F$ has trivial topology, and there is no weak CKM phase. The anomaly also produces $\pi_{0}\to\gamma\gamma$ and the $\eta'$ mass and requires the Wess–Zumino–Witten term.

## The One-Sentence Version
$\theta_{\mathrm{QCD}}$ multiplies a total derivative and is invisible classically, becoming physical only through instantons and the one-loop axial anomaly, with no electromagnetic theta or weak CKM phase.

## What This Simplification Omits
The explicit Chern–Simons current components, the detailed measure/chiral-rotation derivation, the mass-term treatment of the anomaly, the CP-odd electric dipole moment discussion, and the full checks are compressed. The full article gives the derivations and cross-links.
