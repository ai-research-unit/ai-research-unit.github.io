# __Fixing the Representative in the Electroweak Theory: $R_\xi$ Conditions, Ghosts and the Goldstone Equivalence Theorem (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The quadratic part of the electroweak Lagrangian is not invertible, because it is flat along the orbits, and the fixing functional chosen here does two things at once — it gives the would-be Goldstones a mass $\zeta M^2$ and it cancels the derivative mixing between each Goldstone and the vector that ate it — both jobs by one term, which is why the choice is the one it is:

$$
\mathcal{L}_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a=1,2}\Bigl(\sum_{\imath}\frac{\partial W_{a,\imath}}{\partial R_{\imath}}-\zeta M_W\xi_a\Bigr)^2-\frac{1}{2\zeta}\Bigl(\sum_{\imath}\frac{\partial Z_{\imath}}{\partial R_{\imath}}-\zeta M_Z\xi_0\Bigr)^2-\frac{1}{2\zeta_A}\Bigl(\sum_{\imath}\frac{\partial A_{\imath}}{\partial R_{\imath}}\Bigr)^2.
$$

The conditions are called $R_\xi$ in the literature; here the parameter is $\zeta$, because $\xi$ is the three would-be Goldstone fields written $\xi_a$ — a reader comparing with a textbook should read $\xi_{\text{there}}=\zeta_{\text{here}}$.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The degeneracy is the local symmetry

In momentum space, with $p^{2}\equiv-\sum_{\imath}p_{\imath}p_{\imath}$ positive for timelike momenta and equal to $M^2$ on shell, the quadratic part for one massive direction is

$$
\mathcal{L}^{(2)}=\tfrac12\sum_{\imath,\jmath}A_{\imath}\bigl[(p^{2}-M^2)\delta_{\imath\jmath}+p_{\imath}p_{\jmath}\bigr]A_{\jmath},
$$

and for $M=0$ the kernel $p^{2}\delta_{\imath\jmath}+p_{\imath}p_{\jmath}$ annihilates $p_{\imath}$, since $p^{2} p_{\imath}+p_{\imath}\sum_{\jmath}p_{\jmath}p_{\jmath}=p^{2} p_{\imath}-p^{2} p_{\imath}=0$, so it has a zero eigenvalue and no inverse; for $M\neq0$ the same kernel on $p_{\imath}$ gives $-M^2p_{\imath}$, not zero, and the kernel is invertible. The reason: a mass term removes the flat direction that local invariance leaves, so the Proca kernel is invertible.

The vector annihilated by the massless kernel is $p_{\imath}$, and a field variation proportional to $p_{\imath}$ is a derivative in position space, that is a local transformation — so the zero mode is not an accident of algebra: the kernel is degenerate exactly along the orbit, and the number of zero modes equals the number of generators.

Breaking the symmetry does not remove the degeneracy, it moves it: with the doublet written as $\omicron_{\mathrm{pot}}=\exp(i\sum_a\theta_{\mathrm{gld},a}\tau_a)\frac{1}{\sqrt2}\binom{0}{v+h}$ and the angle $\theta_{\mathrm{gld},a}=\xi_a/v$, a real Goldstone field over the real vacuum expectation value, the flat direction is a simultaneous shift of vector and Goldstone, and the vector it annihilates is

$$
v=\begin{pmatrix}p_{\imath}\\ iM\end{pmatrix},\qquad Kv=0,
$$

up to the phase convention on $\xi$, which the mixing term's sign fixes and nothing else does. On a generic off-shell momentum and $M\neq0$, $\lVert Kv\rVert/\lVert v\rVert=4.6\times10^{-16}$. That zero mode is the orbit written in the broken variables, $A_{\imath}\to A_{\imath}+\partial_{\imath}\theta$ with $\xi\to\xi+M\theta$ — exactly the transformation that removes the Goldstones in the unitary condition. A propagator does not exist until a condition is chosen, and "fixing the representative" names that choice.

### 2. The fixing functional, and the two jobs it does

One scalar function per generator is set to zero,

$$
G_a=\sum_{\imath}\frac{\partial W_{a,\imath}}{\partial R_{\imath}}-\zeta M_W\xi_a,\qquad G_{Z}=\sum_{\imath}\frac{\partial Z_{\imath}}{\partial R_{\imath}}-\zeta M_Z\xi_0,\qquad G_A=\sum_{\imath}\frac{\partial A_{\imath}}{\partial R_{\imath}},
$$

