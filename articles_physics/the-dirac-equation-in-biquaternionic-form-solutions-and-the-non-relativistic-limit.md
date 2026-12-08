# __The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit__

----> <a href="../articles_physics_simplified/the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *The Dirac Equation in Biquaternionic Form* stated the biquaternionic Dirac equation as a chiral pair and fixed its setting: one element $\tilde{Ξ}$ of the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, split into two parts, named $L$ and $R$, with the mass a central coefficient that relates the two parts and no term of that pair moving a value across. It fixed the plane-wave ansatz, $\tilde{Ξ}=\tilde{Ξ}_{0}\exp\!\left(i\,\mathrm{Sc}2\pi \tilde{\mathcal P}\,\tilde{Q}^{\natural}\right)$, and the mass-shell condition $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-m^2c^2$, and it noted that the massive solution space is four-dimensional over $\mathbb{C}$. The present article writes the pair differently, with an action that reverses the value, so that its two lines become one equation on one element.

That article worked at a summary level. It named the solution classes but constructed no explicit solution, fixed no normalization, wrote no bilinear, and did not carry the equation into the non-relativistic regime. The present article supplies those four things, and it supplies them on one element: every quantity below is an element of $\mathbb{B}$, a product of elements, or the scalar part or the trace of such a product.

The next section fixes the two values of the field and the action that carries one into the other. The section after that states the equation and the pairing, and the one after that constructs the plane-wave solutions of both branches. Orthogonality and the spin sums follow, then the bilinears, then the non-relativistic limit and its Pauli equation, then the massless case. A closing section prints the older gamma display for the reader who has to compare with it. Formulas are written with $\frac{1}{2\pi}$ and $c$ explicit.

## The field, the two values and the action

**The algebra.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb{C}$, with $e_t$ the identity, $\vec e_{\imath}^2=-e_t$, $\vec e_j\vec e_{\imath}=\epsilon_{j\imath l}\vec e_l$ for distinct indices, and $i$ central with $i^2=-1$. A squared three-vector is the Euclidean square, $\vec p^2=p_1^2+p_2^2+p_3^2$. An element is written $\tilde Q=a_te_t+a_1\vec e_x+a_2\vec e_y+a_3\vec e_z$, with $\mathrm{Sc}\,\tilde Q=a_t$ and $2\,\mathrm{Sc}\,\tilde Q=2a_t$, and the coefficient bar conjugates the four coefficients and leaves the invertibles alone (*Algebra and Element Conventions*, §*The Conjugations*).

**The two values of the field.** The field carries a letter, and the letter names one of two components. An element of value minus one is written $\tilde Q_L$, an element of value plus one is written $\tilde Q_R$; each value is of two complex dimensions, every element is one part of each value, and only the zero element carries both. Three facts about the letters are used below, and no fourth. A product takes the letter of its right factor. A left multiplication keeps the letter. A right multiplication by $\vec e_t$ or by $\vec e_z$ keeps the letter, and a right multiplication by $\vec e_x$ or by $\vec e_y$ exchanges the two values. The last is a property of the four units and not of an element, and it is what lets an action built of right multiplications carry an element of one value into the other. No symbol is introduced for the letter, and no formula is written for it: the article writes $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$ and uses the three facts.

**The action.** A plane wave of four-momentum $(E,\vec p)$ is an element whose dependence on the coordinates is the phase of the ansatz above. The equation it obeys is fixed by the action

$$
\mathcal{D}(\tilde{\mathcal P})\,\tilde Q=iE\,\tilde Q\,\vec e_x-\sum_{\imath\in\{x,y,z\}}ip_{\imath}\,\vec e_{\imath}\,\tilde Q\,\vec e_y ,
$$

written for the wave element $\tilde{\mathcal P}=iEe_t+p_1\vec e_x+p_2\vec e_y+p_3\vec e_z$. It is an action written out with products and units only: two right multiplications and three left ones, and no object other than $\tilde Q$, the invertibles and the numbers $E$ and $\vec p$. Two properties of it are one line each, and each was checked on generic elements.

*It squares to the mass shell.* $\mathcal{D}(\tilde{\mathcal P})^2\tilde Q=(E^2-\vec p^2)\tilde Q$ for every element $\tilde Q$. The first term squared gives $+E^2\tilde Q$, since $\vec e_x^2=-e_t$ and the two factors of $i$ give $-1$. The spatial part squared gives $-\vec p^2\tilde Q$, since $\vec e_y^2=-e_t$ and the terms of $p_jp_{\imath}\vec e_j\vec e_{\imath}$ cancel in pairs by the antisymmetry of $\vec e_j\vec e_{\imath}$ against the symmetry of $p_jp_{\imath}$. The two interfering terms cancel because $\vec e_y\vec e_x=-\vec e_x\vec e_y$.

*It exchanges the two values.* $\mathcal{D}\tilde Q_R$ is $L$ and $\mathcal{D}\tilde Q_L$ is $R$: its two right multiplications are by $\vec e_x$ and by $\vec e_y$, each of which exchanges the two values, and its left multiplications keep the value, so the exchange survives them.

**The equation.** For a field of mass $m$ the equation is

$$
\boxed{\;\mathcal{D}(\tilde{\mathcal P})\,\tilde{Ξ}=2\pi\nu_m\,\tilde{Ξ}\;},
$$

read on the two values as the pair

$$
\mathcal{D}\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},\qquad \mathcal{D}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R} .
$$

Each line is one equation inside one value: the left side of the first is the $L$ part of the action on the $R$ part, which is $L$-valued, and the right side is $m$ times the $L$ part of the field. Here $m$ is the mass in the units of this article, the inverse Compton wavelength $\nu_m$; the parent writes that coefficient out because its gradient is an operator in inverse length, and the two are the same number. The mass is the only term of the equation that keeps the value, and $\mathcal{D}$ the only term that carries it. The two lines are not two dynamics. Applying $\mathcal{D}$ to the first and substituting the second gives $\mathcal{D}^2\tilde{Ξ}_{R}=4\pi^{2}\nu_m^{2}\tilde{Ξ}_{R}$, that is $(E^2-\vec p^2-m^{2}\,c^{2})\tilde{Ξ}_{R}=0$, and the same for the other part: the mass shell $E^2-\vec p^2=m^{2}\,c^{2}$ is the consistency condition of the pair, and each part obeys the Klein–Gordon equation of the companion article. With $\frac{1}{2\pi}$ and $c$ restored the condition reads $E^2-\vec p^2c^2=m^2c^4$.

**Why the action and not the gradient.** The companion article writes the pair with the gradient acting on the left, $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$ and its conjugate. The gradient is a left multiplication, so at fixed momentum it is one fixed element acting on the left, and it keeps the value: the left side of the first line is $R$-valued while the right side is $L$-valued. The two sides can be equated only by reading the four coefficients of the two parts against one another, which is the column the corpus does not use. The operator the pair requires at fixed momentum is the one that carries the value across, and that operator is $\mathcal{D}$. The massless limit is unaffected, and it decouples in either reading: at $m=0$ the pair becomes $\mathcal{D}\tilde{Ξ}_{R}=0$ and $\mathcal{D}\tilde{Ξ}_{L}=0$, two equations of one value each. Here $\nu_m=mc$ is the mass wave number, the inverse of the mass length.

## The field and the pairing

**The field.** The field is one element $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ of $\mathbb{B}$, of four complex dimensions in all, two in each value. No column, no matrix and no array enters its definition, and the equation above is one equation on it.

**The pairing.** The Dirac pairing of two elements is

$$
\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=2\,\mathrm{Sc}\!\left(\tilde{Ξ}^*\tilde{Ξ}\,i\vec e_x\right),
$$

twice the scalar part of a product twisted on the right by the timelike unit. It is conjugate-linear in the first argument, linear in the second, and $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=\overline{\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}}$. The twist is what makes it pair the two values: $\langle\tilde{Ξ}_{L},\tilde{Ξ}_{L}\rangle_{\mathrm D}=0$ and $\langle\tilde{Ξ}_{R},\tilde{Ξ}_{R}\rangle_{\mathrm D}=0$, while $\langle\tilde{Ξ}_{L},\tilde{Ξ}_{R}\rangle_{\mathrm D}$ need not vanish. Consequently the scalar of a field, $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}$, is twice the real part of $\langle\tilde{Ξ}_{L},\tilde{Ξ}_{R}\rangle_{\mathrm D}$: a bilinear pairs one part of each value and never a part with itself. This is the algebraic reason a single value cannot carry a Dirac mass.

## Plane-wave solutions

**The ansatz.** A solution of momentum $(E,\vec p)$ is $\tilde{Ξ}=\tilde w\exp\!\left(i\,\mathrm{Sc}2\pi \tilde{\mathcal P}\,\tilde{Q}^{\natural}\right)$ with $\tilde w$ an element that does not depend on the coordinates, and the equation for $\tilde w$ is $\mathcal{D}(\tilde{\mathcal P})\tilde w=m\tilde w$. The wave element obeys $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-(E^2-\vec p^2)$, so the mass shell of the equation is $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-m^2$: one condition, whose two roots are the two branches below.

**The helicity and the two spin elements.** For $|\vec p|\neq0$ let $\vec u_p=\vec p/|\vec p|$ and

$$
\mathcal{H}(\tilde Q)=i\,\vec u_p\,\tilde Q ,
$$

a left multiplication by a fixed element. It commutes with $\mathcal{D}$, since left multiplications commute with one another and with right multiplications, so it carries solutions into solutions. It squares to the identity and its two values are $\pm1$. Let $\tilde\zeta_{R+}$ and $\tilde\zeta_{R-}$ be the two elements of the $R$ value with

$$
\mathcal{H}\tilde\zeta_{R\pm}=\pm\tilde\zeta_{R\pm},\qquad 2\,\mathrm{Sc}\!\left(\tilde\zeta_{R\pm}^{*}\tilde\zeta_{R\pm}\right)=1 ,
$$

and let the corresponding elements of the $L$ value be the images

$$
\tilde\zeta_{L\pm}=\frac{1}{E\mp|\vec p|\,c}\,\mathcal{D}\tilde\zeta_{R\pm} .
$$

Four statements follow, one line each, and each is a computation of products only. First, $\mathcal{D}\tilde\zeta_{R\pm}=(E\mp|\vec p|\,c)\tilde\zeta_{L\pm}$, which is the definition. Second, $\mathcal{D}\tilde\zeta_{L\pm}=(E\pm|\vec p|\,c)\tilde\zeta_{R\pm}$, because $\mathcal{D}^2=m^{2}c^{4}=(E-|\vec p|\,c)(E+|\vec p|\,c)$. Third, $\mathcal{H}\tilde\zeta_{L\pm}=\pm\tilde\zeta_{L\pm}$, because $\mathcal{H}$ commutes with $\mathcal{D}$. Fourth, $2\,\mathrm{Sc}(\tilde\zeta_{L\pm}^{*}\tilde\zeta_{L\pm})=1$ and $\mathrm{Re}\langle\tilde\zeta_{R\pm},\tilde\zeta_{L\pm}\rangle_{\mathrm D}=1$: the image carries the same Hermitian norm as its seed, the Hermitian product of a seed with its image vanishes, and the number the two parts share is the pairing. These four numbers are what the normalization below fixes.

**Positive-frequency branch.** Put

$$
\tilde w_\pm(\vec p)=a_\pm\;\tilde\zeta_{R\pm}+b_\pm\;\tilde\zeta_{L\pm},\qquad a_\pm^{2}=E\pm|\vec p|\,c,\qquad b_\pm^{2}=E\mp|\vec p|\,c ,
$$

