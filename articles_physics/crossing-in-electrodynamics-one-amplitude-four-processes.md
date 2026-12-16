# __Crossing in Electrodynamics: One Amplitude, Four Processes__

**Coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$ and the unrationalized Coulomb normalization holds. The rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$; every amplitude display below is written in that amplitude normalization.


----> <a href="../articles_physics_simplified/crossing-in-electrodynamics-one-amplitude-four-processes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The category has five tree processes and one vertex. Why does one analytic function serve four of
them, exactly which variable moves when a leg moves, and what does the move leave unchanged?

**The claim.** An amplitude is one analytic function of the Mandelstam variables. Moving a particle from the initial to
the final state and reversing its quantum numbers is a continuation in one of the variables, and the continued
function is the same amplitude. The coupling, the vertex and the propagator do not change; the cross section does.

**The answer.**

$$
\boxed{\;
\mathcal M_{12\to34}(s,t,u)\;\longrightarrow\;
\mathcal M_{1\bar3\to\bar2 4}(s,t,u)
\quad\text{with}\quad
\begin{cases}s\to s\\ t\to t\\ u\to u\end{cases}
\ \text{continued},
\quad
s+t+u=\sum_im_i^{2}
\;}
$$

**What it does not do.** It does not create a new process: the new process is the old one read in another region. It
does not change the dynamics. It does not carry the cross section across: the flux, the phase space and the angular
Jacobian are the new process's, and only the amplitude is shared.

## The Invariants and the Plane

For $1+2\to3+4$ the three invariants are

$$
s=(p_1+p_2)^{2},\qquad t=(p_1-p_3)^{2},\qquad u=(p_1-p_4)^{2},
\qquad
s+t+u=\sum_i m_i^{2}.
$$

The constraint is one line of algebra: expanding the three definitions gives
$3m_1^{2}+m_2^{2}+m_3^{2}+m_4^{2}+2p_1\cdot(p_2-p_3-p_4)$, and momentum conservation $p_1+p_2=p_3+p_4$ makes the
bracket $-p_1$, so the result is the mass sum. The three numbers therefore live on a plane, and a process is a region of that plane.

In the centre-of-mass frame of two equal masses,

$$
s=4E^{2},\qquad
t=-4p^{2}\sin^{2}\tfrac{\theta}{2},\qquad
u=-4p^{2}\cos^{2}\tfrac{\theta}{2},
\qquad
p^{2}=E^{2}-m^{2},
$$

and in the massless limit $p=E=\sqrt{s}/2$, so

$$
t=-\frac{s}{2}(1-\cos\theta),\qquad u=-\frac{s}{2}(1+\cos\theta),\qquad s+t+u=0 .
$$

| frame or limit | $s$ | $t$ | $u$ |
|---|---|---|---|
| equal masses, CM | $4E^{2}$ | $-4p^{2}\sin^{2}(\theta/2)$ | $-4p^{2}\cos^{2}(\theta/2)$ |
| massless, $\theta=90^\circ$ | $s$ | $-s/2$ | $-s/2$ |
| massless, forward | $s$ | $0$ | $-s$ |
| massless, backward | $s$ | $-s$ | $0$ |
| threshold, equal masses | $4m^{2}$ | $0$ | $0$ |

The physical region of the $s$-channel process is $s\ge4m^{2}$, $t\le0$, $u\le0$; the boundary $t=0$ is forward
scattering and $u=0$ is backward scattering, and both are the collinear limits of the exchanged photon. The crossed
process's region is another part of the same plane, where one of the other invariants plays the role of its $s$; the
continuation carries one region into the other around the boundary, and it is the reason the two regions can be
described by one function.

**Why two variables and not three.** The four-momenta carry $4\times4=16$ components; momentum conservation removes
four, the four mass-shell conditions remove four, and the six parameters of the Lorentz group remove six. The count
leaves two, and the two are $s$ and $t$; $u$ is fixed by $s+t+u=\sum m_i^{2}$. The two-to-two kinematics is therefore
a two-dimensional plane, and the three invariants are its coordinates with one linear relation.