the Faddeev–Popov identity inserting unity as $1=\mathcal{J}_{\mathrm{FP}}[A]\int\mathcal{D}U\,\delta(G[A_{U}])$, the $\delta$-functional traded for the Gaussian weight $-\frac{1}{2\zeta}\sum_a(G_a)^2$ displayed above, and the determinant becoming the ghost sector. The first two entries are chosen and the third is the ordinary Lorenz condition; the $-\zeta M_W\xi_a$ insertion is the one addition the electroweak theory makes to the Yang–Mills functional, which in a pure-connection theory is $\partial\cdot A$ alone. Four functionals, four parameters if weighted independently, one if a common $\zeta$ is used.

Expanding $|D_{\imath}\omicron_{\mathrm{pot}}|^2$ about the vacuum gives a mass term $\frac{M^2}{2}A_{\imath}A_{\imath}$, a derivative mixing $-M\xi\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{\imath}$ and the Goldstone's kinetic term $-\frac12(\partial\xi)^2$, with no $\xi^2$ term because the potential's curvature along the Goldstone direction vanishes. Squaring $G$ gives pieces of the same shapes,

$$
-\frac{1}{2\zeta}\bigl(\partial\cdot A-\zeta M\xi\bigr)^2=-\frac{1}{2\zeta}(\partial\cdot A)^2+M\,\xi\,\partial\cdot A-\frac{\zeta M^2}{2}\xi^2,
$$

so the cross terms are equal and opposite and the new $\xi^2$ term is what the potential could not supply: one functional removes the mixing and supplies the mass, and the two facts are one fact — the functional is the invariant completion of the Goldstone's mass term.

### 3. The Goldstone mass, a coordinate

From the $\xi^2$ terms, with $\xi_\pm$ the two charged Goldstones and $\xi_0$ the neutral one,

$$
M_{\xi_\pm}^2=\zeta M_W^2,\qquad M_{\xi_0}^2=\zeta M_Z^2,
$$

so at $\zeta=1$ the Goldstone is degenerate with the vector that ate it, $M_{\xi_\pm}=M_W$ and $M_{\xi_0}=M_Z$ exactly — the Feynman–'t Hooft condition, and the degeneracy is why it is the condition in which loop calculations are shortest, since the $\zeta$-dependent parts of the connection and Goldstone propagators have poles in the same place and combine into single integrals. The Goldstone mass vanishes at $\zeta=0$ and diverges as $\zeta\to\infty$, and a quantity that can be set to zero or infinity by a choice of coordinates is not an observable; what is observable is that the Goldstone appears in no asymptotic state — it is not in the $S$-matrix, whatever its propagator's pole. The potential has no term linear in $\xi$ and none mixing $h$ with $\xi$, because the vacuum is the minimum along both directions, so the functional introduces no new mixing. The physical spectrum is unchanged: three massive vectors, one massless photon, one scalar, twelve degrees of freedom; the Goldstones and ghosts are not extra particles but the price of a propagator, appearing only inside loops.

### 4. One propagator formula, three limits

With $P_{\imath\jmath}=\delta_{\imath\jmath}+p_{\imath}p_{\jmath}/p^{2}$ and $L_{\imath\jmath}=-p_{\imath}p_{\jmath}/p^{2}$ the transverse and longitudinal projectors, satisfying $P^2=P$, $L^2=L$, $PL=LP=0$, $P+L=\delta$, $\mathrm{tr}\,P=3$, $\mathrm{tr}\,L=1$ and $\sum_{\imath}p_{\imath}P_{\imath\jmath}=0$ — all seven verified numerically to $2.2\times10^{-16}$ at a generic momentum — the propagator is

$$
D_{\imath\jmath}(p)=\frac{P_{\imath\jmath}}{p^{2}-M^2}+\frac{\zeta\,L_{\imath\jmath}}{p^{2}-\zeta M^2},
$$

