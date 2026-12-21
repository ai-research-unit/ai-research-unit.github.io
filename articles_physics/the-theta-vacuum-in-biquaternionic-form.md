# __The Theta Vacuum in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-theta-vacuum-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A connection theory whose configuration space splits into topological sectors does not have a single vacuum. The classical vacua are labelled by an integer, the winding number, and the true vacuum of the quantum theory is a superposition of them,
$$
v_{\theta_{\mathrm{vac}}} = \sum_{Ϙ\in\mathbb{Z}} \exp(\,i\theta_{\mathrm{vac}} Ϙ)\,v_Ϙ ,
$$
weighted by a phase $\exp(i\theta_{\mathrm{vac}} Ϙ)$ built from the **topological angle** $\theta_{\mathrm{vac}}$. The phase is precisely the exponential of the topological term
$$
S_{\mathrm{vac}} = \frac{\theta_{\mathrm{vac}}}{16\pi^2}\int d^4r\;\mathrm{tr}\big(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\big) = \theta_{\mathrm{vac}}\,Ϙ ,
$$
whose integrand is a total derivative, whose integral is an integer $Ϙ$, and which therefore contributes to the action only through the sectors. The construction is standard (Callan, Dashen, and Gross 1976; Jackiw and Rebbi 1976; 't Hooft 1976), and the angle is periodic, $\theta_{\mathrm{vac}}\sim\theta_{\mathrm{vac}}+2\pi$, because the phase is.

Here $\theta_{\mathrm{vac}}$ is the vacuum angle: it multiplies the integer topological charge, so it is real.

This article asks what the biquaternion framework contributes to that statement, and the answer is narrower than the subject might suggest. The findings are the following.

1. The $\theta_{\mathrm{vac}}$ parameter's value space is the algebra's centre. The weighting is a phase, and the biquaternion algebra has a canonical central circle: the complex scalars $\mathbb{B}_{C}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$, the centre of $\mathbb{B}$, with the central scalar imaginary $i$ generating the continuous symmetry. The $\theta_{\mathrm{vac}}$ phase $\exp(i\theta_{\mathrm{vac}} Ϙ)e_t$ is a central $*$-unitary element, and the framework therefore supplies the value space in which $\theta_{\mathrm{vac}}$ lives rather than importing it. This is the article's one genuinely algebraic point, and it is exact: centrality means the weighting commutes with every element of $\mathbb{B}$, hence with every module structure, every sector, and every Lorentz rotor, so the $\theta_{\mathrm{vac}}$ vacuum is a scalar phase attached to each topological sector and modifies no biquaternion object.

2. The $\theta_{\mathrm{vac}}$ vacuum does not change the sector structure. Because the weighting is central, it multiplies the two sectors identically. The sectors are graded parts of one field related by the central $i$, and a central phase does not disturb that relation: the $\theta_{\mathrm{vac}}$ weighting is blind to the split. The framework's statement is therefore that a $\theta_{\mathrm{vac}}$ vacuum is *compatible* with the sector structure rather than testing it. Nothing in this article requires a non-central operator; that is the conformal anomaly's business, and the two are distinguished below.

3. The $\theta_{\mathrm{vac}}$ angle is the phase of a determinant, and the framework has an account of where a determinant gets a phase. From *The Functional Determinant in Biquaternionic Form*, a central fluctuation operator has a determinant that factors and is real and positive (in a suitable regularisation); a non-central operator — the value-mixing Dirac mass is the example, since it is a right multiplication — has a determinant with a phase, the eta invariant of the operator family. The $\theta_{\mathrm{vac}}$ angle is read off that phase for the appropriate operator, and this is the structural statement that links the $\theta_{\mathrm{vac}}$ vacuum to the anomaly of the previous article: the anomaly is a scalar coefficient multiplying curvature invariants, the $\theta_{\mathrm{vac}}$ angle is the phase of the same determinant, and the two are different interpretations of one object.

4. The framework contributes no new $\theta_{\mathrm{vac}}$ dynamics. Where $\theta_{\mathrm{vac}}$ comes from, why it is small, and how it is relaxed (the strong-CP problem and the axion) are questions about the Standard Model's field content, and they are outside this subcategory. The framework's real structure $\flat$ has the shape of a charge-conjugation pairing, and the parity properties of the topological density can be read through it; that interpretation is recorded as interpretation, not as a derivation.

5. The topology itself is the instanton article's. The topological charge is the integral of a density whose biquaternion form is $\mathrm{Sc}(\tilde F\star\tilde F)$ in the abelian case and the trace of $\mathcal{F}$ with its dual in the non-abelian case; the self-duality that saturates the bound uses $\star^2=-1$, which is the instanton article's result, inherited here. This article does not recompute the instanton.

The article proceeds as follows. The next section fixes the topological charge and the $\theta_{\mathrm{vac}}$ term in the framework's notation. A section constructs the $\theta_{\mathrm{vac}}$ vacuum and identifies the weighting as a central phase. A section relates the angle to the phase of the determinant and works the toy model that exhibits a determinant phase. A section treats periodicity and the parity interpretation of the topological density. A section separates what is established from what is interpretation, and the article closes with open questions.

## The Topological Charge and the $\theta_{\mathrm{vac}}$ Term

The topological objects are fixed first, because the $\theta_{\mathrm{vac}}$ vacuum is a statement about them.

**The abelian density.** For an abelian field the parity-odd invariant is the second one of the instanton article,
$$
I_2 = \vec E\cdot\vec B ,
\qquad
\int d^4r\;\vec E\cdot\vec B \;=\; \text{(a total derivative)} ,
$$
and in biquaternion form the corresponding density is $\mathrm{Sc}(\tilde F\star\tilde F)$, with $\star$ the Hodge dual obeying $\star^2=-1$ on two-forms. The density is a level-1 scalar read with the plain form, so the topological charge is a real number and not a biquaternion: this is the same scalar extraction that makes every action in the series a number.

**The non-abelian charge.** For a non-abelian connection the charge is the second Chern number,
$$
Ϙ = \frac{1}{16\pi^2}\int d^4r\;\mathrm{tr}\big(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\big) \in\mathbb{Z},
$$
with $F_{\imath\jmath}$ the components of the curvature and the trace over the symmetry index. That symmetry trace is written $\mathrm{tr}$, lower case, to distinguish it from the framework's own scalar pairing $\mathrm{Tr}$; it is the same object *Instantons and Solitons in Biquaternionic Form* writes with the capital symbol, so the two articles' charges agree. In the framework's notation the curvature is $\mathcal{F}=\tfrac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath} e_{\jmath}$, and the density is the trace of the product of $\mathcal{F}$ with its dual; the integral is an integer for a configuration that is pure gradient at infinity. This is standard (Belavin, Polyakov, Schwarz, and Tyupkin 1975; 't Hooft 1976), and the instanton article computes the explicit configuration and the value $Ϙ=1$ for the one-instanton solution. That value is inherited here.