## The Operation

The operation is: replace an incoming particle of momentum $p$ by an outgoing antiparticle of momentum $-p$. The
replacement conserves the total momentum and reverses the charge, the spin and the sign of the energy. On the external
legs it is the replacement of a spinor by its charge conjugate,

$$
u_s(p)\ \longleftrightarrow\ v_s(-p),\qquad
\bar u_s(p)\ \longleftrightarrow\ \bar v_s(-p),
$$

and the vertex, the propagator and the coupling are untouched. The amplitude is the same function evaluated at the
permuted invariants.

| the channels related | permutation | the pair it relates |
|---|---|---|
| $s$ and $t$ | $s\leftrightarrow t$, $u$ fixed | Compton and annihilation |
| $s$ and $u$ | $s\leftrightarrow u$, $t$ fixed | Møller and Bhabha |
| $t$ and $u$ | $t\leftrightarrow u$, $s$ fixed | the two exchange channels |

A two-to-two process keeps its particle number only when one leg is moved each way, so the table lists the net
permutation of such a pair; moving a single leg is the same continuation into a three-body region, and the analytic
statement is identical.

The table is read from the definitions. In the $s$-channel process $s=(p_1+p_2)^{2}$. In the process with legs 2 and 3
crossed, the incoming pair is $(p_1,-p_3)$, so the new $s$ is $(p_1-p_3)^{2}=t$, while the new $t$ is
$(p_1+p_2)^{2}=s$: that is the Compton–annihilation row. Crossing legs 2 and 4 instead gives $(u,t,s)$, the
Møller–Bhabha row.

**Why the amplitude is analytic.** The amplitude is a boundary value of an analytic function whose singularities are
the thresholds and the poles. The continuation is the function's, and it is unique once the singularities and the
$i\epsilon$ are fixed. The statement is the analytic $S$-matrix's, and the category uses it at tree level where the
function is explicit.

## The Same Function, Term by Term

**Møller and Bhabha.** $e_{-}e_{-}\to e_{-}e_{-}$ and $e_{+}e_{-}\to e_{+}e_{-}$ are one function of $s,t,u$. The
$s\leftrightarrow u$ continuation gives the other, and the $u$- and $s$-channel exchanges swap roles. In the massless
limit the two spin-averaged squares are

$$
M(s,t,u)=2\hat e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{s^{2}+t^{2}}{u^{2}}
+\frac{2s^{2}}{tu}\right],
\qquad
B(s,t,u)=2\hat e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{t^{2}+u^{2}}{s^{2}}
+\frac{2u^{2}}{st}\right],
$$

and the identity is term by term:

$$
B(s,t,u)=M(u,t,s).
$$

The first term $(s^{2}+u^{2})/t^{2}$ is symmetric in $s$ and $u$ and does not move; the second term
$(s^{2}+t^{2})/u^{2}$ becomes $(u^{2}+t^{2})/s^{2}$; and the interference $2s^{2}/(tu)$ becomes $2u^{2}/(ts)$. The
relative minus of the identical-fermion exchange is the same function's sign in the two regions: it is the $-$ between
the two diagrams, and crossing does not change it.

**A numerical check.** Take the massless point $s=4$, $t=-1$, $u=-3$, which satisfies $s+t+u=0$. Then

$$
B(4,-1,-3)=25+\frac{10}{16}-\frac{18}{4}=\frac{169}{8}=21.125,
\qquad
M(-3,-1,4)=\frac{169}{8},
$$

while at the same point

$$
M(4,-1,-3)=25+\frac{17}{9}+\frac{32}{3}=\frac{338}{9}=37.556 .
$$

The two numbers differ because they are two different regions of one function: $B$ at the point is $M$ at the
$s\leftrightarrow u$ permuted point, not $M$ at the point. A reader who evaluates both at the same arguments and finds
them unequal has found the crossing, not a contradiction.

**Compton and annihilation.** $\gamma e_{-}\to\gamma e_{-}$ and $e_{+}e_{-}\to\gamma\gamma$ are one function. The
$s\leftrightarrow t$ continuation gives the annihilation, and the $s$- and $t$-channel diagrams swap. In the
massless limit