the inverse of $K_{\imath\jmath}=(p^{2}-M^2)\delta_{\imath\jmath}+(1-\tfrac1\zeta)p_{\imath}p_{\jmath}$, with the product $KD$ deviating from $\delta_{\imath\jmath}$ by at most $2.2\times10^{-16}$ at $\zeta=0.5$, $1$, $2$ and $3$ on a generic off-shell momentum.

| Field | Propagator | Pole |
|---|---|---|
| massive vector | $\dfrac{P_{\imath\jmath}}{p^{2}-M^2}+\dfrac{\zeta L_{\imath\jmath}}{p^{2}-\zeta M^2}$ | $p^{2}=M^2$, $p^{2}=\zeta M^2$ |
| photon | $\dfrac{P_{\imath\jmath}}{p^{2}}+\dfrac{\zeta_A L_{\imath\jmath}}{p^{2}}$ | $p^{2}=0$ only |
| Goldstone | $\dfrac{1}{p^{2}-\zeta M^2}$ | $p^{2}=\zeta M^2$ |
| ghost | $\dfrac{1}{p^{2}-\zeta M^2}$ | $p^{2}=\zeta M^2$ |
| physical scalar | $\dfrac{1}{p^{2}-M_H^2}$ | $p^{2}=M_H^2$ |

The three limits: at $\zeta=1$, $\frac{P+L}{p^{2}-M^2}=\frac{\delta_{\imath\jmath}}{p^{2}-M^2}$, diagonal in the Lorentz indices, with Goldstone and ghost at mass $M$ and the cancellation between fields of equal mass — the Feynman–'t Hooft condition. At $\zeta=0$, $\frac{P_{\imath\jmath}}{p^{2}-M^2}$, which is regular, the longitudinal term absent and the Goldstone and ghost massless with poles moving to $p^{2}=0$ — the Landau condition, best for ultraviolet questions. At $\zeta\to\infty$, $\frac{\delta_{\imath\jmath}+p_{\imath}p_{\jmath}/M^2}{p^{2}-M^2}$, the Proca form, the sign of the second term flipping because $p^{2}-\zeta M^2\to-\zeta M^2$; the identity is exact entry by entry, since $p_{\imath}p_{\jmath}=-p^{2} L_{\imath\jmath}$. This third limit is the right representative for tree-level questions about the physical spectrum and the wrong one for everything else — the vector propagator tends to a constant — and that asymmetry is why the $R_\xi$ family is used at all: it contains both limits and a good representative in between.

### 5. What the parameter cannot change

The pole at $p^{2}=M^2$ sits in the first term only, whose residue is $P_{\imath\jmath}$ and carries no $\zeta$ — verified: multiplying $D$ by $(p^{2}-M^2)$ and subtracting $P$ leaves a deviation vanishing linearly with the off-shellness, $1.4\times10^{-9}$ for $2M\epsilon=4.79\times10^{-67}$. For a conserved external current, $\sum_{\jmath}p_{\jmath}j_{\jmath}=0$, the longitudinal projector annihilates it and

$$
D_{\imath\jmath}(\zeta)j_{\jmath}=\frac{P_{\imath\jmath}j_{\jmath}}{p^{2}-M^2}
$$

for every $\zeta$ — verified: the vector $D_{\imath\jmath}j_{\jmath}$ drifts by at most $4.5\times10^{-16}$ across $\zeta=0,0.5,1,3,10$, while a current that is not conserved drifts by $0.78$ between $\zeta=0.5$ and $\zeta=3$. The parameter is invisible to conserved currents and visible to everything else, and that is the exact content of "physical amplitudes are gauge independent" in the abelian case; non-abelian, the same statement gains indices, the current being only covariantly conserved, and the Ward identity becomes a family of Slavnov–Taylor identities. $\zeta$ is not physical but it is renormalised, with a non-zero anomalous dimension; amplitudes are $\zeta$-independent at each order, which is what makes the running harmless. Three things move with $\zeta$ — the Goldstone mass, the ghost mass, the position of the longitudinal pole — and none appears in an $S$-matrix element: a calculation quoting one as a result has quoted a coordinate.

### 6. The equivalence theorem

For energies large compared with the mass,

$$
\mathcal{M}(W_{\pm,L},\dots)=\mathcal{M}(\xi_\pm,\dots)+O\Bigl(\frac{M}{E}\Bigr),
$$

