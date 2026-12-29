# __The Creation Tension and Its Conservation__

----> <a href="../articles_physics_simplified/the-creation-tension-and-its-conservation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## The Tension Is a Stress

All equations are in the Original Planck Units, $h=c_0=G=k_B=1$, with signature $(-,+,+,+)$.

Under the Biquaternion Universe Dynamic Theory we make the hypothesis that a creation event is
$$
\varnothing \;\longleftrightarrow\; P + T .
$$
$T$ is a local tension: a stress with negative pressure spread over a neighbourhood, which tends to extend the space around it. Coarse-grained over a neighbourhood it is the pair $(\rho_T,p_T)$ with
$$
\rho_T\ge0,\qquad p_T<0,
$$
and its stress is
$$
T^{\mathrm{create}}_{\mu\nu}=\big(\rho_T+p_T\big)u_\mu u_\nu+p_T g_{\mu\nu},
\qquad p_T<0 ,
$$
with $u_\mu$ the four-velocity of the neighbourhood. The defining property is the negative pressure, not an energy density. In the dark branch the tension is pure, $\rho_T=0$, $p_T=-\rho_d$.

## Why a Negative Pressure Pushes

The acceleration equation is
$$
\frac{\ddot a}{a}=-\frac{4\pi}{3}\big(\rho+3p\big),
$$
so a pure tension with $\rho_T=0$, $p_T=-\rho_d$ has $\rho_T+3p_T=-3\rho_d<0$ and gives $\ddot a/a=+4\pi\rho_d>0$: it accelerates the expansion. This is the same statement as $w=-1$ in the dark branch and the same statement as $p_c<0$ in the creation-pressure equation; it is a classical fluid statement, not a quantum effect, and it does not require $\rho_T$ to be negative.

## The Work Ledger and Its Signs

A creation event puts $+E_P$ into the particle; the tension supplies the same energy as stress-work,
$$
W_T=-E_P .
$$
The sign convention: with $p_T<0$, stretching the tension ($dV>0$) does positive work
$$
W_{\mathrm{exp}}=-p_T\,dV=+E_P
$$
**on** the tension. The tension sector passes that work to the particle sector through $Q^\nu$, so its signed net contribution to the event ledger is $W_T=-E_P$, and $E_P+W_T=0$. $W_T$ is an exchange, not a stored energy density: for pure tension $\rho_T=0$, so the work comes from the stress, not from a reservoir. In Planck units one event with $E_P=1$ sweeps a volume
$$
dV=\frac{E_P}{\rho_d}=\frac{1}{\rho_d},
$$
so the volume per event is the inverse of the dark density — the same statement as $N\propto a^3$ with $n$ constant.

## All-Frame Positivity

Take a boost with velocity $v$. The energy density of the tension alone is
$$
T'_{00}=\gamma^2\big(\rho_T+v^2p_T\big),
$$
since the stress part contributes $p_T$ to the $T_{00}$ component and a boost mixes $\rho_T$ and $p_T$ with the factor $v^2$. Requiring $T'_{00}\ge0$ for **all** $v\in[0,1)$ gives two conditions:
$$
\rho_T\ge0\quad(v=0),
\qquad
\rho_T+p_T\ge0\quad(v\to1).
$$
Pure tension ($\rho_T=0$, $p_T=-\rho_d$) satisfies the first and fails the second, so
$$
T'_{00}=-\gamma^2v^2\rho_d<0 :
$$
the tension alone is **not** a positive-energy fluid in all frames. The statement "no negative $T_{00}$" is true only in the tension rest frame, or for the combined sector.

## The Combined Sector

The particle is dust at rest in the same neighbourhood, $(\rho_d,0)$; the tension is pure, $(0,-\rho_d)$. Their sum has
$$
\rho=\rho_d,\qquad p=-\rho_d,\qquad \rho+p=0 .
$$
Because $\rho+p=0$, the stress tensor degenerates:
$$
T^{\mathrm{eff}}_{\mu\nu}=(\rho+p)u_\mu u_\nu+p\,g_{\mu\nu}=-\rho_d\,g_{\mu\nu},
$$
and the boosted density is
$$
T^{\mathrm{eff}\prime}_{00}=\gamma^2\big(\rho_d+v^2(-\rho_d)\big)=\gamma^2\rho_d(1-v^2)=\rho_d
$$
for every $v$: the density is the same in every frame and the pressure is $-\rho_d$. The combined sector is therefore vacuum-like **exactly**, not approximately, and it is positive in every frame. Two consequences: no negative rest-energy density is posited, and $\rho_d+p_{\mathrm{eff}}=0$ is what saturates the null energy condition in the dark branch, which is also the degenerate case $\rho+p=0$ of [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html) where the source $\Gamma(\rho+p)$ vanishes for any rate.

