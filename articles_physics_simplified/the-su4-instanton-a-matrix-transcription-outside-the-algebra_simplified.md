# __The $\mathrm{SU}(4)$ Instanton: A Matrix Transcription Outside the Algebra (simplified)__

----> <a href="../articles_physics/the-su4-instanton-a-matrix-transcription-outside-the-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The primordial phase has non-perturbative structure, and it cannot be written in the algebra: one $\mathrm{SU}(4)$ instanton has action $S=8\pi^2/g_4^2=2\pi/\alpha_4(M_X)=108.2$, is suppressed by $e^{-S}=1.1\times10^{-47}$, and stands on the transcribed side of the ceiling with the fifteen generators and the group itself.

$$
S_{\mathrm{inst}}=\frac{8\pi^2}{g_4^2}=\frac{2\pi}{\alpha_4(M_X)}=108.2,\qquad e^{-S}=1.1\times10^{-47},\qquad \theta_4\ \text{periodic with period }2\pi
$$

## The Load-Bearing Ideas

### 1. The topological term: one coefficient, one integer, one period

$$
\mathcal{L}_\theta=\theta_4\frac{g_4^2}{16\pi^2}\operatorname{tr}\bigl(\mathbb{F}_{\imath\jmath}\tilde{\mathbb{F}}_{\imath\jmath}\bigr),\qquad \tilde{\mathbb{F}}_{\imath\jmath}=\tfrac12\varepsilon_{\imath\jmath\kappa\lambda}\mathbb{F}_{\kappa\lambda},
$$

with $\mathbb{F}=\sum_aF_at_a$ the matrix-valued curvature and the trace over the block; the $t_a$ are the normalised Hermitian generators, $t_a=iG_a/\sqrt{2n_a}$ on the anti-Hermitian printed arrays, with $n_a=\operatorname{tr}(G_a^{\dagger}G_a)$ equal to $2$ for the fourteen and $12$ for the corner, so that $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, $\mathbb{F}$ is Hermitian and $\operatorname{tr}(\mathbb{F}\tilde{\mathbb{F}})$ is real.

The normalisation is the one that makes the integral an integer:

$$
\frac{g_4^2}{16\pi^2}\int\operatorname{tr}(\mathbb{F}\tilde{\mathbb{F}})\in\mathbb{Z}\qquad\text{equivalently}\qquad \frac{g_4^2}{32\pi^2}\int F_{a,\imath\jmath}\tilde{F}_{a,\imath\jmath}\in\mathbb{Z} .
$$

One BPST instanton gives $\int F_a\tilde{F}_a=32\pi^2/g_4^2$, so the sum-over-generators form integrates to $1$ and the trace form to $\tfrac12\times32\pi^2/g_4^2\times g_4^2/16\pi^2=1$: the factor of two between the two displays is the trace's, not the group's — and dropping the $g_4^2$ while keeping the trace is the error that turns the integer $1$ into $1/g_4^2$. The coefficient $\theta_4$ is free and the group does not fix it: a total derivative does not affect the equations of motion but does affect the action of a configuration with nonzero winding, so $\theta_4$ weights every winding sector and no argument in the group selects its value. Its $2\pi$ periodicity follows from integrality: a sector of winding $n$ carries $e^{i\theta_4n}$, and shifting $\theta_4$ by $2\pi$ multiplies it by $e^{2\pi in}=1$ for every integer $n$ at once, which is what makes the shift a symmetry of the whole sum and not of one term. The trace is the matrix trace and not a sum over generators: the two agree as densities ($\operatorname{tr}(\mathbb{F}\tilde{\mathbb{F}})=\tfrac12F_a\tilde{F}_a$), but integrality is a statement about a bundle, and a sum over fifteen generators of fifteen numbers is not a Chern class.

### 2. The action, and the one number that matters

The action is independent of the instanton's size at tree level, because the classical $\mathrm{SU}(4)$ theory with massless content is scale invariant; the size dependence enters only through the running coupling at the inverse size, $S(\rho)=2\pi/\alpha_4(1/\rho)$ with $\alpha_4$ decreasing as $\rho$ decreases — so smaller instantons have larger action and are more suppressed, and the density $dn\sim d\rho\,\rho^{-5}e^{-S(\rho)}$ is dominated by the largest allowed size. The largest allowed size is set by the phase's own end: $\rho_{\mathrm{inst}}\lesssim1/M_{\mathrm{VR}}$, because an instanton larger than the restructuring scale would have to live in a phase that does not exist there — a statement about the model and not about the integral.

