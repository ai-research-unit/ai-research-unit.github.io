# __The Tree Amplitudes of QED: Compton, Bhabha, Møller, and Pair Annihilation__


----> <a href="../articles_physics_simplified/the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The category has one vertex, two propagators and five tree processes. What do the five share, what
does each add, and how much of each answer is kinematics rather than dynamics?

**The claim.** Every tree amplitude has the same shape: the coupling squared, a spinor string, and a propagator. The
five processes are two diagrams each, and crossing makes the pairs one analytic function of the Mandelstam variables.
The category's tree is exact and contains no loop: every number below is an order-$8\pi^{2}e^{2}$ number, and the
corrections are the one-loop slot's.

**The answer.**

| process | the channels | the detailed article |
|---|---|---|
| $\gamma e_{-}\to\gamma e_{-}$ | $s$, $u$ | Thomson and Compton |
| $e_{+}e_{-}\to e_{+}e_{-}$ | $s$, $t$ | Bhabha |
| $e_{-}e_{-}\to e_{-}e_{-}$ | $t$, $u$ | Møller |
| $e_{-}Z\to e_{-}Z$ | $t$ | Coulomb and Rutherford |
| $e_{+}e_{-}\to\gamma\gamma$ | $t$, $u$ | this article's crossing |

$$
\boxed{\;
i\mathcal M=-8\pi^{2}e^{2}\,(\text{a spinor string})\,(\text{a propagator}),
\qquad
\overline{|\mathcal M|^{2}}\ \text{a polynomial in }s,t,u,
\qquad
s+t+u=\sum_i m_i^{2}
\;}
$$

**What it does not do.** It does not carry the loop corrections, the running of $2\pi\alpha_u$, the bound-state effects or
the $Z$ exchange. It does not make a cross section finite at $\theta=0$, where the exchanged photon's propagator is
singular and the electron mass, or a detector's acceptance, is what cuts the divergence off. The tree is the
category's, and the loops are the one-loop slot's.

## The Rules, Assembled

The whole dynamics is five lines and one table. Each external leg carries a free spinor, each internal line a
propagator, each vertex the coupling times the algebra's vector, and each closed fermion line a trace with a minus.

| object | expression | index structure |
|---|---|---|
| incoming fermion | $u_s(p)$ | spinor |
| outgoing fermion | $\bar u_s(p)$ | co-spinor |
| incoming antifermion | $\bar v_s(p)$ | co-spinor |
| outgoing antifermion | $v_s(p)$ | spinor |
| photon | $\epsilon_{\imath}(k)$ | vector |
| fermion propagator | $i(i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)/(p^{2}-m^{2}+i\epsilon)$ | $2\times2$ |
| photon propagator | $-i\delta_{\imath\jmath}/(k^{2}+i\epsilon)$ | $4\times4$ |
| vertex | $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ | vector |
| closed fermion loop | $-1$ and a trace | — |
| exchange of two fermions | $-1$ | — |

The two propagators are the completeness relations read off shell:

$$
S(p)=\frac{i}{i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon}=\frac{i(i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)}{p^{2}-m^{2}+i\epsilon},
\qquad
D_{\imath\jmath}(k)=\frac{-i\delta_{\imath\jmath}}{k^{2}+i\epsilon},
$$

where the numerator of $S$ is $\sum_s u_s(p)\bar u_s(p)$ in the massless case and $i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m$ in general. The
photon's numerator is Feynman gauge's; the gauge-dependent part is proportional to $k_{\imath} k_{\jmath}$ and drops against a
conserved current, which is the Ward identity of the section below.

**The power of the coupling.** Every amplitude is a product of vertices, so its order is the vertex count. All five
processes have two vertices and are order $8\pi^{2}e^{2}$; the Coulomb amplitude is the one exception in appearance, a
single vertex against an external static source, and its cross section is still order $8\pi^{2}e^{2}$ because the source
current carries one power.

**The two signs.** $-1$ per closed fermion loop and $-1$ per exchange of two fermions. At tree level the second rule is
the only one that acts, and it acts in Møller and Bhabha. The first rule is zero here by construction: a tree has no
loop.

