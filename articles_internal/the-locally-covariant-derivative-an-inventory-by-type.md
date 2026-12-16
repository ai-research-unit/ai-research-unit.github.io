# __The Locally Covariant Derivative: An Inventory by Type__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$ and $e^{2}=\alpha_u=1/861.023$; the signed charge is $q=Qe$ with electron $Q=-1$, the Coulomb potential is $e/r$, and the force is $e_1e_2/r^{2}$. The symbol $q$ in covariant derivatives, currents and charge labels is this signed charge or the corresponding eigenvalue; chiral labels $q_L,q_R$ name the two values rather than separate elementary charges.


**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


## Introduction

One operator is written in nine shapes in this corpus, across thirty-four articles. The shapes are not spellings of one array. They differ in what the connection is (a central scalar, an algebra element, a matrix, a link variable), in which side the field is multiplied from, and in whether the derivative is taken before or after the field is split into the two values. Two articles on the same subject can be written in two different shapes, and a reader who takes the letter for the object will substitute one for the other and be wrong.

The object itself is fixed. The covariant derivative is the gradient with the connection added, and the reason it exists is stated in *The Minimal Coupling in Biquaternionic Form*: requiring $D_2(\lambda\tilde{Ξ}_{\mathrm{sp}})=\lambda D\tilde{Ξ}_{\mathrm{sp}}$ for a central phase forces $\tilde A_2=\tilde A-\tilde\nabla\Gamma$, and the connection is the price of that requirement. Everything else in this inventory is a variation on where the connection sits and on which side the multiplication acts.

The count is worth stating at the head, because the figures move. Thirty-seven statements in thirty-four articles. Three articles carry two shapes each: the minimal-coupling principle states the abelian derivative and previews the non-abelian one, and the connection curvature and Yang–Mills articles each write the non-abelian derivative and its adjoint form. The nine shapes are tabulated below, each with the article, a link, and the equation as the article prints it.

Two findings organise the record, and neither is a matter of taste.

**The letter does not fix the object.** $D_{\imath}$ names the covariant derivative in the connection articles and the representative propagator in *The Stueckelberg Mechanism*. $\mathcal D$ names the covariant derivative in the anomaly article and the functional measure in every path-integral article. §*Where the Letter Is Not a Covariant Derivative* lists the seven collisions with a line reference for each.

**The side is carried by position, and it moves the object.** In the abelian connection articles the derivative multiplies the field from the left, $D\tilde{Ξ}_{\mathrm{sp}}$. In the chiral articles the charge sits on the right, $D_{\imath} Q=\partial Q/\partial Q_{\imath}+2\pi iA_{\imath} Qb$. In the spin-connection articles the connection multiplies from both sides, $D_{\imath}\tilde Q=\partial/\partial x_{\imath}\tilde Q+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*}$. The three are not related by a change of letter.

## The Object and Its Layers

**The definition.** The covariant derivative is the sum of the gradient and the connection,

$$
\tilde D=\tilde\nabla+i\kappa\mathcal A,\qquad \kappa=2\pi q,
$$

with $\tilde\nabla=\sum_{\imath} e_{\imath}\partial/\partial Q_{\imath}$ of *Operator and Calculus Conventions*, §*The Gradient*. The assembled operator carries the tilde because its $e_t$ coefficient is $\partial/\partial Q_t+i\kappa\mathcal A_t$, a scalar part; the component carries none.

**The four writings, in one place.** *The Covariant Derivative and Connection in Biquaternionic Form* prints the assembled operator, its expansion, its action, and its component side by side:

$$
D=\tilde{\nabla}+2\pi iq\tilde{A}=\sum_{{\imath}\in\{t,x,y,z\}}e_{\imath}\left(\partial/\partial Q_{\imath}+2\pi iqA_{\imath}\right)=:\sum_{{\imath}\in\{t,x,y,z\}}e_{\imath} D_{\imath},
$$

$$
D\tilde{Ξ}_{\mathrm{sp}}=\tilde{\nabla}\tilde{Ξ}_{\mathrm{sp}}+2\pi iq\tilde{A}\tilde{Ξ}_{\mathrm{sp}},\qquad D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\partial/\partial Q_{\imath}\,\tilde{Ξ}_{\mathrm{sp}}+2\pi iqA_{\imath}\tilde{Ξ}_{\mathrm{sp}}.
$$

**Three properties, and each is a warrant for one of the shapes below.** First, it is a derivation on central scalars, $D(f\tilde{Ξ}_{\mathrm{sp}})=fD\tilde{Ξ}_{\mathrm{sp}}+(\tilde\nabla f)\tilde{Ξ}_{\mathrm{sp}}$; the connection term passes through $f$ because $f$ is central. Second, its commutator with a function is the plain derivative, $[D_{\imath},f]=\partial/\partial Q_{\imath} f$. Third, its commutator with itself closes on the algebra, $[D_{\imath},D_{\jmath}]=i\kappa F_{{\imath}{\jmath}}$, and that is the only one of the three that produces an element rather than an operator.

