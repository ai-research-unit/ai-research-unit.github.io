# __The Theta Vacuum in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-theta-vacuum-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework's contribution to the theta vacuum is the *value space* in which the angle lives and nothing more: the weighting $\exp(i\theta_{\mathrm{vac}}\varrho)$ is a central $*$-unitary element of the algebra's centre $\mathbb{B}_C=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$, so the framework supplies the circle in which $\theta_{\mathrm{vac}}$ is an angle rather than importing it, and it fixes no value of $\theta_{\mathrm{vac}}$.

The vacuum itself, its sectors and its charge are the instanton article's and are transcribed:

$$
|\theta_{\mathrm{vac}}\rangle=\sum_{\varrho\in\mathbb{Z}}\exp(i\theta_{\mathrm{vac}}\varrho)\,|\varrho\rangle,\qquad S_{\mathrm{vac}}=\frac{\theta_{\mathrm{vac}}}{16\pi^2}\int d^4r\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\Bigr)=\theta_{\mathrm{vac}}\varrho,
$$

with $\varrho$ the integer topological charge, $\tilde F$ the dual field strength, and $\operatorname{tr}$ the symmetry trace (lower case, distinguished from the framework's own scalar pairing $\mathrm{Tr}$); the integrand is a total derivative, so the term affects no equations of motion in a fixed sector and only weights the sectors against one another. The construction is standard (Callan–Dashen–Gross 1976; Jackiw–Rebbi 1976; 't Hooft 1976), the angle is periodic, $\theta_{\mathrm{vac}}\sim\theta_{\mathrm{vac}}+2\pi$, and it is real because it multiplies the integer topological charge.

## The Load-Bearing Ideas

### 1. The charge and the theta term

In the abelian case the parity-odd invariant is the second one,

$$
I_2=\vec E\cdot\vec B,\qquad \int d^4r\,\vec E\cdot\vec B=\text{(a total derivative)},
$$

with the biquaternion density $\operatorname{Sc}(\tilde F\star\tilde F)$ and the Hodge dual obeying $\star^2=-1$ on two-forms — a level-1 scalar read with the plain form, so the charge is a real number and not a biquaternion. In the non-abelian case the charge is the second Chern number,

$$
\varrho=\frac{1}{16\pi^2}\int d^4r\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\Bigr)\in\mathbb{Z},
$$

with the curvature $\mathcal{F}=\tfrac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ and the density the trace of $\mathcal{F}$ with its dual, integral for a configuration that is pure gradient at infinity. The theta term $S_{\mathrm{vac}}=\theta_{\mathrm{vac}}\varrho$ is P- and T-odd, and it is the unique marginal operator built from the connections that is a total derivative and leaves the perturbative theory unchanged.

Why the framework's contribution is only the value space: nothing in the construction of $\varrho$ or $S_{\mathrm{vac}}$ uses a biquaternion-specific fact — the charge is a standard invariant, the dual the standard Hodge dual, the trace the standard symmetry trace. What the framework can supply is (i) the space in which the *phase* lives, its centre, and (ii) the statement that the determinant whose phase the angle is has a phase only when the operator is non-central.

### 2. The theta vacuum and the central phase

With $|\varrho\rangle$ a state of definite topological charge, the vacuum's defining property is that the charge operator acts by a phase, $\varrho_{\mathrm{fop}}|\theta_{\mathrm{vac}}\rangle=-i\partial|\theta_{\mathrm{vac}}\rangle/\partial\theta_{\mathrm{vac}}$; the vacuum is an eigenstate of the large local transformation that shifts $\varrho$ by one, with eigenvalue $\exp(-i\theta_{\mathrm{vac}})$.

The weighting is central:

$$
\exp(i\theta_{\mathrm{vac}}\varrho)\,e_t\in\mathbb{B}_C,\qquad \bigl[\exp(i\theta_{\mathrm{vac}}\varrho)e_t,\tilde Q\bigr]=0\quad\text{for every }\tilde Q\in\mathbb{B},
$$

