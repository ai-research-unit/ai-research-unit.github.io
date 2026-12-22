# __The QED Feynman Rules: Two Propagators, the Vertex, and the Tree Amplitudes (simplified)__

----> <a href="../articles_physics/the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The rules are two propagators and one vertex, plus a second vertex if the scalar is kept, and with the action dimensionless in these units — so that the covariant derivative is $\partial_{\imath}+i2\sqrt{2}\,\pi e A_{\imath}$ — they are
$$
\text{photon}:\ \frac{-i}{k^{2}+i\epsilon}\Bigl(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr),
\qquad
\text{fermion}:\ \frac{i}{\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon},
\qquad
\text{vertex}:\ -i2\sqrt{2}\,\pi e\,\mathbf{g}_{\imath} Q,
$$
with $u,\bar u,v,\bar v$ on the fermion legs and $\epsilon_{\imath}(k)$ on the photon's. The tree amplitudes are Compton, Bhabha, Møller, Coulomb and pair annihilation, and crossing makes them one analytic function of the Mandelstam variables. The rules are exact at the order they are written and contain no loop; restoring the quantum multiplies every vertex by $2\pi$ and leaves the propagators alone.

## The Load-Bearing Ideas

### 1. The split, and why the rules are short

The density is split into a quadratic and an interaction part,
$$
\mathcal L_{\mathrm{free}}=-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}+\bar\psi\bigl(\mathbf D_\partial-m\bigr)\psi ,
\qquad
\mathcal L_{\mathrm{int}}=-2\sqrt{2}\,\pi e\,\bar\psi\sum_{\imath}\varepsilon_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath} Q\psi ,
$$
and the split is not a choice: any term quadratic in the fields belongs to the propagator and any term with three or more belongs to a vertex. The abelian sector has exactly one term of the second kind, so the rules are short. The photon line is the inverse of the quadratic Maxwell operator, with $\xi$ the gauge parameter and physical amplitudes $\xi$-independent when the external photons are transverse and the current conserved, and the fermion line is the inverse of the free Dirac operator, $S(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon}$. The vertex is $-i2\sqrt{2}\,\pi e\mathbf{g}_{\imath} Q$, with $Q$ the charge matrix and the same $2\sqrt{2}\,\pi e$ that sits in the derivative; in the units the density slot prints it is $-i\,4\sqrt{2}\,\pi^{2}e\mathbf{g}_{\imath} Q$, the same rule with the angle's $2\pi$ explicit. The factor follows from the exponent $i\,2\pi S$: first order brings $i\,2\pi\mathcal L_{\mathrm{int}}$, whose $i$ and minus sign give the $-i$, and three functional derivatives leave the coefficient. Nothing else in the density is cubic, and the coupling sits in the derivative once, so the vertex is one number times one matrix rather than one per leg. The external legs are the on-shell solutions of the free equations — $u$, $\bar u$, $v$, $\bar v$, $\epsilon_{\imath}$ — so the $S$-matrix is their amputated product; every closed fermion loop and every exchange of two fermion lines carries $-1$, the anticommutator's sign, and the second matters for Møller and Bhabha.

### 2. External legs, spin sums and the trace table

