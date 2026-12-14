from pathlib import Path

FULL = {
"origin-of-the-model-the-bosonic-projection-the-deletion-of-the-spin-half-block-and-the-boundary-of-the-category": r"""
## How the Projection Is Carried Out

The projection begins from the dimension-four electroweak density and removes entire blocks rather than individual coefficients. The gauge block is first restricted to the four connections of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$: the three $W^a_\mu$ and the hypercharge connection $B_\mu$. Because a curvature square is positive and the connection is real, the kinetic terms $-\tfrac14F^a_{\mu\nu}F^{a\mu\nu}$ and $-\tfrac14B_{\mu\nu}B^{\mu\nu}$ are the only gauge-invariant dimension-four operators built from the connections alone. The scalar block is the single complex doublet $H$ with hypercharge $Y_{\mathrm{hch}}=\tfrac12$ and the two potential invariants $H^\dagger H$ and $(H^\dagger H)^2$.

The deletion of the spin-half block removes, in one step, the twelve species of the Standard Model, their kinetic and current terms, their gauge representations, and their colour multiplicity. With them go the Yukawa matrices, the nine fermion masses, the CKM and PMNS matrices, all mixing angles and phases, and the beta-function terms proportional to Yukawa couplings. The deletion of the colour block removes the eight gluon connections, the colour curvature squared, the colour gauge-fixing and ghost terms, the strong topological term and the colour multiplicity on any would-be matter field. Since no matter fields remain, no colour index can be contracted anywhere in the density.

The order of the deletions does not matter. Deleting colour first leaves an electroweak theory with spin-half matter; deleting spin-half matter first leaves a bosonic electroweak theory plus colour; either way the endpoint is the same four connections and one scalar doublet. This commutativity is the formal statement that the category is a well-defined projection: the density obtained is independent of the order in which the deleted blocks are discarded. The same observation applies to the parameter ledger, since neither deleted block supplies a parameter to the retained gauge-and-scalar sector.

## Closure Under Renormalisation and the Absence of Anomalies

Power counting closes the dimension-four list. The four connections have mass dimension one, the scalar has dimension one, and every term in the density has dimension four except the scalar mass operator $H^\dagger H$, which has dimension two and supplies the parameter $\mu^2$ (or, after the tadpole condition, the scale $v$). No counterterm of dimension five or higher is generated at any loop order in a renormalisable gauge theory; the only divergences are absorbed into the wave-function normalisations, the two gauge couplings, the scalar mass and the quartic. The mass operator is the single relevant coupling, and the dimension-four curvature, kinetic and quartic terms are the marginal ones.

The perturbative gauge anomaly is the failure of the regularised fermionic measure to be invariant under the gauge group. It is computed from triangle diagrams with one external gauge field at each vertex and a chiral spin-half field circulating in the loop. In this category there are no chiral spin-half fields, so the sum over species is the empty sum. The three anomaly coefficients — the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$ coefficient, the $\mathrm{SU}(2)_L$ coefficient and the $\mathrm{U}(1)_Y^3$ coefficient — are zero identically, not by cancellation between species. Consequently there is no hypercharge quantisation condition from anomaly cancellation; the value $Y_{\mathrm{hch}}=\tfrac12$ is an input chosen so that the neutral vacuum component is uncharged under $Q=T_3+Y$.

The absence of an anomaly does not mean the quantum theory is trivial. The Slavnov–Taylor identity still holds, the ghost sector still exists in a covariant gauge, and the running of $g$ and $g_{\mathrm Y}$ is nonzero. What is absent is the fermion triangle, so the one-loop gauge beta functions receive only gauge-boson and scalar contributions. In particular the $\mathrm{SU}(2)_L$ coefficient is asymptotically free, driven by the non-abelian self-interaction, with the single scalar doublet giving only a small screening correction. This is qualitatively different from the parent Standard Model, where the spin-half doublets overwhelm the antiscreening and change the sign of the electroweak running at accessible scales.

## Why the Deleted Blocks Cannot Be Reconstructed Inside the Category

Three independent obstructions prevent the deleted blocks from being recovered from the bosonic field content alone. First, a spin-half field is a separate representation of the Lorentz group: it cannot be built as a local composite of integer-spin fields within a renormalisable dimension-four theory. The scalar doublet has four real components and the gauge connections have four real components, but their local products carry only integer spin. Second, a Yukawa coupling is a dimension-four operator linear in a spin-half bilinear and in $H$; with no spin-half fields there is no gauge-invariant bilinear to multiply by $H$ or $i\sigma_2H^*$. Third, a mixing angle such as $\theta_W$ is not a mixing of spin-half species but a rotation of gauge connections, and it is already present as the defined ratio $g_{\mathrm Y}/g$; the CKM and PMNS angles, by contrast, are unitary rotations of spin-half mass eigenstates and have no counterparts among the four connections.

The parameter count reflects these obstructions. The bosonic model has four parameters: the two gauge couplings $g$ and $g_{\mathrm Y}$, the scalar vacuum value $v$ (or $\mu^2$) and the physical scalar mass $m_h$ (or $\lambda$). In the broken basis one may trade $(g,g_{\mathrm Y})$ for $(e,\theta_W)$ through $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$, leaving the same count four. Vector masses $M_W$ and $M_Z$ are derived from $g,g_{\mathrm Y},v$ and are not independent parameters; the Higgs cubic and quartic couplings are derived from $m_h$ and $v$. No fermion mass is present to be added as a fifth parameter, and no mixing angle of spin-half species exists.

## The Boundary in Physical Processes

Every physical process allowed in the category is built from external legs $A$, $Z$, $W^\pm$ and $h$, or from the unphysical Goldstone and ghost fields in intermediate steps. At tree level the allowed vertices are the two gauge triple couplings, the four gauge quartic couplings, the $hVV$ and $hhVV$ couplings generated by the scalar kinetic term, and the $h^3$ and $h^4$ self-couplings. There is no vertex containing a fermion line, no Yukawa vertex, no colour vertex and no $\theta$-term vertex. Loop amplitudes are sums over intermediate gauge, Goldstone, ghost and Higgs lines; there is no fermion loop and hence no triangle anomaly, no top-loop contribution to the scalar effective potential and no loop-induced $h\gamma\gamma$ amplitude at one loop from a charged spin-half carrier. The $h\gamma\gamma$ amplitude in this model can arise only from the charged $W$ loop and is therefore finite and calculable once $g$ and $M_W$ are fixed.

The sphaleron illustrates the care needed with the boundary. The static Yang–Mills–Higgs action has a finite-energy saddle carrying one unit of $\mathrm{SU}(2)_L$ Chern–Simons number. In the parent theory, a change of Chern–Simons number is accompanied by a change of fermion number through the anomaly equation. In this category there is no spin-half field, so there is no baryon-number current, no lepton-number current and no fermion-number operator whose expectation value could change. The sphaleron remains a legitimate bosonic saddle and contributes to the finite-temperature barrier, but the statement "the sphaleron violates baryon number" has no meaning here; the correct statement is that the topological transition exists while the fermionic observable that would measure it does not.

## The Standard Model Remains the Parent

The category is a particular case, not a replacement. The Standard Model article retains its complete density, including the gluon curvature, all colour terms, the full fermion kinetic and Yukawa blocks, the nine fermion masses, the theta term and the CKM and PMNS parameters. Setting those blocks to zero in the parent density produces the density written here; conversely, adding the deleted representations and their invariants returns the parent. The cross-link between the two articles is therefore a map between two parameter points in the same space of gauge-invariant dimension-four Lagrangians, not a redefinition of the Standard Model. The neighbouring categories in the repository make the same point from other directions: the Electroweak Model keeps the spin-half doublets and Yukawa couplings but not the colour connection, while the pure Higgs sector keeps only the scalar potential and deletes all gauge connections.

## Consistency Conditions on the Boundary

The boundary can be checked by counting in three independent ways. First, the gauge sector has four connections: three from $\mathrm{SU}(2)_L$ and one from $\mathrm{U}(1)_Y$; the scalar sector has one complex doublet, four real components. Second, before breaking the vector times two polarisations plus four scalars give twelve real degrees of freedom; after breaking three massive vectors at three polarisations, one massless vector at two and one Higgs give twelve. Third, the broken-basis operator list contains three curvature terms, one scalar kinetic term, one scalar mass, four Higgs–vector interactions and two Higgs self-interactions, with two vector masses appearing as derived rows; the total is eleven pieces or thirteen rows with the masses. All three counts agree with the field content and with the four-parameter ledger.

A fourth check is the absence of a bare vector mass. A term $M^2W^a_\mu W^a_\mu$ is not invariant under $\mathrm{SU}(2)_L$; the only gauge-invariant source of vector mass is the scalar kinetic term evaluated on the vacuum, which gives $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}\,v/2$. A fifth check is the absence of a gauge-invariant scalar cubic: the only invariant built from one doublet is $H^\dagger H$, and after expanding around the vacuum its cubic and quartic terms are fixed by $\lambda$ and $v$, not independent. These checks do not rely on any spin-half or colour input and therefore characterise the category completely within its stated boundary.
""",

"the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list": r"""
## Deriving the Admissible List from Symmetry and Dimension

The list is obtained by enumerating local Lorentz scalars built from the four connections $W^a_\mu$, $B_\mu$, the complex doublet $H$ and their derivatives, subject to gauge invariance, Hermiticity and mass dimension at most four. The connection has dimension one, its curvature has dimension two, and the scalar has dimension one. A term of dimension four can therefore contain at most four derivatives, at most two curvatures, or combinations of curvatures and scalar fields with total engineering dimension four.

For the pure gauge sector, gauge invariance forces every derivative of a connection to appear inside a curvature. The two independent curvature tensors are $F^a_{\mu\nu}$ for $\mathrm{SU}(2)_L$ and $B_{\mu\nu}$ for $\mathrm{U}(1)_Y$. Lorentz invariance contracts their indices; gauge invariance and Hermiticity leave the two positive quadratic forms $F^a_{\mu\nu}F^{a\mu\nu}$ and $B_{\mu\nu}B^{\mu\nu}$. A mixed contraction $F^a_{\mu\nu}B^{\mu\nu}$ is not gauge invariant because $F^a$ transforms in the adjoint of $\mathrm{SU}(2)_L$ while $B$ is a singlet. A term $F\widetilde F$ or $B\widetilde B$ is a total derivative in four dimensions in this abelian and non-abelian theory without a theta angle; it is excluded by the category's deletion of the vacuum-angle block. No cubic or higher pure-gauge invariant of dimension four exists beyond what is contained in the curvature squares: the non-abelian triple and quartic self-interactions are already expanded from $F^a_{\mu\nu}F^{a\mu\nu}$.

For the scalar sector, the basic gauge-invariant bilinears are $H^\dagger H$ and $H^\dagger D_\mu H$ with its conjugate. The derivative bilinear $(D_\mu H)^\dagger D^\mu H$ is the unique dimension-four kinetic term. The potential can contain $H^\dagger H$ (dimension two) and $(H^\dagger H)^2$ (dimension four). An odd number of $H$ fields cannot be contracted into a $\mathrm{U}(1)_Y$ singlet because $Y_{\mathrm{hch}}=\tfrac12$ and $H$ carries hypercharge $+\tfrac12$ while $H^\dagger$ carries $-\tfrac12$. Operators such as $H^\dagger H\,\partial_\mu H^\dagger\partial^\mu H$ are dimension six and excluded; operators with two derivatives on one $H$ reduce by integration by parts to the kinetic term plus total derivatives. A $CP$-odd invariant built from $H$ alone would require a second doublet or an imaginary coefficient; with one doublet and real parameters, $H^\dagger H$ and $(H^\dagger H)^2$ are the complete potential.

Gauge-scalar interactions are not separate operators: they are contained in $(D_\mu H)^\dagger D^\mu H$ after inserting $D_\mu=\partial_\mu+ig\tau_aW^a_\mu+ig_{\mathrm Y}Y_{\mathrm{hch}}B_\mu$. Expanding the square produces terms linear and quadratic in the connections multiplied by one or two scalar fields. These are precisely the vertices that give the vector masses after the neutral component acquires $v$, and the $hVV$ and $hhVV$ interactions after the radial fluctuation is separated. No independent gauge-scalar coupling can be added at dimension four without breaking gauge invariance.

## Components, Real Degrees of Freedom and Conventions

The four gauge connections are $W^a_\mu$ ($a=1,2,3$) and $B_\mu$; each is a real Lorentz vector, so before gauge fixing there are $4\times4=16$ real components. The scalar doublet

$$
H=\begin{pmatrix}H^+\\ H^0\end{pmatrix}=\frac{1}{\sqrt2}\begin{pmatrix}\phi_1+i\phi_2\\ \phi_3+i\phi_4\end{pmatrix}
$$

has four real components. The covariant derivative acts as

$$
D_\mu H=\partial_\mu H+i g\,\tau_a W^a_\mu H+i g_{\mathrm Y}Y_{\mathrm{hch}}B_\mu H,
\qquad
\tau_a=\tfrac12\sigma_a,
\qquad
Y_{\mathrm{hch}}=\tfrac12 .
$$

The generators are normalised so that $\operatorname{tr}(\tau_a\tau_b)=\tfrac12\delta_{ab}$ and $T_3(H^+)=+\tfrac12$, $T_3(H^0)=-\tfrac12$. The electric charge is $Q=T_3+Y$, giving $Q(H^+)=+1$ and $Q(H^0)=0$. The $W^\pm$ combinations are $W^\pm_\mu=(W^1_\mu\mp iW^2_\mu)/\sqrt2$; they are the charged fields and carry $Q=\pm1$.

The curvature conventions are

$$
F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu,
\qquad
B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu .
$$

The sign of the gauge coupling in $D_\mu$ is consistent with the transformation $W^a_\mu$ in the adjoint and with the commutator $[D_\mu,D_\nu]H=ig\tau_aF^a_{\mu\nu}H+ig_{\mathrm Y}Y B_{\mu\nu}H$. Changing the sign convention would change the signs of the cubic and quartic gauge vertices but not any physical mass or cross-section; the relative sign between the $\mathrm{SU}(2)_L$ and $\mathrm{U}(1)_Y$ terms is fixed by $Q=T_3+Y$ and by the choice of hypercharge.

## Completeness, Redundancy and the Parameter Count

The five operators

$$
F^a_{\mu\nu}F^{a\mu\nu},\quad
B_{\mu\nu}B^{\mu\nu},\quad
(D_\mu H)^\dagger D^\mu H,\quad
H^\dagger H,\quad
(H^\dagger H)^2
$$

are linearly independent modulo total derivatives and the equations of motion. There is no redundancy among them: the two curvature squares are distinguished by their gauge representations, the kinetic term has two derivatives and two scalar fields, and the two potential terms have zero and two factors of $H^\dagger H$. The coefficients of the two curvature squares are fixed by the normalisation of the generators and the convention that the gauge couplings appear only in $D_\mu$ and $F^a_{\mu\nu}$; the coefficients of the other three are independent parameters before the tadpole condition. The scalar mass parameter $\mu^2$ is traded for the vacuum value $v=\sqrt{\mu^2/\lambda}$ and the quartic $\lambda$ for $m_h^2=2\lambda v^2$; the two trades are invertible for $\lambda>0$, leaving four parameters in total.

The list is complete at dimension four but not at higher dimension. Operators such as $(H^\dagger H)^3$, $H^\dagger H\,F^a_{\mu\nu}F^{a\mu\nu}$ or $H^\dagger H\,B_{\mu\nu}B^{\mu\nu}$ have dimension six or eight and are absent by the renormalisability cut. In an effective-field-theory extension they would appear with inverse powers of a cutoff; this category, like the Standard Model's renormalisable core, omits them. The absence of a dimension-three scalar cubic is automatic: $H^\dagger H$ has dimension two and there is no gauge-invariant dimension-three invariant built from one doublet. The absence of a dimension-four $CP$-odd scalar operator follows from having only one doublet and real coefficients; the pseudoscalar invariant $H^\dagger H$ is not $CP$ odd, and a combination such as $i(H^\dagger D_\mu H - (D_\mu H)^\dagger H)$ is a total derivative or vanishes for a single doublet in the relevant hypercharge normalization.

## Comparison with the Parent Standard Model List

In the parent Standard Model the dimension-four list has additional gauge and matter rows. The colour curvature $G^A_{\mu\nu}G^{A\mu\nu}$ contributes a third gauge invariant and a new gauge coupling $g_s$; the quark and lepton kinetic terms contribute spin-half bilinears $\bar\psi i\gamma^\mu D_\mu\psi$ with colour multiplicity three on quarks; the Yukawa terms $Y^u_{ij}\bar Q_{Li}\tilde H u_{Rj}+Y^d_{ij}\bar Q_{Li}H d_{Rj}+Y^e_{ij}\bar L_{Li}H e_{Rj}+\mathrm{h.c.}$ contribute three $3\times3$ complex matrices; and the theta term $\theta_{\mathrm{QCD}}G\widetilde G$ contributes a dimension-four total-derivative operator with an angle. The bosonic list is obtained by deleting every row that contains a spin-half field, a colour index or a theta angle. The surviving rows are exactly the five written above, with the same normalisations as in the parent; no coefficient is changed by the deletion.

The comparison also shows why the category has four parameters rather than seventeen. The pair $(g,g_{\mathrm Y})$ is retained, the scalar pair $(\mu^2,\lambda)$ (or $(v,m_h)$) is retained, and the fifteen parameters associated with colour, Yukawa matrices, fermion masses, mixing angles and the theta angle are removed with their carriers. The gauge-scalar interactions and the vector masses are not parameters: they are fixed functions of the four retained ones. This is the same counting rule as in the parent, applied to a smaller set of fields.

## Checks on the Field Content

The real-component count before gauge fixing is $16$ vector components plus $4$ real scalar components; after imposing unitary gauge the four Goldstone components are absorbed into the longitudinal polarisations of $W^\pm$ and $Z$, leaving $4\times2=8$ massless polarisations in the symmetric phase, or $3\times3+2+1=12$ broken degrees of freedom together with the four real scalar components before eating. The scalar doublet has exactly four real components because it is complex with two entries; there is no second doublet and no singlet. The gauge group has rank two, so there are two independent neutral generators; after breaking one linear combination $Q$ remains and one orthogonal combination becomes the massive $Z$. These facts follow from the field list and the covariant derivative, not from any additional assumption. Finally, the absence of a bare mass term for any connection follows from gauge invariance, and the absence of a scalar cubic follows from hypercharge invariance; both are structural checks on the operator list.
""",

"the-symmetry-group-su-2-l-x-u-1-y-of-the-bosonic-electroweak-model-gauge-fields-and-one-scalar-doublet": r"""
## The Algebra, Normalisations and Transformation Laws

The Lie algebra $\mathfrak{su}(2)\oplus\mathfrak u(1)$ has four real generators. The three $\mathrm{SU}(2)_L$ generators are $\tau_a=\tfrac12\sigma_a$ with $[\tau_a,\tau_b]=i\epsilon_{abc}\tau_c$ and $\operatorname{tr}(\tau_a\tau_b)=\tfrac12\delta_{ab}$; the hypercharge generator $Y$ commutes with all of them. A group element acts on the doublet as

$$
U(x)=\exp\!\bigl(i\alpha_a(x)\tau_a+i\beta(x)Y\bigr),
\qquad
H(x)\to U(x)H(x).
$$

The connection transforms as $W^a_\mu\tau_a\to U W^a_\mu\tau_a U^{-1}+\frac{i}{g}(\partial_\mu U)U^{-1}$ in the fundamental representation, and $B_\mu\to B_\mu-\frac{1}{g_{\mathrm Y}}\partial_\mu\beta$. The curvature tensors

$$
F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu,
\qquad
B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu
$$

transform homogeneously, $F^a_{\mu\nu}\tau_a\to U F^a_{\mu\nu}\tau_a U^{-1}$ and $B_{\mu\nu}\to B_{\mu\nu}$. The covariant derivative $D_\mu=\partial_\mu+i g\tau_aW^a_\mu+i g_{\mathrm Y}Y B_\mu$ transforms as $D_\mu\to U D_\mu U^{-1}$ on the doublet, so $(D_\mu H)^\dagger D^\mu H$ is invariant. These transformation laws are the definition of the gauge symmetry in the category and fix the relative sign and normalisation of the couplings.

The group is non-abelian because of the $\mathrm{SU}(2)_L$ factor; its structure constants are $\epsilon_{abc}$, and the curvature contains the quadratic term $g\epsilon^{abc}W^b_\mu W^c_\nu$. The $\mathrm{U}(1)_Y$ factor is abelian, so $B_{\mu\nu}$ has no self-interaction. The direct product is a product because $Y$ commutes with $\tau_a$; there is no mixed structure constant and no mixed curvature term. The absence of a mixed term is a consequence of the group, not of a choice of parameters.

## Representations, Hypercharge and Electric Charge

The field representations are the adjoint $\mathbf3$ for $W^a_\mu$ (hypercharge zero), the singlet $\mathbf1$ for $B_\mu$ (hypercharge zero), and the fundamental $\mathbf2$ with $Y_{\mathrm{hch}}=\tfrac12$ for the scalar doublet. The scalar components are

$$
H=\begin{pmatrix}H^+\\ H^0\end{pmatrix},
\qquad
T_3(H^+)=\tfrac12,\quad T_3(H^0)=-\tfrac12,
\qquad
Q=T_3+Y.
$$

Thus $Q(H^+)=\tfrac12+\tfrac12=+1$ and $Q(H^0)=-\tfrac12+\tfrac12=0$. The conjugate fields have the opposite charges: $Q(H^-)=-1$, $Q(H^{0*})=0$. The neutral component $H^0$ is the only component that can acquire a real vacuum expectation value without breaking electric charge; a vacuum expectation value in $H^+$ would break $\mathrm{U}(1)_{\mathrm{em}}$ and give the photon a mass. The choice $v\ne0$ in the neutral direction therefore defines the residual symmetry.

The hypercharge assignment is an input of this category. In the parent Standard Model it is selected together with the chiral fermion representations by anomaly cancellation and by the known electric charges of the matter fields. Here there are no chiral spin-half fields, so the anomaly sums vanish identically and do not constrain $Y_{\mathrm{hch}}$. The normalisation $Y_{\mathrm{hch}}=\tfrac12$ is nevertheless the one that gives the observed quark and lepton charges in the parent and gives integer charges to the scalar components through $Q=T_3+Y$; changing it would change the photon coupling and the relation between $e$, $g$ and $g_{\mathrm Y}$. In the category it is part of the definition of the particular case.

## Curvatures, Signs and the Free Limit

The sign conventions in $D_\mu$ and $F^a_{\mu\nu}$ are tied together. With $D_\mu=\partial_\mu+ig\tau_aW^a_\mu+ig_{\mathrm Y}YB_\mu$, one finds

$$
[D_\mu,D_\nu]H=ig\tau_aF^a_{\mu\nu}H+ig_{\mathrm Y}Y B_{\mu\nu}H,
$$

so the curvature defined above is the one that appears in the commutator. Under $g\to0$ and $g_{\mathrm Y}\to0$, the four connections become four independent abelian Maxwell fields; the covariant derivative becomes the ordinary derivative, the curvature becomes the abelian field strength, and the scalar kinetic term becomes the free kinetic term of four real massless scalars. The gauge symmetry is then absent, and the four connections have no self-interaction. At nonzero couplings the non-abelian curvature produces the two triple and four quartic gauge vertices; the abelian curvature produces no self-vertex. The gauge boson part of the action is therefore the standard Yang–Mills action for $\mathrm{SU}(2)_L$ plus Maxwell for $\mathrm{U}(1)_Y$.

The scalar kinetic term contains the interactions between the connections and the doublet. Writing $H=(\phi_1+i\phi_2,\phi_3+i\phi_4)^T/\sqrt2$ and expanding $(D_\mu H)^\dagger D^\mu H$ gives quadratic terms in the connections multiplied by $\phi_i\phi_j$ and linear terms in $W^a_\mu$ multiplied by $\phi_i\partial^\mu\phi_j$. The latter are the Goldstone–vector mixing terms that vanish in unitary gauge after the Goldstone fields are eaten; the former become the vector mass matrix after $\phi_3=v$. No independent gauge-scalar coupling appears, because the entire interaction is generated by the covariant derivative.

## The Broken Basis and the Residual Group

After the neutral component acquires $v$, the mass matrix for the neutral connections is

$$
\mathcal M_{\mathrm N}^2=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -g g_{\mathrm Y}\\
-g g_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix}
$$

in the $(W^3,B)$ basis. It has eigenvalues $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$. The massless eigenvector is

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

The charged combinations $W^\pm_\mu=(W^1_\mu\mp iW^2_\mu)/\sqrt2$ have mass $M_W=gv/2$. The surviving gauge transformation is generated by $Q=T_3+Y$; its coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W.
$$

The relation $M_W=M_Z\cos\theta_W$ follows from the two eigenvalues and defines the custodial parameter $\rho=M_W^2/(M_Z^2\cos^2\theta_W)=1$ at tree level. There is no independent mixing angle beyond $\theta_W$; it is fixed by the ratio of the two gauge couplings and runs only through their running.

## Quantum Consistency Without Colour or Spin-Half Fields

The gauge-fixing and ghost sector of the bosonic model has one ghost pair for each of the four connections in a covariant gauge, plus the standard Nielsen–Kallosh ghost if one chooses; these are unphysical anticommuting fields, not spin-half matter. They are required for the Slavnov–Taylor identity and for unitarity of the gauge-fixed amplitude, and they cancel the unphysical longitudinal and timelike polarisations. There are no matter ghosts and no colour ghosts.

The perturbative gauge anomaly is absent because there are no chiral spin-half fields. The Wess–Zumino consistency condition forces any gauge anomaly to be a local dimension-four polynomial in the curvatures, and the only possible terms are the three listed in the article on the gauge identity; each coefficient is a sum over chiral fermions. With no chiral fermions all coefficients vanish. The global $\mathrm{SU}(2)_L$ anomaly is also absent in the sense that $\pi_4(\mathrm{SU}(2))=Z_2$ does not lead to a perturbative anomaly; the bosonic theory is consistent as a gauge theory. The topological structure $\pi_3(\mathrm{SU}(2))=Z$ remains and gives the sphaleron and winding-number sectors, but it does not produce a gauge anomaly without fermions.

The category has no $\mathrm{SU}(3)_c$ factor: there are no colour generators, no colour-indexed connection, no colour curvature and no colour ghost. The only non-abelian structure is $\mathrm{SU}(2)_L$, with its three generators and its adjoint connection. The absence of colour also means there is no strong CP angle and no colour contribution to any beta function or thermal potential. These are not extra assumptions; they follow from the stated field content and gauge group, and they distinguish the model sharply from the parent Standard Model and from QCD.
""",

"the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential": r"""
## Deriving Each Row of the Census

The census rule can be derived directly from the symmetric density. The gauge part has two invariants, $-\tfrac14F^a_{\mu\nu}F^{a\mu\nu}$ and $-\tfrac14B_{\mu\nu}B^{\mu\nu}$. After the neutral rotation

$$
\begin{pmatrix}Z_\mu\\ A_\mu\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W^3_\mu\\ B_\mu\end{pmatrix},
\qquad
W^\pm_\mu=\frac{W^1_\mu\mp iW^2_\mu}{\sqrt2},
$$

the quadratic gauge action becomes

$$
-\frac12 W^+_{\mu\nu}W^{-\mu\nu}
-\frac14 Z_{\mu\nu}Z^{\mu\nu}
-\frac14 F_{\mu\nu}F^{\mu\nu}.
$$

The charged pair contributes one complex curvature term because $W^-_{\mu\nu}$ is the complex conjugate of $W^+_{\mu\nu}$; the neutral sector contributes two real terms, one for the massive $Z$ and one for the massless photon. This gives the count three curvature terms for four connections. The rotation is orthogonal, so it does not change the number of physical fields; it only reorganises the two neutral connections into a mass eigenbasis.

The scalar kinetic term in the symmetric basis is $(D_\mu H)^\dagger D^\mu H$. Inserting $H=(0,(v+h)/\sqrt2)^T$ and the neutral rotation gives

$$
(D_\mu H)^\dagger D^\mu H
=\frac12(\partial_\mu h)^2
+M_W^2 W^+_\mu W^{-\mu}
+\frac12M_Z^2 Z_\mu Z^\mu
+\frac{m_h^2}{2v}h\,W^+_\mu W^{-\mu}
+\frac{m_h^2}{2v}h^2 W^+_\mu W^{-\mu}
+\frac{m_h^2}{4v^2}h^2 Z_\mu Z^\mu
+\cdots,
$$

where the displayed $hZZ$ coefficient follows from the $M_Z^2$ term; in the convention where $m_h^2=2\lambda v^2$ the coefficients can be written in terms of $M_W,M_Z,v$ as $2M_W^2 h/v$ and $M_Z^2 h/v$, etc. The potential

$$
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2
$$

with $H^\dagger H=(v+h)^2/2$ becomes

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4
$$

up to the constant vacuum energy. The linear term vanishes by the minimum condition $\mu^2=\lambda v^2$. This expansion supplies the two scalar mass/kinetic rows, the four Higgs–vector rows and the two Higgs self rows.

The two vector masses are not independent operators in the symmetric basis; they are rows of the broken-basis display obtained from the scalar kinetic term evaluated at $h=0$. Counting them separately is a bookkeeping choice: they are kept as rows because they are the quadratic terms that define the masses $M_W$ and $M_Z$, and because their coefficients are fixed by $g,g_{\mathrm Y},v$. The photon remains massless, and the same requirement, the neutral vacuum being annihilated by $Q$, makes its mass term vanish identically.

## Counting Pieces, Rows and Vertices

The eleven pieces in the broken list are:

- three curvature terms: $W^\pm$, $Z$ and $A$;
- one scalar kinetic term $\tfrac12(\partial h)^2$;
- one scalar mass term $-\tfrac12m_h^2h^2$;
- four Higgs–vector interactions: $hW^+W^-$, $hZZ$, $h^2W^+W^-$, $h^2ZZ$;
- two Higgs self-interactions: $h^3$, $h^4$.

These account for all terms that are not simply quadratic vector mass terms. Adding the two vector mass rows $M_W^2W^+W^-$ and $\tfrac12M_Z^2Z^2$ gives thirteen rows. The difference between pieces and rows is therefore exactly two, the number of massive vector species. There is no row for the photon mass because it is zero; there is no row for a Goldstone mass because the Goldstones are eaten; there is no row for a fermion mass because there are no spin-half fields.

The vertices are counted separately from the pieces because the curvature terms are not single monomials in the broken basis: expanding $W^+_{\mu\nu}W^{-\mu\nu}$ produces derivative terms plus cubic and quartic interactions among the broken-basis vectors, and expanding $Z_{\mu\nu}Z^{\mu\nu}$ and $F_{\mu\nu}F^{\mu\nu}$ produces the photon and $Z$ self-interactions and mixed $AZW^+W^-$ terms. The six gauge self-structures are:

$$
\gamma W^+W^-,\quad ZW^+W^-,\quad W^+W^-W^+W^-,\quad W^+W^-AA,\quad W^+W^-ZZ,\quad W^+W^-AZ.
$$

They are not new pieces because their coefficients are fixed by the gauge couplings and the rotation angle; they are vertices inside the three curvature terms. Adding the six gauge structures to the eleven broken pieces gives $17$ vertices when the vector mass rows are not counted separately and the Higgs–vector and Higgs self terms are counted as pieces.

The parameter count is four: $(g,g_{\mathrm Y},v,m_h)$ or equivalently $(e,\theta_W,v,m_h)$. The two curvature terms fix the two gauge couplings; the scalar kinetic term fixes the normalisation of $v$; the potential fixes $m_h$ and $\lambda$ with $\lambda=m_h^2/(2v^2)$. The vector masses, the Higgs cubic and quartic and all Higgs–vector couplings are predictions of these four. This is why the row and vertex counts do not grow with new parameters: every displayed coefficient is a function of the four inputs.

## Why Two Bases Give Different Counts

The symmetric basis has two gauge kinetic invariants and one scalar kinetic term, while the broken basis has three curvature terms and separates the scalar kinetic term into a radial kinetic term plus mass and interaction terms. The difference is a change of variables in field space and a choice of how to display the quadratic terms. In the symmetric basis the scalar has four real components and the gauge connections are massless; in the broken basis one scalar component is the radial Higgs, three are eaten, and the gauge fields are mass eigenstates. The number of physical degrees of freedom is unchanged: $8$ vector polarisations plus $4$ scalars in the symmetric phase, and $11$ massive/ massless vector polarisations plus $1$ Higgs in the broken phase.

There is a second, more formal reason for the different gauge kinetic counts. In the symmetric basis, the four connections are the components of an $\mathrm{SU}(2)_L$ triplet and a $\mathrm{U}(1)_Y$ singlet, and the two invariant contractions are $F^aF^a$ and $B^2$. In the broken basis, the four connections are the real fields $W^+$, $W^-$, $Z$ and $A$; the complex combination $W^+W^-$ is one term, while $Z^2$ and $A^2$ are two real terms. The count of three is therefore a count of irreducible real representations after the rotation, not a claim that a new gauge invariant has appeared. If one kept the unbroken basis, the count of two invariants would be the natural one; if one uses the mass basis, the count of three curvature terms is the natural one. Both descriptions have the same action.

## Comparison with the Parent Standard Model Census

The parent Standard Model census has additional rows for the colour curvature, the gluon self-interactions, the quark and lepton kinetic terms, the Yukawa couplings, the fermion masses, the CKM and PMNS parameters and the theta angle. In the bosonic electroweak category all of those rows are deleted. The surviving rows are the four electroweak connections, the one scalar doublet and the potential; the only self-interactions are those inside the three broken-basis curvature terms; and the only interactions of the scalar are those generated by the covariant derivative and the potential. The count of eleven pieces, thirteen rows and seventeen vertices is therefore the parent counting restricted to the bosonic electroweak sector, with no new operator and no altered coefficient.

The comparison also clarifies why there is no separate row for a scalar cubic or quartic coupling: in the parent those couplings are likewise fixed by $m_h$ and $v$, not independent; the top Yukawa and the QCD theta angle add parameters to the parent but have no counterpart here. The four-parameter count is the minimal count compatible with the field content and renormalisability. The census rule is thus both a counting statement and a check on completeness: any additional term would either violate one of the retained symmetries, exceed dimension four, or require a deleted field or index.

## Consistency Checks

First, the sum $3+2+4+2=11$ reproduces all broken pieces. Second, adding the two vector masses gives $13$ rows. Third, the six gauge structures lie inside the three curvature terms, so adding them to the eleven pieces gives $17$ vertices. Fourth, the four parameters reproduce all masses and couplings through $M_W=gv/2$, $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$, $\lambda=m_h^2/(2v^2)$, and the expansion of the scalar kinetic term. Fifth, the symmetric basis has five operators (two curvatures, one kinetic, two potential) and the broken basis has eleven pieces; the increase is explained by the expansion of the scalar kinetic term and potential and by the choice of mass eigenbasis, not by new parameters. Sixth, no row carries a colour index, a spin-half field, a Yukawa coupling, a theta angle or a mixing matrix. These checks are independent and together fix the census.
"""
}