**The square, where the shape is the abelian one.** With $\bar D=\sum_{\imath}\bar e_{\imath} D_{\imath}=\tilde\nabla^{\natural}+i\kappa\tilde A^{\natural}$ the quaternion conjugate of the operator, the identity

$$
\bar D D=\sum_{{\imath}\in\{t,x,y,z\}}D_{\imath}^{2}+2\pi iq\tilde F
$$

separates the covariant d'Alembertian from the curvature. The article states that it was checked on random connections and random fields, on constant and on non-constant potentials. The derivation is three lines: the diagonal of $\sum_{{\imath},{\jmath}}\bar e_{\imath} e_{\jmath} D_{\imath} D_{\jmath}$ gives $e_t\sum_{\imath} D_{\imath}^{2}$ because $\bar e_{\imath} e_{\imath}=e_t$, and each off-diagonal pair collapses onto the commutator, $\bar e_{\imath} e_{\jmath} D_{\imath} D_{\jmath}+\bar e_{\jmath} e_{\imath} D_{\jmath} D_{\imath}=\bar e_{\imath} e_{\jmath}[D_{\imath},D_{\jmath}]$, because the anticommutator coefficient vanishes term by term. I did not re-verify the identity here; I take the article's statement. $\bar D$ is the quaternion conjugate of the operator, not the operator of the opposite charge; the article says so, because $\tilde A^{\natural}\neq-\tilde A$ in general.

## Type 1: The Abelian Connection, Acting on the Left

The connection is central. It is a biquaternion, in practice in $\mathbb{B}_{\Phi}$, and it multiplies the field from the left. This is the shape of the minimal-coupling principle and of every article that quantises or perturbs the abelian field.