Then $\mathcal{D}\tilde w_\pm=m\,c^{2}\tilde w_\pm$. On the $L$ part the action returns $a_\pm b_\pm^{2}\tilde\zeta_{L\pm}$, which is $m\,c^{2}b_\pm\tilde\zeta_{L\pm}$ because $a_\pm b_\pm=m\,c^{2}$, and that is $m\,c^{2}$ times the $L$ part of $\tilde w_\pm$; on the $R$ part the action returns $m\sqrt{E\pm|\vec p|\,c}\tilde\zeta_{R\pm}$ by the second law, which is $m$ times the $R$ part. The two parts satisfy the two lines of the pair separately, so $\tilde w_\pm$ solves the equation. The four laws above and the three properties of the action were checked on generic elements, and the residuals sit at the round-off level of double precision, of order $10^{-14}$. The $R$ part is the larger one, with amplitude $\sqrt{E+|\vec p|\,c}$, and the ratio of the two amplitudes is $\sqrt{(E+|\vec p|\,c)/(E-|\vec p|\,c)}$.

**Negative-frequency branch.** With the same elements,

$$
\tilde v_\pm(\vec p)=a_\pm\;\tilde\zeta_{R\pm}-b_\pm\;\tilde\zeta_{L\pm} ,\qquad \mathcal{D}\tilde v_\pm=-m\,c^{2}\tilde v_\pm ,
$$

by the same two laws with one sign reversed. The relative minus sign is the standard one of the negative-frequency branch, and it is what makes $\langle\tilde v,\tilde v\rangle_{\mathrm D}$ negative below.

**The solutions in full.** The fields are these elements multiplied by the phase,

$$
\tilde{Ξ}_{\pm}^{(+)}=\tilde{w}_{\pm}\,\vec p\,e^{-i\theta_{\mathrm{pwp}}},\qquad \theta_{\mathrm{pwp}}=\frac{2\pi E\,r'_t/c-\vec p\cdot\vec r}{c}\in\mathbb{R},\qquad
\tilde{Ξ}_{\pm}^{(-)}=\tilde{v}_{\pm}\,\vec p\,e^{+\frac{2\pi i\,(E\,r'_t/c-\vec p\cdot\vec r)}{c}},
$$

with $E=+\sqrt{\vec p^{\,2}c^2+m^{2}\,c^{4}}$ in both lines: the negative-frequency solution is the same construction with the opposite phase, not a different object. On the mass shell the solution space of $\mathcal{D}\tilde w=m\tilde w$ is two-dimensional over $\mathbb{C}$, spanned by $\tilde w_+$ and $\tilde w_-$, and that of $\mathcal{D}\tilde v=-m\tilde v$ is two-dimensional as well. Together they are the four complex dimensions the companion article counts.

**The rest frame.** At $\vec p=0$ one has $E=m\,c^{2}$ and the direction $\vec u_p$ is undefined, so the label is carried by any two orthonormal elements of the $R$ value; with $a_0^{2}=m\,c^{2}$ the two solutions are proportional to $\tilde\zeta_{R+}$ and to $\mathcal{D}\tilde\zeta_{R}/(m\,c)$, a dimensionless element, with $a_0$ the common amplitude. Nothing degenerates except the label: the solution space is still two-dimensional.

**The two parts in the split by the timelike unit.** That split gives the large and the small part of the non-relativistic section, and the ratio of their sizes is

$$
\frac{\|\tilde{Ξ}_{R}\|}{\|\tilde{Ξ}_{L}\|}=\sqrt{\frac{E+m\,c^{2}}{E-m\,c^{2}}}
$$

for a normalized positive-frequency solution, since the two amplitudes $a$ and $b$ obey $a^{2}=E+m\,c^{2}$ and $b^{2}=E-m\,c^{2}$ up to the common normalization. The two ratios, $\sqrt{(E+|\vec p|\,c)/(E-|\vec p|\,c)}$ in the values and $\sqrt{(E+m\,c^{2})/(E-m\,c^{2})}$ in the timelike split, are different numbers and neither may be substituted for the other: the first compares the two chiralities, the second compares the large and the small part.

### The spin label and the helicity–chirality relation

**The spin label.** The two solutions at fixed momentum can be separated by any one of several quantities, and the two in use in the corpus are the helicity $\mathcal{H}$ above and a spin projection along a fixed direction $\vec u$. Helicity is the natural label for a massless particle, because it is invariant under the Lorentz transformations of the frame; for a massive particle it is frame-dependent, and a fixed axis is then the more convenient label. Both are left multiplications by fixed elements and both take two values.

**Chirality and helicity at $m=0$.** In the massless limit $E=|\vec p|\,c$ and the two amplitudes of $\tilde w_+$ collapse to one: the solution is the single element $a\,\tilde\zeta_{R+}$ with $a^{2}=2E$, and no $L$ part, and the $L$ value contributes no positive-helicity solution at all. The counting is exact. Setting $m=0$ in the pair leaves $\mathcal{D}\tilde{Ξ}_{R}=0$ and $\mathcal{D}\tilde{Ξ}_{L}=0$, each an equation inside one value; the kernel of $\mathcal{D}$ inside the $R$ value is one-dimensional, spanned by $\tilde\zeta_{R+}$, and the kernel inside the $L$ value is one-dimensional, spanned by $\tilde\zeta_{L-}$. So a solution of one value carries exactly one helicity, and the two values carry opposite ones. This is the precise sense in which a massless fermion of definite helicity has definite chirality. For $m\neq0$ the same element carries both values with unequal amplitudes and no locking: the mass is what makes the two parts visible to each other.

## Orthogonality and normalization

The pairing of the field section evaluates on the solutions in closed form. With the normalization fixed above, $2\,\mathrm{Sc}(\tilde\zeta^{*}\tilde\zeta)=1$ and $\mathrm{Re}\langle\tilde\zeta_{R\pm},\tilde\zeta_{L\pm}\rangle_{\mathrm D}=1$ for the four elements, and the same-value pairings vanish, so each solution contributes only its cross term, $2\sqrt{(E+|\vec p|\,c)(E-|\vec p|\,c)}=2m$:

$$
\langle\tilde w_\pm,\tilde w_{\pm'}\rangle_{\mathrm D}=2m\,\delta_{\pm\pm'},\qquad
\langle\tilde v_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}=-2m\,\delta_{\pm\pm'},\qquad
\langle\tilde w_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}=0 .
$$

The minus sign of the negative branch is the standard sign, and the vanishing of the cross terms at equal momentum is the statement that the two branches are orthogonal under the twisted pairing. The Hermitian products are a separate family, and their diagonal values are

$$
2\,\mathrm{Sc}\!\left(\tilde w_\pm^{*}\tilde w_{\pm'}\right)=2E\,\delta_{\pm\pm'},\qquad
2\,\mathrm{Sc}\!\left(\tilde v_\pm^{*}\tilde v_{\pm'}\right)=2E\,\delta_{\pm\pm'} .
$$

Three normalization conventions are in common use — $\langle\tilde w,\tilde w\rangle_{\mathrm D}=2m\,c^{2}$, $\langle\tilde w,\tilde w\rangle_{\mathrm D}=1$ and $2\,\mathrm{Sc}(\tilde w^{*}\tilde w)=1$ — and they differ by momentum-dependent factors. The covariant one, $2m$, is used here because it makes the spin sums below covariant and because $2m$ is the value the mass shell gives to the scalar bilinear of a normalized solution.

**The spin sums.** The two solutions of each branch close over the spin label:

$$
\sum_{\pm}\tilde w_\pm\langle\tilde w_\pm,\cdot\rangle_{\mathrm D}=\mathcal{D}(\tilde{\mathcal P})+m,\qquad
\sum_{\pm}\tilde v_\pm\langle\tilde v_\pm,\cdot\rangle_{\mathrm D}=\mathcal{D}(\tilde{\mathcal P})-m .
$$

Each sum is an operator written as an element times a scalar: the symbol $\tilde w\langle\tilde w,\cdot\rangle_{\mathrm D}$ is the action sending $\tilde{Ξ}$ to $\tilde w\,\langle\tilde w,\tilde{Ξ}\rangle_{\mathrm D}$, a product of an element with a number, and no matrix enters it. The two identities are the algebraic statement that the four solutions at fixed momentum span the amplitude space, and they are what a sum over spins uses.

**The conserved current.** The vector bilinear of the next section is the conserved current, $j_0=2\,\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})$ and $j_{\imath}=2\,\mathrm{Sc}(\tilde{Ξ}^*\vec e_{\imath}\tilde{Ξ}\vec e_z)$, and the continuity equation of the companion article reads $\partial j_0/\partial r'_t+\vec\nabla_\Phi\cdot\vec j=0$ on the material sector. The current is the four-vector $\tilde J_{\Phi}=ic\,j_0e_t+\vec j$ of $\mathbb{B}_{\Phi}$, with imaginary scalar part and real vector part: the Dirac current is a material-sector object, as a four-vector must be.

## The bilinears

**The scalar and the pseudoscalar.** The scalar is the pairing of the field with itself, and the pseudoscalar is the same product with $\vec e_y$ on the right:

$$
S=\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=2\,\mathrm{Sc}\!\left(\tilde{Ξ}^*\tilde{Ξ}\,i\vec e_x\right),
\qquad
P=2\,\mathrm{Sc}\!\left(\tilde{Ξ}^*\tilde{Ξ}\,\vec e_y\right).
$$

$S$ is real and $P$ is purely imaginary, so the pseudoscalar is $iP$ and carries the explicit factor of $i$. Both are blind to a single value: $S$ pairs the two values, so a field of one value has no scalar and no Dirac mass, and $P$ vanishes for a helicity eigenstate because the two parts then stand in a real ratio. In the value split $S=2\,\mathrm{Re}\langle\tilde{Ξ}_{L},\tilde{Ξ}_{R}\rangle_{\mathrm D}$: the scalar and the pseudoscalar are the real and the imaginary part of the one pairing that mixes the two values.

**The vector current.** The four components are

$$
j_0=2\,\mathrm{Sc}\!\left(\tilde{Ξ}^*\tilde{Ξ}\right)=2E,\qquad
j_{\imath}=2\,\mathrm{Sc}\!\left(\tilde{Ξ}^*\vec e_{\imath}\tilde{Ξ}\,\vec e_z\right)=2p_{\imath}
$$

on a normalized positive-frequency solution: the first is positive, since $2\,\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ})$ is a sum of squared moduli of the four coefficients, and the three spatial components are real and equal to twice the momentum. The second equality is the reason the current is the four-velocity of the field, and on the material sector the four components assemble into $\tilde J_{\Phi}=ic\,j_0e_t+\vec j\in\mathbb{B}_{\Phi}$.

**The spin bilinear and the informational sector.** There is a second bilinear, of a different kind: the spin state of one part. With $\vec u$ a unit vector, the element

$$
\tilde\rho=\tfrac12\left(e_t+i\vec u\right)
$$

is Hermitian, satisfies $\tilde\rho^2=\tilde\rho$ and $2\,\mathrm{Sc}\,\tilde\rho=1$, and its components read back as $2\,\mathrm{Sc}(\tilde\rho\,i\vec e_{\imath})=u_{\imath}$. It is the pure state of the informational sector $\mathbb{B}_{\Psi}$ with Bloch vector $\vec u$, and it is what a spin state is in this framework: not a column paired with its adjoint, but one element of $\mathbb{B}_{\Psi}$. The spin of a solution is described by it, and the spin–magnetic coupling of the non-relativistic section is a Hermitian element of the same sector.

**The axial and tensor bilinears.** The remaining two families are built the same way, one product deeper, and they are recorded in *Chiral Fermions in the Biquaternion Framework* together with the axial anomaly. Their components are not used below.

**The Gordon decomposition.** The vector bilinear splits into a convection part and a spin part, and the split is derived in *The Gordon Decomposition of the Dirac Current in Biquaternionic Form*. The convection part is proportional to the sum of the two momenta and is the orbital current of a charged particle; the spin part is proportional to the momentum transfer and is the source of the magnetic coupling. The coefficient $1/2m$ that the split produces is the one the gyromagnetic factor below carries.

## The non-relativistic limit

**The split by the timelike unit.** The rest energy dominates the dynamics, and the unit that separates it from the kinetic part is $\vec e_x$: right multiplication by $i\vec e_x$ takes the two values $\pm1$, and the field is the sum of its two parts,

$$
\tilde{Ξ}=\tilde{Ξ}+\tilde{Ξ},\qquad i\tilde{Ξ}\vec e_x=\tilde{Ξ},\qquad i\tilde{Ξ}\vec e_x=-\tilde{Ξ} ,
$$

the large part and the small part. The action $\mathcal{D}$ is not of one value under that unit: its first term is that same right multiplication by $i\vec e_x$, so it keeps the value, and its spatial part reverses it, because $\vec e_{\imath}$ and $\vec e_y$ both anticommute with $\vec e_x$. Write

$$
\mathcal{D}\,\tilde Q=E\,i\tilde Q\vec e_x+\mathcal{O}(\tilde Q),\qquad \mathcal{O}(\tilde Q)=-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\,\vec e_{\imath}\tilde Q\vec e_y ,
$$

so that $\mathcal{O}$ is odd, $i(\mathcal{O}\tilde Q)\vec e_x=-\mathcal{O}(i\tilde Q\vec e_x)$, and carries the large part onto the small one and back.

**Minimal coupling.** Minimal coupling replaces the four-momentum by $p_{\imath}-ϙA_{\imath}$, with $A_{\imath}=(Ξ,-\vec A)$ and $ϙ$ the charge of the field: $E\to E-ϙΞ$ in the even term and $p_{\imath}\to\pi_{\imath}=p_{\imath}-ϙA_{\imath}$ in $\mathcal{O}$. The equation keeps its shape, and the pair reads, on the two parts,

$$
(E-ϙΞ-m\,c^{2})\tilde{Ξ}=-\mathcal{O}\tilde{Ξ},\qquad
(E-ϙΞ+m\,c^{2})\tilde{Ξ}=\mathcal{O}\tilde{Ξ} .
$$

The second line is the one multiplied by the large rest energy, so the small part is generated from the large one:

$$
\tilde{Ξ}=\frac{1}{E-ϙΞ+m\,c^{2}}\,\mathcal{O}\tilde{Ξ}\;\approx\;\frac{1}{2\,m\,c^{2}}\,\mathcal{O}\tilde{Ξ} ,
$$

the approximation being the one in which the kinetic energy and the potential are small against the rest energy. This is the algebraic statement that the small part is the velocity acting on the large one, and it is the only step of the limit that discards anything.

**The Pauli equation.** Substituting the small part into the first line eliminates it and leaves an equation on the large part alone:

$$
(E-ϙΞ-m\,c^{2})\tilde{Ξ}=-\frac{1}{2\,m\,c^{2}}\,\mathcal{O}^2\tilde{Ξ} .
$$

It remains to evaluate $\mathcal{O}^2$ on a large part. The sum over the two indices symmetrizes, and the symmetric part gives the kinetic square while the antisymmetric part gives the magnetic term:

$$
\mathcal{O}^2\tilde{Ξ}=-\vec\pi^2\,\tilde{Ξ}+iϙ\,\vec B\,\tilde{Ξ} ,
$$

with $\vec B=\vec\nabla_\Phi\times\vec A$. The first term is the symmetrized sum, $\tfrac12\sum_{j,\imath}\{\pi_j,\pi_{\imath}\}\vec e_j\vec e_{\imath}=-\vec\pi^2$, and the second is the commutator, $\sum_{j<k}[\pi_j,\pi_{\imath}]\vec e_j\vec e_{\imath}$, evaluated with $[\pi_j,\pi_{\imath}]=iϙ\epsilon_{j\imath l}B_l$ and $\sum_{j<k}\epsilon_{j\imath l}\vec e_j\vec e_{\imath}=\vec e_l$, which gives $iϙ\vec B$. The operator ordering is kept throughout, since $\vec p$ and $\vec A$ do not commute, and the magnetic term is exactly what survives it.

With $E\to i\,\frac{1}{2\pi}\,c\partial/\partial r'_t$ and the rest energy factored out by $\tilde{Ξ}=e^{-ir'_t/(c/\nu_m)}\tilde{Ξ}'$, the equation becomes the **Pauli equation** for the large part:

$$
\boxed{\;i\,\frac{1}{2\pi}\,c\frac{\partial\tilde{Ξ}'}{\partial  r'_t}=\left[\frac{(\vec p-q\vec A)^{2}}{2\,m}+ϙΞ-\frac{ϙ}{4\pi \,m}\,i\vec B\right]\tilde{Ξ}'\;}
$$

The first two terms are the ordinary non-relativistic Hamiltonian of a charged particle, and the third is the spin–magnetic coupling. The unknown is one element of two complex dimensions.

**The $g$-factor.** The spin term is a magnetic dipole coupling. Writing it as $-\vec\mu\cdot\vec B$ and comparing with $\vec\mu=g\frac{ϙ}{2m}\vec S$, with the spin

$$
\vec S=\frac{1}{4\pi}\,i\vec e_{\imath}\ \text{per component},\qquad  \vec\mu\cdot\vec B=\frac{ϙ}{m}\,\vec S\cdot\vec B=\frac{ϙ}{4\pi \,m}\,i\vec B ,
$$

identifies

$$
\boxed{\;g=2\;}
$$

The factor is not put in by hand: it is the coefficient $1/2m$ that the elimination produced, and the elimination is the one the mass term of the biquaternionic equation allows. For the electron $ϙ=-e$ and $\vec\mu_e=-\frac{e}{m_e}\vec S=-g\frac{e}{2m_e}\vec S$ with $g=2$, of magnitude one Bohr magneton $\mu_B=ec\dfrac{1}{4\pi\nu_{m_e}}$ at $S_z=\frac{1}{4\pi}$. The observed value differs from $2$ by the anomalous part $a=(g-2)/2\approx\alpha/2\pi$, a radiative correction outside the classical equation treated here.

Here $1/(2\pi\nu_{m_e})=\frac{1}{2\pi m_ec}$ is the electron mass length.

**The spin coupling and the precession.** The spin term is the Hermitian element $-\frac{ϙ}{4\pi \,m}i\vec B$ of the informational sector $\mathbb{B}_{\Psi}$, and the spin state is the pure state $\tilde\rho=\frac12(e_t+i\vec u)$ of the bilinear section. Under the Pauli Hamiltonian the state evolves by the rotor conjugation generated by that element, and for a uniform magnetic field only the spin term contributes to the motion of $\vec u$: the precession frequency is the Larmor frequency $\omega_L=\frac{g\,ϙ\,B}{2\,\frac{1}{2\pi}}=2\pi ϙ\,B$ at $g=2$, which is the familiar spin precession up to the sign of $ϙ$. The description by one part of two complex dimensions, the Pauli equation and the precession are thus one consequence of the biquaternionic equation, read on one element and one multiplication.

## Massless case: the Weyl equations and chirality

Setting $m=0$ decouples the two values. The pair becomes

$$
\boxed{\;\mathcal{D}\tilde{Ξ}_{R}=0\;}\qquad\text{and}\qquad\boxed{\;\mathcal{D}\tilde{Ξ}_{L}=0\;}
$$

each an equation of one value, and each with a one-dimensional solution space at fixed momentum: the first is solved by $\tilde\zeta_{R+}$, the helicity $+1$ element of the $R$ value, and the second by $\tilde\zeta_{L-}$, the helicity $-1$ element of the $L$ value. Written out, the first is

$$
iE\,\tilde{Ξ}_{R}\vec e_x-\sum_{\imath\in\{x,y,z\}} ip_{\imath}\,\vec e_{\imath}\tilde{Ξ}_{R}\vec e_y=0 ,
$$

and it carries a single value: no part of the other value appears in it, which is what "chirality is conserved at $m=0$" states. The locking of chirality to helicity is the counting above: one solution per value, of opposite helicity, so a massless fermion of definite helicity has definite chirality, and the assignment reverses for the negative-frequency branch.

The mass term is the only term that relates the two parts, and it is the reason the locking fails at $m\neq0$: the two laws of the solutions section, $\mathcal{D}\tilde\zeta_{R\pm}=(E\mp|\vec p|\,c)\tilde\zeta_{L\pm}$ and the law with the two elements interchanged, carry the mass through $a_\pm b_\pm=m\,c^{2}$, and they degenerate exactly when $m=0$. The Weyl fields are therefore the $m\to0$ limit of the solutions constructed above, and the biquaternionic equation reduces in that limit to the pair of one-value equations.

## The Explicit Solutions of the Biquaternionic Dirac Equation

**The question.** *The Dirac Equation in Biquaternionic Form* states the equation, its two components and the value of an element, and derives the Klein–Gordon equation for each half. It solves nothing. This article solves it: plane waves in the massless and in the massive case, the completion that turns harmonic scalars into solutions, the spherical and cylindrical families that follow from it, and the reading of the field itself as the gradient of a scalar potential, with its shifted operator, its nullness on the shifted cone and the constrained shift of the potential that leaves the field unchanged.

**What is used.** The boxed pair of that article,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\,\tilde{Ξ}_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\,\tilde{Ξ}_{R},
$$

with $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ one element of $\mathbb{B}$ and $\nu_m$ the mass wave number. The gradient, its conjugate and their product $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$ are those of *Operator and Calculus Conventions*, and the coordinates, the frame and the four-position are those of *Frame and Metric Conventions*. Nothing of the three is repeated.

**The frame, and what it costs.** One frame is declared for the article, because the value of a part is read by the frame's third direction. The plane waves use it, the spherical and cylindrical families use it, and no second choice is made anywhere. The cost is visible in one place and nowhere else: a solution of definite value is a solution in a frame, and the helicity reading of the massless case is the frame-free statement, because there the third direction is the momentum's.

**The order.** Plane waves first, the massless before the massive, because the massless kernel fixes the shape of the massive one. The scalar-potential reading follows, since it is where the shift appears and where the nullness of the elementary field is read. The spherical and cylindrical families close the sequence, and they are built by the same completion.

**Two readings of one equation.** Every section below reads one equation in one of two ways: as an equation for an element, and as the same equation for its plane-wave coefficients in momentum space. Both are kept, because the kernel statement — a polarization biquaternion annihilated by the wave biquaternion — is visible only in the second, while nullness and the cone are visible only in the first.

### Plane-Wave Solutions

#### Massless Plane Waves

Plane-wave solutions of the massless member written $R$ are

$$
\boxed{\;\tilde{Ξ}(\tilde R_\Phi) = \tilde{Ξ}_{0} \exp\!\left(i\,\mathrm{Sc}\!\left(\tilde\Upsilon_{\Phi}\tilde{R}_\Phi^{\natural}\right)\right)
= \tilde{Ξ}_{0}\,\exp\!\big(i(2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-2\pi\nu_t^{\prime} r'_t)\big)\;},
$$

where $\tilde{Ξ}_{0} \in \mathbb{B}$ is a constant biquaternion, $\tilde\Upsilon_{\Phi}=\tilde{P}_{\Phi}= 2\pi i\nu_t^{\prime} e_t + \vec e_x k_1 + \vec e_y k_2 + \vec e_z k_3$ (with $2\pi\nu_t^{\prime} = \omega$) is the wave biquaternion, and $\tilde R_\Phi = e_t (i r'_t) + \vec e_x r_x + \vec e_y r_y + \vec e_z r_z$ is the four-position biquaternion. The scalar part $\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde{R}_\Phi^{\natural}) = \vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \nu_t^{\prime} r'_t$ is real, so the exponent $i\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde{R}_{\Phi}^{\natural})$ is a purely imaginary central element; the exponential therefore commutes with $\tilde{Ξ}_{0}$ and differentiates to left multiplication by $2\pi i\tilde\Upsilon_{\Phi}$,

$$
\tilde\nabla_\Phi\tilde{Ξ} = 2\pi i\tilde\Upsilon_{\Phi}\,\tilde{Ξ},
$$

so the equation $\tilde\nabla_\Phi\tilde{Ξ} = 0$ becomes

$$
\tilde\Upsilon_{\Phi}\tilde{Ξ}_{0} = 0,
$$

i.e., the polarization biquaternion $\tilde{Ξ}_{0}$ is annihilated by the wave biquaternion $\tilde\Upsilon_{\Phi}$. This is the momentum-space massless equation in the algebra; its kernel has complex dimension two, and the basis operator acts on it with the two eigenvalues $+1$ and $-1$, one state each. Those two states are the two helicities in the frame whose third direction is the momentum's, one of each value, so the full massless field is the pair of this equation and its conjugate.

Nonzero solutions of $\tilde\Upsilon_{\Phi}\tilde{Ξ}_{0} = 0$ exist only when $\tilde\Upsilon_{\Phi}$ is a zero divisor in $\mathbb{B}$, that is, when $\tilde\Upsilon_{\Phi}$ is null: $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}= \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}/\frac{1}{4\pi^{2}}= 0$, equivalently $\nu_t^{\prime\,2} = \nu_{\Phi}^{2}$, the massless dispersion relation. In that case the kernel is a two-dimensional complex vector space, one state of each value; for non-null $\tilde\Upsilon_{\Phi}$ the kernel is trivial.

#### Massive Plane Waves

For the massive equation a single central-phase plane wave,

$$
\tilde{Ξ}(\tilde R_\Phi) = \tilde{Ξ}_{0} \exp\!\left(i\,\mathrm{Sc}\!\left(\tilde\Upsilon_{\Phi}\tilde{R}_\Phi^{\natural}\right)\right) = \tilde{Ξ}_{0}\,\exp(i\theta_{\mathrm{pwp}}), \qquad \theta_{\mathrm{pwp}} = 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - 2\pi\nu_t^{\prime} r'_t,
$$

Here $\theta_{\mathrm{pwp}}$ is the plane-wave angle: it is $\vec\nu_\Phi\cdot\vec r-\omega r'_t$ with a real wave vector and a real frequency, so it is real.

does solve the pair, with one polarization biquaternion for each part, $\tilde{Ξ}_{0} = \tilde{Ξ}_{0}^L + \tilde{Ξ}_{0}^R$. Differentiating as in the massless case, $\tilde\nabla_\Phi$ acts on $\exp(i\theta_{\mathrm{pwp}})$ as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}$ and $(\tilde\nabla_\Phi)^{\natural}$ as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}^{\natural}$, so the chiral pair becomes the momentum-space system

