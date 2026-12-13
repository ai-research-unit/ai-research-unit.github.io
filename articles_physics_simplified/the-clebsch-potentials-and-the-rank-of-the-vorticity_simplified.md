# __The Clebsch Potentials and the Rank of the Vorticity (simplified)__

----> <a href="../articles_physics/the-clebsch-potentials-and-the-rank-of-the-vorticity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A rotational flow cannot be written with one potential, and the reason is a classification rather than an obstruction: the Clebsch form $v_{\Phi,\imath}=\partial_{\imath}\xi_{\mathrm{pot},\mathrm{clb}}+\alpha_{\mathrm{clb}}\partial_{\imath}\beta_{\mathrm{clb}}$ costs three functions and has vorticity $\omega=\mathrm{d}\alpha_{\mathrm{clb}}\wedge\mathrm{d}\beta_{\mathrm{clb}}$, and a medium that also carries an orientation is the general case — seven data, two vorticities and an antisymmetric stress — of which the classical fluid is the constrained member.

**Symbols:** $R_{\imath}$ the coordinates, $v_{\Phi,\imath}$ the velocity one-form components, $\xi_{\mathrm{pot},\mathrm{clb}}$ the Clebsch scalar, $(\alpha_{\mathrm{clb}},\beta_{\mathrm{clb}})$ the Clebsch pair; $\omega_{\imath\jmath}$ the vorticity two-form, $\vec E_{\mathrm{vrt}}=(\omega_{01},\omega_{02},\omega_{03})$ its electric part, $\vec B_{\mathrm{vrt}}=(\omega_{23},\omega_{31},\omega_{12})$ its magnetic part; $\digamma_{\mathrm{vel}}$ a velocity potential; $\vec e_{\mathrm{mic},i}$ the material triad, $\chi_{\mathrm{mic},\imath}$ its infinitesimal rotation vector, $\kappa_{\imath\jmath}$ the wryness; $\sigma_{ij}$ the stress, $\mu_{\mathrm{cpl},ij}$ the couple stress, $\tau_i$ the torque density, $\varepsilon_{\imath\jmath\ell}$ the Levi-Civita symbol; $\vec v$ velocity, $\vec\omega_{\mathrm{vrt}}$ vorticity vector, $\mathcal H$ the helicity, $\mathrm{d}V$ the volume element.

## The Load-Bearing Ideas

### 1. The Clebsch representation: three functions, one of which carries all the vorticity

In the Clebsch–Lin form $v_{\Phi,\imath}=\frac{\partial\xi_{\mathrm{pot},\mathrm{clb}}}{\partial R_{\imath}}+\alpha_{\mathrm{clb}}\frac{\partial\beta_{\mathrm{clb}}}{\partial R_{\imath}}$ a velocity one-form with vorticity uses three functions in place of a gradient's one. Taking the exterior derivative, $\omega_{\imath\jmath}=\frac{\partial v_{\Phi,\jmath}}{\partial R_{\imath}}-\frac{\partial v_{\Phi,\imath}}{\partial R_{\jmath}}=\frac{\partial\alpha_{\mathrm{clb}}}{\partial R_{\imath}}\frac{\partial\beta_{\mathrm{clb}}}{\partial R_{\jmath}}-\frac{\partial\alpha_{\mathrm{clb}}}{\partial R_{\jmath}}\frac{\partial\beta_{\mathrm{clb}}}{\partial R_{\imath}}$, so $\omega=\mathrm{d}\alpha_{\mathrm{clb}}\wedge\mathrm{d}\beta_{\mathrm{clb}}$ and the scalar $\xi_{\mathrm{pot},\mathrm{clb}}$ drops out: the pair carries all the vorticity, the scalar none. The pair is not a trick but the general solution of the closure question: asking $v_{\Phi,\imath}=\partial_{\imath} S$ is asking a one-form to be exact, one function's worth of data.

### 2. The rank of the vorticity and its test

The vorticity is a two-form, and in four dimensions its rank is $0$, $2$ or $4$: rank zero is the closed one-form, rank two is the wedge of two one-forms, rank four is neither. The test splits $\omega$ into an electric and a magnetic part, $\vec E_{\mathrm{vrt}}=(\omega_{01},\omega_{02},\omega_{03})$ and $\vec B_{\mathrm{vrt}}=(\omega_{23},\omega_{31},\omega_{12})$, and finds $\omega\wedge\omega=(\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}})\mathrm{d}V$ and $\det\omega=(\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}})^{2}$, both checked symbolically on a general antisymmetric array — so simplicity is $\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}}=0$ and the rank is four exactly when that product is not zero.

| Rank of $\omega$ | Condition | Potentials | What it costs |
| --- | --- | --- | --- |
| $0$ | $\omega=0$ | $\xi_{\mathrm{pot},\mathrm{clb}}$ alone | one function |
| $2$ | $\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}}=0$ | $\xi_{\mathrm{pot},\mathrm{clb}}$, $\alpha_{\mathrm{clb}}$, $\beta_{\mathrm{clb}}$ | three functions |
| $4$ | $\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}}\ne0$ | two pairs | five functions |

A potential flow is the first row and nothing else: its velocity is $\partial_{\imath}\digamma_{\mathrm{vel}}$, a closed one-form, so rank zero exactly and its vorticity vanishes identically. In three spatial dimensions the third row does not occur, which is why a Galilean fluid cannot show the effect: a two-form there has three independent components and its four-form vanishes identically, so every Galilean vorticity is simple. A projected vorticity is always simple, $\omega_{\mathrm{vrt}}\wedge\omega_{\mathrm{vrt}}=0$, so the rank of a vorticity is two; the rank-four row belongs to the raw derivative and to the acceleration, since the four-form of the whole derivative is proportional to $v_\Phi\wedge a\wedge\omega_{\mathrm{vrt}}$. The rank is one scalar of the flow, decidable on any solution.

