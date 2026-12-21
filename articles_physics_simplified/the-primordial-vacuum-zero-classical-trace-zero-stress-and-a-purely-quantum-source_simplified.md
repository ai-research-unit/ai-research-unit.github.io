# __The Primordial Vacuum: Zero Classical Trace, Zero Stress and a Purely Quantum Source (simplified)__

----> <a href="../articles_physics/the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Above $M_{\mathrm{VR}}$ the primordial vacuum is the zero matrix, $\langle\Xi\rangle=0$ with $V(0)=0$, so its stress vanishes identically — $\Theta_{\imath\jmath}=\eta_{\imath\jmath}\mathcal{L}=0$ and $\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}=0$ — not by cancellation, subtraction or tuning but because every field vanishes at the minimum, and the vacuum's only source is therefore quantum.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. Three senses of "vacuum", and this article's is the second

| sense | object | where it lives | what it is the vacuum of |
|---|---|---|---|
| algebraic | the minimal idempotent $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$, $\lvert\vec u\rvert=1$ | the algebra $\mathbb{B}$ | one fermionic mode |
| field-theoretic | the expectation $\langle\Xi\rangle$ | the scalar field's configuration space | the primordial scalar |
| quantised | the Fock vector $\lvert0\rangle$, with $a(\vec p)\lvert0\rangle=0$ | the Fock space | the quantised field |

The algebraic vacuum is a rank-one projector, a zero divisor on the light cone and a pure state of one fermionic mode; it is not an element of the scalar's configuration space and not the value of $\Xi$ — a reader who carries the idempotent here will look for a nonzero matrix where the answer is the zero matrix. And the axis is a unit vector, not a coordinate axis: the element $\tfrac12(e_t+i\vec u)$ is idempotent for every unit $\vec u$, and writing it along $\vec e_z$ is one point of an $S^2$ orbit that breaks the permutation symmetry the rest of the algebra keeps — so every statement about "the" idempotent is a statement about the orbit. The field-theoretic vacuum is a matrix-valued order parameter, not a number and not an algebra element: above $M_{\mathrm{VR}}$ that matrix is the zero matrix, which is still a matrix — the object is present, its value is zero, and the vanishing of the value is what makes the stress vanish.

### 2. The stress at the vacuum vanishes one term at a time

$$
\Theta_{\imath\jmath}=\frac{2}{\sqrt{|g|}}\frac{\delta S_{\mathrm{matter}}}{\delta g_{\imath\jmath}},\qquad \Theta_{\imath\jmath}=\operatorname{tr}\bigl(D_{\imath}\Xi\,D_{\jmath}\Xi\bigr)+g_{\imath\jmath}\mathcal{L}_{\Xi},\qquad \mathcal{L}_{\Xi}=-\operatorname{tr}\bigl(D_{\imath}\Xi\,D_{\imath}\Xi\bigr)-V(\Xi),
$$

with $D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4[A_{\imath},\Xi]$, the frame derivative being the definition and the closed form reproducing it once the signature's sign is carried correctly — the check a finite difference against $\delta S/\delta E_{\imath a}$, exact to $1.1\times10^{-10}$.

At the vacuum every term is zero, and zero one term at a time: $D_{\imath}\Xi=0$, because $\Xi$ is constant and zero and the connection is zero at the vacuum; $V(0)=0$, because the potential has no constant term; $F_{\imath\jmath}=0$, because the connection is zero; the fermions are zero and the Yukawa term with them; and the gauge trace is zero identically while the scalar trace is zero at the vacuum. "Identically" is the word that matters: the vanishing is not a cancellation between a positive kinetic and a negative potential term, not a subtraction of a constant, not a fine tuning — each term vanishes because each field vanishes. A vacuum with a nonzero $\Xi$ would have a nonzero $\Theta$ even with no gradient, through the $g_{\imath\jmath}\mathcal{L}$ term; this vacuum has neither.

Two matrices are in the section and they are not the same: $\Xi$ is the internal $4\times4$ Hermitian order parameter, $\Theta_{\imath\jmath}$ the spacetime stress — both zero at the primordial vacuum, where at the broken vacuum the first is $vD$ and the second proportional to the metric. The zero of the internal matrix is what makes the zero of the spacetime matrix.

### 3. The classical trace, and the quantum trace that is not a vacuum source

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}=-\bigl(\partial\Xi\bigr)^2-4V(\Xi)-\sum_fm_f\bar{\tilde\Xi}_f\tilde\Xi_f .
$$

