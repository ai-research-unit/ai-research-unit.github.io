# __The Two Propagators of Electrodynamics: The Photon, the Gauge Parameter, and the Dirac Inverse (simplified)__

----> <a href="../articles_physics/the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A propagator is the inverse of the quadratic operator, and electrodynamics has two of them:
$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}+i\epsilon}\Bigl(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr),
\qquad
S(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon}
=\frac{i(\mathbf{g}_{\imath} p_{\imath}+m)}{p^{2}-m^{2}+i\epsilon}.
$$
The photon's inverse exists for every $\xi$ because the operator is transverse, and only the transverse part is fixed by the action; the longitudinal part is the gauge choice, and amplitudes are independent of it. The fermion's inverse is the Dirac operator's, not the Klein–Gordon one's, and the difference is the spin structure that makes the trace table and the magnetic moment.

## The Load-Bearing Ideas

### 1. Two inverses of two quadratic forms

The free density is quadratic, $\mathcal L_0=-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}+\bar\psi(\mathbf D_\partial-m)\psi$, and each quadratic form has an inverse in momentum space, defined by $D_{\imath\rho}(k)D^{-1}_{\rho\jmath}(k)=\delta_{\imath\jmath}$ for the photon and $S(p)S^{-1}(p)=\mathbf 1$ for the fermion. The photon's operator is
$$
\bigl(D^{-1}\bigr)_{\imath\jmath}(k)=k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath} ,
$$
the transverse projector times $k^{2}$, and it is not invertible on the whole space: the longitudinal vector $k_{\imath}$ is a zero mode, $k_{\imath}(D^{-1})_{\imath\jmath}=0$. The inverse exists only on the transverse subspace, and the general inverse is the transverse one plus a longitudinal piece,
$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}}\Bigl(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr),
$$
with $\xi$ the one free number; the check is $(k^{2}\delta_{\imath\rho}-k_{\imath} k_\rho)D_{\rho\jmath}=-i\delta_{\imath\jmath}$ for every $\xi$, because the longitudinal term is annihilated by the projector. The $+i\epsilon$ moves the poles off the real axis, $k_0=\pm(|\vec k|-i\epsilon)$, so the contour can be rotated; it is the boundary condition that makes the line time-ordered. The fermion's operator is $\mathbf{g}_{\imath} p_{\imath}-m$, whose inverse is
$$
S(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m}=\frac{i(\mathbf{g}_{\imath} p_{\imath}+m)}{p^{2}-m^{2}},
$$
the second form multiplying by $\mathbf{g}_{\imath} p_{\imath}+m$ and using $(\mathbf{g}_{\imath} p_{\imath})^{2}=p^{2}$; the pole is at $p^{2}=m^{2}$, and the $+i\epsilon$ is again the boundary condition. Both propagators are distributions, not functions: the pole prescription is part of the definition, and dropping it changes the answer.

### 2. The gauge parameter

The photon's quadratic operator is transverse, so it fixes $D_{\imath\jmath}$ only up to $k_{\imath} k_{\jmath} f(k^{2})$, and the standard form writes that freedom as $(1-\xi)$ times the longitudinal projector. The two named cases are $\xi=1$, Feynman gauge, where $D_{\imath\jmath}=-i\delta_{\imath\jmath}/k^{2}$, and $\xi=0$, Landau gauge, where the longitudinal term is doubled, $D_{\imath\jmath}=\frac{-i}{k^{2}}(\delta_{\imath\jmath}-k_{\imath} k_{\jmath}/k^{2})$. Neither is more correct: $\xi$ is bookkeeping for the longitudinal part the action does not determine, not a parameter of the theory. The physical statement is that $\xi$ cancels between diagrams: a longitudinal photon couples to a conserved current, $k_{\imath}\Sigma_{\imath\jmath}=0$, so the $(1-\xi)$ term never contributes to an amplitude whose external photons are transverse and whose internal fermions are on shell. The cancellation is exact and diagram by diagram in QED, because the Ward identity holds at every vertex. The scalar makes the contrast: its propagator is $\Delta(k)=i/(k^{2}-m_0^{2}+i\epsilon)$, with the pole at $k^{2}=m_0^{2}$, the residue $i/2m_0$ and no numerator; one component, no spin sum and no $\xi$, and the residue is the relativistic normalisation. The photon has $\xi$ because it has no mass term; the scalar has none because it has no gauge redundancy.

### 3. The Dirac inverse