A fermion leg satisfies $(\mathbf{g}_{\imath} p_{\imath}-m)u(p)=0$ with $p^{2}=m^{2}$, an antifermion leg the same with $v$ and $\bar v$, and a photon leg $k^{2}=0$ with $k_{\imath}\epsilon_{\imath}=0$ — the transversality that makes the amplitude $\xi$-independent. The completeness relations $\sum_s u_s(p)\bar u_s(p)=\mathbf{g}_{\imath} p_{\imath}+m$ and $\sum_s v_s(p)\bar v_s(p)=\mathbf{g}_{\imath} p_{\imath}-m$ close the fermion lines, so a squared amplitude's line becomes a Dirac trace with $(\mathbf{g}_{\imath} p_{\imath}+m)$ for each external pair; the photon's sum is $\sum_\lambda\epsilon_{\imath}\epsilon_{\jmath}\to-\delta_{\imath\jmath}$ in Feynman gauge, the longitudinal pieces dropping against the conserved current. A closed fermion line is a trace, and the four traces the tree needs are
$$
\mathrm{tr}\,\mathbf 1=4,\qquad
\mathrm{tr}\,\mathbf{g}_{\imath}\mathbf{g}_{\jmath}=4\delta_{\imath\jmath},\qquad
\mathrm{tr}\,\mathbf{g}_{\imath}\mathbf{g}_{\jmath}\mathbf{g}_2\pi\alpha_u\mathbf{g}_\beta
=4\bigl(\delta_{\imath\jmath}\delta_{\alpha\beta}-\delta_{\imath\alpha}\delta_{\jmath\beta}
+\delta_{\imath\beta}\delta_{\jmath2\pi\alpha_u}\bigr),
$$
with every odd trace zero; the $4$ is the spinor dimension.  The vertex is $\mathbf{g}_{\imath}$ and nothing else, so there is no $S_{\imath\jmath}q_{\jmath}$ term and the tree magnetic moment is $g=2$; the one-loop correction, outside this table, gives $F_2(0)=\alpha_u$ and $g-2=2\alpha_u=0.0023193$.

### 3. The scalar's second vertex