## The Kinematics

The three invariants are

$$
s=(p_1+p_2)^{2},\qquad t=(p_1-p_3)^{2},\qquad u=(p_1-p_4)^{2},
$$

and they are not independent. In the centre-of-mass frame of two equal masses $m$,

$$
s=4E^{2},\qquad
t=-4p^{2}\sin^{2}\tfrac{\theta}{2},\qquad
u=-4p^{2}\cos^{2}\tfrac{\theta}{2},\qquad
p^{2}=E^{2}-m^{2},
$$

so that $s+t+u=4m^{2}$. The check is one line: $t=2m^{2}-2(E^{2}-p^{2}\cos\theta)=-2p^{2}(1-\cos\theta)$. In the
massless limit $p=E=\sqrt{s}/2$ and

$$
t=-\frac{s}{2}(1-\cos\theta),\qquad u=-\frac{s}{2}(1+\cos\theta),\qquad s+t+u=0 .
$$

| $\theta$ | $t/s$ (massless) | $u/s$ (massless) | the channel that dominates |
|---|---|---|---|
| $0^\circ$ | $0$ | $-1$ | $t$, forward, divergent |
| $60^\circ$ | $-0.25$ | $-0.75$ | mixed |
| $90^\circ$ | $-0.5$ | $-0.5$ | mixed, $t=u$ |
| $180^\circ$ | $-1$ | $0$ | $u$, backward, divergent |

At $\sqrt{s}=3.27\times10^{-20}$ the electron's momentum is $p\approx1.63\times10^{-20}$,
so the mass is negligible for the angular map but not for the collinear cut-off. At $90^\circ$ the table's $t=u=-s/2$
is exact to the digits shown: $t=-5.34\times10^{-40}$.

## The Worked Example

The cleanest case is $e_{+}e_{-}\to\mu_{+}\mu_{-}$, one $s$-channel photon:

$$
i\mathcal M=i8\pi^{2}e^{2}\left(i\bar v(p_2)\,\vec e_{\imath}\,u(p_1)\,\vec e_{\mathrm{spt}(\imath)}\right)\;
\frac{1}{s}\left(i\bar u(p_3)\,\vec e_{\imath}\,v(p_4)\,\vec e_{\mathrm{spt}(\imath)}\right),
$$

and its spin-summed, averaged square is

$$
\overline{|\mathcal M|^{2}}=128\pi^{4}e^{4}\frac{t^{2}+u^{2}}{s^{2}}
=64\pi^{4}e^{4}\bigl(1+\cos^{2}\theta\bigr)
$$

in the massless limit, with $t=-s(1-\cos\theta)/2$ and $u=-s(1+\cos\theta)/2$.

**The trace step.** The average is one quarter, two spins for each initial fermion, and the square contracts two
fermion currents:

$$
\frac14\sum_{\mathrm{spins}}|\mathcal M|^{2}
=\frac{64\pi^{4}e^{4}}{4s^{2}}\,L_{e,\imath\jmath}L_{e,\imath\jmath},
\qquad
L_{\imath\jmath}=4\bigl[p_{\imath} q_{\jmath}+p_{\jmath} q_{\imath}-(p\cdot q)\delta_{\imath\jmath}\bigr]
$$

in the massless limit. Contracting two such tensors gives
$32[(p_1\cdot p_3)(p_2\cdot p_4)+(p_1\cdot p_4)(p_2\cdot p_3)]$, and the invariants replace the dot products by
$-t/2$ and $-u/2$:

$$
L_{e}\cdot L_{\imath}=32\left[\frac{t^{2}}{4}+\frac{u^{2}}{4}\right]=8(t^{2}+u^{2}).
$$

The $1/4$ and the $8$ combine to the $2$ of the displayed square. Finally
$t^{2}+u^{2}=(s^{2}/2)(1+\cos^{2}\theta)$, because $(1-\cos\theta)^{2}+(1+\cos\theta)^{2}=2(1+\cos^{2}\theta)$, which is the second equality.