The fermion term's sign is the all-low reading of the same convention and is what lets a massive fermion contribute negatively to the vacuum energy, as a fermionic zero-point sum does; but it is absent above VR because the fermions are massless there, and absent at the vacuum because $\langle\bar{\tilde\Xi}\tilde\Xi\rangle=0$, so no conclusion depends on the convention. The gauge trace vanishes classically for every configuration, because $F_{\imath n}F_{\jmath,n}-\tfrac14g_{\imath\jmath}F^2$ is traceless in four dimensions — so the classical trace above VR is the scalar's alone, and at the vacuum the scalar's is zero.

The quantum trace is a different object and not a vacuum source: the anomaly

$$
\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}\supset\frac{\beta(g_4)}{2g_4}\sum_{a,\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
$$

is proportional to $F_{\imath\jmath}F_{\imath\jmath}$ and therefore zero on a configuration with $F=0$ — at the perturbative vacuum the field strength is zero, so the anomaly is zero there, and a nonperturbative condensate with $\langle F^2\rangle\ne0$ would be a separate quantum contribution the corpus does not compute. Its coefficient above VR is the same $b_0$ that makes the force asymptotically free:

$$
b_0=\frac{34}{3},\qquad \alpha_4(M_{\mathrm{VR}})=0.058,\qquad \frac{b_0\alpha_4}{2\pi}=0.105,
$$

against QCD's $0.56$ at $3.27\times10^{-20}$, the coefficient quoted against $\tfrac14F^2$ so that the two forms differ by exactly that factor of four and nothing else, with no second factor of two hiding in the conversion. The number measures the quantum trace in a configuration with a field strength; it is not the trace of the vacuum.

The vacuum's quantum source is the zero-point sum, over degrees of freedom and not over fields — each bosonic state contributing $+\tfrac{1}{4\pi}\omega$ and each fermionic state $-\tfrac{1}{4\pi}\omega$, a massless vector counting two polarizations and a massive one three — and the corpus does not compute the sum and does not fix the subtraction either; above VR the zero-point sum is the whole of the cosmological-constant problem. The trace anomaly is not the zero-point sum: the anomaly is a quantum trace at nonzero $F$, the zero-point sum a quantum energy at zero $F$ — both quantum, only the second a vacuum source.

### 4. The ledger, and the one row that carries it

| | broken below VR | primordial above VR |
|---|---|---|
| vacuum matrix | $vD$ | $0$ |
| order-parameter direction | $D=\operatorname{diag}(-3,1,1,1)$; generator $iD$ | none selected |
| potential at the vacuum | $V_{\min}<0$ | $V(0)=0$ |
| classical vacuum energy | $V_{\min}<0$ | $0$ exactly |
| quantum vacuum energy | the zero-point sum | the zero-point sum, not computed |
| classical vacuum stress | $-V_{\min}\eta_{\imath\jmath}\ne0$ | $\mathbf{0}$ identically |
| classical trace at the vacuum | $-4V_{\min}>0$ | $0$ |
| quantum trace at nonzero $F$ | QCD anomaly, $b_0\alpha_s/2\pi=0.56$ at $3.27\times10^{-20}$ | $\mathrm{SU}(4)$ anomaly, $0.105$ |
| source at the vacuum | classical $+$ quantum | purely quantum |

The last row is the article, and the vacuum-stress row is why: above VR the classical stress is zero identically, so the vacuum's source is the zero-point sum and nothing else, while below VR the classical stress is nonzero — the phase difference is categorical, a difference in the presence of a classical source. And the sharp difference between the phases is not the trace anomaly against the potential: read that way the comparison sets a quantum trace beside a classical potential, and both phases have an anomaly and both have a potential, the anomaly not being a vacuum source in either. The row says something else: the broken vacuum carries a classical stress and the primordial one carries none.

### 5. What zero classical stress does not mean

- It does not mean the vacuum does not gravitate: the zero-point sum is a quantum source and the anomaly a quantum trace at nonzero field strength; the classical source is zero, the quantum source is not — a reader who hears "zero stress" and concludes "no gravity" has dropped the word classical.
- It does not mean the vacuum energy is zero physically: the classical contribution is zero in the model's normalisation; a constant term in $V$ would be a cosmological constant and is not part of this $V$, so $V(0)=0$ is a normalisation and not a cancellation — and $\Lambda$ is the name the Friedmann equation gives the total vacuum energy, not a second contribution beside the zero-point sum, so what $\Lambda$ would denote above VR is that sum, and the corpus does not fix it.
- It does not mean the stress is zero for excitations: at $\Xi\ne0$ the gradient and potential terms are nonzero; the statement is about the vacuum, not about the field.
- It does not mean the trace anomaly is zero: the anomaly is nonzero at nonzero $F$ and zero at the vacuum only because $F=0$.
- It does not mean the symmetric phase is stable forever: it is a region, the boundary $\mu_{\Xi}=0$ is the restructuring, and the one-loop potential can move the boundary.
- It does not mean the algebra has no direction: the Hermitian $D$ is a value the order parameter could take and the generator $iD=\operatorname{diag}(-3i,i,i,i)$ is in the algebra at $\operatorname{tr}D^2=12$; the vacuum selects neither, so the direction is latent above VR.

### 6. Why the direction is not in the vacuum

The potential is a function of the trace, so every direction in the fifteen is degenerate at $\mu_{\Xi}$: no direction is preferred, and the vacuum at the origin is invariant under all of $\mathrm{SU}(4)$. The direction becomes physical when the quadratic sign flips — at $M_{\mathrm{VR}}$ the coefficient $\mu_{\Xi}$ crosses zero and becomes negative, the origin becomes a maximum and the minimum moves to a nonzero matrix, and only that one coefficient flips; the trace coefficient keeps its positive sign, which keeps the *origin* curved up in the trace direction while the fifteen turn unstable. The traceless *condensate* is a separate statement: the fifth quartic $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ is even under $\Xi\to-\Xi$ and no symmetry removes it, and on $\Xi=t\mathbb 1+vD$ it gives $\partial V/\partial t|_{t=0}=-96(\lambda_{1}+\lambda_{5})v^{3}$, so the vacuum is traceless only on the branch $\lambda_{5}=-\lambda_{1}$ — a declared coefficient, not a consequence of the trace mass — and on that branch the stability floor is $\mu_{s}\ge\mu_{\Xi}T$ with $T\le0.64$, not $\mu_{s}>\mu_{\Xi}/4$. The direction is $D=\operatorname{diag}(-3,1,1,1)$, forced by the lepton-line declaration and the trace condition $\ell+3q=0$ up to scale; the magnitude is the only free number. So the direction is not a choice above VR and not a gauge artefact below it: the matrix is zero above and $vD$ below, nothing selected above and $vD$ below.

## Five-Sentence Summary

1. The vacuum here is the field-theoretic one, $\langle\Xi\rangle$, a matrix-valued order parameter equal to the zero matrix above $M_{\mathrm{VR}}$ — not the algebraic idempotent and not the Fock vector.
2. The stress is the frame derivative of the matter action, and at the vacuum it vanishes one term at a time — $D_{\imath}\Xi=0$, $V(0)=0$, $F_{\imath\jmath}=0$, the fermions zero — so it is zero identically and not by cancellation.
3. The classical trace is the scalar's alone above VR, the gauge part being traceless in four dimensions, and it is zero at the vacuum; the quantum anomaly is proportional to $F_{\imath\jmath}F_{\imath\jmath}$, zero at $F=0$, and so is a quantum trace at nonzero field strength and not a vacuum source.
4. The vacuum's quantum source is the zero-point sum, with coefficient $b_0\alpha_4/2\pi=0.105$ against QCD's $0.56$ at $3.27\times10^{-20}$ for the anomaly, and the corpus computes neither the sum nor its subtraction.
5. The categorical difference between the phases is the presence of a classical source — $-\eta_{\imath\jmath}V_{\min}$ below against zero identically above — while the direction $\operatorname{diag}(-3,1,1,1)$ stays latent above VR and becomes physical when $\mu_{\Xi}$ flips sign.

## One-Sentence Version

Above $M_{\mathrm{VR}}$ the vacuum is the zero matrix, so its stress and classical trace vanish identically term by term and its only source is the quantum zero-point sum, which the corpus does not compute.

## What This Simplification Omits

- The section on the zero matrix in detail, the two-reading convention reconciliation for the flat frame, the checks table, the distinctions list, the summary, and the notation table and further reading.

Kept: the three senses with the idempotent's orbit caveat; the stress definition with its finite-difference tolerance; the five term-by-term zeros and the identically-not-cancellation argument; the two matrices distinguished; the classical trace with its fermion sign and the gauge-tracelessness; the anomaly with $b_0$, $\alpha_4$ and both numbers; the zero-point-sum statement; the full ledger; all six disclaimers; and the latent-direction argument with $\operatorname{tr}D^2=12$ and the trace condition.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the vacuum's own splitting, and the projection read is the vanishing trace.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
