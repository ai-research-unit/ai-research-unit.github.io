# __The Tree Amplitudes of QED: Compton, Bhabha, Møller, and Pair Annihilation (simplified)__


----> <a href="../articles_physics/the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Every tree amplitude has the same shape — the coupling squared, a spinor string and a propagator — so
$$
i\mathcal M=-8\pi^{2}e^{2}\,(\text{a spinor string})\,(\text{a propagator}),
\qquad
\overline{|\mathcal M|^{2}}\ \text{a polynomial in }s,t,u,
\qquad
s+t+u=\sum_i m_i^{2}.
$$
The five processes are Compton, $\gamma e_{-}\to\gamma e_{-}$; Bhabha, $e_{+}e_{-}\to e_{+}e_{-}$; Møller, $e_{-}e_{-}\to e_{-}e_{-}$; Coulomb, $e_{-}Z\to e_{-}Z$; and pair annihilation, $e_{+}e_{-}\to\gamma\gamma$ — two diagrams each, and crossing makes the pairs one analytic function of the Mandelstam variables. The tree is exact and contains no loop: every number below is order $8\pi^{2}e^{2}$.

## The Load-Bearing Ideas

### 1. The rules assembled

| object | expression |
|---|---|
| fermion propagator | $i(\mathbf{g}_{\imath} p_{\imath}+m)/(p^{2}-m^{2}+i\epsilon)$ |
| photon propagator | $-i\delta_{\imath\jmath}/(k^{2}+i\epsilon)$ |
| vertex | $-i2\sqrt{2}\,\pi e\,\mathbf{g}_{\imath}$ |
| closed fermion loop | $-1$ and a trace |
| exchange of two fermions | $-1$ |

Each external leg carries a free spinor — $u_s(p)$, $\bar u_s(p)$, $\bar v_s(p)$, $v_s(p)$ — or the photon's $\epsilon_{\imath}(k)$. The two propagators are the completeness relations read off shell, $S(p)=i(\mathbf{g}_{\imath} p_{\imath}+m)/(p^{2}-m^{2}+i\epsilon)$ and $D_{\imath\jmath}(k)=-i\delta_{\imath\jmath}/(k^{2}+i\epsilon)$, the latter the Feynman-gauge numerator whose gauge-dependent part drops against a conserved current. Every amplitude is a product of vertices, so its order is the vertex count: all five processes have two vertices and are order $8\pi^{2}e^{2}$, and Coulomb is the apparent exception — one vertex against an external static source — but its cross section is still order $8\pi^{2}e^{2}$ because the source current carries one power. At tree the only sign that acts is the exchange's, and it acts in Møller and Bhabha; the closed-loop $-1$ is zero here by construction.

### 2. The kinematics

The three invariants are $s=(p_1+p_2)^{2}$, $t=(p_1-p_3)^{2}$, $u=(p_1-p_4)^{2}$, and in the centre-of-mass frame of two equal masses $m$ they are $s=4E^{2}$, $t=-4p^{2}\sin^{2}\tfrac{\theta}{2}$, $u=-4p^{2}\cos^{2}\tfrac{\theta}{2}$ with $p^{2}=E^{2}-m^{2}$, so that $s+t+u=4m^{2}$. In the massless limit $p=E=\sqrt{s}/2$ and $t=-\frac{s}{2}(1-\cos\theta)$, $u=-\frac{s}{2}(1+\cos\theta)$, $s+t+u=0$.

| $\theta$ | $t/s$ | $u/s$ | the channel that dominates |
|---|---|---|---|
| $0^\circ$ | $0$ | $-1$ | $t$, forward, divergent |
| $90^\circ$ | $-0.5$ | $-0.5$ | mixed, $t=u$ |
| $180^\circ$ | $-1$ | $0$ | $u$, backward, divergent |