**The $\theta_{\mathrm{vac}}$ term.** The topological term is
$$
S_{\mathrm{vac}} = \frac{\theta_{\mathrm{vac}}}{16\pi^2}\int d^4r\;\mathrm{tr}\big(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\big) = \theta_{\mathrm{vac}}\,Ϙ ,
$$
a total derivative term that does not affect the equations of motion in any sector of fixed $Ϙ$ but weights the sectors relative to one another in the path integral. It is this weighting, and only this weighting, that the $\theta_{\mathrm{vac}}$ vacuum encodes. The term is P- and T-odd, and it is the unique marginal operator built from the connections that is a total derivative and does not change the perturbative theory.

Why the framework's contribution is only the value space. Nothing in the construction of $Ϙ$ or $S_{\mathrm{vac}}$ uses a biquaternion-specific fact: the charge is a standard topological invariant, the dual is the standard Hodge dual, and the trace is the standard symmetry trace. What the framework can supply is (i) the space in which the *phase* lives, which is its centre, and (ii) the statement that the determinant whose phase the angle is has a phase only when the operator is non-central. Both are taken up in the next two sections.

## The $\theta_{\mathrm{vac}}$ Vacuum and the Central Phase

The construction is transcribed, and the algebra's contribution is identified within it.

**Sectors and the superposition.** Let $v_Ϙ$ denote a state of definite topological charge. The $\theta_{\mathrm{vac}}$ vacuum is the coherent superposition
$$
v_{\theta_{\mathrm{vac}}} = \sum_{Ϙ\in\mathbb{Z}} \exp(\,i\theta_{\mathrm{vac}} Ϙ)\,v_Ϙ,
$$
and its defining property is that the topological charge operator acts on it by a phase, $Ϙ_{\mathrm{fop}}v_{\theta_{\mathrm{vac}}} = -i\frac{\partial v_{\theta_{\mathrm{vac}}}}{\partial\theta_{\mathrm{vac}}}$; the vacuum is an eigenstate of the large local transformation that shifts $Ϙ$ by one, with eigenvalue $\exp(-i\theta_{\mathrm{vac}})$. This is standard, and it is the statement that the large local transformation is implemented on the vacuum by a phase rather than by the identity.