$$
C(s,t,u)=2\hat e^{4}\left[-\frac{u}{s}-\frac{s}{u}\right],
\qquad
A(s,t,u)=2\hat e^{4}\left[\frac{u}{t}+\frac{t}{u}\right],
$$

and $C(s,t,u)=-A(t,s,u)$: the continuation carries the minus sign of the crossed fermion line, and the modulus is the
same function. At $s=4$, $t=-1$, $u=-3$ the two values are $C=4.167\hat e^{4}$ and $A=6.667\hat e^{4}$; the identity
relates $C$ at the point to $-A$ at the permuted point $(t,s,u)=(-1,4,-3)$, and both have modulus $4.167\hat e^{4}$.

**The general rule.** Any $2\to2$ process has three crossed channels, obtained by moving legs across in pairs, and the
four share one amplitude. The category's five are three independent functions: the fermion-fermion one, the
fermion-photon one, and the Coulomb limit of the second.

## The Cross Section Does Not Cross

The amplitude is shared; the observable is not. For any $2\to2$ process the differential cross section is

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{\overline{|\mathcal M|^{2}}}{64\pi^{2}s},
\qquad
\frac{\mathrm d\sigma}{\mathrm d t}
=\frac{\overline{|\mathcal M|^{2}}}{16\pi\lambda},
\qquad
\lambda=s^{2}-2s(m_1^{2}+m_2^{2})+(m_1^{2}-m_2^{2})^{2},
$$

so the same $|\mathcal M|^{2}$ at the same $(s,t,u)$ gives a cross section that depends on which $s$ the process calls
its own. At the crossed point the new $s$ is the old $t$ or $u$, which is negative in the old physical region; the new
process's physical region is elsewhere on the plane, and its $s$ is positive there. The function is continuous; the
cross section is not a function of the amplitude alone.

| quantity | crosses? | why |
|---|---|---|
| the amplitude $\mathcal M$ | yes | it is the analytic function |
| the squared amplitude | yes, up to the crossing sign | the spin sum is algebra |
| $\mathrm d\sigma/\mathrm d\Omega$ | no | the $1/s$ and the phase-space region are the process's |
| the total cross section | no | the integration region is the process's |
| the coupling and the vertex | yes, unchanged | one vertex, one coupling |

**The Jacobian.** The map between the angle and $t$ is process-specific:
$\mathrm d t/\mathrm d\Omega=\lambda/(4\pi s)$ in the equal-mass case and $s/(4\pi)$ in the massless limit. The
amplitude at a point is one number; the cross section at an angle is that number times the Jacobian of the map from
the point to the angle. Crossing moves the point and leaves the number; it moves the region and changes the Jacobian.

**The identical-particle factor.** $e_{+}e_{-}\to\gamma\gamma$ has two identical photons, so its phase space carries
$1/2!$ and its total cross section is half the integral over the labelled angle. The amplitude does not know this; the
factor is the phase space's. It is the cleanest example of the article's distinction: crossing gives the amplitude,
and the measurement's bookkeeping is added afterwards.

## The Analytic Structure

Every propagator carries Feynman's $+i\epsilon$:

$$
\frac{1}{t+i\epsilon},\qquad
\frac{1}{t-m^{2}+i\epsilon},\qquad
\frac{1}{s+i\epsilon},\qquad
\frac{1}{s-m^{2}+i\epsilon}.
$$

The poles are the single-particle states the channel can exchange, and their positions are the masses. The branch
points are the thresholds, where a channel opens.

| singularity | position | the state or the cut |
|---|---|---|
| photon exchange | $t=0$ | the massless photon, the Coulomb pole |
| $s$-channel photon | $s=0$ | annihilation through a virtual photon |
| electron exchange | $t=m^{2}$ | the crossed electron line |
| $s$-channel electron | $s=m^{2}$ | Compton's electron pole |
| $e_{+}e_{-}$ threshold | $s=4m^{2}$ | the two-fermion cut |
| $\gamma e_{-}$ threshold | $s=m^{2}$ | the electron-photon cut |