**The cross section.** With $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$ and
$8\pi^{2}e^{2}=8\pi^{2}\alpha_u=4\pi\cdot2\pi\alpha_u$,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr).
$$

The angular integral is $(2\pi\alpha_u)^{2}/(4s)\times16\pi/3=16\pi^3\alpha_u^{2}/(3s)$, which with $\alpha_u^{-1}=861.023$ is
$5.29\times10^{33}$ at $\sqrt{s}=3.27\times10^{-20}$ and $6.34\times10^{29}$ at $\sqrt{s}=2.98\times10^{-18}$; with the
$Z$-pole value $\alpha_u^{-1}=803.934$ the $2.98\times10^{-18}$ number is $7.31\times10^{29}$. The differential value at
$90^\circ$ is $3.16\times10^{32}$ per unit solid angle at $\sqrt{s}=3.27\times10^{-20}$ with $\alpha_u^{-1}=861.023$; the scaling is $1/s$, so doubling
the energy quarters the cross section. The conversion is $2.37\times10^{37}$ Planck areas for one unit of inverse energy squared in the old scale, which
is the one number that turns every display above into a cross section.

**Why this example.** It has one diagram, no identical-fermion sign and no photon in the final state, so the structure
is visible without the bookkeeping. The other four add one diagram, one sign or one polarisation sum.

## The Five Processes

**Compton.** Two diagrams, the $s$- and $u$-channel fermion exchange, with the photon polarisations summed. The
low-energy limit is the Thomson cross section $\sigma_T=8\pi r_e^{2}/3=4.05\times10^{40}$;
the full result is Klein–Nishina,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi\alpha_u)^{2}}{2m^{2}}\Bigl(\frac{\omega'}{\omega}\Bigr)^{2}
\Bigl[\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-\sin^{2}\theta\Bigr],
\qquad
\frac{\omega'}{\omega}=\frac{1}{1+(\omega/m)(1-\cos\theta)} .
$$

At $x=\omega/m=10^{-4}$ the integrated Klein–Nishina cross section is $8.3760\,r_e^{2}$ against the Thomson
$8\pi r_e^{2}/3=8.3776\,r_e^{2}$, a relative difference of $2\times10^{-4}$; the difference is the recoil and it
vanishes as $x\to0$.

**Bhabha.** Two diagrams, the $s$-channel annihilation and the $t$-channel exchange. The spin-averaged square is

$$
\overline{|\mathcal M|^{2}}
=128\pi^{4}e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{t^{2}+u^{2}}{s^{2}}
+\frac{2u^{2}}{st}\right],
$$

and the interference term is negative because $st<0$. At small angles $t\to0^{-}$ and the bracket tends to
$2s^{2}/t^{2}$, so $\mathrm d\sigma/\mathrm d(\cos\theta)\sim2\pi(2\pi\alpha_u)^{2}s/t^{2}$: the forward peak that makes the
process a luminosity monitor. At $\sqrt{s}=3.27\times10^{-20}$ and $90^\circ$ the bracket is $4.5$ and
$\mathrm d\sigma/\mathrm d\Omega=2.85\times10^{33}$ per unit solid angle, nine times the muon-pair value at the same angle.

**Møller.** Two diagrams, the $t$- and $u$-channel exchange, with the relative minus sign of identical fermions. The
sign is the anticommutator's and it is the difference from Bhabha. The two limits are

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{2m^{2}(2\pi\alpha_u)^{2}}{p^{4}\sin^{4}\theta}
\quad(m\gg p),
\qquad
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi\alpha_u)^{2}}{E_{\mathrm{CM}}^{2}\sin^{4}\theta}(3+\cos^{2}\theta)^{2}
\quad(m\ll p).
$$

The low-energy form is the Coulomb $1/p^{4}$ with the identical-fermion factor: it diverges as $p\to0$, and the Born
term is no longer a good approximation there. The high-energy form is $(3+\cos^{2}\theta)^{2}/\sin^{4}\theta$, which is
$9$ at $90^\circ$ and $16$ forward. At $\sqrt{s}=3.27\times10^{-20}$ and $90^\circ$ it gives $1.14\times10^{34}$ per unit solid angle.