| article | complete equation |
|---|---|
| [The Minimal Coupling in Biquaternionic Form](../articles_physics/the-minimal-coupling-in-biquaternionic-form.html) | $D\tilde{Ξ}_{\mathrm{sp}}=\tilde{\nabla}\tilde{Ξ}_{\mathrm{sp}}+2\pi iq\tilde{A}\tilde{Ξ}_{\mathrm{sp}}$, $D_{\imath}=\partial/\partial Q_{\imath}+2\pi iqA_{\imath}$; $[D_{\imath},D_{\jmath}]=2\pi iqF_{{\imath}{\jmath}}$ |
| [The Covariant Derivative and Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html) | $D=\tilde{\nabla}+2\pi iq\tilde{A}$, $\bar D D=\sum_{{\imath}}D_{\imath}^{2}+2\pi iq\tilde{F}$; $[D_{\imath},f]=\partial/\partial Q_{\imath} f$ |
| [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](../articles_physics/the-minimal-coupling-in-biquaternionic-form.html) | $D_{\imath}=\partial/\partial Q_{\imath}+2\pi iqA_{\imath}$; $D\tilde{Ξ}_{\mathrm{sp},R}=m\tilde{Ξ}_{\mathrm{sp},L}$, $\bar{D}\tilde{Ξ}_{\mathrm{sp},L}=m\tilde{Ξ}_{\mathrm{sp},R}$ |
| [The Hydrogen Atom in Biquaternionic Form: The Relativistic Case](../articles_physics/the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html) | $D\tilde{Ξ}_{\mathrm{sp},R}=m\tilde{Ξ}_{\mathrm{sp},L}$, $\bar{D}\tilde{Ξ}_{\mathrm{sp},L}=m\tilde{Ξ}_{\mathrm{sp},R}$; $\bar{D}=\tilde\nabla^{\natural}+2\pi iq\tilde A^{\natural}$ |
| [The Electron in Biquaternionic Form](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html) | $D\tilde{Ξ}_{\mathrm{sp},R}=m\tilde{Ξ}_{\mathrm{sp},L}$, $\bar{D}\tilde{Ξ}_{\mathrm{sp},L}=m\tilde{Ξ}_{\mathrm{sp},R}$ |
| [The Relativistic Particle in an External Field in Biquaternionic Form](archives/Standard Model Approximations/the-relativistic-particle-in-biquaternionic-form.html) | $D=\tilde{\nabla}+2\pi iq\tilde{A}$ with $\tilde{A}_2=\tilde{A}-\tilde{\nabla}\Gamma$; no component display, the letter is used in prose |
| [The Standard Model as the Low-Energy Phase: The U(2) Ceiling and the Four Unbuilt Sectors](../articles_physics/the-compact-subalgebra-of-the-biquaternions-is-u2.html) | $D_{\imath}=\partial/\partial Q_{\imath}+2\pi iqA_{\imath}$; $D=\tilde{\nabla}+2\pi iq\tilde{A}$ |
| [The Higgs Mechanism in Biquaternionic Form](../articles_physics/the-higgs-mechanism-in-biquaternionic-form.html) | $D_{\imath}\tilde{Ξ}=\partial/\partial Q_{\imath}\,\tilde{Ξ}+2\pi iqA_{\imath}\tilde{Ξ}$; $D_{\imath}\tilde{Ξ}\big|_{\mathrm{va}}=2\pi iqA_{\imath}\langle\tilde{Ξ}\rangle$ |
| [The Higgs Mechanism as an Erasure of Information in Biquaternionic Form](../articles_physics/the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form.html) | $D_{\imath}\xi\big|_{\mathrm{va}}=2\pi iqA_{\imath}\frac{v}{\sqrt{2}}$; $-\sum_{{\imath},{\jmath}}g_{{\imath}{\jmath}}(D_{\imath}\xi)^{*}(D_{\jmath}\xi)$ |
| [The Stueckelberg Mechanism in Biquaternionic Form](../articles_physics/the-stueckelberg-mechanism-in-biquaternionic-form.html) | $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa A_{\imath}$, $\kappa=2\pi q$; $D_{\imath}\xi=\frac{1}{\sqrt2}e^{i\vartheta}\big[\partial/\partial Q_{\imath}\,\rho+i(\rho+v)(\partial/\partial Q_{\imath}\,\vartheta+\kappa A_{\imath})\big]$ |
| [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](../articles_physics/the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html) | no display; the notation table fixes $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa A_{\imath}$, $\kappa=2\pi q$ |
| [The Hopf Fibration and the Biquaternion Bundle](../articles_maths/the-hopf-fibration-and-the-biquaternion-bundle.html) | no display; the notation table fixes $D_{\imath}=\partial/\partial x_{\imath}+i\kappa\mathcal A_{\imath}$ |
| [Redundancy and the Information in the Orbit in Biquaternionic Form](../articles_physics/redundancy-and-the-information-in-the-orbit-in-biquaternionic-form.html) | $D=\tilde{\nabla}+i\kappa\tilde{A}$, $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa A_{\imath}$ |
| [Instantons and Solitons in Biquaternionic Form](../articles_physics/instantons-and-solitons-in-biquaternionic-form.html) | $\tilde D\tilde F=\tilde\nabla\tilde F+[\mathcal{A},\tilde F]=0$ |
| [Algebra and Element Conventions](../articles_physics/algebra-and-element-conventions.html) | $\tilde D=\tilde\nabla+i\kappa\mathcal A$; $\tilde D\tilde F=\tilde\nabla\tilde F+i\kappa[\mathcal A,\tilde F]$ |
| [Operator and Calculus Conventions](../articles_physics/operator-and-calculus-conventions.html) | no equation; $\tilde D$ is named among the glyphs read with their scalar part, beside $\tilde p$ and $\tilde\nabla$ |

**The two conventions articles are the anchor, and they differ in scope.** *Algebra and Element Conventions* gives the formula and its use on the curvature. *Operator and Calculus Conventions* only lists the glyph, and it does so to fix the tilde: the operator is read with its scalar part, and the component $D_{\imath}$ carries no tilde. An article that writes $\tilde D$ without a formula is therefore following the second, not defining anything.

**The pair $\bar D$ belongs to this type and is not a second operator.** It is the quaternion conjugate of $D$, and the chiral Dirac pair is written with it. *The Minimal Coupling* is the article that states the pair and checks its covariance; *The Hydrogen Atom* and *The Electron* use it without re-deriving it.

## Type 2: The Algebra-Valued Connection

The connection is an element of $\mathbb{B}$, not a central scalar. Order now matters, a commutator term appears in the curvature, and the derivative acts on its own curvature through the adjoint, which is the next type.