The Dirac operator is first order, $\mathbf{g}_{\imath} p_{\imath}-m$, and its inverse is not the Klein–Gordon propagator $i/(p^{2}-m^{2})$: multiplying by $\mathbf{g}_{\imath} p_{\imath}+m$ gives the scalar denominator times the matrix numerator, so the propagator carries a spin structure the scalar's does not. The numerator is the completeness relation continued off shell, $\mathbf{g}_{\imath} p_{\imath}+m=\sum_su_s(p)\bar u_s(p)$, projecting onto positive-energy solutions on shell; the residue at $p^{2}=m^{2}$ is the wave-function normalisation. The two poles are the particle and the antiparticle, and the $i\epsilon$ puts the particle pole below and the antiparticle pole above the real axis, which is what makes the Feynman propagator the time-ordered product $\langle0|T\psi(x)\bar\psi(y)|0\rangle$. The Klein–Gordon propagator is the square's inverse, $i/(p^{2}-m^{2})$, and it has the same poles; the Dirac propagator differs by the numerator, which is why a fermion loop is a trace with a $\mathbf{g}_{\imath} p_{\imath}+m$ at each external pair and a scalar loop is not. The massless limit is smooth, $S(p)=i\mathbf{g}_{\imath} p_{\imath}/p^{2}$, and the pole at $p^{2}=0$ is the same one the photon has.

### 4. Why the two are enough

The two propagators are the whole free theory: every internal line is one of them, and the vertices are the only other ingredients. The photon's transverse projector is the statement that only two of its four components propagate — the two physical polarisations — the longitudinal and timelike components being gauge artefacts that cancel; the fermion's numerator is the statement that its two spin states propagate with the right spin sum. Neither contains an interaction parameter: $\xi$ is gauge, $m$ and $e$ the fermion's mass and charge, and the residue is fixed by normalisation. The on-shell limit is the external leg: $S(p)$ has a pole at $p^{2}=m^{2}$ and the residue is the spin sum, so an external fermion is the pole's residue and an internal line is the off-shell continuation. The photon's pole at $k^{2}=0$ is the same statement for the transverse modes, and the gauge parameter drops out of the residue.

### 5. What the propagators are not

They are not the dressed propagators: the self-energy and the vacuum polarisation correct them, and the corrected propagator is the geometric series $D+D\Sigma D+\cdots$, whose first term is the tree line. They are not the fields' Green's functions in a fixed background: a background changes the operator, and the propagator becomes the background's inverse. The residue is the wavefunction: the one-loop correction changes it from $-i$ to $-iZ_3$ for the photon and from $i$ to $iZ_2$ for the fermion, and those constants are the fields' renormalisations. The tree table's unit residues are the statement $Z_3=Z_2=1$ at tree order, not a theorem about the quantum theory.

## What the Article Does Not Claim

- It does not derive the propagators from a canonical quantisation; it inverts the quadratic forms and states the pole prescription.
- It does not prove that $\xi$ cancels beyond the diagrams where the current is conserved; the Ward identity does that.
- It does not give the photon a mass or a longitudinal physical mode.

## Five-Sentence Summary

1. The photon propagator is the inverse of $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$, exists for every $\xi$ because the operator is transverse, and carries the gauge freedom in its longitudinal part.
2. The fermion propagator is the inverse of $\mathbf{g}_{\imath} p_{\imath}-m$, with the numerator $\mathbf{g}_{\imath} p_{\imath}+m$ and the Klein–Gordon denominator $p^{2}-m^{2}$.
3. The $i\epsilon$ is the Feynman contour, putting the particle pole below and the antiparticle pole above the real axis.
4. $\xi$ cancels against conserved currents, which is why Feynman gauge is enough; the scalar propagator has no $\xi$, no spin sum and no numerator.
5. The tree lines are the first term of the dressed series, and their unit residues say $Z_3=Z_2=1$ at tree order.

## One-Sentence Version

The photon and fermion propagators are the inverses of $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$ and $\mathbf{g}_{\imath} p_{\imath}-m$, the first carrying a gauge parameter that cancels against conserved currents and the second carrying the spin numerator that distinguishes it from the Klein–Gordon propagator.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: both boxed propagators; the inversion with the transverse zero mode and the $\xi$ check; the $i\epsilon$ contour; the Feynman, Landau and scalar comparisons; the Dirac numerator and its relation to the spin sum; and the list of what the propagators are not.