With $\alpha_4(M_X)=0.0581$, $S=108.2$ and $e^{-S}=1.1\times10^{-47}$; at the restructuring, $S(M_{\mathrm{VR}})=2\pi/0.05776=108.8$, six tenths larger, because the coupling has barely moved. The suppression is the same to two significant figures everywhere in the phase, which is why the article quotes one number. $1.1\times10^{-47}$ per unit four-volume in units of $M_{\mathrm{VR}}$ is not zero, and in a cosmological setting it would matter; inside the phase no observable depends on it at any accuracy the block claims, because every instanton-induced quantity carries at least one factor of $e^{-S}$ and $10^{-47}$ is forty-five orders below the few per cent at which the one-loop running is known. The point is not that the effect is negligible but that it is computable and large — the opposite of a strongly coupled theory where the semi-classical expansion fails.

### 3. The moduli: sixteen, eleven of them orientation

A single instanton has $4N=16$ parameters, and the split is exact for $\mathrm{SU}(N)$.

| modulus | count | what it is |
|---|---|---|
| translations | $4$ | where the instanton sits |
| dilatation | $1$ | its size $\rho$ |
| orientation | $11$ | how its $\mathrm{SU}(2)$ sits inside $\mathrm{SU}(4)$ |
| total | $\mathbf{16}$ | $4N$ with $N=4$ |

The orientation count is $11$ and not $15$, and the difference is what the instanton does not use: the embedded $\mathrm{SU}(2)$ has stabiliser $\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ in $\mathrm{SU}(4)$ — dimension $3+3+1=7$ — so its orbit has dimension $15-7=8$, and the other three are the rotations of the instanton inside its own $\mathrm{SU}(2)$; $8+3=11$ and $4+1+11=16$.

The instanton does not use all fifteen generators: its field strength lies in an $\mathrm{su}(2)$ subalgebra, and the connection can be brought to a representative in which only three generators appear — a choice of representative rather than a property of the solution, since in another fixing condition all fifteen components of $A_{\imath}$ can be nonzero while $F_{\imath\jmath}$ stays inside the $\mathrm{su}(2)$. That is not a defect but the construction, and it bears on the main point: the object that requires fifteen generators to be written at all uses three of them at a time. The embedding is a choice and not a unique one: $\mathrm{SU}(4)$ has several conjugacy classes of $\mathrm{SU}(2)$ subgroups, distinguished by how the $\mathbf{4}$ decomposes — $\mathbf{2}\oplus\mathbf{1}\oplus\mathbf{1}$, $\mathbf{3}\oplus\mathbf{1}$, $\mathbf{2}\oplus\mathbf{2}$, and the irreducible $\mathbf{4}$ of the principal embedding; the standard one is the block embedding $\mathbf{2}\oplus\mathbf{1}\oplus\mathbf{1}$, the most reducible and not the maximal one. The action and the topological charge are the same for all of them, because both know only the winding number; the moduli count and the fluctuation spectrum are not, and the table is the block embedding's.

### 4. Why the algebra cannot hold it

- Dimension: the compact group of $\mathbb{B}$ is $\mathrm{U}(2)$, of real dimension four — fifteen generators do not fit, so the field the instanton is built from is not an algebra element.
- Topology: the instanton exists because $\pi_3(\mathrm{SU}(4))=\mathbb{Z}$; a winding number is a property of a map from the three-sphere into a group, and the algebra has no three-sphere to map.
- The bundle: integrality of the topological charge is a statement about a principal bundle over compactified four-space; the algebra's elements are matrices, and a matrix is not a bundle.

So the instanton sits with the action, the fifteen generators and the $\mathrm{SU}(4)$ group on the transcribed side of the ceiling, and the derived side — $\mathrm{SU}(2)$ and its abelian factor — is untouched by it: the non-perturbative sector of the primordial force is a transcribed object, and no argument in the corpus derives it. What would be needed to derive it is a four-dimensional algebra whose compact group had a nontrivial third homotopy group and enough dimension for the content; the corpus's theorem is that no four-dimensional algebra reaches $\mathrm{SU}(3)$, so such an algebra does not exist among the ones the corpus considers, and the instanton inherits the ceiling rather than escaping it.

### 5. $\theta_4$: free, unobservable, and removable above $M_{\mathrm{VR}}$

It is free in the Lagrangian — no argument in the corpus fixes it. It is not the strong-$CP$ parameter: QCD's $\bar\theta$ is bounded below $10^{-10}$ by the neutron's electric dipole moment, while $\theta_4$ has no such measurement because the phase is not the one we live in, and the two parameters are unrelated. It is unobservable in this phase — and, more strongly, removable there. And there is no axion in the model and none is needed: a Peccei–Quinn field would be a new scalar at a new scale and the content is fixed at two fields, but the absence is not a price, because the parameter such a field would relax is not physical above $M_{\mathrm{VR}}$.

