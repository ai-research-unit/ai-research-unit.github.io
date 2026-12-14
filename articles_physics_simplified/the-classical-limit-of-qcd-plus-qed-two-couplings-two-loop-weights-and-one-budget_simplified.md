# __The Classical Limit of QCD+QED: Two Couplings, Two Loop Weights and One Budget (simplified)__

----> <a href="../articles_physics/the-classical-limit-of-qcd-plus-qed-two-couplings-two-loop-weights-and-one-budget.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The classical limit of QCD+QED is the saddle-point system (Yang–Mills with colour current, Maxwell with electric current, Dirac with combined gauge fields); the loop expansion has one $\hbar$ budget $L$ and two coupling weights $w_s=g_s^2/(16\pi^2)$ and $w_e=e^2/(16\pi^2)$.

## The Load-Bearing Ideas

### 1. The classical equations
With the action restored as $Z=\int\mathcal D\Phi\,e^{iS/\hbar}$, taking $\hbar\to0$ gives $\delta S=0$:
$$
D_\nu G^{a\nu\mu}=g_sJ^{a\mu},\qquad
\partial_\nu F^{\nu\mu}=eJ_{\mathrm{em}}^\mu,
$$
with
$$
J^{a\mu}=\sum_f\bar q_f\mathbf{g}_\mu T^aq_f,
\qquad
J_{\mathrm{em}}^\mu=\sum_fQ_f\bar q_f\mathbf{g}_\mu q_f+\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_\mu\ell_\alpha,
$$
and the Dirac equations with $D_\mu=\partial_\mu-ig_sT^aG^a_\mu-ieQ_fA_\mu$ for quarks and with $eQ_\alpha A_\mu$ only for leptons. The two gauge fields couple only through the quark current; there is no direct photon–gluon coupling. The theta term is a total derivative and does not affect the classical equations.

### 2. Two loop weights
Define
$$
w_s=\frac{g_s^2}{16\pi^2},\qquad w_e=\frac{e^2}{16\pi^2}=\frac{\alpha}{4\pi}.
$$
An $L$-loop diagram with $V_s$ colour and $V_e$ electromagnetic vertices scales as
$$
\mathcal M^{(L)}\sim\left(\frac{1}{16\pi^2}\right)^L g_s^{V_s}e^{V_e}\hbar^L.
$$
The couplings weight the vertices; the loop count is shared. The one-loop coefficients are $b_0=7$ (colour) and $b_{\mathrm{em}}=32/3$ (electromagnetism); mixed corrections carry products of the weights at higher loop order.

### 3. One budget
$$
L=L_{\mathrm{colour}}+L_{\mathrm{em}}+L_{\mathrm{mixed}},
\qquad
\Gamma=S+\hbar\Gamma_1+\hbar^2\Gamma_2+\cdots.
$$
All loops — colour, electromagnetic or mixed — sit at the same power $\hbar^L$; there is no separate $\hbar_s$ and $\hbar_e$. The classical limit removes all loops at once. Relative importance is set by $w_s$ versus $w_e$, not by different powers of $\hbar$.

### 4. Effective action and Euler–Heisenberg
The one-loop effective Lagrangian $\Gamma_1$ is a log-determinant over gluon, photon, quark, lepton and ghost fluctuations, with the two couplings entering through the background covariant derivatives. The Euler–Heisenberg four-photon term is the order-$\hbar$ term with coefficient $e^4/(16\pi^2m_e^4)$ times kinematics; the theta term acquires quantum significance through instantons and the anomaly at loop/topological level.

### 5. Checks
Classical equations as above; coupling orders: tree $q\bar q\to\gamma$ is $e$ ($\hbar^0$), one-loop photon polarisation $e^2\hbar$ with $b_{\mathrm{em}}=32/3$, one-loop gluon polarisation $g_s^2\hbar$ with $b_0=7$, mixed two-loop is $g_s^2e^2\hbar^2$. No scalar, weak, neutrino or gravitational loop weight.


### 6. Additional review points
- Taking $\hbar\to0$ at fixed couplings and masses selects the saddle points of the path integral, giving the combined classical field equations.
- Each loop carries one factor of $\hbar$; there is a single loop-counting budget for the whole theory.
- The two couplings weight vertices separately through $g_s$ and $e$, with loop weights $\alpha_s/(4\pi)$ and $\alpha/(4\pi)$.
- A quark loop with both gluon and photon insertions is one loop of weight proportional to $g_se$, not two independently counted loops.
- The theta term is a total derivative and does not enter the local classical equations of motion.

### Why this article is longer than a bare definition

The full article derives the saddle-point condition, explains the single loop-counting rule with two coupling weights, treats mixed diagrams without double-counting, and checks the QCD and QED limits.


### 7. Key checks and limits

**Derivation snapshot.** Restoring $\hbar$ in the path integral gives $Z=\int\mathcal D\Phi\,e^{iS[\Phi]/\hbar}$, so as $\hbar\to0$ the stationary phase is governed by $\delta S=0$, which yields the classical field equations. A diagram with $L$ independent loops carries $\hbar^L$ regardless of whether the loop is a colour loop or an electromagnetic loop; the couplings enter through vertex factors $g_s$ and $e$, and the loop weights are $g_s^2/(16\pi^2)$ and $e^2/(16\pi^2)$ or their $\alpha_s/(4\pi)$, $\alpha/(4\pi)$ equivalents.

**Counting check.** The saddle-point condition $\delta S=0$ gives the combined field equations. A diagram with $L$ loops carries $\hbar^L$ and vertex factors from $g_s$ and $e$; the loop expansion is organised by $L$, not by two independent loop counts.

**Limit check.** Set $g_s=0$: the colour vertices drop out and the classical limit is Maxwell plus Dirac. Set $e=0$: the photon vertices drop out and the classical limit is Yang–Mills plus Dirac. The loop-counting rule remains one $\hbar$ per loop in both limits.


**Place in the category.** The classical equations are used in The Field Equation and the loop weights in The One-Loop Coefficient. The promotion is in The Promotion. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The classical limit retains the Yang–Mills, Maxwell and Dirac equations coupled through the quark colour and electric currents. The loop expansion is a single expansion in powers of $\hbar$, with total loop number $L=L_{\mathrm{colour}}+L_{\mathrm{em}}+L_{\mathrm{mixed}}$. The two couplings give two loop weights, $w_s=g_s^2/(16\pi^2)$ and $w_e=e^2/(16\pi^2)$, multiplying the vertices. The one-loop coefficients are $b_0=7$ and $b_{\mathrm{em}}=32/3$, and mixed corrections carry products of the weights. There is no separate loop budget per sector and no scalar, weak or neutrino loop weight; the theta term is a total derivative classically.

## The One-Sentence Version
One $\hbar$ counts all loops, while $w_s=g_s^2/(16\pi^2)$ and $w_e=e^2/(16\pi^2)$ weight the colour and electromagnetic vertices of the classical Yang–Mills–Maxwell–Dirac system.

## What This Simplification Omits
The background-field derivation, the explicit effective-potential coefficients, the fluctuation-operator details for ghosts and fermions, and the comparison with the free layer are compressed. The full article includes the table and checks.