verified on explicit matrices ($\mathbb{Z}_4$ basis, $2\times2$ images). Three structural consequences: it commutes with the Lorentz rotors, so the weighting does not disturb the covariance of any state; it commutes with the module structure, since the module $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^2$ is an image under the isomorphism $\mathsf{M}_2$ and a central phase acts as a scalar on it, multiplying every spinor component equally; and it is blind to the sectors — although $i$ exchanges them, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$, the sectors are the $\pm1$ eigenspaces of the *antilinear* involution $\flat$ and not of $i$, and $i$ is central rather than a grading operator, so the phase is the same on both.

The value space is supplied, not imported: a superposition of sectors requires a phase, a phase requires a unit-modulus group, and the framework has a canonical such group in its centre — the $\theta_{\mathrm{vac}}$ parameter is an angle in $\mathbb{B}_C$, and the periodicity is the periodicity of the central circle.

### 3. The angle as the phase of a determinant

A central fluctuation operator $S^{(2)}=\kappa e_t$ has a determinant that factors — on the two-complex-dimensional module it is $\kappa^2$, real and positive for a positive operator, its logarithm the central scalar entering the effective action. A non-central operator has a determinant that does not factor and acquires a phase; the value-mixing Dirac mass is the instance, being a right multiplication that mixes the two minimal left ideals, and the determinant of the family $\mathcal{D}$ has a phase given by the eta invariant, the spectral asymmetry of the family.

The link: for an operator family whose parameter is a background configuration, the phase of the determinant is the weighted count of spectral crossings, and the topological charge is what the phase counts, with $\theta_{\mathrm{vac}}$ the coefficient of that phase. So the conformal anomaly is the *modulus* statement about the same determinant and the theta angle is the *phase* statement: one determinant, two anomalous interpretations.

The toy model, verified explicitly:

$$
\mathcal{D}(\digamma_{\mathrm{mss}})=\begin{pmatrix}\digamma_{\mathrm{mss}}&m\\ m&-\digamma_{\mathrm{mss}}\end{pmatrix},\qquad \det\mathcal{D}(\digamma_{\mathrm{mss}})=-\digamma_{\mathrm{mss}}^2-m^2,
$$

which has the block structure of a mass term coupling the two values; its determinant is negative real for large real $\digamma_{\mathrm{mss}}$ — phase $\pi$, not $0$ — and the phase is stable as $\digamma_{\mathrm{mss}}\to\infty$. By contrast the central family

$$
\mathcal{C}(\digamma_{\mathrm{mss}})=\begin{pmatrix}\digamma_{\mathrm{mss}}&0\\ 0&\digamma_{\mathrm{mss}}\end{pmatrix},\qquad \det\mathcal{C}(\digamma_{\mathrm{mss}})=\digamma_{\mathrm{mss}}^2,
$$

has a strictly positive determinant and no phase. So a determinant phase requires the operator to mix the two values — exactly the non-centrality of the mass term — and a *varying* phase requires the crossing: with $\mathcal{D}(\mu)=\begin{smallmatrix}\digamma_{\mathrm{mss}}&i\mu\\ i\mu&-\digamma_{\mathrm{mss}}\end{smallmatrix}$ at $\digamma_{\mathrm{mss}}=1$, the determinant vanishes at $\mu=1$ and its phase jumps from $\pi$ to $0$ across it.

What the phase is not: not the $i\epsilon$ prescription (which fixes a contour, not a topology), not the sign ambiguity of a fermion determinant (a boundary condition on the family, not a winding), and not the central phase of idea 2 (which weights sectors and is an input to the state) — the central phase lies in the centre, the determinant phase in the argument of a complex number computed from a non-central operator, and the $i\epsilon$ in the propagator.

### 4. Periodicity, and the parity reading as interpretation

