from pathlib import Path

FULL = {
"the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs": r"""
## From the Symmetric Phase to the Broken Content

The symmetric-phase field content is four massless connections $W^1,W^2,W^3,B$ and one complex doublet $H=(H^+,H^0)^T$. The connections are real Lorentz vectors, each with two transverse polarisations after the free Maxwell/Yang–Mills gauge redundancy is fixed, so the vector content carries $4\times2=8$ polarisations. The doublet has four real scalar components, which can be written as

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}\phi_1+i\phi_2\\ \phi_3+i\phi_4\end{pmatrix}.
$$

The classical scalar kinetic term has eight first-order derivative degrees of freedom, equivalent to four real scalar fields; the count of real components is four. The total symmetric-phase content is therefore $8+4=12$ real degrees of freedom. No constraint removes a physical scalar in the symmetric phase because the scalar potential at the origin is quadratic with positive mass-squared; the doublet is a genuine four-component real scalar multiplet.

When the neutral component acquires a vacuum expectation value, the doublet is expanded as

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}\pi_2+i\pi_1\\ v+h+i\pi_3\end{pmatrix},
$$

where the three $\pi_a$ are the Goldstone fields and $h$ is the radial fluctuation. The phase direction of the charged component and the two neutral directions orthogonal to the vacuum are the three Goldstone modes. In a covariant gauge they remain in the Lagrangian as unphysical scalar ghosts of the gauge transformations; in unitary gauge they are set to zero and reappear as the longitudinal polarisations of the three massive vectors. The radial field $h$ has a positive mass-squared $m_h^2=2\lambda v^2$ and remains a physical scalar.

The gauge-field sector reorganises at the same time. The charged combinations

$$
W^\pm_\mu=\frac{W^1_\mu\mp iW^2_\mu}{\sqrt2}
$$

have mass $M_W=gv/2$. The neutral combinations are rotated by

$$
\begin{pmatrix}Z_\mu\\ A_\mu\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W^3_\mu\\ B_\mu\end{pmatrix},
\qquad
\tan\theta_W=\frac{g_{\mathrm Y}}{g},
$$

with $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ and $M_A=0$. The photon is the unbroken combination associated with $Q=T_3+Y$; the $Z$ is the massive orthogonal combination. The four connections are the same four fields before and after the rotation, but the mass eigenbasis is the natural basis for the broken-phase content.

## Counting Polarizations and the Little Group

A massless vector in four dimensions has two physical polarisations because the little group is $\mathrm{SO}(2)$; a massive vector has three because the little group is $\mathrm{SO}(3)$. This distinction is the source of the degree-of-freedom balance. Before breaking, each of the four connections is massless, so the vector count is $4\times2=8$. After breaking, $W^+$, $W^-$ and $Z$ are massive and each carries three polarisations; the photon remains massless and carries two. Thus the vector count is $3\times3+2=11$, and one physical scalar $h$ remains, for a total of $12$.

The three Goldstones account for the three longitudinal polarisations gained by the massive vectors. In the high-energy limit $E\gg M_W$, the longitudinal polarisation vector of a massive vector behaves as $\epsilon_L^\mu(p)\simeq p^\mu/M_W+\cdots$; the Goldstone equivalence theorem relates the amplitude with external longitudinal vectors to the amplitude with external Goldstone fields. This is why the scalar doublet has four real components before breaking and why only one physical scalar remains after breaking: three scalar components are absorbed, one stays. The count is not a bookkeeping convention; it is the matching of physical polarisations across the phase transition.

The photon masslessness is protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ and by the vacuum alignment $QH_0=0$. In the neutral mass matrix the determinant is proportional to $g^2g_{\mathrm Y}^2-g^2g_{\mathrm Y}^2=0$, so one eigenvalue is exactly zero for any $g,g_{\mathrm Y}$ and any $v$. The massless eigenvector is $A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu$, and its coupling to the charged $W^\pm$ is $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. No spin-half field is needed to protect the photon mass; the protection is the residual gauge symmetry of the scalar vacuum.

## What Is Physical Content and What Is Bookkeeping

The broken-phase content contains four vector fields, one complex doublet written in components, and the potential. It does not contain a separate Goldstone particle: the Goldstones are the would-be Nambu–Goldstone modes of the spontaneously broken global part of the gauge group, and in a gauge theory they are eaten. It does not contain a second scalar doublet, a scalar singlet, an axion or a pseudoscalar; the scalar sector is exactly one complex doublet. It does not contain any spin-half field, any colour field or any gluon. The field-content list is therefore shorter than the parent Standard Model's list, where twelve spin-half species with colour multiplicity three, eight gluons and the associated antiparticles enlarge the content enormously.

The vector masses are properties of the broken field content, not additional fields. The two mass parameters $M_W$ and $M_Z$ are functions of $g,g_{\mathrm Y},v$; they do not add parameters to the four-parameter ledger. The same is true of the Higgs mass and the Higgs self-couplings: $m_h$ is the curvature of the potential at the vacuum, and the cubic and quartic couplings are fixed by $m_h$ and $v$. The only independent masses in the model are the vector masses generated by the scalar kinetic term and the scalar mass generated by the potential; there is no fermion mass because there is no spin-half field.

## Comparison with the Symmetric Content and the Parent

In the symmetric phase the four connections are massless and the scalar has four real components; in the broken phase the three massive vectors, the photon and the Higgs exhaust the same twelve degrees of freedom. The broken-phase content is thus not a new field content; it is the same content in a different vacuum and a different field basis. The two unbroken neutral generators are rotated into the photon and the $Z$, and the four real scalar components are split into three eaten Goldstones and one radial Higgs.

The parent Standard Model has the same broken electroweak content plus the QCD sector. Its vector content includes the eight gluons, which remain massless and carry two polarisations each in the confined phase; its matter content includes the twelve spin-half species and their antiparticles, with colour multiplicity three on quarks. In the bosonic category all of those fields are absent, so the total content is exactly four vectors, one complex doublet and nothing else. The absence of spin-half fields means there are no Yukawa couplings, no fermion masses and no mixing matrices; the absence of colour means there is no gluon, no colour index and no theta angle. These absences do not remove any of the electroweak vector or scalar degrees of freedom: the four connections and the doublet are retained with the same normalisations as in the parent.

## Checks on the Broken Content

First, the vector field count is four: $A$, $Z$, $W^+$ and $W^-$. Second, the massive vector count is three and the massless vector count is one. Third, the scalar content is one complex doublet, equivalently four real components, of which three are eaten and one remains. Fourth, the degree-of-freedom count is $8+4=12$ before breaking and $9+2+1=12$ after breaking. Fifth, the photon is exactly massless because $QH_0=0$ and the neutral mass matrix has a zero eigenvalue. Sixth, there is no spin-half field, no colour field and no second scalar multiplet. These checks can be made directly from the field list and the mass matrix; they do not depend on any loop calculation or on the value of $\lambda$. The broken-phase content is therefore fixed entirely by the gauge group, the scalar representation and the choice of vacuum.
""",

"the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential": r"""
## The Symmetric Density and Its Gauge Invariance

The symmetric density is

$$
\mathcal L_{\mathrm{BE}}
=-\frac14F^a_{\mu\nu}F^{a\mu\nu}
-\frac14B_{\mu\nu}B^{\mu\nu}
+(D_\mu H)^\dagger(D^\mu H)
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2,
$$

with

$$
F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu,
\qquad
B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu,
$$

$$
D_\mu H=\partial_\mu H+ig\tau_aW^a_\mu H+ig_{\mathrm Y}Y_{\mathrm{hch}}B_\mu H,
\qquad
Y_{\mathrm{hch}}=\tfrac12 .
$$

Each term is separately invariant under the local gauge transformation $H\to U H$, $W^a_\mu\tau_a\to U W^a_\mu\tau_aU^{-1}+\frac{i}{g}(\partial_\mu U)U^{-1}$, $B_\mu\to B_\mu-\frac{1}{g_{\mathrm Y}}\partial_\mu\beta$. The curvature squares are invariant because the curvatures transform homogeneously; the scalar kinetic term is invariant because $D_\mu H\to U D_\mu H$; the potential is invariant because $H^\dagger H$ is a singlet. The relative signs of the gauge couplings in $D_\mu$ are fixed by the generator normalisation and by the requirement that $Q=T_3+Y$ be the unbroken electric charge. The overall sign of the gauge kinetic terms is the standard field-theory convention with a mostly-plus or mostly-minus metric; physical masses and cross-sections do not depend on that convention, only the signs of intermediate expressions do.

The density contains no total derivative except the ones that can be added without changing the action. A theta term $\theta F^a_{\mu\nu}\widetilde F^{a\mu\nu}$ is a total derivative in this bosonic theory and is excluded by the category's definition; a $B\widetilde B$ term is likewise excluded. The scalar potential has the sign $\mu^2$ for the mass term and $-\lambda$ for the quartic in the Lagrangian, so that $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ is bounded below for $\lambda>0$ and has a nontrivial minimum for $\mu^2>0$. The values $\mu^2>0$ and $\lambda>0$ are part of the broken-phase choice; the symmetric phase would correspond to $\mu^2<0$, where the minimum is at $H=0$.

## From the Symmetric to the Broken Form

Set $H=(0,(v+h)/\sqrt2)^T$ and define

$$
W^\pm_\mu=\frac{W^1_\mu\mp iW^2_\mu}{\sqrt2},
\qquad
\begin{pmatrix}Z_\mu\\ A_\mu\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W^3_\mu\\ B_\mu\end{pmatrix}.
$$

The four connections are unchanged as fields; the rotation is a change of basis. The gauge kinetic terms become

$$
-\frac12W^+_{\mu\nu}W^{-\mu\nu}
-\frac14Z_{\mu\nu}Z^{\mu\nu}
-\frac14F_{\mu\nu}F^{\mu\nu},
$$

where $W^\pm_{\mu\nu}=\partial_\mu W^\pm_\nu-\partial_\nu W^\pm_\mu\pm ig\sin\theta_W(W^3_\mu W^\pm_\nu-W^3_\nu W^\pm_\mu)\pm ig\sin\theta_W\cdots$ in the broken basis; more compactly, the curvatures are the original $F^a$ and $B$ expressed in the rotated components, with the photon curvature $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, the $Z$ curvature $Z_{\mu\nu}=\partial_\mu Z_\nu-\partial_\nu Z_\mu-ig\cos\theta_W(W^+_\mu W^-_\nu-W^+_\nu W^-_\mu)$, and the charged curvature containing the photon and $Z$ couplings. The scalar kinetic term produces the mass terms and the Higgs–vector interaction terms; the potential with the tadpole condition becomes

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4 .
$$

The broken form is therefore the same action in a different field coordinate, with the Goldstone fields set to zero by the unitary gauge choice. The gauge-fixing term and ghost action are not displayed in the classical broken density; they are added in the quantum theory and are described in the article on the promotion of the model. The broken density is not a different theory: it is the gauge-fixed classical image of the symmetric density.

## The Action, Equations of Motion and Stress Tensor

The action is $S_{\mathrm{BE}}=\int d^4x\,\mathcal L_{\mathrm{BE}}$. Varying with respect to the connections gives the Yang–Mills equations with the scalar current as source; varying with respect to $H^\dagger$ gives the gauged Klein–Gordon equation. These equations are written out in [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The variation with respect to the metric gives the symmetric stress–energy tensor

$$
T_{\mu\nu}=T^{(V)}_{\mu\nu}+T^{(S)}_{\mu\nu},
$$

where the gauge part is

$$
T^{(V)}_{\mu\nu}
=\frac14 g_{\mu\nu}F^a_{\rho\sigma}F^{a\rho\sigma}
-F^a_{\mu\rho}F^a_{\nu}{}^{\rho}
+\frac14 g_{\mu\nu}B_{\rho\sigma}B^{\rho\sigma}
-B_{\mu\rho}B_{\nu}{}^{\rho}
$$

(up to the sign convention for the metric), and the scalar part is

$$
T^{(S)}_{\mu\nu}
=(D_\mu H)^\dagger(D_\nu H)+(D_\nu H)^\dagger(D_\mu H)
-g_{\mu\nu}\left[(D_\rho H)^\dagger(D^\rho H)+V(H)\right].
$$

There is no spin-half contribution to $T_{\mu\nu}$ because there is no spin-half field. The trace of the classical stress tensor is proportional to the mass term $\mu^2 H^\dagger H$ and vanishes in the scale-invariant limit $\mu^2=0$ and $V=0$; at one loop the trace has the bosonic trace anomaly from the gauge and scalar beta functions. The action is real and Hermitian; the potential is bounded below for $\lambda>0$; the kinetic terms have the correct signs for ghosts to be absent in the physical sector.

## What the Density Does Not Contain and Why

There is no colour field strength, no colour index and no gluon term because there is no $\mathrm{SU}(3)_c$ factor. There is no spin-half kinetic term, no gauge current built from spin-half fields, no Yukawa coupling and no fermion mass because there is no spin-half representation. There is no $\theta_{\mathrm{QCD}}$ term and no mixing parameter because the colour angle and the spin-half mass matrices are absent. The density does not contain a bare vector mass term $M^2W^aW^a$ because such a term is not gauge invariant; the vector masses arise only from the scalar kinetic term after the vacuum is chosen. It does not contain a scalar cubic term in the symmetric variables because $H^\dagger H$ has dimension two and the only gauge-invariant scalar invariant is even in $H$; the cubic appears only after shifting $H$ to the broken vacuum and is fixed by $\lambda$ and $v$.

The absence of a theta term deserves a comment because the bosonic gauge theory still has nontrivial topology. The term $F^a_{\mu\nu}\widetilde F^{a\mu\nu}$ is a total derivative, so it does not affect the local equations of motion; in the parent Standard Model its coefficient is an angle that can be rotated away by a chiral transformation of the fermions, and its physical effects require fermions or a boundary. Here there are no fermions, so the theta angle is removed with the vacuum-angle block and no observable depends on it. The sphaleron and winding-number sectors remain, but they are properties of the gauge-field configuration space, not of a theta term in the density.

## Normalisations and Checks

The gauge kinetic terms have the canonical normalisation $-\tfrac14F^2$ for each real connection. The scalar kinetic term is $(D_\mu H)^\dagger D^\mu H$ with the doublet normalised so that the vacuum is $H_0=(0,v/\sqrt2)^T$ and $H^\dagger H=v^2/2$; this gives the standard vector masses $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$. If the doublet were normalised differently, $v$ would be rescaled and the numerical values of the couplings would change accordingly; the physical masses and dimensionless ratios would not. The four parameters are $g,g_{\mathrm Y},\mu^2,\lambda$, or equivalently $g,g_{\mathrm Y},v,m_h$ after $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$.

The checks on the density are: each term is a Lorentz scalar; each term is invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$; every operator has dimension at most four; the potential is bounded below for $\lambda>0$; the kinetic terms have the correct signs; the two gauge couplings and the two scalar potential parameters are the only free coefficients; and the broken form has three curvature terms, two vector masses, the correct Higgs couplings and no tree-level $h\gamma\gamma$ term. These checks fix the action completely within the stated field content.
""",

"the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices": r"""
## Expanding the Curvatures in the Mass Basis

The gauge self-interactions are contained in the two curvature squares

$$
-\frac14F^a_{\mu\nu}F^{a\mu\nu}-\frac14B_{\mu\nu}B^{\mu\nu}.
$$

Before rotation, the non-abelian curvature is $F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu$. The $\epsilon^{abc}$ term generates a cubic interaction among the three $W^a$ and a quartic interaction from the square of the commutator. The abelian curvature $B_{\mu\nu}$ has no self-interaction. After the neutral rotation and the definition of $W^\pm$, the same two terms produce the interactions of the broken mass basis. The rotation is orthogonal, so it preserves the normalisation of the kinetic terms and cannot change the total number of independent gauge self-couplings; it only distributes them among the mass eigenstates.

Consider first the triple interactions. The charged combinations $W^\pm$ couple to the neutral combination $W^3$, and $W^3$ is a linear combination of $A$ and $Z$:

$$
W^3_\mu=\cos\theta_W Z_\mu+\sin\theta_W A_\mu.
$$

Substituting into the cubic part of $F^aF^a$ gives two triple vertices, $\gamma W^+W^-$ with strength $e=g\sin\theta_W$ and $ZW^+W^-$ with strength $g\cos\theta_W$. Their ratio is $\cot\theta_W$. The tensor structure is fixed by Yang–Mills gauge invariance:

$$
\Gamma^{\mu\nu\rho}_{\gamma WW}(k_1,k_2,k_3)
=ie\left[g^{\mu\nu}(k_1-k_2)^\rho+g^{\nu\rho}(k_2-k_3)^\mu+g^{\rho\mu}(k_3-k_1)^\nu\right],
$$

with all momenta incoming and the $W$ lines carrying the appropriate signs; the $Z$ vertex has the same tensor with $e\to g\cos\theta_W$. A three-$W$ vertex would require three charged fields with charges $+1,+1,-1$ or similar; the charges cannot sum to zero, and the neutral $W^3$ is not a charged field. The absence of a three-$W$ vertex is therefore a consequence of electric charge conservation, not of a cancellation. In the unbroken basis the cubic vertex is the antisymmetric $\epsilon^{abc}$ coupling of three $W^a$; after rotation, the charge basis separates it into the two neutral-plus-charged vertices and the would-be charged triple, which is absent because there is no neutral charged vector.

The quartic interactions come from the square of the commutator term in $F^aF^a$. Four-vector contact terms must be gauge invariant and symmetric under the interchange of the two identical legs of the same species. The broken mass basis has four quartic structures:

$$
W^+W^-W^+W^-,\qquad W^+W^-AA,\qquad W^+W^-ZZ,\qquad W^+W^-AZ .
$$

Their coefficients are fixed by the gauge couplings and the rotation angle. Writing the common tensor bracket as

$$
\Gamma_{4V}^{\mu\nu\rho\sigma}
=-i\,c_{4V}\left[2g^{\mu\nu}g^{\rho\sigma}-g^{\mu\rho}g^{\nu\sigma}-g^{\mu\sigma}g^{\nu\rho}\right],
$$

the coefficients are $c_{WWWW}=g^2$, $c_{WWAA}=e^2=g^2\sin^2\theta_W$, $c_{WWZZ}=g^2\cos^2\theta_W$, and $c_{WWAZ}=eg\cos\theta_W$. The geometric-mean identity

$$
c_{WWAA}c_{WWZZ}=e^2g^2\cos^2\theta_W=(eg\cos\theta_W)^2=c_{WWAZ}^2
$$

is a direct consequence of the fact that all four coefficients come from one $g^2$ times the two rotation factors on the neutral legs. There is no independent quartic coupling; a deviation from this pattern would mean that the gauge kinetic term is not the curvature square of a single connection.

## Why Gauge Invariance Fixes the Coefficients

The six self-interactions are not six parameters. They are the components of two structure constants: the non-abelian triple vertex is fixed by $g$ and $\epsilon^{abc}$, and the quartic is fixed by $g^2$ and the same structure constants. The Ward identities of the gauge theory follow from the Slavnov–Taylor identity and force the triple and quartic couplings to satisfy the same algebraic relations as the commutators of the generators. If one wrote an effective Lagrangian with independent $\kappa_\gamma$ and $\kappa_Z$ multiplying the triple vertices and independent $\lambda$'s multiplying the quartics, the resulting theory would not be renormalisable as a gauge theory unless the deviations were accompanied by higher-dimension operators suppressed by a cutoff. In the renormalisable bosonic electroweak model the six structures are therefore predictions of the two gauge couplings.

The same statement holds for the relation between the $W^+W^-$ gauge couplings and the vector masses. The scalar kinetic term gives $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$; the gauge self-interactions are fixed by $g$ and $g_{\mathrm Y}$ alone. There is no independent "anomalous triple coupling" or "anomalous quartic coupling" at dimension four. The only possible independent couplings of this kind would be dimension-six or higher operators such as $(W^+_{\mu\nu}W^{-\mu\nu})^2/v^2$, excluded by the renormalisable cut. This is the sense in which the bosonic electroweak model is predictive: once the four parameters are fixed, all gauge self-interactions are fixed.

## Physical Consequences and High-Energy Behaviour

The two triple and four quartic vertices control the scattering of electroweak gauge bosons at high energy. In the absence of a Higgs, the longitudinal $W$ scattering amplitude grows as $E^2/v^2$ and violates unitarity at a scale of order $4\pi v\approx3$ TeV. In the bosonic model the Higgs and the Goldstone excursions cancel this growth below the scale $m_h$, as required by gauge invariance; the quartic gauge vertices are part of the cancellation together with the $s$- and $t$-channel Higgs exchanges and the contact $hhVV$ interactions. The exact cancellations are encoded in the Slavnov–Taylor identities and in the equivalence theorem; they are not accidental relations among independent couplings.

The photon triple vertex $\gamma W^+W^-$ gives the electric charge of the $W$ and controls the $W$ magnetic dipole moment at tree level. The ratio of the $ZWW$ and $\gamma WW$ couplings is $\cot\theta_W$, which is one of the precision electroweak relations. The quartic vertices contribute to vector-boson scattering and to processes with two gauge bosons in the final state; their coefficients are fixed by the same $e$ and $\theta_W$. Since there are no spin-half fields, there is no fermion-antifermion annihilation into gauge bosons, no top-quark loop correction to the $WW$ or $ZZ$ vertices, and no colour-octet exchange. The gauge self-interactions are therefore the entire non-scalar interaction content of the model.

## Comparison with the Parent and with QCD

In the parent Standard Model the gauge self-interactions include the electroweak set above plus the gluon self-interactions from $\mathrm{SU}(3)_c$: the triple $g_s f^{ABC}$ and quartic $g_s^2 f^{ABE}f^{CDE}$ vertices, and the mixed $q\bar q g$ vertices with spin-half fields. In this category the colour set is deleted with the gluon field, and the spin-half set is deleted with the matter fields. The surviving electroweak set has the same structure as in the parent; no coefficient is altered by the deletion. The two triple vertices and four quartic vertices are the only gauge self-interactions; the four parameters do not include any new coupling for them.

The comparison with QCD is also instructive. Pure Yang–Mills with a simple group has a single gauge coupling and a family of triple and quartic self-interactions fixed by the structure constants. The bosonic electroweak model has a product group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, so it has two couplings and a richer mass-basis structure; after breaking, the neutral rotation distributes the single $\mathrm{SU}(2)_L$ self-interaction among the photon, $Z$ and charged pairs. The abelian hypercharge connection has no self-interaction, so there is no $B^3$ or $B^4$ term. The absence of a three-$W$ vertex in the broken basis is the charge-selection rule; in the unbroken basis there is a three-$W^a$ vertex, so the counting depends on the basis but the physical content does not.

## Checks on the Self-Interaction Sector

First, there are two triple vertices: $\gamma W^+W^-$ and $ZW^+W^-$. Second, there are four quartic vertices: $W^+W^-W^+W^-$, $W^+W^-AA$, $W^+W^-ZZ$ and $W^+W^-AZ$. Third, the ratio of the triple couplings is $\cot\theta_W$, and the quartic coefficients satisfy the geometric-mean identity. Fourth, there is no three-$W$ vertex by charge conservation. Fifth, the coefficients are functions of $g$ and $g_{\mathrm Y}$ (or $e$ and $\theta_W$) and introduce no new parameter. Sixth, the six structures sit inside the three broken-basis curvature terms, so the vertex count is eleven pieces plus six structures equals seventeen. Seventh, there is no colour factor and no gluon vertex. These checks hold in any gauge; the Feynman rules in a covariant gauge also include the Goldstone and ghost vertices, but those are gauge-fixing artefacts and not additional gauge self-interactions.
""",

"the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition": r"""
## The Potential, the Minimum and the Scalar Mass

The bosonic electroweak potential is

$$
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2,
\qquad \mu^2>0,\quad \lambda>0 .
$$

Let $\rho^2=H^\dagger H$. Then $V(\rho)=-\mu^2\rho^2+\lambda\rho^4$. The stationary points satisfy

$$
\frac{\partial V}{\partial \rho}=2\rho(-\mu^2+\lambda\rho^2)=0,
$$

so $\rho=0$ is a local maximum for $\mu^2>0$ and the minimum is at $\rho^2=\mu^2/\lambda$. The value of the potential at the minimum is

$$
V_{\min}=-\frac{\mu^4}{\lambda}+\frac{\mu^4}{\lambda}\cdot\frac14
=-\frac{\mu^4}{4\lambda}
=-\frac{\lambda v^4}{4},
$$

where $v^2=\mu^2/\lambda$. The constant vacuum energy is not a prediction of the electroweak model alone; in the parent it is a gravitational input. The combination $H^\dagger H=v^2/2$ is the standard normalisation when the vacuum is written as $H_0=(0,v/\sqrt2)^T$.

Expanding around the vacuum in the unitary chart,

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}0\\ v+h\end{pmatrix},
\qquad
H^\dagger H=\frac{(v+h)^2}{2},
$$

gives

$$
V(h)=-\frac{\mu^2(v+h)^2}{2}+\frac{\lambda(v+h)^4}{4}.
$$

The linear term is

$$
\left.\frac{\partial V}{\partial h}\right|_{h=0}
=-\mu^2v+\lambda v^3
=v(-\mu^2+\lambda v^2)=0,
$$

which is the tadpole condition: the same equation that locates the minimum removes the term linear in $h$. The quadratic term is

$$
\frac12\left.\frac{\partial^2V}{\partial h^2}\right|_{h=0}h^2
=\frac12(2\lambda v^2)h^2=\frac12m_h^2h^2,
\qquad m_h^2=2\lambda v^2 .
$$

The cubic and quartic terms are

$$
V(h)\supset \frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4 .
$$

Thus the two potential parameters $(\mu^2,\lambda)$ are equivalent to $(v,m_h)$ for $\lambda>0$; the map is

$$
v^2=\frac{\mu^2}{\lambda},\qquad
m_h^2=2\lambda v^2,\qquad
\lambda=\frac{m_h^2}{2v^2},\qquad
\mu^2=\frac{m_h^2}{2}.
$$

There is no additional scalar cubic or quartic parameter. The cubic and quartic couplings are fixed by $m_h$ and $v$, and the constant term is fixed by the minimum condition. The radial mass $m_h$ is the only physical scalar mass in the model.

## The Vector Mass Matrix and Its Eigenvalues

The scalar kinetic term evaluated on the vacuum is

$$
(D_\mu H_0)^\dagger(D^\mu H_0)
=\frac{v^2}{8}\left[g^2\bigl((W^1_\mu)^2+(W^2_\mu)^2\bigr)+(gW^3_\mu-g_{\mathrm Y}B_\mu)^2\right].
$$

In the charged basis $W^\pm_\mu=(W^1_\mu\mp iW^2_\mu)/\sqrt2$,

$$
\frac{g^2v^2}{8}\bigl((W^1_\mu)^2+(W^2_\mu)^2\bigr)
=\frac{g^2v^2}{4}W^+_\mu W^{-\mu}
=M_W^2W^+_\mu W^{-\mu},
\qquad M_W=\frac{gv}{2}.
$$

In the neutral basis $(W^3,B)$ the mass matrix is

$$
\mathcal M_{\mathrm N}^2
=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -g g_{\mathrm Y}\\
-g g_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix},
$$

whose trace is $(g^2+g_{\mathrm Y}^2)v^2/4$ and whose determinant is zero. Its eigenvalues are $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$. The massless eigenvector is the photon:

$$
A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu,
\qquad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
$$

and the massive eigenvector is

$$
Z_\mu=\cos\theta_W W^3_\mu-\sin\theta_W B_\mu,
\qquad
M_Z=\frac{\sqrt{g^2+g_{\mathrm Y}^2}\,v}{2}.
$$

The angle satisfies $\tan\theta_W=g_{\mathrm Y}/g$, and the electric coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W.
$$

The mass ratio is

$$
\frac{M_Z}{M_W}=\frac{1}{\cos\theta_W},
\qquad
\rho\equiv\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1 .
$$

The photon masslessness is exact because the determinant of the neutral mass matrix vanishes identically; the zero eigenvalue is protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ generated by $Q=T_3+Y$.

## The Four-Parameter Ledger and Its Transformations

The parameters can be given in two equivalent sets:

| Set | Members | How they enter |
|---|---|---|
| Symmetric | $g$, $g_{\mathrm Y}$, $v$, $m_h$ | $g,g_{\mathrm Y}$ in the curvature and covariant derivative; $v$ in the vacuum and vector masses; $m_h$ in the scalar potential |
| Broken | $e$, $\theta_W$, $v$, $m_h$ | $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $\tan\theta_W=g_{\mathrm Y}/g$ |

A third representation uses $(g,g_{\mathrm Y},\mu^2,\lambda)$ with $\mu^2=\lambda v^2$ and $m_h^2=2\lambda v^2$. All three sets have four members; the transformations between them are algebraic and invertible for $\lambda>0$. The vector masses $M_W,M_Z$ are not independent: they are fixed by $g,g_{\mathrm Y},v$. The scalar self-couplings are not independent: they are fixed by $m_h$ and $v$. The gauge self-interactions are fixed by $g$ and $g_{\mathrm Y}$. There is no fermion mass, no Yukawa coupling, no CKM or PMNS matrix and no theta angle; those would add parameters to the parent but have no carriers in this category.

The same counting applies in the broken basis. The three parameters $e,\theta_W,v$ determine $M_W$ and $M_Z$ through

$$
M_W=\frac{e v}{2\sin\theta_W},
\qquad
M_Z=\frac{e v}{2\sin\theta_W\cos\theta_W},
$$

and the fourth parameter $m_h$ determines the quartic through

$$
\lambda=\frac{m_h^2}{2v^2}.
$$

A measurement of $M_W$, $M_Z$ and $e$ determines $v$ and $\sin^2\theta_W$; a measurement of $m_h$ then determines $\lambda$. The model has one more prediction than measurements needed to fix these four parameters: all Higgs–vector couplings and all gauge self-interactions are determined once the four are known. In particular the $hWW$ and $hZZ$ couplings are proportional to $M_W^2$ and $M_Z^2$, and the $hhWW$ and $hhZZ$ couplings are proportional to $M_W^2$ and $M_Z^2$ divided by $v^2$.

## Numerical Values and Checks

Using the Standard Model's bosonic inputs in the corpus's original Planck units:

| Quantity | Value |
|---|---:|
| $v$ | $8.0456\times10^{-18}$ |
| $m_h$ | $4.088\times10^{-18}$ |
| $g$ | $0.65174$ |
| $g_{\mathrm Y}$ | $0.35742$ |
| $e$ | $0.31339$ |
| $\sin^2\theta_W$ | $0.23121$ |
| $\theta_W$ | $28.7408^\circ$ |
| $M_W$ | $2.624\times10^{-18}$ |
| $M_Z$ | $2.981\times10^{-18}$ |
| $\lambda$ | $0.129$ |

These numbers illustrate the relations; they are not additional parameters. The vector mass ratio $M_Z/M_W=1/\cos\theta_W$ and the custodial parameter $\rho=1$ hold at tree level for the single-doublet potential. The tadpole condition removes the linear term and fixes $v^2=\mu^2/\lambda$; the scalar mass fixes $m_h^2=2\lambda v^2$; the gauge couplings fix $e$ and $\theta_W$. No spin-half loop or fermion mass enters these tree-level relations. At one loop the relations receive computable gauge and scalar corrections, but there is still no fermion or colour loop in this category. The broken-phase potential is bounded below for $\lambda>0$, and the vacuum is stable against the scalar radial direction for $m_h^2>0$. These are the consistency conditions that make the four-parameter electroweak vacuum well defined.
"""
}