At $\sqrt{s}=3.27\times10^{-20}$ the momentum is $p\approx1.63\times10^{-20}$ and $t=-5.34\times10^{-40}$ at $90^\circ$; the mass is negligible for the angular map but not for the collinear cut-off.

### 3. The worked example $e_{+}e_{-}\to\mu_{+}\mu_{-}$

One $s$-channel photon gives $i\mathcal M=i8\pi^{2}e^{2}\,\sum_{\imath}\varepsilon_{\imath}\bar v(p_2)\mathbf{g}_{\imath} u(p_1)\,\frac{1}{s}\,\bar u(p_3)\mathbf{g}_{\imath} v(p_4)$, and its spin-summed, averaged square is
$$
\overline{|\mathcal M|^{2}}=128\pi^{4}e^{4}\frac{t^{2}+u^{2}}{s^{2}}
=64\pi^{4}e^{4}\bigl(1+\cos^{2}\theta\bigr)
$$
in the massless limit, with $t=-s(1-\cos\theta)/2$ and $u=-s(1+\cos\theta)/2$. The average is one quarter, and the square contracts two fermion currents, $\frac14\sum|\mathcal M|^{2}=\frac{64\pi^{4}e^{4}}{4s^{2}}L_{e,\imath\jmath}L_{e,\imath\jmath}$ with $L_{\imath\jmath}=4[p_{\imath} q_{\jmath}+p_{\jmath} q_{\imath}-(p\cdot q)\delta_{\imath\jmath}]$ in the massless limit; two such tensors contract to $32[(p_1\cdot p_3)(p_2\cdot p_4)+(p_1\cdot p_4)(p_2\cdot p_3)]$, and the invariants replace the dot products by $-t/2$ and $-u/2$, giving $8(t^{2}+u^{2})$. The $1/4$ and the $8$ combine to the $2$ of the displayed square, and $t^{2}+u^{2}=(s^{2}/2)(1+\cos^{2}\theta)$. With $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$ and $8\pi^{2}e^{2}=8\pi^{2}\alpha_u=4\pi\cdot2\pi\alpha_u$,
$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr),
$$
whose angular integral is $16\pi^3\alpha_u^{2}/(3s)$: $5.29\times10^{33}$ at $\sqrt{s}=3.27\times10^{-20}$, $6.34\times10^{29}$ at $\sqrt{s}=2.98\times10^{-18}$, and $7.31\times10^{29}$ at the $Z$ scale with $\alpha_u^{-1}=803.934$. The differential value at $90^\circ$ is $3.16\times10^{32}$ per unit solid angle at $\sqrt{s}=3.27\times10^{-20}$, the scaling is $1/s$, and every cross section is in Planck areas.

### 4. The five processes