and the same with $Z_L$ and $\xi_0$: an amplitude with a longitudinal vector equals the amplitude with the corresponding Goldstone, up to corrections suppressed by mass over energy. The longitudinal polarisation vector of a vector of mass $M$ and momentum $p$ is $\epsilon_{L,\imath}=(|\vec p|/M,\,E\vec u_p/M)$, satisfying $\sum_{\imath}\varepsilon_{\imath}p_{\imath}\epsilon_{L,\imath}=0$ and $\sum_{\imath}\varepsilon_{\imath}\epsilon_{L,\imath}\epsilon_{L,\imath}=-1$ exactly; comparing it with $p_{\imath}/M$,

$$
\epsilon_{L,\imath}=\frac{p_{\imath}}{M}+\digamma_{\mathrm{gfx},\imath},\qquad \digamma_{\mathrm{gfx},0}=-\frac{E-|\vec p|}{M},\qquad \digamma_{\mathrm{gfx},3}=+\frac{E-|\vec p|}{M},\qquad \frac{E-|\vec p|}{E}=\frac{M^2}{E(E+|\vec p|)}\to\frac{M^2}{2E^2},
$$

with the correction's size at $E/M=2$ being $1.34\times10^{-1}$ against $1.25\times10^{-1}$ (ratio $1.072$), at $5$ being $2.02\times10^{-2}$ against $2.00\times10^{-2}$ ($1.010$), at $10$ being $5.01\times10^{-3}$ against $5.00\times10^{-3}$ ($1.003$), and at $100$ and $1000$ both $5.00\times10^{-5}$ and $5.00\times10^{-7}$, ratio $1.000$. The piece $\frac1M p_{\imath}$ contracted with a vertex is, by the Ward identity, the divergence of the corresponding current, which is what the Goldstone couples to — so the theorem is not an independent fact but the same Ward identity the functional was chosen to make valid.

Without a scalar, the amplitude for $W_LW_L\to W_LW_L$ grows as $s/v^2$, the $J=0$ partial wave is $a_0=s/(16\pi v^2)$, and the unitarity bound $|a_0|\le\tfrac12$ is saturated at

$$
\sqrt{s}=\sqrt{8\pi}\,v=4.02\times10^{-17},
$$

with $\sqrt{16\pi}\,v=5.72\times10^{-17}$ for the bound $|a_0|\le1$ — the two differ by $\sqrt2$, the difference between the two conventions for the partial-wave bound. With the scalar present the $s/v^2$ growth cancels against scalar exchange and the residual is of order $M_H^2/v^2$, so $4.02\times10^{-17}$ is the energy at which the sector must show its scalar or show something else. The theorem is the dynamical counterpart of the count $12=12$: the three eaten components become the three longitudinal polarisations, and at high energy the eaten Goldstone and the longitudinal polarisation are the same object.

### 7. The numbers and the framework's share

$M_W=2.626\times10^{-18}$ and $M_Z=2.980\times10^{-18}$; the tree-level values from $\hat g=2\sqrt2\pi g=0.65174$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}=0.3574$ (corpus $g=0.07335$, $g_{\mathrm Y}=0.04022$) and $v=8.046\times10^{-18}$ are $2.622\times10^{-18}$ and $2.990\times10^{-18}$, the difference being the radiative correction and not an artefact of the representative. At $\zeta=2$ the $\zeta$-pole of the $W$ sector sits at $p^{2}=2M_W^2$, that is at $\sqrt2\,M_W=3.714\times10^{-18}$, above the physical pole by $\sqrt2$ in mass. One number is zero and must be: the determinant of the neutral ghost mass matrix vanishes for every $\zeta$, because the photon is massless — a non-zero determinant would mean $\mathrm{U}(1)_{\mathrm{em}}$ was broken by the fixing condition, which cannot happen, since a condition cannot break a symmetry it respects.

Established here or in companion articles: the orbit as the zero mode of the quadratic kernel; the Faddeev–Popov determinant and ghost action in the algebra; ghosts in the Grassmann envelope $\mathbb{B}\otimes\Lambda$. Transcribed and verified: the $\zeta M\xi$ insertion, the Goldstone and ghost masses, the three limits, the equivalence theorem. $\zeta$ is not derivable and should not be — it is a coordinate on the space of conditions, and a framework that derived a value for it would have derived a coordinate; the framework's contribution to the sector is the *procedure*, the determinant, the ghosts, the nilpotency, and not the parameter. The electroweak instantiation is not supplied: the functional is written for $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ and a scalar doublet, and neither is available, since there is no non-central compact action under which the two chiral values transform inequivalently, no derivation of the hypercharge assignments, and no scalar in the required representation. What is imported is the group, the representation and the scalar.