| article | complete equation |
|---|---|
| [Non-Abelian Connections in Biquaternionic Form](../articles_physics/non-abelian-connections-in-biquaternionic-form.html) | $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa\,\mathcal{A}_{\imath}$, $D=\tilde{\nabla}+i\kappa\,\mathcal{A}$; $[D_{\imath},D_{\jmath}]=i\kappa\,F_{{\imath}{\jmath}}$, $F_{{\imath}{\jmath}}=\partial/\partial Q_{\imath}\mathcal{A}_{\jmath}-\partial/\partial Q_{\jmath}\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$; $D_\lambda F_{{\imath}{\jmath}}+D_{\imath} F_{{\jmath}\lambda}+D_{\jmath} F_{\lambda{\imath}}=0$ |
| [The Yang–Mills Equation in Biquaternionic Form](../articles_physics/the-yang-mills-equation-in-biquaternionic-form.html) | $\sum_{\imath} D_{\imath} F_{{\imath}{\jmath}}=J_{\jmath}$; $\tilde D\tilde F=\tilde\nabla\tilde F+i\kappa[\mathcal{A},\tilde F]$, $\tilde J:=\tilde D\tilde F$ |
| [Connection Curvature and the Bianchi Identity in Biquaternionic Form](../articles_physics/connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.html) | $[D_{\imath},D_{\jmath}]=i\kappa\,F_{{\imath}{\jmath}}$, $F_{{\imath}{\jmath}}=\partial/\partial Q_{\imath}\mathcal{A}_{\jmath}-\partial/\partial Q_{\jmath}\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$; $D_\lambda F_{{\imath}{\jmath}}+D_{\imath} F_{{\jmath}\lambda}+D_{\jmath} F_{\lambda{\imath}}=0$ |
| [The Yang–Mills Path Integral and the Faddeev–Popov Procedure in Biquaternionic Form](../articles_physics/the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html) | $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa\mathcal{A}_{\imath}$; $\mathcal{A}_{{\imath} a}\longmapsto\mathcal{A}_{{\imath} a}-(D_{\imath}\Gamma)_a$ |
| [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The Colour Wall, Restated](../articles_physics/quantum-chromodynamics-as-the-residual-of-su4.html) | $[D_{\imath},D_{\jmath}]=i\kappa F_{{\imath}{\jmath}}$; $D_\lambda F_{{\imath}{\jmath}}+D_{\imath} F_{{\jmath}\lambda}+D_{\jmath} F_{\lambda{\imath}}=0$ |
| [The Schwinger–Dyson Equations and the Ward–Takahashi Identities in Biquaternionic Form](../articles_physics/the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html) | $\big\langle\big(\sum_{\imath} D_{\imath} F_{{\imath}{\jmath}}\big)_a\big\rangle=\langle J_{\mathrm{gf},{\jmath} a}\rangle+\langle J_{\mathrm{gh},{\jmath} a}\rangle$ |
| [BRST Symmetry in Biquaternionic Form](../articles_physics/brst-symmetry-in-biquaternionic-form.html) | $sA_{{\imath} a}=(D_{\imath})_a=\partial/\partial Q_{\imath} c_a+g\sum_{b,c}f_{abc}A_{{\imath} b}c_c$ |
| [The Minimal Coupling in Biquaternionic Form](../articles_physics/the-minimal-coupling-in-biquaternionic-form.html) | the preview: $F_{{\imath}{\jmath}}=\partial/\partial Q_{\imath} A_{\jmath}-\partial/\partial Q_{\jmath} A_{\imath}+2\pi iq[A_{\imath},A_{\jmath}]$; $D_{\imath} D_{\jmath}\tilde{Ξ}_{\mathrm{sp}}-D_{\jmath} D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=2\pi iqF_{{\imath}{\jmath}}\tilde{Ξ}_{\mathrm{sp}}$ |

**The minimal-coupling principle article appears twice, and the second entry is a preview, not a result.** It says so in its own words: the non-abelian case "belongs to the planned companion articles", and what it states is the commutator identity and the gap in the reality condition. The exact treatment is in *Non-Abelian Connections*, which recomputes everything on $\mathrm{SU}(2)$ and on generic non-commuting connections.

**One shape, two carriers.** In these articles $F_{{\imath}{\jmath}}$ is an algebra element rotated by the symmetry group. *Non-Abelian Connections* makes the point its first claim: a component of the field strength is not a number, and every other non-abelian feature is downstream of that.

## Type 3: The Adjoint Action

The derivative acts on an element that transforms in the adjoint, so the connection multiplies from both sides and the two multipliers are the connection and its conjugate.

| article | complete equation |
|---|---|
| [Connection Curvature and the Bianchi Identity in Biquaternionic Form](../articles_physics/connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.html) | $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\partial/\partial Q_{\imath}\tilde{Ξ}_{\mathrm{sp}}+i\kappa\mathcal{A}_{\imath}\tilde{Ξ}_{\mathrm{sp}}$ on matter; $D_\lambda\tilde{Q}=\partial/\partial Q_\lambda\tilde{Q}+i\kappa[\mathcal{A}_\lambda,\tilde{Q}]$ on the adjoint; $D_{\imath}\tilde{Q}=\partial/\partial Q_{\imath}\tilde{Q}+\vec\Gamma_{\imath}\tilde{Q}+\tilde{Q}\vec\Gamma_{\imath}^{*}$ |
| [The Yang–Mills Equation in Biquaternionic Form](../articles_physics/the-yang-mills-equation-in-biquaternionic-form.html) | $D_{\imath}\bigl(F_{{\imath}{\jmath}}e_{\jmath}\bigr)=\bigl(D_{\imath} F_{{\imath}{\jmath}}\bigr)e_{\jmath}+i\kappa\,F_{{\imath}{\jmath}}\,[\mathcal{A}_{\imath},e_{\jmath}]$ |