**Coulomb.** The $t$-channel photon exchange in the static limit; the non-relativistic reduction is Rutherford's
formula,

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi Z\alpha_u)^{2}}{4p^{2}\tanh^{2}\theta_{\mathrm{rap}}\sin^{4}(\theta/2)},
$$

with $\tanh\theta_{\mathrm{rap}}=v$. At $p=3.27\times10^{-23}$, $Z=1$ and $\theta=90^\circ$ it is
$1.26\times10^{39}$ per unit solid angle; the $1/\sin^{4}(\theta/2)$ is the
photon propagator's $1/t^{2}$ rewritten, since $t=-4p^{2}\sin^{2}(\theta/2)$.

**Annihilation.** Two diagrams, the $t$- and $u$-channel fermion exchange; it is Compton crossed. In the massless limit

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{(2\pi\alpha_u)^{2}}{2s}\Bigl(\frac{u}{t}+\frac{t}{u}\Bigr),
$$

which at $90^\circ$ and $\sqrt{s}=3.27\times10^{-20}$ is $1.26\times10^{33}$ per unit solid angle. The mantissa coincides
with Rutherford's $1.26\times10^{39}$ at $p=3.27\times10^{-23}$, and the two values are not equal: the ratio is
$(10^{3})^{2}=10^{6}$, the square of the energy ratio, which is why the mantissas agree and the exponents do not. The
coincidence is the unit's, not the physics', and it is the reason every number in this article carries its
energy scale. The total is collinear divergent in the massless limit; with the electron mass,

$$
\sigma(e_{+}e_{-}\to\gamma\gamma)=\frac{16\pi^3\alpha_u^{2}}{s}
\left[\ln\frac{s}{m^{2}}-1\right],
$$

which is $2.25\times10^{35}$ at $\sqrt{s}=3.27\times10^{-20}$: the logarithm of $s/m^{2}=3.8\times10^{6}$ is $15.2$, and it is
the whole difference between a finite total and the $1/t$ and $1/u$ spikes.

## The Polarized Amplitude Is a Pairing

**Every number above is a spin average. The polarized amplitude has a one-line algebraic form, and stating it shows which parts of the scattering the algebra owns.**

**The Thomson amplitude is the scalar pairing of two polarization vectors.** With $\vec\varepsilon$ and $\vec\varepsilon_{\mathrm{out}}$ the incident and outgoing photon polarizations — pure vectors of $\mathbb{B}_{\Phi}$, real for linear and complexified for circular — the amplitude is

$$
\mathcal M\bigl(\vec\varepsilon_{\mathrm{out}},\vec\varepsilon\bigr)=\mathrm{Sc}\bigl(\vec\varepsilon_{\mathrm{out}}^{*}\,\vec\varepsilon\bigr),
$$

the scalar part of one product, and the differential cross-section is its squared modulus times $r_e^{2}$. **The polarization sum is the transverse projector** $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$, the algebra's statement that the physical polarizations span the plane orthogonal to the propagation direction; the **unpolarized average** replaces the squared pairing by a product of two projectors, $\tfrac{r_e^{2}}{2}P'_{ij}P_{ij}$, and $\int\tfrac{r_e^{2}}{2}P'_{ij}P_{ij}\,\mathrm d\Omega=\sigma_T=8\pi r_e^{2}/3$ is the integral that reproduces the constant quoted above. Every ingredient is one of the two pairings the algebra supplies, applied to polarization vectors — the same structure as the action's Lagrangians, which are pairings of fields and gradients.

**When the spin is resolved the amplitude becomes trilinear.** The electron enters through the trace part of its informational-sector element, so writing $\vec s$ for its spin direction the amplitude acquires a third factor and is linear in $(\vec\varepsilon,\vec\varepsilon_{\mathrm{out}},\vec s)$; the trace computation is what the spin-summed matrix element above does implicitly, and the polarization transfer — the outgoing polarization's dependence on the incoming spin — is that third slot read directly rather than summed.