Compton has two diagrams, the $s$- and $u$-channel fermion exchange; its low-energy limit is Thomson, $\sigma_T=8\pi r_e^{2}/3=4.05\times10^{40}$, and the full result is Klein–Nishina,
$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi\alpha_u)^{2}}{2m^{2}}\Bigl(\frac{\omega'}{\omega}\Bigr)^{2}
\Bigl[\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-\sin^{2}\theta\Bigr],
\qquad
\frac{\omega'}{\omega}=\frac{1}{1+(\omega/m)(1-\cos\theta)} .
$$
At $x=\omega/m=10^{-4}$ the integrated Klein–Nishina cross section is $8.3760\,r_e^{2}$ against the Thomson $8\pi r_e^{2}/3=8.3776\,r_e^{2}$, a relative difference $2\times10^{-4}$ that is the recoil and vanishes as $x\to0$. Bhabha is the $s$-channel annihilation and the $t$-channel exchange, with square
$$
\overline{|\mathcal M|^{2}}
=128\pi^{4}e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{t^{2}+u^{2}}{s^{2}}
+\frac{2u^{2}}{st}\right],
$$
whose interference term is negative because $st<0$; at small angles the bracket tends to $2s^{2}/t^{2}$, the forward peak that makes the process a luminosity monitor, and at $\sqrt{s}=3.27\times10^{-20}$ and $90^\circ$ the bracket is $4.5$ and $\mathrm d\sigma/\mathrm d\Omega=2.85\times10^{33}$. Møller is the $t$- and $u$-channel exchange with the relative minus of identical fermions, which reverses the interference; its limits are $\mathrm d\sigma/\mathrm d\Omega=2m^{2}(2\pi\alpha_u)^{2}/(p^{4}\sin^{4}\theta)$ for $m\gg p$ and $(2\pi\alpha_u)^{2}(3+\cos^{2}\theta)^{2}/(E_{\mathrm{CM}}^{2}\sin^{4}\theta)$ for $m\ll p$, the latter $9$ at $90^\circ$ and $1.14\times10^{34}$ at $\sqrt{s}=3.27\times10^{-20}$. Coulomb is the $t$-channel photon exchange in the static limit, with Rutherford's $\mathrm d\sigma/\mathrm d\Omega=(2\pi Z\alpha_u)^{2}/(4p^{2}\tanh^{2}\theta_{\mathrm{rap}}\sin^{4}(\theta/2))$, which is $1.26\times10^{39}$ per unit solid angle at $p=3.27\times10^{-23}$, $Z=1$ and $90^\circ$. Annihilation is Compton crossed, with $\mathrm d\sigma/\mathrm d\Omega=(2\pi\alpha_u)^{2}(u/t+t/u)/(2s)$ in the massless limit, $1.26\times10^{33}$ per unit solid angle at $90^\circ$ and $\sqrt{s}=3.27\times10^{-20}$, and total $\sigma=16\pi^3\alpha_u^{2}/s\,[\ln(s/m^{2})-1]=2.25\times10^{35}$ at $\sqrt{s}=3.27\times10^{-20}$ once the electron mass cuts the collinear divergence.

### 5. The polarized amplitude is a pairing

Every number above is a spin average. The polarized Thomson amplitude is one scalar part, $\mathcal M(\vec\varepsilon_{\mathrm{out}},\vec\varepsilon)=\mathrm{Sc}(\vec\varepsilon_{\mathrm{out}}^{*}\vec\varepsilon)$, with the polarizations pure vectors of $\mathbb{B}_{\Phi}$; the cross-section is its squared modulus times $r_e^{2}$.

**The polarization sum is the transverse projector** $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$, and the unpolarized average is the product of two of them, $\tfrac{r_e^{2}}{2}P'_{ij}P_{ij}$, whose sphere integral gives $\sigma_T=8\pi r_e^{2}/3$. When the spin is resolved the amplitude becomes **trilinear** in $(\vec\varepsilon,\vec\varepsilon_{\mathrm{out}},\vec s)$ — the electron entering through the trace part.

**The mass is the one external scale, and it is a norm**: $\langle\tilde P_{\Phi,e}\rangle_{\natural}=-m^{2}$ against $\langle\tilde P_{\Phi,\mathrm{ph}}\rangle_{\natural}=0$, so $x=f/m$ is a ratio of two biquaternion norms. What the algebra does not give is the dynamics: $r_e^{2}$ and $(\omega' /\omega)^{2}$ are the field theory's.

### 6. Gauge invariance, signs and traces

Each amplitude is invariant under $\epsilon\to\epsilon+\lambda k$ for an external photon, and the invariance is the Ward identity on the external legs: $k_{\imath}\,\bar u(p')\mathbf{g}_{\imath} u(p)=\bar u(p')\bigl[(\mathbf{g}_{\imath} p'_{\imath})-(\mathbf{g}_{\imath} p_{\imath})\bigr]u(p)=0$ for $p'=p+k$ on shell, because $\mathbf{g}_{\imath} p_{\imath}\,u(p)=m\,u(p)$ and $\bar u(p')\mathbf{g}_{\imath} p'_{\imath}=m\,\bar u(p')$. The same identity contracts the internal photon, $k_{\imath}\Pi_{\imath\jmath}=0$, so the $k_{\imath} k_{\jmath}$ part of the propagator never meets a conserved current and the amplitude is independent of the gauge parameter and of the longitudinal polarisation — which is why the Feynman-gauge numerator is enough. The signs are $-1$ per closed loop, zero at tree, and $-1$ per exchange, which acts in Møller and Bhabha. The traceless identities that produce the polynomial form are $\operatorname{tr}\mathbf 1=4$, $\operatorname{tr}(\mathbf{g}_{\imath} a_{\imath}\,\mathbf{g}_{\jmath} b_{\jmath})=4\,a\cdot b$ and $\operatorname{tr}(\mathbf{g}_{\imath} a_{\imath}\,\mathbf{g}_{\jmath} b_{\jmath}\,\mathbf{g}_\rho c_\rho\,\mathbf{g}_\sigma d_\sigma)=4[(a\cdot b)(c\cdot d)-(a\cdot c)(b\cdot d)+(a\cdot d)(b\cdot c)]$; the first two make a massless amplitude homogeneous in the momenta, and the third is why the muon-pair square is $t^{2}+u^{2}$ rather than four terms. The cross section is $\mathrm d\sigma=\overline{|\mathcal M|^{2}}\,\mathrm d\Phi_n/\bigl(4\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}\bigr)$, whose massless limit is $\overline{|\mathcal M|^{2}}/(16\pi^{2}s)$ per unit solid angle.

## What the Article Does Not Claim

- It does not carry the loop corrections, the running of $2\pi\alpha_u$, the bound-state effects or the $Z$ exchange.
- It does not make the cross section finite at $\theta=0$, where the exchanged photon's propagator is singular and the electron mass or a detector's acceptance cuts the divergence off.
- It does not run $2\pi\alpha_u$: the value here is at zero momentum, and the difference to $803.934$ at $M_Z$ is $9.09$, a loop effect.

## Five-Sentence Summary

1. Every tree amplitude is the coupling squared times a spinor string times a propagator, and all five processes are order $8\pi^{2}e^{2}$.
2. The kinematics obey $s+t+u=4m^{2}$, zero in the massless limit, with $t=u=-s/2$ at $90^\circ$ and the forward and backward divergences from the $t$- and $u$-channels.
3. The worked $e_{+}e_{-}\to\mu_{+}\mu_{-}$ example gives $\overline{|\mathcal M|^{2}}=64\pi^{4}e^{4}(1+\cos^{2}\theta)$ and $\mathrm d\sigma/\mathrm d\Omega=(2\pi\alpha_u)^{2}(1+\cos^{2}\theta)/(4s)$, which is $3.16\times10^{32}$ per unit solid angle at $90^\circ$ and $\sqrt{s}=3.27\times10^{-20}$.
4. Compton, Bhabha, Møller, Coulomb and annihilation add one diagram, one sign or one polarisation sum each, with Thomson, the Bhabha forward peak, the Møller minus, Rutherford and the annihilation logarithm.
5. Gauge invariance is the Ward identity on the external legs, the signs are the exchange's, and the traces are what make each square a polynomial in $s,t,u$.

## One-Sentence Version

Five tree processes, two diagrams each and one coupling, have the shape "coupling squared times spinor string times propagator", differ only by one diagram, one identical-fermion sign or one polarisation sum, and are one analytic function of the Mandelstam variables under crossing.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: the boxed shape and the five-process list; the rules table and the coupling power; the kinematics with the angular table; the worked muon-pair amplitude with its traces and numbers; all five processes with their formulas and values; the polarized amplitude as a pairing, the projector form of the average, and the mass as a ratio of biquaternion norms; the gauge-invariance check; the signs and trace identities; and the cross-section formula.