**The article prints the two side by side, and that is the cleanest statement of the distinction in the corpus.** Its display labels the matter field "one-sided (left)" and the adjoint-valued curvature "two-sided", in the same bracket. The third line is the three-term form with the two frame multipliers, which is the shape of the next type; the article writes it as the bivector form of the same action.

## Type 4: The Spin Connection, Two-Sided

The connection is a frame element $\vec\Gamma_{\imath}\in\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}\subset\mathbb{B}$, and it multiplies from both sides. The derivative of a field that carries one index keeps one multiplier; the derivative of an element keeps both.

| article | complete equation |
|---|---|
| [Curved Spacetime and the Biquaternion Framework](../articles_physics/curved-spacetime-and-the-biquaternion-framework.html) | $D_{\imath}\tilde{Q}=\partial/\partial x_{\imath}\tilde{Q}+\vec\Gamma_{\imath}\tilde{Q}+\tilde{Q}\vec\Gamma_{\imath}^{*}$; $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\partial/\partial x_{\imath}\tilde{Ξ}_{\mathrm{sp}}+\vec\Gamma_{\imath}\tilde{Ξ}_{\mathrm{sp}}$; $\tilde F_{\imath} D_{\imath}\tilde{Ξ}_{\mathrm{sp},R}=m\tilde{Ξ}_{\mathrm{sp},L}$ |
| [Torsion, Contorsion and the Spin Connection in Biquaternionic Form](../articles_physics/torsion-contorsion-and-the-spin-connection-in-biquaternionic-form.html) | $D_{\imath}\tilde Q=\partial/\partial x_{\imath}\tilde Q+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*}$; $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\partial/\partial x_{\imath}\tilde{Ξ}_{\mathrm{sp}}+\vec\Gamma_{\imath}\tilde{Ξ}_{\mathrm{sp}}$ |
| [Quantum Gravity in the Biquaternion Framework: The Two-Sided Obstruction and the Modular Temperature](../articles_physics/quantum-gravity-in-the-biquaternion-framework-the-two-sided-obstruction-and-the-modular-temperature.html) | $D_{\imath}\tilde{Q}=\partial/\partial Q_{\imath}\tilde{Q}+\vec\Gamma_{\imath}\tilde{Q}+\tilde{Q}\vec\Gamma_{\imath}^{*}$; $D_{\imath}=\partial/\partial Q_{\imath}+2\pi iqA_{\imath}$, $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\partial/\partial Q_{\imath}\tilde{Ξ}_{\mathrm{sp}}+2\pi iqA_{\imath}\tilde{Ξ}_{\mathrm{sp}}$ |

**These three articles carry both an abelian and a two-sided derivative, and they keep them apart by the connection, not by the letter.** *Quantum Gravity* uses $A_{\imath}$ for the abelian case and $\vec\Gamma_{\imath}$ for the frame case, and the two derivatives are both written $D_{\imath}$. *Torsion, Contorsion and the Spin Connection* adds the warning that the abbreviation $D_{\imath}=\partial/\partial x_{\imath}+[\vec\Gamma_{\imath},\cdot]$ is wrong for the boosts, which is a statement about the two-sided form and not about the torsion.

## Type 5: The Chiral Charge Acting on the Right

The charge is not a scalar but an element $b$, and it multiplies the field from the right, so one letter carries two charges and the two halves see different ones.

| article | complete equation |
|---|---|
| [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html) | $D_{\imath} Q=\partial Q/\partial Q_{\imath}+2\pi iA_{\imath} Qb$, with $b=\tfrac{q_L+q_R}{2}e_t-\tfrac{i}{2}(q_R-q_L)\vec e_z$ |
| [Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall](../articles_physics/electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall.html) | $\tilde{Ξ}_{\mathrm{sp}}\longmapsto\tilde{Ξ}_{\mathrm{sp}} b$; $D_{\imath}:\tilde{Ξ}_{\mathrm{sp}}\longmapsto\frac{\partial}{\partial Q_{\imath}}\tilde{Ξ}_{\mathrm{sp}}+2\pi iA_{\imath}(\tilde{Ξ}_{\mathrm{sp}} b)$; $[D_{\imath},D_{\jmath}]:\tilde{Ξ}_{\mathrm{sp}}\longmapsto\,2\pi iF_{{\imath}{\jmath}}(\tilde{Ξ}_{\mathrm{sp}} b)$ |
| [The Proton in Biquaternionic Form](../articles_physics/the-proton-in-biquaternionic-form.html) | $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\frac{\partial\tilde{Ξ}_{\mathrm{sp}}}{\partial Q_{\imath}}+2\pi iA_{\imath}\tilde{Ξ}_{\mathrm{sp}}Ϙ$, the charge element $Ϙ$ sitting on the right |

