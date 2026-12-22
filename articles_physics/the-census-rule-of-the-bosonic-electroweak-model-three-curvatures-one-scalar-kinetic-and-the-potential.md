# __The Census Rule of the Bosonic Electroweak Model: Three Curvatures, One Scalar Kinetic and the Potential__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the broken phase the bosonic electroweak list has a simple census: three curvature terms, one scalar kinetic term, the scalar mass and self-interactions, and the two vector masses.

**The answer.**

$$
\boxed{\;
\text{pieces }=11=3+8,\qquad
\text{rows }=13=11+2,\qquad
\text{vertices }=17=11+6,\qquad
\text{parameters }=4\;}
$$

The three curvature terms are the broken-basis count: the charged $W$ pair is one complex curvature term, the $Z$ is one real term and the photon is one real term. In the symmetric basis the same four connections appear as the two invariants $F_{a}F_{a}$ and $B^2$; the rotation trades two symmetric invariants for three mass-basis kinetic terms and must not be double-counted.

## Why Three Curvatures

| Basis | Kinetic terms | Count |
|---|---|---:|
| Symmetric | $-\tfrac14F_{a,\imath\jmath}F_{a,\imath\jmath}$, $-\tfrac14B_{\imath\jmath}B_{\imath\jmath}$ | $2$ invariants for $4$ connections |
| Broken | $-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}$, $-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}$, $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | $3$ curvature terms for $4$ fields |

$W_{+}$ and $W_{-}$ are conjugates and make one complex term; the photon and $Z$ are two real neutral terms. Both descriptions are the same Lagrangian and the same four connections.

## The Census of the Broken Phase

The eleven pieces are the three curvatures, the scalar kinetic term $\tfrac12(\partial h)^2$, the scalar mass $-\tfrac12m_h^2h^2$, the four Higgs–vector interactions $hW_{+}W_{-}$, $hZZ$, $h^2W_{+}W_{-}$, $h^2ZZ$, and the two Higgs self-interactions $h^3$, $h^4$. The two vector masses are rows but not invariants of the unbroken group.

| Group | Rows | Contents |
|---|---:|---|
| curvatures | $3$ | $W_{\pm}$, $Z$, photon |
| scalar kinetic and mass | $2$ | $\tfrac12(\partial h)^2$, $-\tfrac12m_h^2h^2$ |
| Higgs–vector | $4$ | $hW_{+}W_{-}$, $hZZ$, $h^2W_{+}W_{-}$, $h^2ZZ$ |
| Higgs self | $2$ | $h^3$, $h^4$ |
| vector masses | $2$ | $W$ and $Z$ |
| **total rows** | **$13$** | eleven pieces plus two Proca masses |

**Vertices.** Six gauge self-structures sit inside the curvatures: the two triples $\gamma W_{+}W_{-}$ and $ZW_{+}W_{-}$ and the four quartics $W_{+}W_{-}W_{+}W_{-}$, $W_{+}W_{-}AA$, $W_{+}W_{-}ZZ$, $W_{+}W_{-}AZ$. They are vertices, not separate pieces. The vertex total is $11+6=17$.

**Constants.** Four: $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$. All vector masses and Higgs couplings follow from them.

## Symmetric versus Broken Counts

| Count | Symmetric basis | Broken basis |
|---|---:|---:|
| gauge kinetic invariants | $2$ | $3$ curvature terms |
| scalar operators | $2$ potential terms + $1$ kinetic | $1$ kinetic + $1$ mass + $6$ interactions |
| pieces | $5$ | $11$ |
| rows with vector masses | $5$ | $13$ |
| parameters | $4$ | $4$ |

The difference is the expansion of the scalar kinetic term and the potential into the physical mass basis; the field content and parameter count are unchanged.

## Deriving Each Row of the Census

The census rule can be derived directly from the symmetric density. The gauge part has two invariants, $-\tfrac14F_{a,\imath\jmath}F_{a,\imath\jmath}$ and $-\tfrac14B_{\imath\jmath}B_{\imath\jmath}$. After the neutral rotation

$$
\begin{pmatrix}Z_{\imath}\\ A_{\imath}\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W_{3,\imath}\\ B_{\imath}\end{pmatrix},
\qquad
W_{\pm,\imath}=\frac{W_{1,\imath}\mp iW_{2,\imath}}{\sqrt2},
$$

the quadratic gauge action becomes