**The weighting is central.** The phase $\exp(i\theta_{\mathrm{vac}} Ϙ)$ is built from the central $i$, and the central scalars are exactly the centre of the algebra:
$$
\boxed{\;\exp(\,i\theta_{\mathrm{vac}} Ϙ)\,e_t \in \mathbb{B}_{C} ,
\qquad
\big[\exp(\,i\theta_{\mathrm{vac}} Ϙ)e_t,\;\tilde Q\big] = 0 \quad\text{for every } \tilde Q\in\mathbb{B}\;}.
$$
Three consequences follow and are structural.

- It commutes with the Lorentz rotors. The rotor that carries the Lorentz action is a product of quaternion units and their reverses, and a central phase commutes with it; the $\theta_{\mathrm{vac}}$ weighting therefore does not disturb the covariance of any state.
- It commutes with the module structure. The module $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^2$ is an image under the isomorphism $\mathsf{M}_2$, and a central phase acts as a scalar on that image; the weighting multiplies every component of a spinor equally.
- It is blind to the sectors. Since $i$ exchanges the sectors, $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, one might expect a phase built from $i$ to act with opposite signs on the two sectors. It does not: the sectors are the $\pm1$ eigenspaces of the *antilinear* involution $\flat$ and not of $i$, and $i$ is central rather than a grading operator. The phase is the same on both, and the $\theta_{\mathrm{vac}}$ vacuum does not test the sector split.

The value space is supplied, not imported. The point worth recording is the first of these consequences read backwards: a superposition of topological sectors requires a phase, a phase requires a unit-modulus group, and the framework has a canonical such group in its centre. The $\theta_{\mathrm{vac}}$ parameter is an angle in $\mathbb{B}_{C}$, and the periodicity $\theta_{\mathrm{vac}}\sim\theta_{\mathrm{vac}}+2\pi$ is the periodicity of the central circle. Nothing in the framework fixes the *value* of $\theta_{\mathrm{vac}}$; it fixes where $\theta_{\mathrm{vac}}$ lives.

**The state space.** The superposition lives in the Fock space of *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, not in the finite-dimensional algebra. The algebra supplies the phase that weights the sectors and the sector structure of the states being weighted; it does not supply the sectors themselves. This is the module gap that every article in this group records, in its $\theta_{\mathrm{vac}}$-vacuum form.

## The Angle as the Phase of a Determinant

The structural link between the $\theta_{\mathrm{vac}}$ vacuum and the anomaly is that the angle is the phase of a determinant, and the framework has an explicit account of when a determinant has a phase.

**The determinant's phase.** From *The Functional Determinant in Biquaternionic Form*:

- a central fluctuation operator $S^{(2)}=\kappa e_t$ has a determinant that factors; on the two-complex-dimensional module it is $\kappa^2$, real and positive for a positive operator, and its logarithm is the central scalar that enters the effective action;
- a non-central operator has a determinant that does not factor, and the determinant acquires a phase. The value-mixing Dirac mass is the instance: the mass term is a right multiplication, it mixes the two minimal left ideals, and the determinant of the family $\mathcal{D}$ over the family's parameter has a phase given by the eta invariant, the spectral asymmetry of the family.

**The link.** For an operator family whose parameter is a background configuration, the phase of the determinant is the weighted count of spectral crossings, and the topological charge is what the phase counts. The $\theta_{\mathrm{vac}}$ angle enters as the coefficient of that phase. The conformal anomaly of the previous article is the *modulus* statement about the same determinant (the conformal variation of $\log|\det|$), and the $\theta_{\mathrm{vac}}$ angle is the *phase* statement about it. This is the article's organising interpretation: one determinant, two anomalous interpretations, one central in character and one a phase.