Periodicity is exact: $\exp(i(\theta_{\mathrm{vac}}+2\pi)\varrho)=\exp(i\theta_{\mathrm{vac}}\varrho)$ for integer $\varrho$, so the physical parameter space is a circle of circumference $2\pi$ and only $\exp(i\theta_{\mathrm{vac}})$ (and, with fermions, more refined combinations) is physical; in the framework this is the statement that the phase is an element of the central circle's unit subgroup, and there is nothing further to derive, because the periodicity is the periodicity of $\exp(i\cdot)$.

The parity reading is a reading and not a derivation: the topological density is parity- and time-reversal-odd, and the real structure $\flat=-{}^{*}$ has the shape of a charge-conjugation pairing, acting by a sign on the two sectors with its fixed space the material sector — so reading the density through $\flat$ gives the framework's expression of its parity character, a P-odd, C-even object acquiring the sector sign under $\flat$ without a complex conjugation of the coefficients.

And the two effects separate cleanly: the conformal anomaly is a scalar coefficient multiplying curvature invariants, produced by any operator central or not, read from the modulus of the determinant; the theta angle is the phase of the determinant of a non-central operator, produced only when the operator mixes chiralities, read from the determinant's argument.

### 5. The index, the eta invariant, and the central integer

The charge as an index:

$$
\varrho=\operatorname{ind}\mathcal{D}_+=\dim\ker\mathcal{D}_+-\dim\ker\mathcal{D}_-,
$$

computed by Atiyah–Singer as $\frac{1}{8\pi^2}\int\operatorname{tr}(F\wedge F)$, the second Chern number, on a four-manifold without boundary; since $\operatorname{tr}(F\wedge F)=\tfrac12\operatorname{tr}(\sum F\tilde F)d^4r$, this is the same number as before. Read in the framework, the sector label is a central integer, and together with the weighting:

$$
\varrho\in\mathbb{Z}e_t\subset\mathbb{B}_C,\qquad \exp(i\theta_{\mathrm{vac}}\varrho)\in\mathrm{U}(1)\subset\mathbb{B}_C,
$$

so the sector label and its weight are central and only the states $|\varrho\rangle$ are not — the sharpest form of the point that the theta vacuum's data live in the centre.

The eta invariant, on a manifold with boundary,

$$
\varsigma_{\mathrm{aPS}}=\lim_{s\to0^+}\sum_n\frac{\operatorname{sign}(\eta_n)}{|\eta_n|^s},
$$

is the spectral asymmetry of the Dirac operator, appearing in the Atiyah–Patodi–Singer boundary index theorem; it is the phase of the determinant of the operator family, and $\theta_{\mathrm{vac}}$ is the coefficient of that phase — so the topological charge is the *interior, integer* half of the same information and the eta invariant is the *phase* half.

Spectral flow counts the charge: for a family $\mathcal{D}(s)$ interpolating between two configurations,

$$
\delta\varrho=\mathrm{SF}\bigl(\mathcal{D}(s)\bigr),
$$

the net signed number of eigenvalues crossing zero; each crossing adds $\pm1$ to the index and flips the sign of the determinant, which is why a crossing contributes a factor $-1$. The toy family, whose determinant changes sign exactly once between $\mu=0$ and $\mu=2$ at $\digamma_{\mathrm{mss}}=1$, exhibits one unit of spectral flow, verified by evaluating $\det\mathcal{D}(\mu)=-\digamma_{\mathrm{mss}}^2+\mu^2$ at $\mu=0,2$.

### 6. The partition function and the topological susceptibility

$$
Z(\theta_{\mathrm{vac}})=\sum_{\varrho\in\mathbb{Z}}\exp(i\theta_{\mathrm{vac}}\varrho)Z_\varrho,
$$

a periodic function of $\theta_{\mathrm{vac}}$ with period $2\pi$; each $Z_\varrho$ is the functional integral restricted to the sector, with the one-loop factor from the functional determinant, and the sector structure factorises so that $Z_\varrho$ is a central factor times a module factor, the theta dependence entering only through the central phase.

The topological susceptibility,