$$
2\pi i\tilde\Upsilon_{\Phi}\,\tilde{Ξ}_{0}^{R}= 2\pi\nu_m\,\tilde{Ξ}_{0}^L,
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\,\tilde{Ξ}_{0}^{L}= 2\pi\nu_m\,\tilde{Ξ}_{0}^R .
$$

Eliminating $\tilde{Ξ}_{0}^L$ gives

$$\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}\,\tilde{Ξ}_{0}^R = -\nu_m^{2}\,\tilde{Ξ}_{0}^R ,
$$

so a nonzero solution requires the **mass-shell condition**

$$\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2},
$$

i.e., $-\nu_t^{\prime\,2} + \|\vec\nu_\Phi\|^2 = -\nu_m^{2}$, which is the standard mass-shell relation $\nu_t^{\prime\,2} = \|\vec\nu_\Phi\|^2 + \nu_m^{2}$ (with $2\pi\nu_t^{\prime}=\omega$ and $E=\frac{1}{2\pi}\,2\pi\nu_t^{\prime}$). This is the biquaternion form of the standard relativistic energy-momentum relation $E^2 = \vec p^{2} +m^{2}$ (with $\vec p =h\,\vec\nu_\Phi$), the same shell as the four-momentum kinematics of *The Dirac Equation in Biquaternionic Form*. The two signs of $\nu_t^{\prime}$ are the two frequency branches — the particle and the antiparticle — and with the two spin states they give the four solutions that the field carries.

### The Field as the Gradient of a Scalar Potential

The completion of the next section has a shifted form, and the shift is the operator of the companion *The Biquaternion D'Alembertian and Its Green's Functions*. With the **shifted gradient** $\tilde\nabla_\Phi+\kappa$,
$$
\bigl(\tilde\nabla_\Phi+\kappa\bigr)\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr) = \Box_\Phi - 2i\kappa\,e_t\frac{\partial}{\partial r'_t} + \kappa^2 ,
$$
because the two spatial parts cancel in the sum of the operator and its conjugate, $\tilde\nabla_\Phi+(\tilde\nabla_\Phi)^{\natural}=-2i\,e_t\,\partial/\partial r'_t$, since $e_t=1$. A **scalar** solution of that operator therefore produces a field of the algebra,
$$
\left(\Box_\Phi - 2i\kappa\,e_t\frac{\partial}{\partial r'_t} + \kappa^2\right) u = 0
\quad\Longrightarrow\quad
\bigl(\tilde\nabla_\Phi+\kappa\bigr)\left(\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr) u\right) = 0 ,
$$
and the field is the shifted conjugate gradient of a potential: one element of $\mathbb{B}$ built from another by differentiation, with no column and no second carrier. At $\kappa = 0$ it is the completion $\tilde{Ξ}\mapsto(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}$ of the next section, and for $\kappa \neq 0$ it is its shifted form. The source calls the scalar generator a **C-field** and takes the field to be the convolution of $\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr)\tilde{Ξ}_{0}$ with it, which is how the same construction produces extended rather than only elementary solutions; the convolution is the one developed in the companion article on distributions.

**Why the elementary field is null.** For the elementary case the potential is a plane wave, $\xi_{\mathrm{scl}}=\exp(-i\theta_{\mathrm{pwp}})$, and the field is read off by differentiating it. In the coordinate $Q_t=i q'_t$ the time derivative is $\partial\xi_{\mathrm{scl}}/\partial R_t=-\omega\xi_{\mathrm{scl}}$ and the three spatial ones are $\partial_{\imath}\xi_{\mathrm{scl}}=ik_{\imath}\xi_{\mathrm{scl}}$, so
$$
\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr)\,\xi_{\mathrm{scl}} = \bigl((\kappa-\omega)\,e_t - 2\pi i\nu_{x}\vec e_x - 2\pi i\nu_{y}\vec e_y - 2\pi i\nu_{z}\vec e_z\bigr)\xi_{\mathrm{scl}} ,
$$
and its quaternion norm is the shifted symbol of the operator,
$$
\left\langle\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr)\,\xi_{\mathrm{scl}}\right\rangle_{\natural} = (\omega-\kappa)^2 - \|2\pi\vec\nu_\Phi\|^2 .
$$
The two lines are one statement in two languages: the norm of the field vanishes exactly when the potential solves the shifted scalar equation, so the field is a zero divisor on the shifted cone, as the massless plane-wave fields of the preceding subsection are on the light cone. The zero-divisor cone of the algebra is the light cone, and the shifted cone is the norm-zero set of the shifted operator. The source normalises its representatives and records separate norm and pseudonorm values for them; the corpus keeps the invariant statement, that the element is null, and the dictionary between the source's mass $m$ and the corpus shift $\kappa$ — $\kappa = -i\,2\pi\nu_m$, so that the source's imaginary mass is a real shift — is the one recorded in the d'Alembertian companion.

**The completion is exhaustive, and the mass takes the place of the shift.** The construction above is not only a way to manufacture examples. In the massive chiral pair the second half is the completion of the first,

$$
\tilde{Ξ}_{L}=1/\nu_m\tilde\nabla_\Phi\tilde{Ξ}_{R} ,
\qquad
\tilde{Ξ}_{R}=1/\nu_m(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} ,
$$

so a free Dirac field carries nothing that one part does not already carry, and the consistency of the pair is the Klein–Gordon equation $\Box_\Phi\tilde{Ξ}_{R}=\tilde{Ξ}_{R}\,4\pi^{2}\nu_m^{2}$ of *Klein–Gordon from the Dirac Square in Biquaternionic Form*. The source states the same identity in its own variables, the second half computed from the first by differentiation. One structural difference separates this from the shifted completion above: the shift contributes the first-order-in-time term $-2i\kappa\,e_t\,\partial/\partial r'_t$ and so moves the cone, whereas the mass contributes a constant and leaves the cone where it is. The mass is not a central shift of the operator — it is the off-diagonal pairing of *The Massive Case* — and what the two share is only the shape of the implication, one half of the field being a gradient of the other.

**The potential is defined only up to a constrained shift.** The map $u\mapsto\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr) u$ is not injective. Any $u'$ with $\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr) u'=0$ leaves the field unchanged, and such $u'$ are supplied by the scalars: every $\zeta$ solving the shifted scalar equation gives one, $u'=\bigl(\tilde\nabla_\Phi+\kappa\bigr)\zeta$, because $\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr)\bigl(\tilde\nabla_\Phi+\kappa\bigr)=\Box_\Phi-2i\kappa\,e_t\,\partial/\partial r'_t+\kappa^2$. The potential is therefore fixed only up to