### 3. The spinning fluid: a second vorticity and an antisymmetric stress

A medium carrying an orientation at each material point is a Cosserat (micropolar) medium: its kinematics are a position field and, independently, a triad $\vec e_{\mathrm{mic},i}$ that rotates as the point moves. It has two vorticities where the classical fluid has one: the curl of the velocity, and the wryness $\kappa_{\imath\jmath}=\frac{\partial\chi_{\mathrm{mic},\jmath}}{\partial R_{\imath}}-\frac{\partial\chi_{\mathrm{mic},\imath}}{\partial R_{\jmath}}$ with $\chi_{\mathrm{mic},\imath}$ the triad's infinitesimal rotation vector — a medium whose triad is constant is a classical fluid, one whose triad varies has a second vorticity the velocity knows nothing about. Its stress is not symmetric, and the antisymmetry is a torque, not a force: with $\mu_{\mathrm{cpl},ij}$ the couple stress and $\tau_i=\varepsilon_{\imath\jmath\ell}\sigma_{j\imath}$ the torque density, the moment balance is $\partial_j\mu_{\mathrm{cpl},ij}=-\tau_i$. With no couple stress the stress is symmetric and the fluid classical; with one, the antisymmetric part is fixed by the couple stress's divergence and is a density of internal angular momentum. The count is seven data — mass density, velocity, orientation triad, $1+3+3=7$ — and eight with the internal energy. The wryness is what a triad contributes and a velocity cannot: a medium can be at rest with non-zero $\kappa_{\imath\jmath}$, as a solid with disclinations or a twisted liquid crystal does, and the macro-vorticity is blind to it.

### 4. The classical fluid as the constrained case

| Case | Velocity | Orientation | Vorticity rank | Stress |
| --- | --- | --- | --- | --- |
| Potential flow | a gradient | none | $0$ | symmetric |
| Classical rotational fluid | a Clebsch field | none | $2$ in three dimensions | symmetric |
| Cosserat medium | a Clebsch field or any field | an independent triad | $0$, $2$ or $4$ | antisymmetric |

The classical fluid is not a different theory but the constrained Cosserat medium: if the microrotation is not independent but carried and rotated by the deformation, the couple stress is determined by the velocity and the medium reduces — the observation of Cosserat and Cosserat, and later Koiter. The reduction takes two independent steps, which the table separates; the middle row is the one the fluid layer carries, since Euler and continuity, the vorticity form, viscosity, the equation of state and the reverse maps are all written for a medium with a velocity and no triad. So a potential flow is not the general case but its lowest member, with the smallest value of every entry in the table.

### 5. What the criterion becomes, and the invariant

The first two clauses merge: "the velocity is a gradient" and "the flow is irrotational" are one clause, the general form being a statement about the vorticity's rank. The third clause becomes two, the second being the couple stress's: "every force is a gradient" is about the longitudinal part of the stress, and a medium with orientation departs in the transverse part. The fourth clause is untouched and decides whether the fluid reads a free or an interacting equation: a potential that is a function of the density makes the wave equation nonlinear, one that is not makes it linear. So the criterion generalises towards more structure, not less, and the scalar case is the member with one potential, no triad and a symmetric stress. The conserved quantity of the rank-zero case is the circulation, fixed only by boundary conditions; its general counterpart is the helicity $\mathcal H=\int\vec v\cdot\vec\omega_{\mathrm{vrt}}\,\mathrm{d}V$, conserved for a barotropic inviscid flow and not for a general one; for a medium with orientation the invariant is built from spin and vorticity together. The change from a topological invariant to a differential one is the right expectation and not a loss.

## What the Article Does Not Claim

It does not claim any given flow reaches the rank-four row: the condition is the acceleration's alignment with the vorticity, the test is written down, and no solution of a field equation is examined. It does not claim a potential flow is the only fluid satisfying the four-item criterion: the Gross–Pitaevskii fluid also does, being irrotational, and the fourth clause distinguishes them. It does not claim the spinning fluid's helicity is the axial charge: that identification is quoted from the literature and not derived. It does not claim a particular Cosserat constitutive law is right for a given medium: the kinematics is fixed and the closure is open. It does not claim the rank-four case occurs in a Galilean fluid: every two-form in three dimensions is simple. It does not claim the orientation medium is more than kinematics and stress: identifying it with a Weyssenhoff–Raabe spin fluid is an identification of kinematics and stress, and a constitutive law would be a further statement.

## Five-Sentence Summary

1. A rotational velocity still has a potential representation, but the Clebsch form costs three functions and its vorticity is the wedge of the pair.
2. Two-forms are classified by rank $0$, $2$ or $4$, tested by $\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}}$, and a Galilean fluid can only reach ranks zero and two.
3. A Cosserat medium carries an independent triad, giving it a second vorticity, a couple stress and seven data at a point.
4. The classical fluid is the constrained Cosserat medium whose triad is tied to the velocity gradient, so potential flow is the lowest member of a hierarchy.
5. The criterion generalises towards more structure, and the circulation's general counterpart is the helicity, conserved only for barotropic inviscid flow.

## One-Sentence Version

The Clebsch potentials cost three functions and carry all the vorticity in a wedge, the vorticity's rank classifies what a flow can be, and the classical fluid is the constrained case of an orientation-carrying medium with a second vorticity and an antisymmetric stress.

## What This Simplification Omits

- The four-form check details; the acceleration/vorticity rank argument in full; the relativistic spin-fluid discussion; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the Clebsch representation and its vorticity identity; both tables with all rows; the rank test and the three-dimensional remark; the Cosserat kinematics, moment balance and count; the criterion's rewriting; the helicity; every non-claim.