SIMP = {
"the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs": r"""
The symmetric content is four massless connections (two polarisations each, eight) plus four real scalar components, twelve in total. The doublet is written as $H=(\phi_1+i\phi_2,\phi_3+i\phi_4)^T/\sqrt2$; after the neutral component acquires $v$, three combinations are the Goldstone fields and one radial field $h$ remains. In a covariant gauge the Goldstones are unphysical; in unitary gauge they are zero and reappear as the longitudinal polarisations of the massive vectors. The massive vectors $W^\pm$ and $Z$ each carry three polarisations, the photon carries two, and the Higgs carries one: $3\times3+2+1=12$, matching the symmetric count. The photon masslessness follows from $QH_0=0$ and from the zero determinant of the neutral mass matrix. There is no second doublet, no singlet, no spin-half field, no colour field and no gluon; the vector masses $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ are derived properties, not extra fields.
""",
"the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential": r"""
The symmetric density is $\mathcal L_{\mathrm{BE}}=-\frac14F^a_{\mu\nu}F^{a\mu\nu}-\frac14B_{\mu\nu}B^{\mu\nu}+(D_\mu H)^\dagger D^\mu H+\mu^2H^\dagger H-\lambda(H^\dagger H)^2$, with $D_\mu=\partial_\mu+ig\tau_aW^a_\mu+ig_{\mathrm Y}\frac12B_\mu$. Each term is separately local-gauge invariant: the curvatures transform homogeneously, the scalar kinetic term transforms as $D_\mu H\to U D_\mu H$, and $H^\dagger H$ is a singlet. The potential is bounded below for $\lambda>0$ and has a nontrivial minimum for $\mu^2>0$; the sign of the mass term is such that $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. After $H=(0,(v+h)/\sqrt2)^T$ and the neutral rotation, the gauge terms become three curvature terms, the scalar kinetic term gives the two vector masses and the Higgs–vector interactions, and the potential gives the scalar mass, cubic and quartic terms. The stress–energy tensor is the sum of the gauge and scalar parts with no spin-half contribution; its classical trace is proportional to the mass term and vanishes in the scale-invariant limit. A theta term is a total derivative and is excluded with the vacuum-angle block. No bare vector mass or gauge-invariant scalar cubic exists.
""",
"the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices": r"""
The cubic and quartic gauge self-interactions follow from expanding $-\frac14F^a_{\mu\nu}F^{a\mu\nu}$ in the broken mass basis. The charged combination $W^\pm$ couples to $W^3=\cos\theta_W Z+\sin\theta_W A$, producing two triple vertices: $\gamma W^+W^-$ with coupling $e=g\sin\theta_W$ and $ZW^+W^-$ with coupling $g\cos\theta_W$; their ratio is $\cot\theta_W$. The common tensor structure is fixed by gauge invariance, and there is no three-$W$ vertex because three charged fields cannot have zero total electric charge. The quartic vertices are $W^+W^-W^+W^-$, $W^+W^-AA$, $W^+W^-ZZ$ and $W^+W^-AZ$, with coefficients $g^2$, $e^2$, $g^2\cos^2\theta_W$ and $eg\cos\theta_W$ multiplying the standard tensor bracket. The geometric-mean identity $c_{WWAA}c_{WWZZ}=c_{WWAZ}^2$ holds identically. There are six gauge structures and two gauge couplings; no new parameter is introduced, and no colour or gluon self-interaction is present. The six structures sit inside the three broken-basis curvature terms, giving seventeen vertices when combined with the eleven pieces of the broken list.
""",
"the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition": r"""
The potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ has its minimum at $H^\dagger H=v^2/2$ with $v^2=\mu^2/\lambda$ and $V_{\min}=-\lambda v^4/4$. Expanding in $H=(0,(v+h)/\sqrt2)^T$ gives the linear term $v(-\mu^2+\lambda v^2)=0$; this tadpole condition is the same equation as the minimum condition and removes the term linear in $h$. The quadratic term is $\frac12m_h^2h^2$ with $m_h^2=2\lambda v^2$, so $\lambda=m_h^2/(2v^2)$ and the cubic and quartic couplings are $m_h^2/(2v)$ and $m_h^2/(8v^2)$. The scalar kinetic term evaluated on the vacuum gives $M_W=gv/2$; the neutral mass matrix is $\frac{v^2}{4}\begin{pmatrix}g^2&-gg_{\mathrm Y}\\-gg_{\mathrm Y}&g_{\mathrm Y}^2\end{pmatrix}$ with eigenvalues $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$, so $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ and $M_A=0$. The rotation is by $\tan\theta_W=g_{\mathrm Y}/g$, and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The four independent parameters are $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$; all vector masses, Higgs couplings and gauge self-couplings follow from them. No spin-half loop or fermion mass enters the tree-level relations.
"""
}

for slug, extra in FULL.items():
    p = Path("articles_physics") / f"{slug}.md"
    t = p.read_text()
    marker = "## Standing" if "## Standing" in t else ("## Checks" if "## Checks" in t else "## Summary")
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    p.write_text(t)

for slug, extra in SIMP.items():
    p = Path("articles_physics_simplified") / f"{slug}_simplified.md"
    t = p.read_text()
    marker = "## Five-Sentence Summary"
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    t = t.rstrip() + "\n\n" + "The expanded full article also records the detailed field-by-field and operator-by-operator checks."
    p.write_text(t + "\n")
print("batch2 done")