**The same article that introduces this shape states why it is not the abelian one.** *Electroweak Theory* writes that the chiral action "coincides with a left multiplication — and hence with the framework's $\mathbb{B}$-valued connection — only when $q_L=q_R$, where $b$ is central". The chirality basis operator is not central, so the right multiplier does not fold into the connection, and the commutator closes on two multipliers rather than on one element.

## Type 6: The Transcribed Standard-Model Derivative

One article writes the derivative of the Standard Model as it stands, with the representative matrices as matrices and not as algebra elements. It is a different object and it is labelled as such.

| article | complete equation |
|---|---|
| [The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form](../articles_physics/the-w-and-z-bosons-in-biquaternionic-form.html) | $D_{\imath}=\partial/\partial Q_{\imath}+ig\sum_a T_aW_{{\imath} a}+ig_{\mathrm{Y}}Y_{\xi,\mathrm{scl}} B_{\imath}$, entering through the kinetic term $\lvert D_{\imath}\xi_{\mathrm{scl}}\rvert^2$ |

**Why it is not Type 2.** The $T_a$ are the generators of the symmetry group in the representation carried by $\xi_{\mathrm{scl}}$, and they are not elements of $\mathbb{B}$; $g$ and $g_{\mathrm Y}$ are two couplings, not one. The article uses the abelian shape $D_{\imath}=\partial/\partial Q_{\imath}+i\kappa A_{\imath}$ in its own biquaternionic computation and the transcribed shape only where the two couplings must be displayed separately.

## Type 7: The Derivative in a Representation

The derivative is twisted by a representation $R$, and the index is taken of the twisted operator. This is the only article in the corpus that writes the subscript.

| article | complete equation |
|---|---|
| [The Index Theorem and the Zero-Mode Count in Biquaternionic Form](../articles_physics/the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form.html) | $\tilde D_R=\sum_{{\imath}}e_{\imath} D_{\imath}$, $D_{\imath}\tilde{Ξ}_{\mathrm{sp}}=\frac{\partial\tilde{Ξ}_{\mathrm{sp}}}{\partial Q_{\imath}}+i\kappa\mathcal{A}_{\imath}\tilde{Ξ}_{\mathrm{sp}}$; $[D_{\imath},D_{\jmath}]\tilde{Ξ}_{\mathrm{sp}}=i\kappa F_{{\imath}{\jmath}}\tilde{Ξ}_{\mathrm{sp}}$; $\mathrm{ind}\,\tilde D_R=\int_M A_{\mathrm{aro}}(TM)\wedge\mathrm{ch}(E_R)=\frac{1}{8\pi^2}\int_{\mathbb{R}^4}\mathrm{Tr}_R(F\wedge F)$ |

**The subscript $R$ is a representation label and not a side.** The article says so where it introduces the symbol. It also fixes which trace it means, in its own words: "the trace is the matrix trace, and the framework's biquaternion norm does not supply it", writing $\mathrm{Tr}_R$ in the index.

## Type 8: The Lattice Derivative

On a lattice there is no derivative, so the covariant derivative is a finite difference and the connection is a link variable.

| article | complete equation |
|---|---|
| [Lattice Connection Theory and the Biquaternion Path Integral](../articles_physics/lattice-connection-theory-and-the-biquaternion-path-integral.html) | $(D_{\imath}\xi)(n)\longmapsto\frac{1}{a}\Big(\tilde U_{\imath}(n)\xi(n+\vec u_{\imath})-\xi(n)\Big)$ |
| [Fermion Doubling and the Nielsen–Ninomiya Theorem in Biquaternionic Form](../articles_physics/fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form.html) | $D_{\imath}\tilde{Ξ}_{\mathrm{sp},n}=\frac{\tilde{Ξ}_{\mathrm{sp},n+\vec u_{\imath}}-\tilde{Ξ}_{\mathrm{sp},n-\vec u_{\imath}}}{2a}$, $\tilde\nabla^{L}=\sum_{{\imath}}e_{\imath} D_{\imath}$ |

