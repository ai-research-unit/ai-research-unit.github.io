# __Crossing in Electrodynamics: One Amplitude, Four Processes (simplified)__

**Coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$ and the unrationalized Coulomb normalization holds. The rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$; every amplitude display below is written in that amplitude normalization.


----> <a href="../articles_physics/crossing-in-electrodynamics-one-amplitude-four-processes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An amplitude is one analytic function of the Mandelstam variables, and moving a particle from the initial to the final state while reversing its quantum numbers is a continuation in one of them: $\mathcal M_{12\to34}(s,t,u)\to\mathcal M_{1\bar3\to\bar24}(s,t,u)$ with $s\to s$, $t\to t$, $u\to u$ continued and $s+t+u=\sum_i m_i^2$, so the coupling, the vertex and the diagrams are untouched, only the region changes, and the cross section does not cross.

## The Load-Bearing Ideas

### 1. The plane of the three invariants

For $1+2\to3+4$ the invariants are $s=(p_1+p_2)^2$, $t=(p_1-p_3)^2$, $u=(p_1-p_4)^2$, and they obey one linear constraint, $s+t+u=\sum_i m_i^2$, from expanding the definitions and using $p_1+p_2=p_3+p_4$. A process is therefore a region of a plane, not three independent numbers. In the centre-of-mass frame of two equal masses $s=4E^2$, $t=-4p^2\sin^2(\theta/2)$, $u=-4p^2\cos^2(\theta/2)$ with $p^2=E^2-m^2$, and in the massless limit $t=-\frac{s}{2}(1-\cos\theta)$, $u=-\frac{s}{2}(1+\cos\theta)$, $s+t+u=0$. The physical region of the $s$-channel is $s\ge4m^2$, $t\le0$, $u\le0$; the boundary $t=0$ is forward scattering and $u=0$ backward, the collinear limits of the exchanged photon. Two variables suffice because the count is $16-4-4-6=2$: sixteen momentum components, minus four for momentum conservation, four for the mass shells and six for the Lorentz group, leaving $s$ and $t$ with $u$ fixed by the constraint.

### 2. The operation, and which variable moves

The operation replaces an incoming particle of momentum $p$ by an outgoing antiparticle of momentum $-p$, conserving the total momentum and reversing the charge, the spin and the sign of the energy. On the external legs it is the spinor replacement $u_s(p)\leftrightarrow v_s(-p)$, $\bar u_s(p)\leftrightarrow\bar v_s(-p)$, with the vertex, propagator and coupling untouched. Which invariant moves is read from the definitions: the process with legs 2 and 3 crossed has incoming pair $(p_1,-p_3)$, so its new $s$ is $(p_1-p_3)^2=t$ and its new $t$ is $(p_1+p_2)^2=s$; crossing legs 2 and 4 instead gives $(u,t,s)$. The pairs are therefore one function's two regions:

| the channels related | permutation | the pair it relates |
|---|---|---|
| $s$ and $t$ | $s\leftrightarrow t$, $u$ fixed | Compton and annihilation |
| $s$ and $u$ | $s\leftrightarrow u$, $t$ fixed | Møller and Bhabha |
| $t$ and $u$ | $t\leftrightarrow u$, $s$ fixed | the two exchange channels |

A two-to-two process keeps its particle number only when one leg is moved each way, so the table lists the net permutation of such a pair; moving a single leg is the same continuation into a three-body region.

### 3. One function, term by term

Møller and Bhabha are one function of $s,t,u$, and the $s\leftrightarrow u$ continuation gives one from the other. In the massless limit the two spin-averaged squares are

$$
M(s,t,u)=2\hat e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{s^{2}+t^{2}}{u^{2}}+\frac{2s^{2}}{tu}\right],
\qquad
B(s,t,u)=2\hat e^{4}\left[\frac{s^{2}+u^{2}}{t^{2}}+\frac{t^{2}+u^{2}}{s^{2}}+\frac{2u^{2}}{st}\right],
$$

and the identity is term by term: $B(s,t,u)=M(u,t,s)$. The first term is symmetric in $s$ and $u$ and does not move, the second becomes $(u^2+t^2)/s^2$, and the interference $2s^2/(tu)$ becomes $2u^2/(ts)$. The numerical check makes the point. At $s=4$, $t=-1$, $u=-3$, which satisfies $s+t+u=0$,

$$
B(4,-1,-3)=25+\frac{10}{16}-\frac{18}{4}=\frac{169}{8}=21.125,
\qquad
M(-3,-1,4)=\frac{169}{8},
$$

while at the same point $M(4,-1,-3)=25+\frac{17}{9}+\frac{32}{3}=\frac{338}{9}=37.556$. The two differ because they are two regions of one function: $B$ at the point is $M$ at the permuted point. Compton and annihilation are likewise one function, $C(s,t,u)=2\hat e^4[-u/s-s/u]$ and $A(s,t,u)=2\hat e^4[u/t+t/u]$, with $C(s,t,u)=-A(t,s,u)$; at the same point $C=4.167\hat e^4$ and $A=6.667\hat e^4$. The category's five tree processes are three independent functions: the fermion-fermion one, the fermion-photon one, and the Coulomb limit of the second.