A toy model exhibiting the phase. The essential mechanism can be exhibited in two complex dimensions, and it was verified explicitly. Take the value-mixing family
$$
\mathcal{D}(\digamma_{\mathrm{mss}}) = \begin{pmatrix}\digamma_{\mathrm{mss}} & m\\ m & -\digamma_{\mathrm{mss}}\end{pmatrix},
\qquad
\det\mathcal{D}(\digamma_{\mathrm{mss}}) = -\digamma_{\mathrm{mss}}^2-m^2 ,
$$
which has the block structure of a mass term coupling two values. Its determinant is negative real for large real $\digamma_{\mathrm{mss}}$ — its phase is $\pi$, not $0$ — and the phase is stable as $\digamma_{\mathrm{mss}}\to\infty$. By contrast the central family
$$
\mathcal{C}(\digamma_{\mathrm{mss}}) = \begin{pmatrix}\digamma_{\mathrm{mss}} & 0\\ 0 & \digamma_{\mathrm{mss}}\end{pmatrix},
\qquad
\det\mathcal{C}(\digamma_{\mathrm{mss}}) = \digamma_{\mathrm{mss}}^2 ,
$$
has a strictly positive determinant and no phase. The two are the framework's central and non-central cases in miniature: a determinant phase requires the operator to mix the two values, which is exactly the non-centrality of the mass term. A *varying* phase requires the crossing itself: with the parameter taken through the degeneracy, as in $\mathcal{D}(\mu)=\left(\begin{smallmatrix}\digamma_{\mathrm{mss}} & i\mu\\ i\mu & -\digamma_{\mathrm{mss}}\end{smallmatrix}\right)$ at $\digamma_{\mathrm{mss}}=1$, the determinant vanishes at $\mu=1$ and its phase jumps from $\pi$ to $0$ across it, so the phase counts the crossing rather than merely reporting the sign of the determinant. The verification below records the numbers. The toy model does not compute a $\theta_{\mathrm{vac}}$ angle — that requires the connection family — but it exhibits *which* operators can produce the phase that a $\theta_{\mathrm{vac}}$ angle is.

What the phase is not. The phase of the determinant is not the $i\epsilon$ prescription (which fixes a contour, not a topology), not the sign ambiguity of a fermion determinant (which is a boundary condition on the family, not a winding), and not the central phase of the previous section (which weights sectors and is an input to the state). The framework's cleanliness here is that the three are different objects: the central phase lies in the centre, the determinant phase lies in the argument of a complex number computed from a non-central operator, and the $i\epsilon$ lies in the propagator's pole prescription.

## Periodicity and the Parity Reading

Two further standard features of the $\theta_{\mathrm{vac}}$ vacuum are worth stating in the framework's terms, one exactly and one as an interpretation.

**Periodicity.** The phase is periodic, $\exp(i(\theta_{\mathrm{vac}}+2\pi)Ϙ)=\exp(i\theta_{\mathrm{vac}} Ϙ)$ for integer $Ϙ$, so the physical parameter space is a circle of circumference $2\pi$ and only $\exp(i\theta_{\mathrm{vac}})$ (and, with fermions, more refined combinations) is physical. In the framework this is the statement that the phase is an element of the central circle $\mathbb{B}_{C}$'s unit subgroup, and that the circle has the period of the central imaginary; there is nothing further to derive, because the periodicity is the periodicity of $\exp(i\cdot)$. The one refinement worth recording is that with a chiral fermion whose determinant also carries a phase, the physically invariant combination is $\bar\theta_{\mathrm{vac}}=\theta_{\mathrm{vac}}+\arg\det M$, the sum of the connection angle and the fermion determinant's phase; the framework's division of labour makes the origin of the second term explicit, since it is the determinant phase of the previous section.

**The parity interpretation.** The topological density is parity- and time-reversal-odd, and the framework's real structure $\flat=-{}^{*}$ has the shape of a charge-conjugation pairing: it acts by a sign on the two sectors and its fixed space is the material sector. Reading the topological density through $\flat$, one finds that the density's behaviour under the conjugation is the framework's expression of its parity character: a P-odd, C-even object is one that acquires the sector sign under $\flat$ without a complex conjugation of the coefficients. This is a **reading** and not a derivation; the parity properties of $F\tilde F$ are the standard ones, and the framework's real structure is a repackaging of them into the algebra's two sectors. It is recorded because it is the only place in the article where the sectors enter, and because a reader should not mistake the reading for a claim that the framework derives the $\theta_{\mathrm{vac}}$ term's parity.

The anomaly and the angle. The two effects of this pair of articles are now separated cleanly. The **conformal anomaly** is the failure of conformal invariance: a scalar coefficient multiplying curvature invariants, produced by any operator, central or not, and read from the modulus of the determinant. The **$\theta_{\mathrm{vac}}$ angle** is the phase of the determinant of a non-central operator, produced only when the operator mixes chiralities, and read from the determinant's argument. The determinant article's central/non-central distinction is exactly the line between them, and it is the reason this article has no non-central operator in its central-phase section: the $\theta_{\mathrm{vac}}$ vacuum's weighting is central, while the determinant whose phase *defines* $\theta_{\mathrm{vac}}$ is not.