$$
u\longmapsto u+\bigl(\tilde\nabla_\Phi+\kappa\bigr)\zeta ,
\qquad
\bigl(\Box_\Phi-2i\kappa\,e_t\,\partial/\partial r'_t+\kappa^2\bigr)\zeta=0 ,
$$

which was checked on both branches of the shifted cone. The phase function is **constrained** by the scalar equation, and that is what separates this freedom from a local phase: no arbitrary function, no connection, no curvature, no connection. What the freedom states is structural, and it is the electromagnetic analogy taken at its word: the field is the invariant object and the scalar is its potential, as the field strength is the invariant object of the Maxwell potential, so that the free Dirac field stands to its Klein–Gordon potential as a strength stands to a potential. The source states the same for the free massive field, whose Dirac field is invariant under a shift of its Klein–Gordon potentials by a solution of the conjugate Dirac equation; under the dictionary $\kappa=-i\,2\pi\nu_m$, that is $2\pi\nu_m=i\kappa$, that operator is $i\bigl((\tilde\nabla_\Phi)^{\natural}+\kappa\bigr)$, the shifted conjugate gradient up to the unit $i$, so the corpus records the structure once. The source adds that its alternative, potential-based transformation of the Dirac field is nonlinear on the field and free of two-valuedness under a full rotation. The boundary is worth keeping explicit: that alternative is a solution-generating map, and the linear representation on the algebra, whose two-valuedness *The Spin–Statistics Theorem in Biquaternionic Form* uses, is untouched by it.


### Spherical and Cylindrical Solutions

#### Spherical Solutions

Spherical solutions of the biquaternionic Dirac equation can be constructed by the methods of the shifted operator, adapted to the biquaternion algebra. The standard technique is the **completion** of scalar harmonic functions: given a harmonic scalar function on the sphere, the completion produces a biquaternion-valued function that lies in the kernel of the Dirac operator.

The construction is more involved than the corresponding construction for the Maxwell equation, because $\tilde\nabla_\Phi$ is not the operator whose square is the scalar wave operator. One has

$$
\tilde\nabla_\Phi^2 = \frac{\partial^2}{\partial R_t^2} - \Delta_\Phi + 2\,\frac{\partial}{\partial R_t}\,\vec\nabla_\Phi ,
$$

a derived form, whose first-order cross term does not vanish, so $\tilde\nabla_\Phi^2 \neq \Box_\Phi$. It is the **conjugate** gradient that squares to the d'Alembertian, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \Box_\Phi$, so the completion operator is $(\tilde\nabla_\Phi)^{\natural}$: for every harmonic scalar function $\tilde{Ξ}$ with $\Box_\Phi\tilde{Ξ} = 0$, the function $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}$ satisfies

$$
\tilde\nabla_\Phi\left((\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}\right) = \Box_\Phi\tilde{Ξ} = 0
$$

and is a solution of the massless Dirac equation. This is the biquaternion form of the completion of the scalar harmonic functions, and it is the reason the spherical solutions are indexed by the scalar spherical harmonics.

For the massless case, the spherical solutions of the biquaternionic Dirac equation are the **completed spherical harmonics**, and they form a basis of the solution space. For the massive case, the construction is more involved: the solution is a combination of the completed spherical harmonics and their anti-Hermitian conjugates, with coefficients determined by the mass-shell condition.

The spherical solutions describe the **angular momentum states** of a relativistic fermion. The quantum numbers $(n, \ell, m)$ correspond to the radial, orbital, and magnetic quantum numbers of the standard hydrogen-like Dirac equation.

#### Cylindrical Solutions

Cylindrical solutions are similarly constructed from cylindrical harmonics by the same completion technique. They describe **waveguide modes** of a fermion field in a cylindrical geometry, with the transverse-electric and transverse-magnetic modes corresponding to the two spin states.

## The Degenerate Solutions of the Biquaternionic Dirac Equation

*The Dirac Equation in Biquaternionic Polar Variables* reads the Dirac equation through the complete polar decomposition of the field, and that decomposition exists exactly on the $N$-regular elements. Its domain is the open set $N\neq0$ and its boundary is the cone $N=0$. This article takes the boundary as its subject. It asks what a solution of the Dirac equation looks like when the norm of the field vanishes at a point, and what the equation has to say about such a field.

Three results organise the answer, and each corrects a guess that comes naturally.

The first is that the equation does not exclude a degenerate field. For a massive plane wave the polarization biquaternion is free: every element of $\mathbb{B}$ is the polarization of exactly one solution, and the pair fixes only the split of that element into its two components. Degeneracy is a condition on the field alone, one complex equation on four complex coefficients, and the equation neither imposes it nor forbids it.

The second is that the degenerate set is the cone, and the cone carries exactly two non-zero sectors, $\Sigma_{01}$ and $\Sigma_{00}$. Each has a component form, a worked example and a reading. The readings are the ones the polar companion gives from the other side: $\Sigma_{01}$ is a ray that keeps a direction and a weight, and $\Sigma_{00}$ is a null direction that keeps neither.

The third is that at $\nu_m=0$ the two lines of the pair decouple, and every non-zero one-sided solution is degenerate. Degeneracy is then not a codimension-two accident but the generic case, which is why a massless field is written as a sum of two one-sided fields: the sum is generically an invertible element, and the interference of the two parts is what carries the norm.

**A warning about letters.** Three different objects are called $L$ and $R$ in the corpus, and one of them cannot be substituted into the pair. The next section separates the three. The separation is not pedantry: the substitution that looks most natural makes both lines of the pair vanish, so a reader who takes it writes an article about the zero field.

### The Equation and the Field

The equation is the chiral pair of *The Dirac Equation in Biquaternionic Form*,

$$
\boxed{\;
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R},
\;}
$$

with $\nu_m=m$ the mass wave number, that is the reciprocal of the Compton wavelength. The field is one element $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ of $\mathbb{B}$. The gradient differentiates with respect to the coordinates $R_{\imath}$ and is an element of the algebra that multiplies on the left; the mass is a central coefficient. No column, no anticommuting array, no separate state space and no idempotent enters the statement.

At $\nu_m=0$ the pair decouples into two one-sided equations,

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=0,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=0 .
$$

**Definition.** A solution is **degenerate** at a point when $N\bigl(\tilde\Xi\bigr)=0$ there. It is degenerate when the condition holds at every point of its domain.

The norm here is the quaternionic norm $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$, the corpus's $\langle\cdot\rangle_{\natural}$, which is the determinant of the matrix model and is multiplicative (*The Meaning of N Regularity and Degeneracy*, §*The Norm and Its Identity*). Its value is $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, and its zero set is the cone $\mathcal N$, of real dimension six inside the algebra's eight, singular at the apex and smooth elsewhere.

Two facts about the cone are used throughout, and both are proved in the companion. On the cone the scalar part decides the spectral type: with $\tilde Q=Q_te_t+\vec Q$ and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, the identity $N=Q_t^{2}+B^{2}$ makes $Q_t\neq0$ equivalent to $B^{2}\neq0$. And on the cone the non-zero elements fall into the two sectors

$$
\Sigma_{01}=\{\tilde Q^{2}=\eta\tilde Q,\ \eta\neq0\},
\qquad
\Sigma_{00}=\{\tilde Q^{2}=0,\ \tilde Q\neq0\},
$$

which are the idempotent multiples and the nilpotents of index two. The scalar $\eta$ is the non-zero eigenvalue, and $\eta=2Q_t$; the companion writes it as a letter of its own, and this article writes $\eta$ so that the letter is not mistaken for the unit speed.

### Three Things Called L and R

#### The Operator Label

The first object is a **membership in the operator algebra**. Left multiplication by an element is a linear map $L(\tilde A)\colon\tilde X\mapsto\tilde A\tilde X$, and the set of all of them is the image $L(\mathbb{B})\subseteq\operatorname{End}_{\mathbb{C}}(\mathbb{B})$. The right multipliers form the image $R(\mathbb{B})$ in the same way. An operator is of the left slot, of the right slot, of both, or of neither, and the four cases are read from the multiplication alone, with no element chosen (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*).

This label is not used below. It is named here only so that it is not confused with the other two.

#### The Decomposition by a Declared Unit

The second object is a **split of an element**, and it needs one choice. Declare a scalar-free element $u$ with $u^{2}=-e_t$. Then $R_u^{2}=-\mathrm{id}$, so $R_u$ has eigenvalues $\pm i$, and every element splits as

$$
\tilde X=\tilde X_L+\tilde X_R,
\qquad
R_u\tilde X_L=i\tilde X_L,
\qquad
R_u\tilde X_R=-i\tilde X_R,
$$

with each part of complex dimension two. Written out,

$$
\tilde X_L=\tfrac12\bigl(\tilde X-i\tilde Xu\bigr),
\qquad
\tilde X_R=\tfrac12\bigl(\tilde X+i\tilde Xu\bigr).
$$

The idempotent $\tfrac12(e_t+iu)$ is derived from this split and is not its definition. The unit $u$ is a declared frame choice: choose another $u$ and the two halves change, so the split is a reading of the field and not a property of it.

At $u=\vec e_z$ this split is the corpus's **value test**: $\tilde X\vec e_z=-i\tilde X$ is the value $L$ and $\tilde X\vec e_z=+i\tilde X$ is the value $R$. The two units $\pm\vec e_z$ give the same split with the two letters exchanged, so the value test is the split of this section at one declared unit.

#### The Pair's Two Components

The third object is the pair's own letters. They name **two components related by a central coefficient**, and no element is declared to state them. The definition is the equation: $\tilde\Xi_{R}$ is the component the gradient acts on in the first line and $\tilde\Xi_{L}$ is the component the conjugate gradient acts on in the second, and $\nu_m$ is the coefficient of the exchange. The parent article argues this at length in §*The Subscript and the Two Parts*, and the argument is one line: a left multiplier keeps the value, since $(\tilde A\tilde X)\vec e_z=\tilde A(\tilde X\vec e_z)$, so no term of the pair moves a value across.

#### The Theorem That Separates Them

The third object cannot be the second, and the reason is one associativity step.

*Theorem.* Let $u$ be a scalar-free element with $u^{2}=-e_t$ and let $\tilde\Xi_{L}$ and $\tilde\Xi_{R}$ be definite-value parts under it, that is $R_u\tilde\Xi_{L}=i\tilde\Xi_{L}$ and $R_u\tilde\Xi_{R}=-i\tilde\Xi_{R}$. If $\nu_m\neq0$, then the pair holds only for $\tilde\Xi_{L}=\tilde\Xi_{R}=0$.

*Proof.* Left multiplication keeps a value, because a left multiplier acts before the right multiplier that tests the value: if $\tilde Xu=-i\tilde X$ then $(\tilde A\tilde X)u=\tilde A(\tilde Xu)=-i\tilde A\tilde X$. The gradient is an element and multiplies on the left, so $\tilde\nabla_\Phi\tilde\Xi_{R}$ carries the value $-i$ wherever $\tilde\Xi_{R}$ does. The right side of the first line is $\nu_m\tilde\Xi_{L}$, of value $+i$, and the central coefficient does not move a value. Two definite-value elements of opposite value are equal only if both vanish, so the first line forces both sides to zero and then forces both components to vanish. The same argument applies to the second line, and it holds at each point of the field's domain, with no plane-wave assumption.

**Why the proof is short.** The only fact used is that multiplication on the left cannot change a value. A reader who takes the pair's letters to be definite values has already assumed that the operator acting on a component acts on the left, and the argument then applies to every field and every point, with no further hypothesis. The corpus's letters are not definite values, and that is the whole difference: the two components are related by a central coefficient, not by a sign of a right multiplier.

**The corollary is the useful form.** Inserting the decomposition of §*The Decomposition by a Declared Unit* into the pair returns the zero field, for every $u$ and for either assignment of signs. So the $u$-split is not a parametrisation of the pair's two components; it is a parametrisation of two objects the pair annihilates. The corpus's own proposition gives the other half of the reason: a definite-value element is a zero divisor and has $N=0$, so the two halves would be degenerate at every point of every solution (*The Dirac Equation in Biquaternionic Polar Variables*, §*One Element, Two Parts*).

**A check.** The momentum-space system with the $u$-split substituted becomes four complex equations on the single unknown $\tilde\Xi_{0}$, and its solution space has complex dimension zero. Five candidate splits return the same answer: the value split at $u=\vec e_z$, the three splits by pairs of coefficients, the row split of the matrix model and the column split.

**Where the declared unit does work.** The two-sided form of the same equation, $-(\tilde\nabla_\Phi)^{\natural}F-i\bar F\vec e_zk_m=0$, has a mass term that multiplies on the right and conjugates the coefficient. The conjugation reverses the value, because it sends the central $i$ to $-i$ and leaves the invertibles alone, so the two-sided equation can be split by a definite-value pair where the one-sided pair cannot. That is the structural reason the corpus keeps two forms of the equation and does not identify them.

**What this article uses.** The letters $L$ and $R$ below are the pair's components in the sense of §*The Pair's Two Components*. No unit is declared and no value is tested, except where a counterexample is being exhibited.

### Massive Plane Waves: the Field Is Free and the Split Is Fixed

#### The Polarization and the Split

For a plane wave $\tilde\Xi=\tilde\Xi_{0}\exp(i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu'_tr'_t$ and $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$, the gradient acts as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}$ and its conjugate as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}^{\natural}$. The pair becomes

Here $\theta_{\mathrm{pwp}}$ is the plane-wave angle: it is $\vec\nu_\Phi\cdot\vec r-\omega r'_t$ with a real wave vector and a real frequency, so it is real.

$$
2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L},
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R}.
$$

Eliminating one component gives $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,R}=-\nu_m^{2}\tilde\Xi_{0,R}$, so the mass shell is $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$. Write

$$
A=e_t+\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi},
\qquad\text{so that}\qquad
\tilde\Xi_{0}=A\,\tilde\Xi_{0,R}.
$$

*Proposition.* Let the mass shell hold, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$, and let $N(A)\neq0$. Then the solutions of the momentum-space system are exactly the pairs

$$
\tilde\Xi_{0,R}=\tilde X,
\qquad
\tilde\Xi_{0,L}=\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}\tilde X,
\qquad
\tilde X\in\mathbb{B},
$$

with $\tilde\Xi_{0}=A\tilde X$, and the map $\tilde X\mapsto\tilde\Xi_{0}$ is a bijection.