SIMP = {
"origin-of-the-model-the-bosonic-projection-the-deletion-of-the-spin-half-block-and-the-boundary-of-the-category": r"""
The deletion is blockwise and commutes: removing the colour sector and the spin-half sector in either order leaves the same four electroweak connections, one complex doublet and four parameters. The power-counting closure is exact because every retained operator has dimension four except the scalar mass operator, and no higher-dimension counterterm is required in a renormalisable theory. The three perturbative gauge-anomaly coefficients are empty sums over chiral spin-half species and therefore vanish identically; there is no hypercharge quantisation condition from an anomaly. The kappa theta term is a total derivative in the bosonic theory and is removed with the vacuum-angle block.

The broken-basis expansion has three curvature terms, one radial scalar kinetic term, one scalar mass, four Higgs–vector interactions, two Higgs self-interactions and two vector masses, giving eleven pieces or thirteen rows with the masses, and seventeen vertices including the six gauge self-structures. The vector masses $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ are derived, not independent. No bare vector mass is gauge invariant, no scalar cubic is hypercharge invariant, and no Yukawa, fermion mass, CKM or PMNS parameter can be built without spin-half fields. The sphaleron remains a bosonic saddle changing Chern–Simons number, but there is no baryon or lepton current in the model, so no baryon-number or lepton-number violation is claimed. The Standard Model parent is unchanged and retains its complete Lagrangian, gluon, fermion, Yukawa and theta blocks.
""",
"the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list": r"""
The five operators are linearly independent modulo total derivatives and equations of motion. Gauge invariance forces every derivative of a connection into a curvature, so the only pure-gauge dimension-four invariants are the two curvature squares; a mixed $F^aB$ contraction is not an $\mathrm{SU}(2)_L$ singlet, and $F\widetilde F$ is a total derivative excluded with the theta angle. Hypercharge invariance forces every scalar potential term to contain equal numbers of $H$ and $H^\dagger$; with one doublet the only invariants are $H^\dagger H$ and $(H^\dagger H)^2$. The covariant derivative inserts both gauge connections into the scalar kinetic term and thereby generates all gauge-scalar couplings, the vector masses and the Higgs–vector interactions without independent parameters.

In components the field content is four real vector connections, sixteen components before gauge fixing, and one complex doublet with four real components. The electric charge is $Q=T_3+Y$, so $H^+$ has charge $+1$ and $H^0$ has charge $0$. The parameter count is four after trading $(\mu^2,\lambda)$ for $(v,m_h)$ through $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. There is no dimension-three invariant, no odd power of $H$, no bare vector mass and no gauge-invariant scalar cubic. Dimension-five and higher terms are outside the renormalisable cut. In the parent Standard Model the additional rows are the colour curvature, the fermion kinetic terms with colour multiplicity on quarks, the Yukawa matrices and the theta term; deleting them leaves exactly this five-operator list, with no surviving coefficient changed.
""",
"the-symmetry-group-su-2-l-x-u-1-y-of-the-bosonic-electroweak-model-gauge-fields-and-one-scalar-doublet": r"""
The gauge algebra has four real generators, three $\mathrm{SU}(2)_L$ generators $\tau_a=\sigma_a/2$ with $[\tau_a,\tau_b]=i\epsilon_{abc}\tau_c$ and one commuting hypercharge generator $Y$. With $D_\mu=\partial_\mu+ig\tau_aW^a_\mu+ig_{\mathrm Y}YB_\mu$ the curvature tensors are $F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu$ and $B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu$, and the commutator $[D_\mu,D_\nu]H=ig\tau_aF^a_{\mu\nu}H+ig_{\mathrm Y}YB_{\mu\nu}H$ fixes the sign conventions. The doublet $H=(H^+,H^0)^T$ has hypercharge $1/2$, so $Q=T_3+Y$ gives charges $+1$ and $0$. The neutral component is the only component that can acquire a vacuum expectation value without breaking electromagnetism.

The neutral mass matrix in the $(W^3,B)$ basis is $\frac{v^2}{4}\begin{pmatrix}g^2&-gg_{\mathrm Y}\\-gg_{\mathrm Y}&g_{\mathrm Y}^2\end{pmatrix}$ with eigenvalues $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$. The massless eigenstate is the photon $A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu$ and the massive eigenstate is $Z_\mu=\cos\theta_W W^3_\mu-\sin\theta_W B_\mu$, with $\sin\theta_W=g_{\mathrm Y}/\sqrt{g^2+g_{\mathrm Y}^2}$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The charged combinations $W^\pm$ have mass $M_W=gv/2$, and $M_Z=M_W/\cos\theta_W$, so $\rho=1$ at tree level. The perturbative gauge anomaly vanishes identically because there are no chiral spin-half fields; the surviving residual symmetry is $\mathrm{U}(1)_{\mathrm{em}}$. There is no colour factor and no spin-half representation in the group or in the field list.
""",
"the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential": r"""
The symmetric basis has two gauge kinetic invariants and one scalar kinetic term; after the neutral rotation the same gauge action is three curvature terms for the four connections because $W^+$ and $W^-$ form one complex term while $Z$ and the photon are two real terms. The scalar kinetic term expands to the radial kinetic term, the two vector masses, four Higgs–vector interactions and the two Higgs self-couplings, and the potential expands to the scalar mass and the cubic and quartic self-interactions with the linear term removed by the tadpole condition. The eleven pieces are $3+1+1+4+2$; adding the two vector mass rows gives thirteen; the six gauge self-structures inside the three curvatures give seventeen vertices. The four parameters are $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$; all masses and couplings follow from them through $M_W=gv/2$, $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ and $\lambda=m_h^2/(2v^2)$. The difference between symmetric and broken counts is the expansion of the scalar kinetic term and the choice of mass eigenbasis, not new fields or parameters. There is no row for colour, spin-half fields, Yukawa couplings, theta angle, fermion masses or mixing parameters, and the photon mass is identically zero.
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
print("batch1 done")