### 4. What crosses and what does not

The amplitude is shared; the observable is not. For any $2\to2$ process

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{\overline{|\mathcal M|^{2}}}{64\pi^{2}s},
\qquad
\frac{\mathrm d\sigma}{\mathrm d t}=\frac{\overline{|\mathcal M|^{2}}}{16\pi\lambda},
\qquad
\lambda=s^{2}-2s(m_1^{2}+m_2^{2})+(m_1^{2}-m_2^{2})^{2},
$$

so the same $|\mathcal M|^2$ at the same $(s,t,u)$ gives a cross section that depends on which $s$ the process calls its own. At the crossed point the new $s$ is the old $t$ or $u$, negative in the old region, while the new process's own $s$ is positive elsewhere on the plane.

| quantity | crosses? | why |
|---|---|---|
| the amplitude $\mathcal M$ | yes | it is the analytic function |
| the squared amplitude | yes, up to the crossing sign | the spin sum is algebra |
| $\mathrm d\sigma/\mathrm d\Omega$ | no | the $1/s$ and the phase-space region are the process's |
| the total cross section | no | the integration region is the process's |
| the coupling and the vertex | yes, unchanged | one vertex, one coupling |

The map between angle and $t$ is process-specific, $\mathrm d t/\mathrm d\Omega=\lambda/(4\pi s)$ for equal masses and $s/(4\pi)$ in the massless limit; crossing moves the point and leaves the number, moves the region and changes the Jacobian. The identical-particle $1/2!$ of $e_{+}e_{-}\to\gamma\gamma$ is the phase space's, not the amplitude's.

### 5. The analytic structure

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Every propagator carries Feynman's $+i\epsilon$: $1/(t+i\epsilon)$, $1/(t-m^2+i\epsilon)$, $1/(s+i\epsilon)$, $1/(s-m^2+i\epsilon)$. The poles are the single-particle states a channel can exchange, at $t=0$ and $s=0$ for the photon and $t=m^2$, $s=m^2$ for the electron; the branch points are the thresholds, $s=4m^2$ for $e_{+}e_{-}$ and $s=m^2$ for $\gamma e_{-}$. The $+i\epsilon$ picks the boundary value: the physical amplitude is approached from above the cut, and the continuation to another region is a path around the branch point on the side the $+i\epsilon$ selects. The discontinuity is $\mathcal M(s+i\epsilon)-\mathcal M(s-i\epsilon)=2i\,\mathrm{Im}\,\mathcal M(s)$, which the optical theorem identifies with the sum over intermediate states. At $\sqrt s=3.268\times10^{-20}$ the $e_{+}e_{-}$ threshold $4m^2=1.110\times10^{-45}$ lies six orders below $s$, so the logarithm $\ln(s/m^2)=15.2$ is the whole effect of the mass.

## What the Article Does Not Claim

- It does not create a new process: the new process is the old one read in another region.
- It does not change the dynamics: the coupling, vertex and diagrams are the same.
- It does not carry the cross section across: the flux, phase space and Jacobian are the new process's.
- It does not add a sign beyond the identical-fermion exchange's; the single crossed line's sign squares away.
- It does not make the continuation ambiguous: the $i\epsilon$ fixes which side of the branch cut.

## Five-Sentence Summary

1. For $1+2\to3+4$ the three invariants obey $s+t+u=\sum m_i^2$, so a process is a region of a two-dimensional plane.
2. Crossing replaces an incoming $p$ by an outgoing antiparticle $-p$, a spinor by its conjugate, and continues in $s,t,u$.
3. Møller and Bhabha are one function, $B(s,t,u)=M(u,t,s)$; Compton and annihilation are one up to the crossed fermion's sign.
4. The five tree processes are three independent functions, and the coupling and vertex are identical in every region.
5. The amplitude crosses but the cross section does not: it carries the flux, the phase space and the Jacobian of one region.

## One-Sentence Version

Crossing is analytic continuation in the Mandelstam variables: one function of $s,t,u$ describes four processes, and only the region, not the coupling or the vertex, changes.

## What This Simplification Omits

- The fuller conventions, the frame and limit table in full, the proof of analyticity, the $s\leftrightarrow u$ and $t\leftrightarrow u$ derivations in full, the singularity table, the threshold and Coulomb limits, the high-energy numbers, the checks list, the summary of notation, the summary, and the further reading.

Kept: the invariant definitions and the $16-4-4-6=2$ count; the crossing operation with the spinor exchange and the three-row permutation table; the Møller–Bhabha and Compton–annihilation functions with the $B=M(u,t,s)$ and $C=-A(t,s,u)$ identities and the $(4,-1,-3)$ numbers; the cross-section formulas, the "what crosses" table, the Jacobian and the identical-particle factor; the $+i\epsilon$ prescription, the pole and threshold positions, the discontinuity and the $\ln(s/m^2)=15.2$ number; and the disclaimers.