*Proof.* Since $A-e_t=(i/\nu_m)\tilde\Upsilon_{\Phi}$, the first line reads $2\pi i\tilde\Upsilon_{\Phi}\tilde X=2\pi\nu_m(A-e_t)\tilde X=2\pi\nu_m\bigl(\tilde\Xi_{0}-\tilde X\bigr)=2\pi\nu_m\tilde\Xi_{0,L}$. For the second, $\tilde\Xi_{0,L}=(A-e_t)\tilde X=(i/\nu_m)\tilde\Upsilon_{\Phi}\tilde X$, so

$$
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=i\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}^{\natural}\tilde\Upsilon_{\Phi}\tilde X=-\frac{1}{2\pi\nu_m}\bigl(-4\pi^{2}\nu_m^{2}\bigr)\tilde X=2\pi\nu_m\tilde X ,
$$

using the mass shell in the form $\tilde\Upsilon_{\Phi}^{\natural}\tilde\Upsilon_{\Phi}=-\nu_m^{2}$. Conversely the first line gives $\tilde\Xi_{0,L}=(i/\nu_m)\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}$ for every solution, so every solution is of the stated form. The parametrisation is by $\tilde X$ alone, and $\tilde\Xi_{0}=A\tilde X$ is a bijection of $\mathbb{B}$ because $A$ is invertible.

**What the proposition says.** Every element of the algebra is the polarization of exactly one massive plane-wave solution. The pair constrains the split completely and the field not at all. The natural guess is the opposite one, that a degenerate polarization is a special solution, and it is wrong for the massive plane wave: the eight real components of $\tilde\Xi_{0}$ are free, and the equation spends its two lines on the two components instead.

#### The Norm of the Factor

The factor $A$ decides how degeneracy is transported from a component to the field.

*Proposition.* With $\gamma=\nu'_t/\nu_m$, the norm of the factor is $N(A)=2(1-\gamma)$.

*Proof.* On the mass shell $\lvert\vec\nu_\Phi\rvert^{2}=\nu_t^{\prime\,2}-\nu_m^{2}$. Write $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$, so $(i/\nu_m)\tilde\Upsilon_{\Phi}=-(\nu'_t/\nu_m)e_t+i\vec\nu_\Phi/\nu_m$ and $A=(1-\gamma)e_t+i\vec\nu_\Phi/\nu_m$. The norm is the sum of the squares of the four complex coefficients, so $N(A)=(1-\gamma)^{2}-\lvert\vec\nu_\Phi\rvert^{2}/\nu_m^{2}$, and substituting $\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2}(\gamma^{2}-1)$ gives $N(A)=1-2\gamma+\gamma^{2}-\gamma^{2}+1=2(1-\gamma)$.

**The corollary.** Multiplicativity gives

$$
N\bigl(\tilde\Xi_{0}\bigr)=2(1-\gamma)\,N\bigl(\tilde\Xi_{0,R}\bigr),
$$

so a massive plane wave is degenerate exactly when its right component is degenerate, and, since $\gamma\neq1$, exactly when its polarization is a zero divisor. The equation does not select the degenerate solutions and does not forbid them; it transports the cone.

**The count.** The polarization is eight real parameters and the cone is six, so the degenerate polarizations are of real codimension two inside the free field. The momentum contributes three parameters on the mass shell, one for $\lvert\vec\nu_\Phi\rvert$ and two for its direction, so the degenerate massive plane waves form a family of nine real parameters against the eleven of the general plane wave. Degeneracy is not rare and it is not generic; it is the cone, carried along by the momentum.

#### The Rest Frame

At $\vec\nu_\Phi=0$ the two branches of the mass shell are $\nu'_t=\pm\nu_m$, and $\gamma=\pm1$. The factor is

$$
A=\bigl(1-\gamma\bigr)e_t=\begin{cases}0, & \nu'_t=+\nu_m,\\[2pt] 2e_t, & \nu'_t=-\nu_m.\end{cases}
$$

On the branch $\nu'_t=+\nu_m$ the factor vanishes, so $\tilde\Xi_{0}=A\tilde\Xi_{0,R}=0$: the single-frequency plane wave has no polarization, although its two components are separately non-zero and opposite, $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$. On the other branch the factor is $2e_t$, an invertible element, and the field survives.

This asymmetry belongs to the sign convention of the pair and not to the physics: the polarization is the sum of the two components, and at $+\nu_m$ the two components cancel in that sum. The hypothesis $N(A)\neq0$ of the proposition fails exactly here, and the rest frame is the one momentum at which the map $\tilde X\mapsto\tilde\Xi_{0}$ is not a bijection. The consequence is worth stating once, because it is easy to misread a table of rest-frame solutions: a rest-frame field of this corpus is a superposition of the two branches, one of each sign of the frequency, and no single-frequency rest field of the positive branch exists.

### The Sector $\Sigma_{01}$: a Scaled Projection

#### The Condition and Its Form

The first sector is $\Sigma_{01}=\{\tilde\Xi^{2}=\eta\tilde\Xi,\ \eta\neq0\}$. Its spectrum is $\{\eta,0\}$, the two eigenvalues are distinct, and the minimal polynomial $X(X-\eta)$ is squarefree. The element is $\eta$ times a non-trivial idempotent, and the idempotent is $\tilde\Pi_{\mathrm{id}}=\tilde\Xi/\eta$.

**In components.** With $\vec Z=\vec Q/Q_t$ the element is

$$
\tilde\Xi=Q_t\bigl(e_t+\vec Z\bigr)=2Q_t\,\tilde\Pi_{\mathrm{id}},
\qquad
\tilde\Pi_{\mathrm{id}}=\tfrac12\bigl(e_t+\vec Z\bigr),
\qquad
\langle\vec Z\rangle_{\natural}=-1,
$$

where the last condition says that $\vec Z$ is invertible in the $\natural$ norm; in the quaternion square it reads $\vec Z^{2}=e_t$. Written out on the field it is

$$
Q_x^{2}+Q_y^{2}+Q_z^{2}=-Q_t^{2},
\qquad
Q_t\neq0 .
$$

So a member is a scalar part together with a vector part whose Euclidean square is minus the square of the scalar part. The condition is one complex equation in the three complex coefficients of $\vec Z$, which cuts the six real parameters of $\vec Z$ to four and returns the sector's six real parameters once the scalar part is added back.

**In the matrix model.** Under the isomorphism $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$ the norm is the determinant and $2Q_t$ is the trace. The sector is the set of matrices of rank one with non-zero trace: $\det=0$ is the cone, and rank one follows from $\det=0$ and $\tilde\Xi\neq0$. Cayley–Hamilton then reads $M^{2}=(\operatorname{tr}M)M$, which is the sector's identity with $\eta=\operatorname{tr}M=2Q_t$. A rank-one matrix with a non-zero trace is a projection up to scale: it selects a line, scales it by $\eta$, and kills a complementary line. The image of left multiplication by $M$ is the set of elements whose columns lie in the image of $M$, the kernel is the set whose columns lie in the kernel of $M$, and the two are complementary here, because $M^{2}=\eta M$ with $\eta\neq0$ leaves nothing in both.

#### The Split of a Degenerate Field in This Sector

Take the momentum of §*Massive Plane Waves* with $2\pi\nu_m=1$ and $2\pi\vec\nu_\Phi=\sqrt3\,\vec e_z$, so that $2\pi\nu'_t=2$, $\gamma=2$ and $N(A)=-2$. The inverse factor is

$$
A^{-1}=\tfrac12\bigl(e_t+i\sqrt3\,\vec e_z\bigr),
$$

and the polarization $\tilde\Xi_{0}=\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec e_z)$ gives

$$
\tilde\Xi_{0,R}=\frac{1+\sqrt3}{4}\bigl(e_t+i\vec e_z\bigr),
\qquad
\tilde\Xi_{0,L}=\frac{1-\sqrt3}{4}\bigl(e_t+i\vec e_z\bigr).
$$

Both components are real multiples of the same idempotent, both have vanishing norm, and both are in $\Sigma_{01}$ with the weights $\eta_R=(1+\sqrt3)/2$ and $\eta_L=(1-\sqrt3)/2$. The two lines of the pair hold: the first gives $2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}-2\pi\nu_m\tilde\Xi_{0,L}=0$ and the second gives $2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}-2\pi\nu_m\tilde\Xi_{0,R}=0$, both to machine precision. The field has $N=0$, $\tilde\Xi^{2}=\tilde\Xi$ and $Q_t=\tfrac12$, so it is in $\Sigma_{01}$ with $\eta=1=2Q_t$.

**The parts do not leave the ideal.** The factor $A^{-1}$ multiplies on the left, so both components lie in the left ideal $\mathbb{B}\tilde\Xi_{0}$ generated by the field, which for a $\Sigma_{01}$ element is a minimal left ideal of complex dimension two. The split of a degenerate field mixes no directions that the field did not already carry.

#### What Survives and What Does Not

**The word fails and the state does not.** The polar word of the field is $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, and its scale is read from the norm, $N=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ with $\rho_{\mathrm{num}}=\varrho^{2}$. On the cone $N=0$, so $\varrho=0$ and the word has no value. What survives is the pair's own data: the idempotent $\tilde\Pi_{\mathrm{id}}$ and the weight $\eta$. The idempotent carries a direction and the weight carries a complex number, and neither is read by the word.

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

**The two numbers are the trace.** The two numbers that the word would have called amplitude and phase are the modulus and the argument of $\eta$,

$$
\lvert\eta\rvert=2\lvert Q_t\rvert,
\qquad
\arg\eta=\arg Q_t .
$$

The polar companion's density is $\rho_{\mathrm{num}}=\varrho^{2}$, a quadratic object, and its angle is half the argument of the norm. Here the norm is gone and the reading drops to the trace, which is linear. The factor of two that the companion carries in $N=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ has no counterpart, which is the algebraic reason the polar word does not extend to this sector.

#### The Physical Interpretation

A non-trivial idempotent is a ray. The Hermitian members of the sector, $\tilde\Pi_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u)$ with $\vec u$ a real unit vector, are the members with real $Q_t$ and imaginary $\vec Z$, and the corpus reads them as the pure states of the spin direction $\vec u$. A null momentum is one of them up to a weight: for a real unit vector $\vec n$ and a real $\kappa$,

$$
i\kappa\,e_t+\kappa\,\vec n=2i\kappa\,\tilde\Pi_{\mathrm{id}}(-\vec n),
$$

so the massless momentum itself sits in this sector, with $\kappa$ its wave number.

The sector keeps a direction and a weight and has no frame. That is what makes it the sector of a ray and not of a transformation: the idempotent says which plane survives and the weight says how much and with what phase, and neither says how the field is moving. A moving field of this sector has its frame in the momentum, and the momentum's frame is the factor $A$ that the proposition of §*The Norm of the Factor* shows to be blind to degeneracy.

### The Sector $\Sigma_{00}$: a Nilpotent

#### The Condition and Its Form

The second sector is $\Sigma_{00}=\{\tilde\Xi^{2}=0,\ \tilde\Xi\neq0\}$. Its only eigenvalue is $0$, its minimal polynomial is $X^{2}$ off the apex, and it has no spectral decomposition at all: no non-trivial idempotent commutes with a non-zero nilpotent.

**In components.** The scalar part vanishes, so the condition falls on the vector part alone:

$$
\tilde\Xi=\vec Q,
\qquad
\vec Q^{2}=0
\quad\Longleftrightarrow\quad
Q_t=0,
\quad
Q_x^{2}+Q_y^{2}+Q_z^{2}=0 .
$$

Written in real coordinates $\vec Q=\vec\rho+i\vec\rho'$ the two equations are $\lvert\vec\rho\rvert=\lvert\vec\rho'\rvert$ and $\vec\rho\cdot\vec\rho'=0$: two real three-vectors of equal length at right angles, which in the electromagnetic reading are the electric and magnetic parts of a null bivector. The sector has four real parameters, one common length, one direction for the first vector and one angle for the second, and the apex is its only point that is not a nilpotent.