If the scalar is kept, its kinetic term produces two more rules. With $D_{\imath}\Xi=\partial_{\imath}\Xi+i2\sqrt{2}\,\pi e QA_{\imath}\Xi$, the expansion is
$$
(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)
=(\partial_{\imath}\Xi)^{\natural}(\partial_{\imath}\Xi)
+i2\sqrt{2}\,\pi e QA_{\imath}\bigl(\Xi^{\natural}\partial_{\imath}\Xi-\partial_{\imath}\Xi^{\natural}\,\Xi\bigr)
+8\pi^{2}e^{2}Q^{2}A_{\imath} A_{\imath}\,\Xi^{\natural}\Xi ,
$$
so the connection appears once and twice, and each appearance is a rule. The linear term gives the scalar-photon vertex $-i2\sqrt{2}\,\pi e(p+p')_{\imath} Q$, with $p$ and $p'$ the incoming and outgoing momenta and $Q=\pm1$ for the charged singlet; the $(p+p')$ is the derivative acting on the two external legs, the scalar's counterpart of the fermion's $\mathbf{g}_{\imath}$. The quadratic term gives the seagull $16i\pi^{2}e^{2}\delta_{\imath\jmath}Q^{2}$, the $2$ being the two ways the two photons attach and the $\delta_{\imath\jmath}$ the metric contracting the two connections. The photon has no seagull because the Maxwell term is quadratic in derivatives of $A_{\imath}$ and has no $A^{2}$ piece; the fermion has none because its kinetic term is linear in $\mathbf D$, so the connection appears once.

### 4. The worked amplitude $e_{+}e_{-}\to\mu_{+}\mu_{-}$

One $s$-channel photon gives, in one line,
$$
i\mathcal M=i8\pi^{2}e^{2}\;\sum_{\imath}\varepsilon_{\imath}\varepsilon_{\imath}\bar v(p_2)\mathbf{g}_{\imath} u(p_1)\;\frac{1}{s}\;\bar u(p_3)\mathbf{g}_{\imath} v(p_4),
$$
with $s=(p_1+p_2)^{2}$: a coupling squared, a spinor string and a propagator. Two traces replace the four spin sums and give $\sum_{\mathrm{spins}}\lvert\mathcal M\rvert^{2}=512\pi^{4}e^{4}(t^{2}+u^{2})/s^{2}$ with $t=(p_1-p_3)^{2}$ and $u=(p_1-p_4)^{2}$; dividing by the four initial spin states,
$$
\overline{\lvert\mathcal M\rvert^{2}}=\frac{128\pi^{4}e^{4}(t^{2}+u^{2})}{s^{2}}=64\pi^{4}e^{4}\bigl(1+\cos^{2}\theta\bigr),
$$
the last equality using $t=-s(1-\cos\theta)/2$ and $u=-s(1+\cos\theta)/2$, so that $t^{2}+u^{2}=s^{2}(1+\cos^{2}\theta)/2$. With $\mathrm d\sigma/\mathrm d\Omega=\overline{\lvert\mathcal M\rvert^{2}}/(64\pi^{2}s)$ and $64\pi^{4}e^{4}=16\pi^{2}(2\pi\alpha_u)^{2}$,
$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr),
\qquad
\sigma=\frac{16\pi^3\alpha_u^{2}}{3s},
$$
and the total into all charged species multiplies by $\sum_fQ_f^{2}=14/3$, giving $56\pi(2\pi\alpha_u)^{2}/(9s)$.

### 5. The five amplitudes and crossing

Compton, $\gamma e_{-}\to\gamma e_{-}$, is the $s$- and $u$-channel fermion exchange; its spin-summed square is Klein–Nishina, reducing at low energy to the Thomson value $\sigma_{\mathrm T}=8\pi r_e^{2}/3$ with $r_e=e^{2}/m=\alpha_u/m=6.96\times10^{19}$ and $\sigma_{\mathrm T}=4.05\times10^{40}$. Bhabha, $e_{+}e_{-}\to e_{+}e_{-}$, is the $s$-channel annihilation and the $t$-channel exchange with a relative sign, the $1/t$ the forward peak. Møller, $e_{-}e_{-}\to e_{-}e_{-}$, is the $t$- and $u$-channel exchange with the relative minus of two identical fermions, which reverses the sign of the interference term. Coulomb, $e_{-}Z\to e_{-}Z$, is the $t$-channel photon exchange in the static limit, whose non-relativistic reduction is Rutherford's formula $\mathrm d\sigma/\mathrm d\Omega=(2\pi Z\alpha_u)^{2}/(16E_{\mathrm{kin}}^{2}\sin^{4}(\theta/2))$, multiplied for a spin-$\tfrac12$ electron by the Mott factor $1-v^{2}\sin^{2}(\theta/2)$. Annihilation, $e_{+}e_{-}\to\gamma\gamma$, is the $t$- and $u$-channel fermion exchange, the crossing of Compton, with threshold $\sqrt s\geq2m$.

The invariants obey $s+t+u=\sum_im_i^{2}$, zero in the massless limit, and the five processes are one function of the three. Crossing replaces an outgoing momentum $p$ by an incoming $-p$ and flips $u\leftrightarrow v$: the amplitude does not change, only the region of the Mandelstam plane, so one computation produces four processes.

## What the Article Does Not Claim

- It does not evaluate a loop, renormalise, or include a counterterm, a running coupling or a resummed propagator.
- It does not contain the numbers $g-2$, the running of $2\pi\alpha_u$ or the Uehling correction; each is a one-loop correction to a line or vertex fixed here at tree.
- It does not go beyond tree order: a reader who uses these rules at a loop and finds a divergence has used them outside their order.

## Five-Sentence Summary

1. Two propagators and one vertex — plus the scalar's two — are read off the density's quadratic and cubic parts, and the angle's $2\pi$ multiplies each vertex.
2. The photon propagator carries $\xi$, the fermion propagator is the Dirac inverse, and the vertex is $-i2\sqrt{2}\,\pi e\mathbf{g}_{\imath} Q$.
3. External legs are $u,\bar u,v,\bar v,\epsilon$; the spin sums give Dirac traces, the trace table and tree $g=2$.
4. The worked $e_{+}e_{-}\to\mu_{+}\mu_{-}$ amplitude gives $\overline{\lvert\mathcal M\rvert^{2}}=64\pi^{4}e^{4}(1+\cos^{2}\theta)$ and $\sigma=16\pi^3\alpha_u^{2}/(3s)$, times $14/3$ for all species.
5. Compton, Bhabha, Møller, Coulomb and pair annihilation are two diagrams each, one analytic function of $s,t,u$ under crossing, and the rules contain no loop.

## One-Sentence Version

Two propagators and one vertex — the photon's with $\xi$, the fermion's as the Dirac inverse, the vertex $-i2\sqrt{2}\,\pi e\mathbf{g}_{\imath} Q$ — give the five tree amplitudes, which crossing makes one analytic function of the Mandelstam variables.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: the boxed rules with the quantum conversion; the split; the vertex factor's origin; the external legs, spin sums, trace table and $g=2$; the scalar vertex and seagull; the worked muon-pair amplitude; and the five processes with crossing.