The $+i\epsilon$ is the prescription that picks the boundary value: the physical amplitude is the function approached
from above the cut, and the continuation to another region is a path in the cut plane that goes around the branch
point on the side the $+i\epsilon$ selects. The discontinuity across the cut is the imaginary part,

$$
\mathcal M(s+i\epsilon)-\mathcal M(s-i\epsilon)=2i\,\mathrm{Im}\,\mathcal M(s),
$$

and the optical theorem identifies $2\,\mathrm{Im}\,\mathcal M$ with the sum over intermediate states. The
prescription is part of the amplitude, not a calculational afterthought: a continuation that crossed the cut on the
wrong side would give the complex conjugate's region and the wrong sign of the imaginary part.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The numbers.** At $\sqrt{s}=3.268\times10^{-20}$ the $e_{+}e_{-}$ threshold $4m^{2}=1.110\times10^{-45}$
is six orders of magnitude below $s$, so the cut is effectively at the origin and the logarithm $\ln(s/m^{2})=15.2$ is
the whole effect of the mass. At a threshold the cross section is not analytic: the phase space vanishes like
$p_{\mathrm{cm}}$, and the amplitude's branch point is the statement.

## The Limits

**The massless limit.** With $s+t+u=0$, the squared amplitude is a homogeneous function of degree zero:
$\overline{|\mathcal M|^{2}}(\lambda s,\lambda t,\lambda u)=\overline{|\mathcal M|^{2}}(s,t,u)$. The cross section
then scales as $1/s$, because $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$ and the
numerator is scale-free. This is why every massless curve in the companion articles is a function of angles alone.

**The high-energy limit.** At finite mass the corrections are powers of $m^{2}/s$: at $\sqrt{s}=3.268\times10^{-20}$ with
$m=1.670\times10^{-23}$ the ratio is $2.6\times10^{-7}$, and at $2.980\times10^{-18}$ it is $3.1\times10^{-11}$. The
massive formulae of Møller and Bhabha reduce to the massless ones term by term, and the reduction is the statement
that the same three invariants satisfy $s+t+u=0$ in the limit.

**The threshold limit.** As $s\to4m^{2}$ the cm momentum vanishes, $p\to0$, and the non-relativistic Møller cross
section carries $1/p^{4}$, so it grows without bound at threshold and the Born term is no longer a good approximation. Crossing
maps the threshold of one channel to a pseudo-threshold of another: the point $s=4m^{2}$ of the $s$-channel is the
point $u=4m^{2}$ of the crossed process, which lies outside that process's physical region. The continuation passes
it, and the branch point is what makes the passage non-trivial.

**The Coulomb limit.** The $t$-channel photon pole at $t=0$ is the Rutherford singularity, and its residue is the
charge squared. In the crossed process the same pole appears as the $s$-channel photon at $s=0$; the residue is the
same $\hat e^{2}$, which is the statement that the annihilation and the scattering use one coupling.

## What Crossing Does Not Do

It does not change the coupling. The vertex is the same $\hat eiL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ in every region, and the residue of
every photon pole is the same $\hat e^{2}$; the two amplitudes at a crossed pair of points differ by kinematics, not
by a coupling.

It does not change the number of diagrams. The two diagrams of one process are the two of the crossed process, with the
legs relabelled. Møller's $t$- and $u$-channel exchanges become Bhabha's $t$- and $s$-channel diagrams; nothing is
added and nothing is dropped.

It does not add a sign beyond the exchange's. The identical-fermion minus is the anticommutator's and is present in
both regions; the extra minus that a single crossed fermion line carries is an overall sign of the amplitude, and it
squares away in the observable. The relative sign between two diagrams is not a crossing artefact, and it is the one
that survives in the interference term.

**The one subtlety.** The crossed process's amplitude is the continued function evaluated in the crossed region, and
the continuation's prescription, which side of the branch cut, is fixed by the $i\epsilon$. The prescription is part
of the amplitude, and the article states it rather than hiding it: every propagator carries $+i\epsilon$, the
physical region is the boundary value from above, and the continuation goes around the branch point on that side. A
formula that dropped the $i\epsilon$ would leave the continuation ambiguous at every threshold.