$$
-\frac12 W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14 Z_{\imath\jmath}Z_{\imath\jmath}
-\frac14 F_{\imath\jmath}F_{\imath\jmath}.
$$

The charged pair contributes one complex curvature term because $W_{-,\imath\jmath}$ is the complex conjugate of $W_{+,\imath\jmath}$; the neutral sector contributes two real terms, one for the massive $Z$ and one for the massless photon. This gives the count three curvature terms for four connections. The rotation is orthogonal, so it does not change the number of physical fields; it only reorganises the two neutral connections into a mass eigenbasis.

The scalar kinetic term in the symmetric basis is $(D_{\imath} H)^\dagger D_{\imath} H$. Inserting $H=(0,(v+h)/\sqrt2)^T$ and the neutral rotation gives

$$
(D_{\imath} H)^\dagger D_{\imath} H
=\frac12(\partial_{\imath} h)^2
+M_W^2 W_{+,\imath} W_{-,\imath}
+\frac12M_Z^2 Z_{\imath} Z_{\imath}
+\frac{m_h^2}{2v}h\,W_{+,\imath} W_{-,\imath}
+\frac{m_h^2}{2v}h^2 W_{+,\imath} W_{-,\imath}
+\frac{m_h^2}{4v^2}h^2 Z_{\imath} Z_{\imath}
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

- three curvature terms: $W_{\pm}$, $Z$ and $A$;
- one scalar kinetic term $\tfrac12(\partial h)^2$;
- one scalar mass term $-\tfrac12m_h^2h^2$;
- four Higgs–vector interactions: $hW_{+}W_{-}$, $hZZ$, $h^2W_{+}W_{-}$, $h^2ZZ$;
- two Higgs self-interactions: $h^3$, $h^4$.

These account for all terms that are not simply quadratic vector mass terms. Adding the two vector mass rows $M_W^2W_{+}W_{-}$ and $\tfrac12M_Z^2Z^2$ gives thirteen rows. The difference between pieces and rows is therefore exactly two, the number of massive vector species. There is no row for the photon mass because it is zero; there is no row for a Goldstone mass because the Goldstones are eaten; there is no row for a fermion mass because there are no spin-half fields.

The vertices are counted separately from the pieces because the curvature terms are not single monomials in the broken basis: expanding $W_{+,\imath\jmath}W_{-,\imath\jmath}$ produces derivative terms plus cubic and quartic interactions among the broken-basis vectors, and expanding $Z_{\imath\jmath}Z_{\imath\jmath}$ and $F_{\imath\jmath}F_{\imath\jmath}$ produces the photon and $Z$ self-interactions and mixed $AZW_{+}W_{-}$ terms. The six gauge self-structures are:

$$
\gamma W_{+}W_{-},\quad ZW_{+}W_{-},\quad W_{+}W_{-}W_{+}W_{-},\quad W_{+}W_{-}AA,\quad W_{+}W_{-}ZZ,\quad W_{+}W_{-}AZ.
$$

They are not new pieces because their coefficients are fixed by the gauge couplings and the rotation angle; they are vertices inside the three curvature terms. Adding the six gauge structures to the eleven broken pieces gives $17$ vertices when the vector mass rows are not counted separately and the Higgs–vector and Higgs self terms are counted as pieces.

The parameter count is four: $(g,g_{\mathrm Y},v,m_h)$ or equivalently $(e,\theta_W,v,m_h)$. The two curvature terms fix the two gauge couplings; the scalar kinetic term fixes the normalisation of $v$; the potential fixes $m_h$ and $\lambda$ with $\lambda=m_h^2/(2v^2)$. The vector masses, the Higgs cubic and quartic and all Higgs–vector couplings are predictions of these four. This is why the row and vertex counts do not grow with new parameters: every displayed coefficient is a function of the four inputs.

## Why Two Bases Give Different Counts

The symmetric basis has two gauge kinetic invariants and one scalar kinetic term, while the broken basis has three curvature terms and separates the scalar kinetic term into a radial kinetic term plus mass and interaction terms. The difference is a change of variables in field space and a choice of how to display the quadratic terms. In the symmetric basis the scalar has four real components and the gauge connections are massless; in the broken basis one scalar component is the radial Higgs, three are eaten, and the gauge fields are mass eigenstates. The number of physical degrees of freedom is unchanged: $8$ vector polarisations plus $4$ scalars in the symmetric phase, and $11$ massive/ massless vector polarisations plus $1$ Higgs in the broken phase.