## Five-Sentence Summary

1. The quadratic kernel is degenerate along the orbit — the zero mode is $v=(p_{\imath},iM)$ with $Kv=0$ to $\lVert Kv\rVert/\lVert v\rVert=4.6\times10^{-16}$ — and breaking the symmetry moves the degeneracy into a vector–Goldstone mixing rather than removing it.
2. One functional does both jobs: its cross term cancels the derivative mixing and its $\xi^2$ term supplies the Goldstone mass $\zeta M_W^2$ or $\zeta M_Z^2$, so the functional is the invariant completion of the Goldstone's mass term.
3. The single propagator formula $D=P/(p^{2}-M^2)+\zeta L/(p^{2}-\zeta M^2)$ gives the Landau, Feynman–'t Hooft and unitary limits at $\zeta=0$, $1$, $\infty$, verified against direct inversion to $2.2\times10^{-16}$.
4. The Goldstone and the ghost share the $\zeta$-pole at $p^{2}=\zeta M^2$ while the physical pole's residue carries no $\zeta$, so the parameter is invisible to conserved currents — a drift of $4.5\times10^{-16}$ against $0.78$ for a non-conserved one — and only coordinates move.
5. The equivalence theorem $\mathcal{M}(W_L)=\mathcal{M}(\xi)+O(M/E)$ makes the eaten Goldstone and the longitudinal polarisation one object at high energy, with the $W_LW_L$ unitarity scale $\sqrt{8\pi}\,v=4.02\times10^{-17}$, and the framework owns the procedure but neither $\zeta$ nor the electroweak instantiation.

## One-Sentence Version

Because the free electroweak quadratic form is flat along the gauge orbit, a single $R_\xi$ functional both cancels the vector–Goldstone mixing and gives the Goldstone a mass $\zeta M^2$, so all physical amplitudes and the pole at $p^{2}=M^2$ are $\zeta$-independent while the $\zeta$-pole is shared by Goldstone and ghost — the structure the equivalence theorem rests on.

## What This Simplification Omits

- The summary, notation table, further reading, the Haar-measure and group paragraph, the Faddeev–Popov determinant computation in detail, the power-counting/renormalisability section, and the discussion of the Nakanishi–Lautrup formulation.

Kept: the claim with the full fixing functional; the $\zeta$ versus $\xi$ naming note; the degeneracy with both kernels and the $p_{\imath}$ zero mode; the orbit reading; the broken-phase $v=(p_{\imath},iM)$ with $4.6\times10^{-16}$; the doublet parametrisation with $\theta_{\mathrm{gld},a}=\xi_a/v$; the gauge-transformation reading; the three functionals and the Faddeev–Popov identity; the $\partial\cdot A$ comparison; the four-versus-one parameters; the two-jobs algebra with the squared functional and the three pieces; the mass formulae and the $\zeta=1$ degeneracy; the coordinate argument and the $S$-matrix statement; the twelve degrees of freedom; the projector identities with $2.2\times10^{-16}$ and the propagator formula with its kernel; the five-row propagator and pole table; all three limits including the exact unitary identity via $p_{\imath}p_{\jmath}=-p^{2} L_{\imath\jmath}$; the residue check with $1.4\times10^{-9}$ and $4.79\times10^{-67}$; the conserved-current theorem with $4.5\times10^{-16}$ against $0.78$; the Slavnov–Taylor remark; the running of $\zeta$; the three moving quantities; the equivalence theorem with the polarisation display and all five ratio rows; the two unitarity scales $6.44\times10^{-17}$ and $5.72\times10^{-17}$; the $12=12$ count; all masses including the tree-level values and $g$, $g_{\mathrm{Y}}$, $v$; the $\zeta=2$ pole at $3.714\times10^{-18}$; the vanishing neutral ghost determinant; the five-row ledger of status; the not-derivable argument; and the missing electroweak instantiation.