## Checks

1. The function. One analytic function of $s,t,u$; three invariants and one constraint.
2. The constraint. $s+t+u=\sum m_i^{2}$; massless, $s+t+u=0$.
3. The massless map. $t=-s(1-\cos\theta)/2$, $u=-s(1+\cos\theta)/2$; at $90^\circ$, $t=u=-s/2$.
4. The operation. Incoming particle to outgoing antiparticle, $p\to-p$, spinor to conjugate.
5. The permutations. $s\leftrightarrow t$; $s\leftrightarrow u$ (Møller–Bhabha); $t\leftrightarrow u$ (Compton–annihilation).
6. The invariance. Coupling, vertex and propagator unchanged; $\hat e^{2}$ at every photon pole.
7. Møller $\leftrightarrow$ Bhabha. One function, two regions; $B(s,t,u)=M(u,t,s)$.
8. The numerical point. At $(4,-1,-3)$: $B=169/8=21.125$ and $M(-3,-1,4)=169/8$.
9. The same point twice. $M(4,-1,-3)=338/9=37.556$, a different region of the same function.
10. Compton $\leftrightarrow$ annihilation. $C(s,t,u)=-A(t,s,u)$; at $(4,-1,-3)$, $C=4.167\hat e^{4}$ and $A=6.667\hat e^{4}$.
11. The cross section. $\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$; it does not cross.
12. The Jacobian. $\mathrm d t/\mathrm d\Omega=\lambda/(4\pi s)$; massless, $s/(4\pi)$.
13. The poles. $t=0$, $s=0$, $t=m^{2}$, $s=m^{2}$; the thresholds $s=4m^{2}$ and $s=m^{2}$.
14. The prescription. $+i\epsilon$; the discontinuity $2i\,\mathrm{Im}\,\mathcal M$; the optical theorem.

## Summary

Crossing is analytic continuation: an incoming particle becomes an outgoing antiparticle with reversed quantum numbers,
and the amplitude is the same function of $s,t,u$ in another region. The coupling, the vertex and the diagrams do not
change.

Møller and Bhabha are one function, $B(s,t,u)=M(u,t,s)$; Compton and annihilation are one function up to the crossed
fermion's sign; and the five tree processes are three independent functions. The pole structure and the $i\epsilon$
prescription are part of the amplitude, and the article states them.

The distinction the article turns on is between the amplitude and the observable. The amplitude is a function on the
Mandelstam plane and it crosses; the cross section is the function times the flux, the phase space and the Jacobian of
one region, and it does not. A reader who remembers only the boxed continuation has the amplitude; a reader who also
remembers the $1/(64\pi^{2}s)$ has the measurement.

## Summary of Notation

| symbol | meaning |
|---|---|
| $s,t,u$ | the Mandelstam variables, $s+t+u=\sum m_i^{2}$ |
| $\mathcal M_{12\to34}$ | the amplitude for $1+2\to3+4$ |
| $i\epsilon$ | the continuation's prescription |
| $\lambda$ | the Källén function, $s^{2}-2s(m_1^{2}+m_2^{2})+(m_1^{2}-m_2^{2})^{2}$ |
| $p_{\mathrm{cm}}$ | the centre-of-mass momentum, $\lambda^{1/2}/(2\sqrt{s})$ |
| $u_s,v_s$ | the spinors, exchanged under crossing |
| $\theta$ | the centre-of-mass scattering angle |

## Further Reading

- [Crossing: One Amplitude, Four Processes](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html). The general statement.
- [The Tree Amplitudes of QED](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The five processes.
- [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html). The $s$–$t$ pair.
- [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The identical-fermion sign.
- [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html). The fermion-photon function.
- [The S-Matrix](the-s-matrix-in-biquaternionic-form.html). The analytic structure.
- [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html). Where the amplitude comes from.
- [The QED Feynman Rules](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The rules crossing acts on.