There is a second, more formal reason for the different gauge kinetic counts. In the symmetric basis, the four connections are the components of an $\mathrm{SU}(2)_L$ triplet and a $\mathrm{U}(1)_Y$ singlet, and the two invariant contractions are $F_{a}F_{a}$ and $B^2$. In the broken basis, the four connections are the real fields $W_{+}$, $W_{-}$, $Z$ and $A$; the complex combination $W_{+}W_{-}$ is one term, while $Z^2$ and $A^2$ are two real terms. The count of three is therefore a count of irreducible real representations after the rotation, not a claim that a new gauge invariant has appeared. If one kept the unbroken basis, the count of two invariants would be the natural one; if one uses the mass basis, the count of three curvature terms is the natural one. Both descriptions have the same action.

## Comparison with the Parent Standard Model Census

The parent Standard Model census has additional rows for the colour curvature, the gluon self-interactions, the quark and lepton kinetic terms, the Yukawa couplings, the fermion masses, the CKM and PMNS parameters and the theta angle. In the bosonic electroweak category all of those rows are deleted. The surviving rows are the four electroweak connections, the one scalar doublet and the potential; the only self-interactions are those inside the three broken-basis curvature terms; and the only interactions of the scalar are those generated by the covariant derivative and the potential. The count of eleven pieces, thirteen rows and seventeen vertices is therefore the parent counting restricted to the bosonic electroweak sector, with no new operator and no altered coefficient.

The comparison also clarifies why there is no separate row for a scalar cubic or quartic coupling: in the parent those couplings are likewise fixed by $m_h$ and $v$, not independent; the top Yukawa and the QCD theta angle add parameters to the parent but have no counterpart here. The four-parameter count is the minimal count compatible with the field content and renormalisability. The census rule is thus both a counting statement and a check on completeness: any additional term would either violate one of the retained symmetries, exceed dimension four, or require a deleted field or index.

## Consistency Checks

First, the sum $3+2+4+2=11$ reproduces all broken pieces. Second, adding the two vector masses gives $13$ rows. Third, the six gauge structures lie inside the three curvature terms, so adding them to the eleven pieces gives $17$ vertices. Fourth, the four parameters reproduce all masses and couplings through $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $\lambda=m_h^2/(2v^2)$, and the expansion of the scalar kinetic term. Fifth, the symmetric basis has five operators (two curvatures, one kinetic, two potential) and the broken basis has eleven pieces; the increase is explained by the expansion of the scalar kinetic term and potential and by the choice of mass eigenbasis, not by new parameters. Sixth, no row carries a colour index, a spin-half field, a Yukawa coupling, a theta angle or a mixing matrix. These checks are independent and together fix the census.

## Standing

The census rule is the Standard Model's [The Census Rule: Dimension Four, Residual Invariance, and One Canonical Term per Field](the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html), with colour, spin-half and Yukawa rows deleted. The broken content is [The Broken-Phase Content](the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs.html); the self-interactions are [The Gauge Self-Interactions](the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices.html).

## Checks

1. Broken-basis curvature terms: $3$ ($W_{\pm}$ complex, $Z$, photon).
2. Symmetric-basis invariants: $2$ ($F_{a}F_{a}$, $B^2$) for the same four connections.
3. Pieces: $3+2+4+2=11$.
4. Rows: $11+2=13$.
5. Vertices: $11+6=17$.
6. Parameters: $4$.
7. No colour, spin-half, Yukawa, theta or mixing row.

## Summary

In the broken phase the bosonic electroweak list has three curvature terms, one scalar kinetic term, one scalar mass, four Higgs–vector interactions, two Higgs self-interactions and two vector masses: eleven pieces and thirteen rows.

The three curvatures are the charged pair, $Z$ and photon; in the symmetric basis they are two invariants. Six gauge self-structures give seventeen vertices. The model has four parameters.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_{\pm,\imath}$, $Z_{\imath}$, $A_{\imath}$ | Broken-basis vector fields |
| $F_{\imath\jmath}$ | Photon curvature |
| $h$ | Physical scalar |
| $v$, $m_h$ | Vacuum value and scalar mass |
| $11$, $13$, $17$ | Pieces, rows, vertices |

## Further Reading

- [The Broken-Phase Content of the Bosonic Electroweak Model](the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs.html). The field count.
- [The Gauge Self-Interactions of the Bosonic Electroweak Model](the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices.html). The six structures.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The assembled list.