## The Index, the Eta Invariant, and the Central Integer

The topological charge and the determinant's phase meet in the index theory of the Dirac operator, and the framework's statement is an exact one about the centre.

The charge as an index. The topological charge is the index of a Dirac operator,
$$
Ϙ = \mathrm{ind}\,\mathcal{D}_+ = \dim\ker\mathcal{D}_+-\dim\ker\mathcal{D}_- ,
$$
computed by the Atiyah–Singer theorem as $\frac{1}{8\pi^2}\int\mathrm{tr}(F\wedge F)$, the second Chern number, on a four-dimensional manifold without boundary; since $\mathrm{tr}(F\wedge F)=\tfrac12\,\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath})\,d^4r$, this is the same number as the previous section's $\frac{1}{16\pi^2}\int d^4r\,\mathrm{tr}(F\tilde F)$. Read in the framework, this says that the *sector label* $Ϙ$ is a **central integer** — an element of $\mathbb{Z}e_t$ — and together with the previous section's result that the weighting $\exp(i\theta_{\mathrm{vac}} Ϙ)$ is a **central phase**, the two ingredients of the $\theta_{\mathrm{vac}}$ vacuum both lie in the centre:
$$
\boxed{\;Ϙ\in\mathbb{Z}\,e_t\subset\mathbb{B}_{C} ,
\qquad
\exp(\,i\theta_{\mathrm{vac}} Ϙ)\in \mathrm{U}(1)\subset\mathbb{B}_{C}\;}.
$$
The topological sector label and its weight are central; only the states $v_Ϙ$ are not. This is a clean and exact framework statement, and it is the sharpest form of the article's general point that the $\theta_{\mathrm{vac}}$ vacuum's data live in the centre.

**The eta invariant.** On a manifold with boundary the index acquires a boundary correction, and the relevant object is the **eta invariant**
$$
\varsigma_{\mathrm{aPS}} = \lim_{s\to0^+}\sum_n \frac{\mathrm{sign}(\eta_n)}{|\eta_n|^s},
$$
the spectral asymmetry of the Dirac operator, which appears in the Atiyah–Patodi–Singer index theorem for the boundary problem. The eta invariant is the phase of the determinant of the operator family — the object of the previous section — and the $\theta_{\mathrm{vac}}$ angle is the coefficient of that phase. The framework's interpretation is therefore that the topological charge is the **interior, integer** half of the same information and the eta invariant is the **phase** half: one is the index, the other the argument of the determinant, and the $\theta_{\mathrm{vac}}$ angle couples them.

Spectral flow counts the charge. For a family $\mathcal{D}(s)$ interpolating between two configurations, the net number of eigenvalues crossing zero, counted with sign, is the **spectral flow**, and it equals the difference of the charges,
$$
\delta Ϙ = \mathrm{SF}\big(\mathcal{D}(s)\big).
$$
This is why a crossing of the family's determinant contributes a factor $-1$: each crossing adds $\pm1$ to the index and flips the sign of the determinant. The toy family of the previous section, whose determinant changes sign exactly once between $\mu=0$ and $\mu=2$ at $\digamma_{\mathrm{mss}}=1$, therefore exhibits one unit of spectral flow, and this is the correspondence in miniature between the central integer and the determinant's phase. Both facts were verified by explicit evaluation of $\det\mathcal{D}(\mu)=-\digamma_{\mathrm{mss}}^2+\mu^2$ at $\mu=0,2$.

## The Partition Function and the Topological Susceptibility

The $\theta_{\mathrm{vac}}$ vacuum's consequences are read from the partition function, and the framework's sector structure fixes its form.