$$
\xi=\frac{1}{V}\frac{\partial^2}{\partial\theta^2}\log Z(\theta_{\mathrm{vac}})\Big|_{\theta_{\mathrm{vac}}=0},
$$

is minus the second cumulant of the charge per unit volume; because the theta dependence sits in the phase alone, only the magnitudes $|Z_\varrho|$ contribute at $\theta_{\mathrm{vac}}=0$ — the linear terms cancel by the sum's reality and the quadratic term is minus the variance of $\varrho$ in the distribution $|Z_\varrho|$, which computed directly from the weights gives $4.000000\ldots$ — so the susceptibility measures the width of the sector distribution. Equivalently the effective action acquires

$$
\Gamma_{\theta_{\mathrm{vac}}}=-i\log Z(\theta_{\mathrm{vac}})\supset\frac{\theta_{\mathrm{vac}}^2}{2}\,\xi\,V
$$

at small $\theta_{\mathrm{vac}}$, so a nonzero $\xi$ is what makes $\theta_{\mathrm{vac}}$ a physical parameter with observable consequences.

## Five-Sentence Summary

1. The theta vacuum superposes integer-charge sectors with the phase $\exp(i\theta_{\mathrm{vac}}\varrho)$, and the term $S_{\mathrm{vac}}=\theta_{\mathrm{vac}}\varrho$ is a P- and T-odd total derivative that weights sectors without touching the equations of motion.
2. The weighting is a central $*$-unitary element commuting with every element, every Lorentz rotor, the module structure and the sector split, so the framework supplies the circle in which the angle lives and fixes no value.
3. The angle is the phase of a determinant: a central operator's determinant factors and is positive ($\kappa^2$), while a non-central value-mixing one has determinant $-\digamma_{\mathrm{mss}}^2-m^2$ with phase $\pi$, and the phase jumps at the crossing $\mu=1$.
4. The charge is a central integer, $\varrho\in\mathbb{Z}e_t$, its index reading is the second Chern number, the eta invariant is the phase half, and spectral flow $\delta\varrho=\mathrm{SF}$ counts crossings; the parity reading through $\flat$ is interpretation, not derivation.
5. The partition function is the weighted sector sum, its susceptibility is minus the charge variance, computed as $4.000000\ldots$, and a nonzero $\xi$ makes $\theta_{\mathrm{vac}}$ physical.

## One-Sentence Version

The theta vacuum is standard and imported; what the algebra contributes is that its weight is a central phase in $\mathbb{B}_C$ and its charge a central integer, so the angle has a home in the centre and the determinant phase a non-central origin.

## What This Simplification Omits

- The summary, the notation table, further reading and the cross-references; the established/interpretation ledger's remaining bullets; the open questions; and the application of $\xi$ to the would-be Goldstone mass.

Kept: the claim and the imported construction with the Callan–Dashen–Gross, Jackiw–Rebbi and 't Hooft references; the realness of $\theta_{\mathrm{vac}}$; the abelian $I_2$ and total-derivative statement with $\star^2=-1$; the second Chern number with $\operatorname{tr}$ versus $\mathrm{Tr}$; the curvature $\mathcal{F}$; the marginal-operator statement; the two things the framework can supply; the charge-operator property and the eigenvalue; the centrality boxed display with the $\mathbb{Z}_4$ verification; all three consequences including $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^2$ and the $\flat$ eigenspaces; the value-space argument; the central/non-central determinant distinction with $\kappa^2$; the modulus/phase split; both toy displays and the $\mu=1$ crossing; the three things the phase is not; the periodicity argument; the parity reading with $\flat=-{}^{*}$ and its interpretation status; the separation of the two anomalies; the index display and $1/8\pi^2$; the central-integer display; the eta invariant display; the spectral flow with $\delta\varrho=\mathrm{SF}$ and the $\mu=0,2$ evaluation; the partition function, the factorisation, the susceptibility display and $4.000000\ldots$; and the effective-action display.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the vacuum's phase, and the projection read is the theta weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