**The mass is the one external scale, and it is a norm.** The Klein–Nishina function depends on the single ratio $x=\frac{f}{m}$, and in the algebra's own language the reason there is exactly one is that the two momenta have two different norms: $\langle\tilde P_{\Phi,e}\rangle_{\natural}=-m^{2}$ for the electron and $\langle\tilde P_{\Phi,\mathrm{ph}}\rangle_{\natural}=0$ for the photon. The kinematics joins a timelike momentum to a null one, and $x$ is the photon's energy in units of the electron's rest energy — the recoil parameter is the ratio of two biquaternion norms.

**What this section does not give.** It does not derive the dynamics. The $r_e^{2}$ and the $(\omega_{\mathrm{out}}/\omega)^{2}$ come from the Maxwell–Dirac action and its quantisation, not from the algebra; the algebra organises the bookkeeping — the states, the observables, the geometric factors — as elements of one structure, and the cross-sections stay the field theory's. That is the same boundary the photon article draws, stated here because the polarized form makes it easy to overread: a one-line amplitude is not a one-line derivation.

## Gauge Invariance on the External Legs

Each amplitude is invariant under $\epsilon\to\epsilon+\lambda k$ for an external photon, and the invariance is the
Ward identity on the external legs. The check is the spinor identity

$$
k_{\imath}\left(i\bar u(p')\,\vec e_{\imath}\,u(p)\,\vec e_{\mathrm{spt}(\imath)}\right)
=\bar u(p')\bigl[(i\sum_{\imath}p'_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})-(i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})\bigr]u(p)=0
\qquad(p'=p+k,\ \text{both on shell}),
$$

because $i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,u(p)=m\,u(p)$ and $\bar u(p')i\sum_{\imath}p'_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=m\,\bar u(p')$. The same identity contracts the
internal photon: $k_{\imath}\Pi_{\imath\jmath}=0$, so the $k_{\imath} k_{\jmath}$ part of the propagator never meets a conserved current
and the amplitude is independent of the gauge parameter and of the longitudinal polarisation. This is why the
Feynman-gauge numerator above is enough.

## Signs, Averages and Identical Particles

| process | diagrams | relative sign | initial average | final-state factor |
|---|---|---|---|---|
| $e_{+}e_{-}\to\mu_{+}\mu_{-}$ | $1$ | — | $1/4$ | $1$ |
| $e_{+}e_{-}\to e_{+}e_{-}$ | $2$ | $-$ between $s$ and $t$ | $1/4$ | $1$ |
| $e_{-}e_{-}\to e_{-}e_{-}$ | $2$ | $-$ between $t$ and $u$ | $1/4$ | $1/2$ (identical) |
| $\gamma e_{-}\to\gamma e_{-}$ | $2$ | $+$ | $1/4$ | $1$ |
| $e_{+}e_{-}\to\gamma\gamma$ | $2$ | $+$ | $1/4$ | $1/2$ (identical) |

The last column is the phase-space symmetry factor, not a dynamical sign: two identical particles in the final state
are one configuration counted twice, so the integral is divided by $2!$. The Møller and Bhabha rows carry no such
factor in the differential cross section, where the two final electrons are labelled by their momenta; the $1/2$
belongs to the total cross section, where the two halves of the angular range are the same configuration.

**The averaging.** An initial-state average divides by the number of spin states, $2$ per fermion and $2$ per photon.
The averaged square is the observable, and the division is the flux factor's. The photon's two polarisations are the
two transverse states; the longitudinal and timelike states are not states of the massless field, and the Ward
identity above is what removes their would-be contributions from the sum.

## The Traces

A closed fermion line becomes a trace, and the trace is the reason the amplitudes are polynomials in the Mandelstam
variables. The four identities that do all the work are

$$
\operatorname{tr}\mathbf 1=4,\qquad
\operatorname{tr}\bigl(i\sum_{\imath}a_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\,i\sum_{\imath}b_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)=4\,a\cdot b,
$$
$$
\operatorname{tr}\bigl(i\sum_{\imath}a_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\,i\sum_{\imath}b_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\,i\sum_{\imath}c_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\,i\sum_{\imath}d_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)
=4\bigl[(a\cdot b)(c\cdot d)-(a\cdot c)(b\cdot d)+(a\cdot d)(b\cdot c)\bigr],
\qquad
\operatorname{tr}R_{\vec e_z}(\text{two vectors})=0 .
$$

The first two are the reason a massless amplitude is homogeneous in the momenta; the third is the reason the muon-pair
square is a sum of two terms, $t^{2}$ and $u^{2}$, rather than four. The trace algebra is the $4$ and $7$ of the
effective theory, read at the tree. The value trace vanishes for two vectors, which is why the parity-even
processes of this article carry no $\epsilon_{\imath\jmath\rho\sigma}$; the parity-odd ones appear when four vectors meet
the axial vertex.

## The Cross Section

$$
\mathrm d\sigma=\frac{\overline{|\mathcal M|^{2}}}{4\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}}\;\mathrm d\Phi_n ,
$$

with the flux, the averaged square and the phase space. In the massless limit the flux is $2s$ and the two-body phase
space is $\mathrm d\Omega/(8\pi)^{2}$, so the cross section is $\overline{|\mathcal M|^{2}}/(16\pi^{2}s)$ per unit
solid angle. For equal masses the flux factor is $4p\sqrt{s}=2\sqrt{s(s-4m^{2})}$, which is the $\lambda^{1/2}$ that
the general formula carries; the massless $2s$ is its $m\to0$ limit.

**The units.** The amplitude is dimensionless in the unit-action convention, and the cross section has the dimension of
an area. The conversion to the corpus's units restores the $2\pi$ factors at each vertex. One inverse energy squared in the old scale is $2.37\times10^{37}$ Planck areas, which is the factor behind every cross section above.

## Where the Details Live

Each process has its own article, and the articles carry the traces, the polarisation algebra and the limits.

**Compton.** [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html)
carries the polarisation algebra and the Klein–Nishina formula.

**Bhabha.** [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html) carries the two diagrams and the
interference.

**Møller.** [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) carries the identical-fermion sign.

**Coulomb.** Coulomb Scattering and Rutherford's Formula
carries the static limit.

## What the Tree Does Not Do

**It does not run.** $2\pi\alpha_u$ is a constant here, evaluated at zero momentum. The one-loop slot makes it
$2\pi\alpha_u(\mu)$ with $\alpha_u^{-1}(0)=861.023$ and $\alpha_u^{-1}(M_Z)=803.934$; the difference is $9.09$ in the inverse,
and it is a loop effect of order $2\pi\alpha_u$ relative to everything above.

**It does not make the collinear region finite.** The $t$- and $u$-channel photon exchanges diverge as $\theta\to0$
and $\theta\to\pi$; the electron mass cuts the divergence at $\theta\sim m/E$, and the integrated cross section then
carries $\ln(s/m^{2})$. The tree's $1/t^{2}$ is the Coulomb singularity, and it is physical until the detector's
angular cut or the mass removes it.

**It does not include the $Z$.** Above $\sqrt{s}\sim M_Z$ the neutral current contributes, and the $Z$-exchange
interference is the parity-violating asymmetry of the Møller article. The category's photon is the whole gauge sector
here.

**It does not bind.** Positronium, the Coulomb bound states and the resonances are non-perturbative in the
non-relativistic regime; the tree cross section is the Born term those corrections resum.

## Checks

1. The processes. Five, two diagrams each; the Coulomb limit is one diagram against a static source.
2. The coupling power. $8\pi^{2}e^{2}$ for all five, from two vertices.
3. The constraint. $s+t+u=4m^{2}$; massless, $s+t+u=0$.
4. Right angles. $t=u=-s/2$; at $\sqrt{s}=3.27\times10^{-20}$, $t=-5.34\times10^{-40}$.
5. The worked square. $128\pi^{4}e^{4}(t^{2}+u^{2})/s^{2}=64\pi^{4}e^{4}(1+\cos^{2}\theta)$.
6. The differential cross section. $\mathrm d\sigma/\mathrm d\Omega=(2\pi\alpha_u)^{2}(1+\cos^{2}\theta)/(4s)$.
7. The numbers at $\sqrt{s}=3.27\times10^{-20}$. $3.16\times10^{32}$ per unit solid angle at $90^\circ$; $5.29\times10^{33}$ total.
8. The scaling. $\sigma\propto1/s$; at $\sqrt{s}=6.54\times10^{-20}$ the total is $1.32\times10^{33}$.
9. The $Z$ scale. $6.34\times10^{29}$ at $\sqrt{s}=2.98\times10^{-18}$ with $\alpha_u^{-1}=861.023$, $7.31\times10^{29}$ with $803.934$; photon exchange alone in both.
10. Thomson. $8\pi r_e^{2}/3=4.05\times10^{40}$.
11. Klein–Nishina at $x=10^{-4}$. $8.3760\,r_e^{2}$ against $8.3776\,r_e^{2}$.
12. Bhabha at $90^\circ$, $\sqrt{s}=3.27\times10^{-20}$. Bracket $4.5$; $2.85\times10^{33}$ per unit solid angle.
13. Møller at $90^\circ$, $\sqrt{s}=3.27\times10^{-20}$. $(3+0)^{2}=9$; $1.14\times10^{34}$ per unit solid angle.
14. Rutherford at $p=3.27\times10^{-23}$, $90^\circ$. $1.26\times10^{39}$ per unit solid angle; the ratio to the $90^\circ$ annihilation value at $\sqrt{s}=3.27\times10^{-20}$ is $4\times10^{6}$, which is $(10^{3})^{2}$ times the angular factor $4$.

## Summary

Five tree processes, two diagrams each, one coupling. The amplitude is the coupling squared times a spinor string times
a propagator; the signs are the exchange's; and the gauge invariance is the Ward identity on the external legs.

The worked $s$-channel example gives $\overline{|\mathcal M|^{2}}=64\pi^{4}e^{4}(1+\cos^{2}\theta)$ and
$\mathrm d\sigma/\mathrm d\Omega=(2\pi\alpha_u)^{2}(1+\cos^{2}\theta)/(4s)$, which is $3.16\times10^{32}$ per unit solid angle at $90^\circ$ and
$\sqrt{s}=3.27\times10^{-20}$. The other four add one diagram, one sign or one polarisation sum, and each has its own article.

What the tree leaves out is stated rather than hidden: the loop that runs $2\pi\alpha_u$, the mass that cuts the collinear
singularity, the $Z$ that takes over above $2.98\times10^{-18}$, and the binding that the Born term only approximates.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal M$ | the invariant amplitude |
| $s,t,u$ | the Mandelstam variables, $s+t+u=\sum m_i^{2}$ |
| $u_s,v_s$ | the spinors; $\bar u,\bar v$ their conjugates |
| $\epsilon_{\imath}$ | the photon polarisation |
| $e$ | the charge, $e^{2}=\alpha_u=1/861.023$; the amplitude carries $8\pi^{2}e^{2}=4\pi(2\pi\alpha_u)$ |
| $r_e$ | the classical electron radius, $2\pi\alpha_u/m$ |
| $E_{\mathrm{CM}}$ | $\sqrt{s}$ |
| $\mathrm d\Phi_n$ | the $n$-body phase space |

## Further Reading

- [The QED Feynman Rules](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The rules these amplitudes use.
- [Crossing in Electrodynamics](crossing-in-electrodynamics-one-amplitude-four-processes.html). Why one function serves four processes.
- [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The polarisation algebra.
- [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html). The $s$–$t$ pair.
- [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The identical-fermion sign.
- [Scalar Electrodynamics at Tree Level](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The scalar's amplitudes.
- [The Chain of Electrodynamics](the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html). The ladder these amplitudes sit on.
- [The One-Loop Coefficient](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). Where the tree's constants acquire a scale.