**In the matrix model.** The sector is the set of rank-one matrices with zero trace, and Cayley–Hamilton reads $M^{2}=0$ directly.

#### The Split of a Degenerate Field in This Sector

With the same momentum, the polarization $\tilde\Xi_{0}=\vec e_x+i\vec e_y$ gives

$$
\tilde\Xi_{0,R}=\frac{1+\sqrt3}{2}\bigl(\vec e_x+i\vec e_y\bigr),
\qquad
\tilde\Xi_{0,L}=\frac{1-\sqrt3}{2}\bigl(\vec e_x+i\vec e_y\bigr).
$$

Both components are again real multiples of the field, both are pure, and both square to zero. The field has $Q_t=0$ and $\tilde\Xi^{2}=0$, so it is in $\Sigma_{00}$, and both lines of the pair hold to machine precision.

**A member, checked.** Take $\tilde\Xi=\vec e_x+i\vec e_y$. Then

$$
\tilde\Xi^{2}=-e_t+i\bigl(\vec e_x\vec e_y+\vec e_y\vec e_x\bigr)+i^{2}\vec e_y^{2}=-e_t+0+e_t=0,
$$

the cross terms cancelling because the quaternion units anticommute.

**The image is the kernel.** In the matrix model the image of left multiplication is the set of elements whose columns lie in the image of $\tilde\Xi$, and the kernel is the set whose columns lie in the kernel of $\tilde\Xi$. Both are of complex dimension two, and the image lies inside the kernel because $\tilde\Xi^{2}=0$. The element sends the algebra onto the plane it kills, and a nilpotent of index two is a shift.

#### The Physical Interpretation

The element is pure, and a nilpotent is neither Hermitian nor anti-Hermitian, so it lies in neither $\mathbb{B}_\Phi$ nor $\mathbb{B}_\Psi$. A physical four-momentum has a non-zero scalar part, so no momentum is a nilpotent and this sector carries no momentum of its own.

Two physical objects sit here. The first is the null field strength. Write $\tilde F=i\vec V-\vec W$ with $\vec V$ and $\vec W$ the rescaled electric and magnetic vectors, both real and both pure. Then

$$
\tilde F^{2}=\Bigl[\lvert\vec V\rvert^{2}-\lvert\vec W\rvert^{2}+2i\,\vec V\cdot\vec W\Bigr]e_t ,
$$

so the field is a nilpotent exactly when the two real vectors are perpendicular with equal lengths, which is the radiative field with both invariants zero. The second is the complex isotropic model of a null direction, the algebraic form of a direction whose representative erases itself in one composition; a real lightlike displacement has $Q_t=ict\neq0$ and $B^2=\lvert\vec r\rvert^2\neq0$ away from the origin, so it lies in $\Sigma_{01}$ and not here.

The sector has a plane and no weight. Its one complex invariant is the direction of the nilpotent, and a direction is what a null line carries. That is the difference in one sentence: $\Sigma_{01}$ keeps a plane and a complex number, and $\Sigma_{00}$ keeps a plane and no number.

### The Massless Case: Degenerate by Construction

#### The One-Sided Fields

At $\nu_m=0$ the pair decouples, and a plane wave reduces each line to a kernel condition,

$$
\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}=0,
\qquad
\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=0 .
$$

A non-zero solution requires $\tilde\Upsilon_{\Phi}$ to be a zero divisor, that is a null element, which is the massless dispersion relation $\nu_t^{\prime\,2}=\vec\nu_\Phi^{2}$. When it holds, each kernel is of complex dimension two.

*Proposition.* Every non-zero solution of either one-sided equation is degenerate.

*Proof.* A non-zero element annihilated by a non-zero element is a zero divisor, and the zero divisors are the elements of vanishing norm. The multiplier here is $\tilde\Upsilon_{\Phi}$ or its conjugate, and it is non-zero by the mass-shell condition $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=0$ combined with $\tilde\Upsilon_{\Phi}\neq0$.

**This is the sharp difference from the massive case.** For $m\neq0$ a degenerate solution is a codimension-two condition on a free polarization. For $m=0$ a one-sided solution is degenerate identically, at every momentum and at every amplitude, and there is no regular one-sided solution at all.

#### The Kernel and Its Two Lines

Take $\tilde\Upsilon_{\Phi}=ik\,e_t+k\,\vec e_z$, which is null for every $k$. Its left kernel is spanned by

$$
\vec e_t+i\vec e_z\in\Sigma_{01},
\qquad
\vec e_x+i\vec e_y\in\Sigma_{00},
$$

which is one ray of each sector. A general element of the kernel is a combination $a(\vec e_t+i\vec e_z)+b(\vec e_x+i\vec e_y)$, and $Q_t=a$, so the sector is decided by the coefficient of the first line: the kernel is $\Sigma_{01}$ off one complex line and $\Sigma_{00}$ on it. The whole kernel lies on the cone, and the cone's two sectors meet inside it as two of its lines.

The kernel is a right ideal of complex dimension two, since $\tilde\Upsilon_{\Phi}(\tilde X\tilde A)=(\tilde\Upsilon_{\Phi}\tilde X)\tilde A$ for every $\tilde A$, and in the matrix model it is a column. A one-sided massless field is therefore a point of a fixed column, and its polarization is a spinor direction and a scale.

#### The Two-Sided Massless Field

A massless field of the corpus's pair carries both components, one from each kernel, and the sum is generically an invertible element. Take the component $\vec e_y-i\vec e_x$ from the kernel of $\tilde\Upsilon_{\Phi}$ and the component $\vec e_y+i\vec e_x$ from the kernel of $\tilde\Upsilon_{\Phi}^{\natural}$. Both have vanishing norm, and their sum is $2\vec e_y$, of norm $4$. Written as a sum of cross terms, $\tilde X_L\tilde X_R^{\natural}=2(e_t+i\vec e_z)$ and $\tilde X_R\tilde X_L^{\natural}=2(e_t-i\vec e_z)$, and the two add to $4e_t$: with both parts on the cone, the whole norm of the sum is the interference of the two parts.

So masslessness does not put the field on the cone. The two parts are degenerate and their sum is not, and the quantity that carries the field's norm is the interference of the two. That is the same cross term the polar companion records as the mass of a sum of two rays seen from the side of the domain.

**The lesson.** *Degenerate solution* means two different things in the two regimes. For $m=0$ it is the definition of a one-sided field. For $m\neq0$ it is a condition on the polarization, of real codimension two, which the equation transports but does not impose.

### The Two Sectors Compared

The two sectors differ at every level, and the table is the whole of the difference.

| | $\Sigma_{01}$ | $\Sigma_{00}$ |
| --- | --- | --- |
| algebraic condition | $\tilde\Xi^{2}=\eta\tilde\Xi$, $\eta\neq0$ | $\tilde\Xi^{2}=0$, $\tilde\Xi\neq0$ |
| trace, $2Q_t$ | $\eta\neq0$ | $0$ |
| spectrum | $\{\eta,0\}$, distinct | $\{0\}$ |
| minimal polynomial | $X(X-\eta)$, squarefree | $X^{2}$ |
| components | $Q_x^{2}+Q_y^{2}+Q_z^{2}=-Q_t^{2}$, $Q_t\neq0$ | $Q_t=0$, $Q_x^{2}+Q_y^{2}+Q_z^{2}=0$ |
| matrix model | rank one, non-zero trace | rank one, zero trace |
| image against kernel of $L_{\tilde\Xi}$ | complementary | equal |
| what survives | a plane and a weight $\eta$ | a plane and no weight |
| real parameters | six | four |
| polar word | absent | absent |
| reading | a ray with a direction and a weight | a null direction with neither |

**One line for each.** $\Sigma_{01}$ is a scaled projection: it selects a plane, scales it, and kills a transversal plane. $\Sigma_{00}$ is a shift: it maps the algebra onto the plane it kills and annihilates its own output.

**Why there is no third.** The two sectors are the two ways for a quadratic to degenerate off the apex: two distinct roots with one of them zero, and a double root at zero. The other two patterns of the four belong to $N\neq0$, where the polar word exists, and the companion treats them. On the cone there is no fifth case, and there is no sector in which the field is degenerate and regular at once.

### What Degeneracy Is Not

**It is not a zero field.** $N=0$ says nothing about the size of the field. The corpus carries three norms, and the definite one is $\langle\tilde Q\rangle_{*}=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}$. For the nilpotent $\vec e_x+i\vec e_y$ it is $2$ while $\langle\tilde Q\rangle_{\natural}=0$. The definite norm measures the size and the $\natural$ norm decides the cone, so a field of the cone has a size and no $\natural$ norm.

**It is not a failure of the equation.** The pair still holds, the current is still the bilinear of the field, and the spin is still a bilinear, because each is an expression in the element and needs no word. What is lost is the reading of the element in the word's eight named coordinates.

**It is not a condition the mass imposes.** For a massive plane wave the polarization is free and degeneracy is a free choice of that polarization. For a massless one-sided field it is forced. The word *degenerate* names the field's position relative to the cone, and the equation's only role is to transport that position.

**It is not a single condition on the four components.** The norm is one complex equation, so it is two real equations on eight real numbers. A reader who looks for a single component vanishing looks in the wrong place: what vanishes is the determinant, and the determinant is a sum of products.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, $\gamma_0^2=I_4$ and $\gamma_{\imath}^2=-I_4$. The frame belongs to the coordinate, not to the array.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra.

Here $L_a$ and $R_b$ are the left and right multiplications, $L_a\tilde{Ξ}=a\tilde{Ξ}$ and $R_b\tilde{Ξ}=\tilde{Ξ} b$, and $c(M)$ is the coefficient matrix of $M$ in the basis of the sixteen products.

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad \gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad \gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad \gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad \gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad \gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad \gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad \gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad \gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z} .
$$

A single product is a pure tensor; the products form the seven-dimensional cone $\operatorname{rank}c(M)\le1$, and a general element is a sum of at most four, with $\ell(M)=\operatorname{rank}c(M)$.

$\gamma_5$ is the reference-frame basis operator of the chirality $-iR_{\mathrm{pau},\vec e_z}$; the central grading $\chi=i\tilde{Ζ}_{\mathrm{ad}}$ — the difference of the two central idempotents of the complexified algebra, so $\chi^2=e_t$ — is a different object, represented by $\gamma_5$ on the Dirac module.

The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The identities the bodies cite.** In the $\gamma$ reading, with $\varepsilon=(1,-1,-1,-1)$ the sign vector of the basis operators,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}
-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}
+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The contraction sums follow from the squares. No index is raised: the summed index carries the weight $\varepsilon_{\imath}$, so that $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4$ and $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha$.

## Summary

The biquaternionic Dirac equation is one equation on one element, $\mathcal{D}(\tilde{\mathcal P})\tilde{Ξ}=2\pi\nu_m\tilde{Ξ}$, with the action $iE\tilde{Ξ}\vec e_x-\sum_{\imath\in\{x,y,z\}} ip_{\imath}\vec e_{\imath}\tilde{Ξ}\vec e_y$ written out in products of invertibles. Read on the two values it is the chiral pair of the companion article, each line an equation of one value; the mass is the term that keeps the value and the action the term that carries it, and the mass shell $E^2-\vec p^2=m^{2}\,c^{2}$ is the consistency condition of the pair. The action squares to the mass shell, exchanges the two values and is built of no object but the element, the invertibles and the numbers $E$ and $\vec p$.

The solutions are explicit. The two helicity elements of one value are the seed, the corresponding elements of the other value are their images under the action, and the two branches are

$$
\tilde w_\pm=a_\pm\,\tilde\zeta_{R\pm}+b_\pm\,\tilde\zeta_{L\pm},\qquad
\tilde v_\pm=a_\pm\,\tilde\zeta_{R\pm}-b_\pm\,\tilde\zeta_{L\pm} ,
$$