**The two articles discretise different things, and the difference is the subject of the pair.** The lattice-connection article keeps the link and drops the difference to first order, which is the locally covariant choice; the fermion-doubling article uses the centred difference, which carries no link variable and is therefore not locally covariant at nonzero coupling, and that is the situation the doubling theorem is about. A reader who takes $D_{\imath}$ for one thing across the two will miss that.

## Type 9: Inside an Action or a Determinant

The derivative appears as a factor of an operator whose determinant or trace is taken, so what matters is its square and its eigenfunctions rather than its action on a field.

| article | complete equation |
|---|---|
| [The Fujikawa Method and the Path Integral Anomaly in Biquaternionic Form](../articles_physics/the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form.html) | $Z[A]=\int\mathcal{D}\tilde{Ξ}_{\mathrm{sp}}\,\mathcal{D}\tilde{Ξ}_{\mathrm{sp}}^{\dagger}\exp\big(i\int d^4x\,\tilde{Ξ}_{\mathrm{sp}}^{\dagger}(\tilde D-m)\tilde{Ξ}_{\mathrm{sp}}\big)$; $\mathcal{H}=-(\tilde D\tilde D^{\natural})_E$ |

**Note the two glyphs in the first equation.** The two $\mathcal D$ are the functional measure; the $\tilde D$ inside the parentheses is the covariant derivative. The article writes both letters, and this is the one place in the corpus where the measure and the derivative meet inside a single display.

## The Counts

| type | articles | of which also appear in another type |
|---|---|---|
| 1, abelian and left | 16 | 1 |
| 2, algebra-valued | 8 | 3 |
| 3, adjoint | 2 | 2 |
| 4, spin connection | 3 | 0 |
| 5, chiral charge on the right | 3 | 0 |
| 6, transcribed Standard Model | 1 | 0 |
| 7, in a representation | 1 | 0 |
| 8, lattice | 2 | 0 |
| 9, inside an action | 1 | 0 |
| **total** | **37 statements** | **34 distinct articles** |

**The three articles that carry two shapes are the ones to read twice.** *The Minimal-Coupling Principle* states the abelian derivative and previews the non-abelian one. *Connection Curvature and the Bianchi Identity* writes the matter derivative, the adjoint derivative and the two-sided derivative in one display. *The Yang–Mills Equation* writes the equation of motion and the derivative of the curvature. In each case the shapes are distinguished by what the derivative acts on, not by a change of letter.

**What is not in the count, and why.** Path-integral articles that write only $\mathcal D\tilde A$ as a measure, articles that use $D_{\imath}$ for a propagator, and articles that name the derivative without an equation are excluded. The exclusions are listed below with a line reference, because a count that silently drops them is not a count of anything.

## Where the Letter Is Not a Covariant Derivative

Seven objects carry one of the letters, and none is the covariant derivative. Each entry gives the article and the object.

| glyph | object | article and line |
|---|---|---|
| $D_{{\imath}{\jmath}}(p)$ | the representative propagator, $-\frac{i}{N+\mu^{2}}\big(g_{{\imath}{\jmath}}[\mathbb{B}_{\Phi}]+\frac{(\xi-1)p_{\imath} p_{\jmath}}{N+\xi\mu^{2}}\big)$ | *The Stueckelberg Mechanism*, line 137; *Wilson Loops in Biquaternionic Form*, line 124 |
| $\mathcal{D}\tilde{A}$, $\mathcal{D}\tilde{Ξ}_{\mathrm{sp}}$ | the functional measure | *The Connection Path Integral in Biquaternionic Form*, line 23; *The Fermionic Path Integral in Biquaternionic Form*, line 130 |
| $\tilde D$ | a boost rotor, $\cosh\frac{w}{2}+\sinh\frac{w}{2}\vec u\vec u_k$ | *The Boost of an Electromagnetic Plane Wave as a Rotation and a Dilation*, line 101 |
| $\tilde D$ | a central unit, $\tilde D=\lambda e_t$ with $\lambda\in\mathbb{C}^{\times}$ | *The Canonical Hermitian Form on the Regular Module of the Biquaternion Algebra*, line 174 |
| $\tilde D$ | a generic element of the algebra, in a two-sided product $L_{\tilde A}R_{\tilde B}=L_{\tilde C}R_{\tilde D}$ | *Element and Operator Representations: The Three Actions*, line 259 |
| $D_{\imath}$ | a dilation vector field, $D_{\imath}=\sum_{\jmath}\Theta_{{\imath}{\jmath}}x_{\jmath}$ | *Conformal Invariance and the Massless Limit in Biquaternionic Form*, line 195 |
| $\tilde D$ | the convective derivative, $\tilde D=\tilde S^{\natural}\tilde\nabla$, in the biquaternion-analysis articles | *Biquaternion Analysis* and *Split-Biquaternion Analysis*, line 425 and line 372; eight articles of that group in all |