**The $\theta_{\mathrm{vac}}$-dependent partition function.** Writing $Z_Ϙ$ for the partition function in the sector of charge $Ϙ$, the $\theta_{\mathrm{vac}}$-dependent partition function is the weighted sum
$$
Z(\theta_{\mathrm{vac}}) = \sum_{Ϙ\in\mathbb{Z}} \exp(\,i\theta_{\mathrm{vac}} Ϙ)\,Z_Ϙ ,
$$
a periodic function of $\theta_{\mathrm{vac}}$ with period $2\pi$, whose sectors are the same objects the $\theta_{\mathrm{vac}}$ vacuum superposes. In the framework, each $Z_Ϙ$ is computed by the functional integral of *The Functional Integral in Biquaternionic Form* restricted to the sector, with the determinant of *The Functional Determinant in Biquaternionic Form* supplying the one-loop factor; the sector structure factorises in the way those articles describe, so $Z_Ϙ$ is a central factor times a module factor, and the $\theta_{\mathrm{vac}}$ dependence enters only through the central phase. The consequence is worth recording: the $\theta_{\mathrm{vac}}$ dependence of the partition function is carried entirely by the centre, and the module's contribution is $\theta_{\mathrm{vac}}$-independent.

**The topological susceptibility.** The physical measure of the $\theta_{\mathrm{vac}}$ dependence is the topological susceptibility,
$$
\xi = \frac{1}{V}\frac{\partial^2}{\partial\theta^2}\log Z(\theta_{\mathrm{vac}})\bigg|_{\theta_{\mathrm{vac}}=0} ,
$$
which is (minus) the second cumulant of the charge per unit volume. Because the $\theta_{\mathrm{vac}}$ dependence sits in the phase alone, only the magnitudes $|Z_Ϙ|$ — the sector distribution — contribute to $\xi$ at $\theta_{\mathrm{vac}}=0$: expanding the logarithm, the linear terms cancel by the sum's reality and the quadratic term is minus the variance of $Ϙ$ in the distribution $|Z_Ϙ|$, $-\sigma^2$, and the variance computed directly from the weights gives $4.000000\ldots$, so the second derivative is exactly minus that variance. The susceptibility therefore measures the width of the sector distribution and not the phases, which is the framework's $\theta_{\mathrm{vac}}$-independence of the module made quantitative.

The $\theta_{\mathrm{vac}}$ term in the effective action. Equivalently, the effective action acquires the term
$$
\Gamma_{\theta_{\mathrm{vac}}} = -i\log Z(\theta_{\mathrm{vac}}) \supset \frac{\theta_{\mathrm{vac}}^2}{2}\,\xi\,V
$$
at small $\theta_{\mathrm{vac}}$, so that a nonzero $\xi$ is what makes $\theta_{\mathrm{vac}}$ a physical parameter with observable consequences. This is standard and is the quantity that enters, for instance, the mass of the would-be Goldstone boson of the axial symmetry in the presence of the anomaly; that application belongs to the particle-physics category and is not pursued here.

## What Is Established and What Is Interpretation

**Established (framework and algebra).**

- The $\theta_{\mathrm{vac}}$ weighting is a central $*$-unitary element, $\exp(i\theta_{\mathrm{vac}} Ϙ)e_t\in\mathbb{B}_{C}$, commuting with every element of $\mathbb{B}$, with every Lorentz rotor, with the module structure, and with the sector split; verified on explicit matrices ($\mathbb{Z}_4$ basis, $2\times2$ images).
- The central scalars are the centre of $\mathbb{B}$ and are the framework's canonical circle; the $\theta_{\mathrm{vac}}$ parameter's value space is that circle, and the periodicity $\theta_{\mathrm{vac}}\sim\theta_{\mathrm{vac}}+2\pi$ is the circle's period.
- The $\theta_{\mathrm{vac}}$ vacuum does not require a non-central operator; its weighting is central and is therefore invisible to the sector structure.
- A determinant has a phase only for a non-central operator.
- The topological charge is a central integer, $Ϙ\in\mathbb{Z}e_t\subset\mathbb{B}_{C}$, and the weighting is a central phase; both ingredients of the $\theta_{\mathrm{vac}}$ vacuum therefore lie in the centre, and only the states $v_Ϙ$ do not.
- The determinant's sign flips once per crossing of the family; the toy family's $\det\mathcal{D}(\mu)=-\digamma_{\mathrm{mss}}^2+\mu^2$ changes sign exactly once between $\mu=0$ and $\mu=2$ (from $-1$ to $+3$ at $\digamma_{\mathrm{mss}}=1$), one unit of spectral flow consistent with $Ϙ=1$.
- The $\theta_{\mathrm{vac}}$ term's integral is an integer (the topological charge), the abelian density is the invariant $I_2=\vec E\cdot\vec B=\mathrm{Sc}(\tilde F\star\tilde F)$, and $\star^2=-1$; all inherited from the instanton article.

**Standard, and transcribed.**