Two anomalies are usually run together here and only the second concerns this term. The triangle of three fixing-condition currents vanishes for this content, since $\mathbf{4}$ and $\bar{\mathbf{4}}$ contribute oppositely and in equal number: $2A(\mathbf{4})+2A(\bar{\mathbf{4}})=0$ — what makes the theory consistent. The axial anomaly does not vanish: its divergence is proportional to $(g_4^2/16\pi^2)\operatorname{tr}(F\tilde{F})\sum_f2T(R_f)$, and every term in that sum is positive — the two chiralities of a Dirac field add here instead of cancelling, so the coefficient is eight times a single fundamental Dirac field's. So a chiral rotation does shift $\theta_4$, and above $M_{\mathrm{VR}}$ the shift costs nothing: the sixteen are massless, with no Yukawa because $\langle\Xi\rangle=0$ and no mass term because the model sets $m=0$; a rotation multiplying the $\mathbf{4}$ by $e^{i\alpha}$ and the $\bar{\mathbf{4}}$ by $e^{-i\alpha}$ changes nothing but $\theta_4\to\theta_4+c\alpha$ with $c\ne0$, and $\alpha$ can carry $\theta_4$ to zero. The invariant is $\bar\theta_4=\theta_4+\arg\det m$, and setting $m=0$ fixes it at zero — so above $M_{\mathrm{VR}}$, $\theta_4$ is a coefficient of the Lagrangian and not a parameter of the phase. What would make it physical is the mass term the phase does not write: with massive fermions the rotation moves the phases of $m$ instead of removing $\theta_4$, and $\bar\theta_4$ becomes a genuine parameter — QCD's situation, not this phase's; even then its effects would be weighted by $1.1\times10^{-47}$. Two consequences: the unobservability is exact rather than an estimate, and the missing axion is a non-issue rather than a cost. The corpus does not thereby solve the strong-$CP$ problem: $\theta_4$ above $M_{\mathrm{VR}}$ is not $\bar\theta$ below it.

## What the Article Does Not Do

- No $\theta_4$ dependence of any observable, no dilute-gas model, and no discussion of the strong-$CP$ problem beyond saying why it does not arise above $M_{\mathrm{VR}}$.

## Five-Sentence Summary

1. The primordial phase has instantons, transcribed rather than derived, with action $S=8\pi^2/g_4^2=2\pi/\alpha_4=108.2$ and suppression $e^{-S}=1.1\times10^{-47}$, the largest exponent in the coupling block.
2. The topological term is normalised so that one instanton integrates to the integer one, its coefficient $\theta_4$ is free with a $2\pi$ period, and its winding weights are the only place it enters.
3. The action is size-independent at tree level and grows for smaller instantons through the running coupling, with the size modulus cut off at $1/M_{\mathrm{VR}}$ by the phase ending, so the suppression is $108.8$ in action at the restructuring.
4. Sixteen moduli split as four translations, one dilatation and eleven orientations, the eleven being an eight-dimensional orbit of $\mathrm{SU}(2)$ inside $\mathrm{SU}(4)$ plus three internal rotations, while the solution excites only three of the fifteen generators at a time.
5. The algebra cannot hold the instanton — $\mathrm{U}(2)$ has dimension four, $\pi_3(\mathrm{SU}(4))=\mathbb{Z}$ needs a three-sphere, and a matrix is not a bundle — and above $M_{\mathrm{VR}}$ the axial anomaly with massless fermions makes $\theta_4$ removable, so no axion is needed and strong $CP$ is neither solved nor inherited.

## One-Sentence Version

One $\mathrm{SU}(4)$ instanton has action $108.2$ and suppression $1.1\times10^{-47}$, sixteen moduli of which eleven are orientation, a size cut off at $1/M_{\mathrm{VR}}$, and a free angle $\theta_4$ that massless fermions make removable — all of it transcribed outside the algebra, since $\mathrm{U}(2)$ is four-dimensional, the winding needs $\pi_3$ of a group, and a matrix is not a bundle.

## What This Simplification Omits

- The introduction's statement of the question and the two conventions, the checks table, and the summary, notation table and further reading.

Kept: the topological term with both normalisations and the factor-of-two warning; $\theta_4$'s freedom and periodicity; the action with the size dependence, the cutoff and the $108.8$; the moduli table with the $15-7+3$ count and the embedding's non-uniqueness; the three reasons the algebra cannot hold it with the no-four-dimensional-algebra theorem; and the whole $\theta_4$ argument with both anomalies, the invariant and the axion remark.