## What the Model Avoids

- **Ghost.** No new quantum mode: the tension is a classical stress sourced by the creation rate, not a propagating negative-energy oscillator.
- **Negative-energy substance.** No negative rest-energy-density substance is posited; the tension alone is a stress whose boosted $T_{00}$ can be negative, while the combined sector is vacuum-like and positive in every frame.
- **Dirac sea.** A filled sea has negative energy and an antiparticle is a hole. The tension is a negative-pressure stress, not a filled negative-energy state.

## Operator Core

No new operator is needed for the tension: the only quantum object is the particle ladder $a_y,a_y^\dagger$ of the corpus's [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), and the tension is the classical stress determined by the creation rate. The algebra's split of positive from negative energy is external to the algebra; see [AI Physics Review](ai-physics-review.html). In particular the created tension is not a pair creation of two ladder states: $T$ is not an antiparticle mode.

## The Local Statement

The local conservation law is
$$
\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0,
\qquad
T^{\mu\nu}_{\mathrm{tot}}=T^{\mu\nu}_m+T^{\mu\nu}_{\mathrm{create}} ,
$$
with the exchange carried by the separate sector equations,
$$
\nabla_\mu T^{\mu\nu}_m=Q^\nu,
\qquad
\nabla_\mu T^{\mu\nu}_{\mathrm{create}}=-Q^\nu .
$$
The total is conserved and $Q^\nu$ is a transfer between the particle sector and the tension/geometry sector, not a creation of net energy.

## The Exchange on a Homogeneous Background

For a perfect fluid with four-velocity $u^\nu$ the divergence splits as
$$
\nabla_\mu T^{\mu\nu}_m=\big(\dot\rho+3H(\rho+p)\big)u^\nu+(\rho+p)a^\nu ,
$$
where $a^\nu$ is the acceleration, zero for a comoving fluid. Setting this equal to $Q^\nu$ and matching the balance $\dot\rho+3H(\rho+p)=\Gamma(\rho+p)$ fixes
$$
Q^\nu=\Gamma(\rho+p)u^\nu .
$$
Conversely, substituting this $Q^\nu$ reproduces the balance identically, so the sector equations and the thermodynamic equation are the same statement: the creation pressure of [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html) *is* the exchange term, and the sign is fixed by $\Gamma>0$ pushing space. For the dark branch $\rho+p=0$ and the exchange vanishes: the combined sector exchanges nothing with geometry, which is why it is conserved like a cosmological constant. What remains open is the covariant form of $Q^\nu$ off a homogeneous background, where the acceleration term and the spatial gradients of $\Gamma$ enter.

## Where the Conservation Identity Comes From

The corpus's [Energy and Information: Four Conservation Laws from One Identity](energy-and-information-four-conservation-laws-from-one-identity.html) derives conservation from the Noether identity. [Conservation as a Consequence](conservation-as-a-consequence.html) records that on a curved frame the ordinary divergence $\partial\cdot T=0$ is not the conservation law, and that covariant conservation needs the connection the corpus does not derive. At a point in Riemann normal coordinates the two coincide, so the pointwise statement used here is valid. The algebra supplies a conservation identity for a closed reversible system: energy is twice the scalar part of the four-momentum, fixed by $*$-unitary conjugation because the scalar part is cyclic and the quaternionic norm is multiplicative. The Hermitian norm is positive definite, but the quaternionic form is indefinite of signature $(3,1)$, so $m^2=E^2-|\mathbf p|^2$. The corpus's [AI Physics Review](ai-physics-review.html) states explicitly that the split of positive from negative energy is external to the algebra. The negative-pressure tension is therefore an external sector, not a consequence of $\mathbb B$.

## What the Model Keeps and Drops

Kept: local conservation with an exchange term $Q_{\mathrm{exchange}}$ between the sectors; the tension as negative pressure, not a negative-density substance; no net-energy postulate of any kind and no global constraint. Dropped: a global zero-energy balance; the total-energy bookkeeping of a zero-energy universe; any claim that $Q^\nu$ is a source of the total.

## Further Reading

- [Energy and Information: Four Conservation Laws from One Identity](energy-and-information-four-conservation-laws-from-one-identity.html), for the Noether identity.
- [Conservation as a Consequence](conservation-as-a-consequence.html), for the curved-frame caveat.
- [AI Physics Review](ai-physics-review.html), for the statement that the positive/negative energy split is external to the algebra.
- [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html), for the balance the exchange reproduces.
- [Biquaternion Universe Dynamic Theory: Creation Pressure and Growth](biquaternion-universe-dynamic-theory-creation-pressure-and-growth.html), for the overview.