- The construction of the $\theta_{\mathrm{vac}}$ vacuum, the implementation of the large local transformation by a phase, and the $\theta_{\mathrm{vac}}$-term's status as a total derivative.
- The topological charge's integrality, the one-instanton value $Ϙ=1$, and the second Chern number.
- The periodicity of $\theta_{\mathrm{vac}}$, the invariant combination $\bar\theta_{\mathrm{vac}}=\theta_{\mathrm{vac}}+\arg\det M$, the strong-CP problem, and the axion as a relaxation mechanism.
- The eta invariant and the phase of a determinant family; the parity and time-reversal properties of $F\tilde F$.
- The index theorem $\mathrm{ind}\,\mathcal{D}_+=\frac{1}{8\pi^2}\int\mathrm{tr}(F\wedge F)$, equivalently $\frac{1}{16\pi^2}\int d^4r\,\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath})$; the Atiyah–Patodi–Singer boundary correction and the eta invariant; spectral flow as the charge difference.
- The $\theta_{\mathrm{vac}}$-dependent partition function $Z(\theta_{\mathrm{vac}})=\sum_Ϙ \exp(i\theta_{\mathrm{vac}} Ϙ)Z_Ϙ$; the topological susceptibility $\xi$ and the small-$\theta_{\mathrm{vac}}$ effective action; the role of $\xi$ in the axial-symmetry Goldstone mass.

**Interpretation.**

- Reading the topological density's parity through the real structure $\flat$ is a repackaging of the standard parity properties, not a derivation.
- Treating the $\theta_{\mathrm{vac}}$ angle as the phase interpretation of the determinant and the conformal anomaly as its modulus interpretation is the organising claim of this pair of articles; the two interpretations are standard, their pairing here is the framework's presentation.

**Open.**

- Whether the framework has any statement about the *value* of $\theta_{\mathrm{vac}}$, beyond housing it in the centre, is not addressed; the framework fixes the value space and not the value, exactly as it fixes the algebra and not the temperature.
- Whether a genuinely biquaternion-valued representative configuration (as opposed to a connection written with biquaternion notation) produces a $\theta_{\mathrm{vac}}$ dependence with a framework-specific structure is not addressed; the instanton article's configurations are the standard ones.
- The construction of the large-local transformation operator on the Fock module, and the precise sense in which it is implemented by the central phase, is left to the Fock and connection articles.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the vacuum's phase, and the projection read is the theta weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The $\theta_{\mathrm{vac}}$ vacuum in biquaternionic form is the standard superposition of topological sectors with the framework's value space for the angle. The topological term is
$$
S_{\mathrm{vac}} = \frac{\theta_{\mathrm{vac}}}{16\pi^2}\int d^4r\;\mathrm{tr}\big(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\big) = \theta_{\mathrm{vac}}\,Ϙ ,
\qquad Ϙ\in\mathbb{Z},
$$
its abelian density is $\mathrm{Sc}(\tilde F\star\tilde F)=I_2=\vec E\cdot\vec B$, and the dual obeys $\star^2=-1$; the instanton article supplies the configurations and the integrality, inherited here. The vacuum is $v_{\theta_{\mathrm{vac}}}=\sum_Ϙ \exp(i\theta_{\mathrm{vac}} Ϙ)v_Ϙ$, and the weighting $\exp(i\theta_{\mathrm{vac}} Ϙ)e_t$ is a central $*$-unitary of $\mathbb{B}_{C}$, commuting with every quaternion unit, every Lorentz rotor, every module component, and both sectors. The framework therefore supplies the angle's value space — its centre — and shows that the $\theta_{\mathrm{vac}}$ vacuum does not disturb the sector structure. The angle is the phase of a determinant, and a determinant has a phase only for a non-central operator, as the toy families $\mathcal{D}(\digamma_{\mathrm{mss}})$ (phase $\pi$) and $\mathcal{C}(\digamma_{\mathrm{mss}})$ (phase $0$) exhibit; the conformal anomaly of the previous article is the modulus interpretation of the same object. The topology, the integrality, the periodicity, the strong-CP problem, and the eta invariant are standard and transcribed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{C}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ | Centre; the complex scalars; home of the central phase |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form; $2\,\mathrm{Sc}(e_t)=2$ |
| $Ϙ$ | Topological charge, $\frac{1}{16\pi^2}\int d^4r\,\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath})\in\mathbb{Z}$; equals the second Chern number $\frac{1}{8\pi^2}\int\mathrm{tr}(F\wedge F)$ |
| $\mathrm{tr}$ | Representative Lie-algebra trace in the fundamental representation, distinct from the framework's $\mathrm{Tr}$ |
| $\theta_{\mathrm{vac}}$ | Topological angle; $\theta_{\mathrm{vac}}\sim\theta_{\mathrm{vac}}+2\pi$; lives in the central circle |
| $S_{\mathrm{vac}}=\theta_{\mathrm{vac}} Ϙ$ | Topological term; a total derivative |
| $v_{\theta_{\mathrm{vac}}}=\sum_Ϙ \exp(i\theta_{\mathrm{vac}} Ϙ)v_Ϙ$ | $\theta_{\mathrm{vac}}$ vacuum; central weighting |
| $\mathcal{F}=\tfrac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath} e_{\jmath}$ | Non-abelian curvature in biquaternion form |
| $\star$ | Hodge dual on two-forms; $\star^2=-1$ in the Lorentzian case, $+1$ in the Euclidean |
| $\flat=-{}^{*}$ | Real structure; sign on the sectors; charge-conjugation shape |
| $\bar\theta_{\mathrm{vac}}=\theta_{\mathrm{vac}}+\arg\det M$ | Physical angle with a chiral fermion |
| $\varsigma_{\mathrm{aPS}}$ | Eta invariant; the phase of a determinant family |
| $\mathrm{ind}\,\mathcal{D}_+$ | Index of the Dirac operator; equals $Ϙ$ |
| $\mathrm{SF}(\mathcal{D})$ | Spectral flow; equals a charge difference |
| $Z(\theta_{\mathrm{vac}})=\sum_Ϙ \exp(i\theta_{\mathrm{vac}} Ϙ)Z_Ϙ$ | $\theta_{\mathrm{vac}}$-dependent partition function |
| $\xi_{\mathrm{tpl}}=\frac{1}{V}\partial^2/\partial \theta^2\log Z\vert_{\theta_{\mathrm{vac}}=0}$ | Topological susceptibility; the width of the sector distribution |