**The last row is the one that matters most for a search.** The glyph $\tilde D$ occurs in ten physics articles as the locally covariant derivative, in eight mathematics articles as the convective derivative, and in two more mathematics articles as a generic element. The tilde and the position are the same in all three. The mathematics articles use $\bar s_{\imath}$ and the unbarred $s$ for the multipliers, so the object is a directional derivative in the direction of an element, not a connection. Anything counted by glyph alone will add the two together.

**The measure is the easiest collision to avoid, because the letter is calligraphic and the covariant derivative is not.** The corpus writes $\mathcal{D}$ for the measure and $D$ or $\tilde D$ for the operator, and it keeps the two apart everywhere except in the Fujikawa display, where both occur in one equation and the context separates them.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The corpus writes one object in nine shapes and thirty-seven statements, in thirty-four articles. The abelian shape dominates with sixteen articles; the algebra-valued shape follows with eight, of which two also carry the adjoint form. The remaining shapes are few and each belongs to one task: the spin connection to gravity, the chiral charge to the electroweak sector, the transcribed form to the Standard Model comparison, the twisted form to the index theorem, the lattice form to the regularisation articles, and the operator-in-a-determinant form to the anomaly computation.

The shapes differ in three respects, and each is visible in the equation rather than in the letter. The connection is central or algebra-valued. The multiplication is one-sided or two-sided. The carrier is a continuous space or a lattice. The letter $D$ is the same in all of them, and so is the tilde on the assembled operator.

The collisions are seven, and one of them is systematic: in the mathematics articles $\tilde D$ is a convective derivative, so a glyph count over the two corpora is wrong by ten articles. The others are local: a propagator, a measure, a rotor, a central unit, a generic element, a dilation field.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde D$ | the locally covariant derivative, $\tilde\nabla+i\kappa\mathcal A$; assembled, read with its scalar part; in the mathematics articles the convective derivative $\tilde S^{\natural}\tilde\nabla$ |
| $D$ | the same operator written without the tilde, where the assembled form is not needed |
| $D_{\imath}$ | the component, $\partial/\partial Q_{\imath}+i\kappa\mathcal A_{\imath}$; never carries the tilde; also the representative propagator $D_{{\imath}{\jmath}}$ in two articles |
| $\bar D$ | the quaternion conjugate, $\sum_{\imath}\bar e_{\imath} D_{\imath}=\tilde\nabla^{\natural}+i\kappa\tilde A^{\natural}$; not the operator of the opposite charge |
| $\bar e_{\imath}$ | the conjugate basis, $\bar e_t=e_t$ and $\bar e_k=-\vec e_k$ |
| $\kappa$ | the coupling, $\kappa=2\pi q$; the corpus writes both letters for one number |
| $\mathcal A$, $\tilde A$ | the connection; the script letter where the non-abelian case is meant, the tilde where the element is |
| $\tilde A^{\natural}$ | its quaternion conjugate; not $-\tilde A$, so $\bar D$ is not charge conjugation |
| $F_{{\imath}{\jmath}}$ | the curvature, $\partial_{\imath}\mathcal A_{\jmath}-\partial_{\jmath}\mathcal A_{\imath}+i\kappa[\mathcal A_{\imath},\mathcal A_{\jmath}]$ |
| $b$, $Ϙ$ | the charge element of the chiral sector, multiplying the field from the right |
| $\vec\Gamma_{\imath}$ | the spin connection, an element of $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}\subset\mathbb{B}$, multiplying from both sides |
| $\tilde D_R$ | the derivative twisted by a representation $R$; the subscript is a label, not a side |
| $\tilde U_{\imath}(n)$ | the lattice link variable, the connection on the discretised carrier |
| $\mathcal{D}$ | the functional measure; the same glyph as the covariant derivative only in the Fujikawa display |

## Further Reading

- [The Minimal Coupling in Biquaternionic Form](../articles_physics/the-minimal-coupling-in-biquaternionic-form.html), for the derivation of the connection from the localised central phase.
- [The Covariant Derivative and Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the operator, its square and the covariant curvature identity.
- [Non-Abelian Connections in Biquaternionic Form](../articles_physics/non-abelian-connections-in-biquaternionic-form.html), for the algebra-valued connection and the recomputation on $\mathrm{SU}(2)$.
- [Connection Curvature and the Bianchi Identity in Biquaternionic Form](../articles_physics/connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.html), for the three shapes side by side in one display.
- [The Index Theorem and the Zero-Mode Count in Biquaternionic Form](../articles_physics/the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form.html), for the twisted operator and the index.
- The Gradient, the D'Alembertian and the Frame Generators, for the gradient and its conjugates, of which every entry above is a sum with a connection.