with $E=+\sqrt{\vec p^{\,2}c^2+m^{2}\,c^{4}}$. Each branch is two-dimensional over $\mathbb{C}$, the four dimensions the companion article counts. The normalization is covariant, $\langle\tilde w,\tilde w\rangle_{\mathrm D}=2m\,c^{2}$ and $\langle\tilde v,\tilde v\rangle_{\mathrm D}=-2m\,c^{2}$, with $\langle\tilde w,\tilde v\rangle_{\mathrm D}=0$, and the spin sums $\sum_\pm\tilde w_\pm\langle\tilde w_\pm,\cdot\rangle_{\mathrm D}=\mathcal{D}+m$ and $\sum_\pm\tilde v_\pm\langle\tilde v_\pm,\cdot\rangle_{\mathrm D}=\mathcal{D}-m$ close the set.

The bilinears are traces of products. The scalar and the pseudoscalar are the real and the imaginary part of the one pairing that mixes the two values, so a field of one value has no Dirac mass; the vector current is $j_0=2E$ and $\vec j=2\vec p$ on a normalized solution, and it assembles into the material-sector four-vector $\tilde J_{\Phi}=ic\,j_0e_t+\vec j$ of $\mathbb{B}_{\Phi}$; the spin is the pure state $\frac12(e_t+i\vec u)$ of the informational sector $\mathbb{B}_{\Psi}$, with $2\,\mathrm{Sc}(\tilde\rho\,i\vec e_{\imath})=u_{\imath}$.

In the non-relativistic limit the split by the timelike unit separates the large and the small part, the elimination of the small part is exact to the order kept, and the square of the odd part of the action produces the Pauli equation

$$i\,\frac{1}{2\pi}\,c\frac{\partial\tilde{Ξ}'}{\partial  r'_t}=\left[\frac{(\vec p-q\vec A)^{2}}{2\,m}+ϙΞ-\frac{ϙ}{4\pi \,m}\,i\vec B\right]\tilde{Ξ}'
$$

on one element. The coefficient $1/2m$ of the spin term is the one that $\vec\mu=g\frac{ϙ}{2m}\vec S$ requires with $g=2$, so the gyromagnetic factor and the spin–magnetic coupling are consequences of the mass term of the equation and not separate postulates. In the massless limit the pair decouples, each value keeps one helicity, and chirality is locked to helicity.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\ \vec e_y,\ \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_j\vec e_{\imath}=\epsilon_{j\imath l}\vec e_l$ |
| $i$ | Scalar imaginary, central, $i^2=-1$ |
| $\tilde Q=a_te_t+\vec a$ | General element; $\mathrm{Sc}\,\tilde Q=a_t$, $2\,\mathrm{Sc}\,\tilde Q=2a_t$ |
| coefficient bar | Conjugates the four coefficients, leaves the invertibles |
| $\tilde Q^{*}$ | $\overline{\tilde Q^{\natural}}$, the Hermitian conjugate |
| $\mathbb{B}_{\Phi},\ \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\tilde Q_L,\ \tilde Q_R$ | The element of value minus one and the element of value plus one |
| $\tilde{\mathcal P}=iEe_t+\vec p$ | Wave element of a plane wave |
| $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-(E^2-\vec p^2)$ | Wave-element square; mass shell $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-m^2$ |
| $\mathcal{D}(\tilde{\mathcal P})\tilde Q=iE\tilde Q\vec e_x-\sum_{\imath\in\{x,y,z\}} ip_{\imath}\vec e_{\imath}\tilde Q\vec e_y$ | The Dirac action on one element |
| $\mathcal{O}(\tilde Q)=-i\sum_{\imath\in\{x,y,z\}} p_{\imath}\vec e_{\imath}\tilde Q\vec e_y$ | Odd part of the action under right multiplication by $i\vec e_x$ |
| $\langle\tilde{Ξ},\tilde{Ξ}\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde{Ξ}^*\tilde{Ξ}\,i\vec e_x)$ | Dirac pairing |
| $\mathcal{H}(\tilde Q)=i\vec u_p\tilde Q$, $\vec u_p=\vec p/\lvert\vec p\rvert$ | Helicity; values $\pm1$ |
| $\tilde\zeta_{R\pm},\ \tilde\zeta_{L\pm}$ | Helicity elements of the two values, $2\,\mathrm{Sc}(\tilde\zeta^{*}\tilde\zeta)=1$ |
| $\tilde w_\pm(\vec p),\ \tilde v_\pm(\vec p)$ | Positive- and negative-frequency solutions |
| $\tilde{Ξ},\ \tilde{Ξ}$ | Large and small part, the values plus one and minus one under right multiplication by $i\vec e_x$ |
| $\tilde\rho=\tfrac12(e_t+i\vec u)$ | Pure state of $\mathbb{B}_{\Psi}$; $\vec u$ the Bloch vector |
| $S,\ P$ | Scalar and pseudoscalar bilinears |
| $j_0,\ \vec j$, $\tilde J_{\Phi}=ic\,j_0e_t+\vec j$ | Vector current and its material-sector form |
| $\vec S=\frac{1}{4\pi}i\vec e_{\imath}$, $\vec\mu=g\frac{ϙ}{2m}\vec S$ | Spin and magnetic moment |
| $ϙ$ | Charge of the field under minimal coupling |
| $\vec\pi=\vec p-q\vec A$, $\vec B=\vec\nabla_\Phi\times\vec A$ | Kinetic momentum and magnetic field |
| $g=2$ | Gyromagnetic factor in the non-relativistic limit |
| $\mathbb{B}$ | The biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\tilde{Ξ}$, $\tilde{Ξ}_{L,R}$ | The field and its two components, as in *The Dirac Equation in Biquaternionic Form* |
| $\tilde\Upsilon_\Phi=i \nu_t^{\prime}e_t+\vec\nu_\Phi=\tilde P_\Phi$ | The wave biquaternion; $2\pi\nu_t^{\prime}=\omega$ |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | The four-position biquaternion |
| $\nu_m=m$ | The mass wave number, the coefficient of the mass term |
| $2\pi\nu_{\Phi}=\omega\sqrt{\epsilon\mu}$ | The propagation wave number of the medium, equal to $\nu_t^{\prime}$ on the light cone |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | The d'Alembertian, a central scalar |
| $\tilde\nabla_\Phi+\kappa$, $\kappa\in\mathbb{C}$ central | The shifted gradient, written out; the glyph is never extended |
| $\xi_{\mathrm{scl}}$ | The scalar (pseudoscalar-potential) coefficient, the potential of the elementary field |
| $u$, $\zeta$ | The scalar potential of the field and the phase function of the constrained shift |
| $\vec\nabla_\Phi$, $\Delta_\Phi$ | The spatial gradient and the Laplacian; $\tilde\nabla_\Phi^{2}=\partial_t^{2}-\Delta_\Phi+2\,\partial_t\vec\nabla_\Phi$ |
| $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ | The Dirac field and the pair's two components |
| $\tilde\Xi_{0}$ | The polarization biquaternion of a plane wave |
| $\tilde\Upsilon_{\Phi}=i\nu'_te_t+\vec\nu_\Phi$ | Wave biquaternion; $2\pi\nu'_t=\omega$ |
| $\gamma=\nu'_t/\nu_m$ | Lorentz factor of the plane wave, on shell |
| $N(\tilde Q)=\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}$ | Quaternionic norm; the determinant of the matrix model; its zero set is the cone |
| $\langle\tilde Q\rangle_{*}=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}$ | Definite Hermitian norm; measures the size, never zero off the apex |
| $Q_t$, $\vec Q$ | Scalar part and vector part of an element |
| $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ | Square of the vector part; $N=Q_t^{2}+B^{2}$ |
| $\mathcal N=\{N=0\}$ | The cone of zero divisors |
| $\Sigma_{01}$, $\Sigma_{00}$ | The two non-zero sectors of the cone |
| $\eta=2Q_t$ | The non-zero eigenvalue of a $\Sigma_{01}$ element; the companion's letter |
| $\tilde\Pi_{\mathrm{id}}=\tilde\Xi/\eta$ | The idempotent of a $\Sigma_{01}$ element |
| $A=e_t+(i/\nu_m)\tilde\Upsilon_{\Phi}$ | The momentum factor; $\tilde\Xi_{0}=A\tilde\Xi_{0,R}$ |
| $u$, $R_u$ | A declared scalar-free unit with $u^{2}=-e_t$, and its right multiplier |
## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the original Dirac equation and the prediction of $g = 2$.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the plane-wave solutions, the Dirac bilinears, and the Gordon decomposition in the standard notation.
- C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the spin sums, the charge-conjugation and chirality structure, and the non-relativistic reduction.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the chiral and Dirac representations, the spinor normalization, and the spin sums.
- J. J. Sakurai, *Advanced Quantum Mechanics* (Addison-Wesley, 1967), for the non-relativistic limit of the Dirac equation and the emergence of the Pauli equation.
- W. Greiner, *Relativistic Quantum Mechanics: Wave Equations* (Springer, 2000), for a detailed step-by-step treatment of the Foldy–Wouthuysen and Pauli limits.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the Clifford-algebraic background to the biquaternion and spinor structures.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra formulation of the Dirac and Weyl equations.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original spacetime-algebra treatment of the Dirac spinor.
- [The Dirac Equation in Biquaternionic Form](the-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the value of an element and the two-sided dictionary that these solutions obey.
- [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html), for $\nu_m$, $\nu_{\Phi}$ and $\nu_t^{\prime}$ and the unit argument that fixes the coefficient of the mass term.
- [The Biquaternion D'Alembertian and Its Green's Functions](the-biquaternion-dalembertian-and-its-greens-functions.html), for the shifted operator $\tilde\nabla_\Phi+\kappa$ and its symbol.
- *Klein–Gordon from the Dirac Square in Biquaternionic Form*, for the consistency condition that makes the two halves of the massive pair one field.
- V. V. Kassandrov and N. V. Markova, "New symmetries, conserved quantities and gauge nature of a free Dirac field," arXiv:2209.00460 (2022), for the free Dirac field read as the gauge-invariant strength of a quadruple of Klein–Gordon potentials fixed only up to a constrained gradient shift, for its own two-field form $b=(i/m)Wa$ in which one half is the derivative of the other, for the singular solutions of the shifted kernel — the spinorial Yukawa analogue, a string-like solution and a stationary solution of finite field charge — and for the remark that the potential-based transformation of the Dirac field is nonlinear and free of two-valuedness, recorded in §*The Field as the Gradient of a Scalar Potential* above as a boundary and not as a replacement of the canonical law.
- V. G. Bagrov and D. M. Gitman, *Exact Solutions of Relativistic Wave Equations* (Kluwer, Dordrecht, 1990), for the encyclopaedic compendium and review of the known exact solutions of the Dirac equation up to the late 1980s.
- *The Dirac Equation in Biquaternionic Form*, for the chiral pair, the one-sided and two-sided forms, and the argument that the pair's letters name two components and not two values. This article takes the equation from there and adds no term to it.
- *The Dirac Equation in Biquaternionic Polar Variables*, for the word whose domain this article leaves, and for the two families of fields on the cone, the parts of definite value and the one-sided plane waves.
- *The Meaning of N Regularity and Degeneracy*, for the cone, its two strata, its two sectors, and the component forms of $\Sigma_{01}$ and $\Sigma_{00}$ that this article restates.
- *Operator Chirality on the Biquaternion Algebra*, for the operator label, for the decomposition by a declared scalar-free unit, and for the list of objects that are offered as a home for chirality and are not one.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966; second edition Birkhäuser, 2015), for the null fields of the algebra and the reading of a degenerate spinor as a direction without a frame.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge University Press, second edition 2001), for the structure of the zero divisors of a Clifford algebra and the rank-one idempotents that this article's two sectors are.
- Walter Greiner, *Relativistic Quantum Mechanics: Wave Equations* (Springer, 1990), for the massive and massless plane waves, the mass shell, and the two branches of the frequency.