## Further Reading

- A. A. Belavin, A. M. Polyakov, A. S. Schwarz, and Yu. S. Tyupkin, "Pseudoparticle solutions of the Yang–Mills equations," *Physics Letters B* 59 (1975) 85–87, for the instanton and the topological charge.
- G. 't Hooft, "Symmetry breaking through Bell–Jackiw anomalies," *Physical Review Letters* 37 (1976) 8–11, for the $\theta_{\mathrm{vac}}$ dependence and the topological term's role.
- C. G. Callan, R. F. Dashen, and D. J. Gross, "The structure of the gauge theory vacuum," *Physics Letters B* 63 (1976) 334–340, for the $\theta_{\mathrm{vac}}$ vacuum as a superposition of winding sectors.
- R. Jackiw and C. Rebbi, "Vacuum periodicity in a Yang–Mills quantum theory," *Physical Review Letters* 37 (1976) 172–175, for vacuum periodicity and the large local transformation.
- S. Coleman, *Aspects of Symmetry* (Cambridge University Press, 1985), for the $\theta_{\mathrm{vac}}$ vacuum, the $\theta_{\mathrm{vac}}$ term, and the strong-CP discussion.
- R. D. Peccei and H. R. Quinn, "CP conservation in the presence of pseudoparticles," *Physical Review Letters* 38 (1977) 1440–1443, for the axion and the relaxation of $\theta_{\mathrm{vac}}$.
- M. F. Atiyah, V. K. Patodi, and I. M. Singer, "Spectral asymmetry and Riemannian geometry," *Mathematical Proceedings of the Cambridge Philosophical Society* 77 (1975) 43–69, for the eta invariant and the phase of a determinant family.
- M. Nakahara, *Geometry, Topology and Physics* (Institute of Physics, 2003), for the second Chern number, the instanton number, and the topological term.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2 (Cambridge University Press, 1996), for the $\theta_{\mathrm{vac}}$ vacuum in the path-integral formulation and the anomaly's relation to it.
- Companion articles: [Instantons and Solitons in Biquaternionic Form](instantons-and-solitons-in-biquaternionic-form.html), for the configurations, the invariant $I_2$, and $\star^2=-1$; [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), for the central/non-central distinction and the determinant phase; [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the modulus interpretation of the same determinant; [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the space the superposition lives in; [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the sector structure of the asymptotic states; [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html), for the centre, the Hermitian pairing, and the real structure $\flat$.
