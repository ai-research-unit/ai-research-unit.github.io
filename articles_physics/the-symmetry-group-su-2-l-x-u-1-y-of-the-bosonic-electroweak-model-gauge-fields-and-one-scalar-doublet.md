# __The Symmetry Group SU(2)_L × U(1)_Y of the Bosonic Electroweak Model: Gauge Fields and One Scalar Doublet__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-symmetry-group-su-2-l-x-u-1-y-of-the-bosonic-electroweak-model-gauge-fields-and-one-scalar-doublet_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak model has gauge group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ and one scalar doublet of hypercharge $\tfrac12$. Four connections gauge the group; the neutral vacuum component breaks it to $\mathrm{U}(1)_{\mathrm{em}}$.

**The answer.**

$$
\boxed{\;
G=\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y,\qquad
H\sim(\mathbf2,\tfrac12),\qquad
Q=T_3+Y,\qquad
G\longrightarrow \mathrm{U}(1)_{\mathrm{em}}\;}
$$

The group has dimension $3+1=4$. Three generators are broken by the vacuum and one unbroken combination survives, the photon's $\mathrm{U}(1)_{\mathrm{em}}$.

## The Group and the Representations

**The gauge algebra.** $\mathfrak{su}(2)\oplus\mathfrak u(1)$ has dimension $4$. The three $\mathfrak{su}(2)_L$ generators $\tau_a=\tfrac12\sigma_a$ obey $[\tau_a,\tau_b]=i\epsilon_{abc}\tau_c$; the hypercharge generator $Y$ commutes with them.

**The fields.** The gauge fields are the four connections $W_{a,\imath}$ ($a=1,2,3$) and $B_{\imath}$, with couplings $g$ and $g_{\mathrm Y}$. The scalar is one complex doublet

$$
H=\begin{pmatrix}H_{+}\\ H_{0}\end{pmatrix},
\qquad
T_3(H_{+})=\tfrac12,\quad T_3(H_{0})=-\tfrac12,\quad
Y_{\mathrm{hch}}=+\tfrac12 .
$$

The electric charges are $Q(H_{+})=+1$ and $Q(H_{0})=0$.

**Why the hypercharge is $\tfrac12$.** The normalization is fixed in the Standard Model by the observed charges and by the requirement that the neutral component acquire a vacuum expectation value without breaking electromagnetism. In this category the assignment is an input; the anomaly conditions that constrain it in the parent are empty because there are no chiral spin-half fields.

## The Covariant Derivative

$$
D_{\imath} H=\partial_{\imath} H+i g\,\tau_aW_{a,\imath} H+i g_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H.
$$

On the neutral vacuum direction $H_0=(0,v/\sqrt2)^T$, $Q H_0=(T_3+Y)H_0=0$, while the orthogonal three generators act nontrivially. That alignment is the whole breaking pattern.

## The Four Connections and Their Curvatures

| Connection | Generator | Curvature | Coupling |
|---|---|---|---:|
| $W_{1,\imath},W_{2,\imath},W_{3,\imath}$ | $\tau_a=\tfrac12\sigma_a$ | $F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ | $g$ |
| $B_{\imath}$ | $Y$ | $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$ | $g_{\mathrm Y}$ |

The non-abelian curvature contains the self-interactions of the three $W$ connections; the abelian curvature has no commutator term.

## The Broken Basis

After symmetry breaking the neutral connections mix by the Weinberg angle,

$$
\begin{pmatrix}Z_{\imath}\\ A_{\imath}\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W_{3,\imath}\\ B_{\imath}\end{pmatrix},
\quad
\cos\theta_W=\frac{g}{\sqrt{g^2+g_{\mathrm Y}^2}},
\quad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}}.
$$

The charged combinations are $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$. The surviving massless field is $A_{\imath}$ with $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the massive neutral field is $Z_{\imath}$. The four connections are the same four fields before and after the rotation.

## No Colour and No Spin-Half Content

The group has no $\mathrm{SU}(3)_c$ factor, no gluon and no colour index. Its representations are the adjoint of $\mathrm{SU}(2)_L$, the singlet of $\mathrm{U}(1)_Y$, and the doublet $H$. There is no spin-half representation, so no chiral gauge anomaly sum exists; the anomaly condition is empty.

## The Algebra, Normalisations and Transformation Laws

The Lie algebra $\mathfrak{su}(2)\oplus\mathfrak u(1)$ has four real generators. The three $\mathfrak{su}(2)_L$ generators are $\tau_a=\tfrac12\sigma_a$ with $[\tau_a,\tau_b]=i\epsilon_{abc}\tau_c$ and $\operatorname{tr}(\tau_a\tau_b)=\tfrac12\delta_{ab}$; the hypercharge generator $Y$ commutes with all of them. A group element acts on the doublet as

$$
U(x)=\exp\!\bigl(i\alpha_a(x)\tau_a+i\beta(x)Y\bigr),
\qquad
H(x)\to U(x)H(x).
$$

The connection transforms as $W_{a,\imath}\tau_a\to U W_{a,\imath}\tau_a U^{-1}+\frac{i}{g}(\partial_{\imath} U)U^{-1}$ in the fundamental representation, and $B_{\imath}\to B_{\imath}-\frac{1}{g_{\mathrm Y}}\partial_{\imath}\beta$. The curvature tensors

$$
F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath},
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}
$$

transform homogeneously, $F_{a,\imath\jmath}\tau_a\to U F_{a,\imath\jmath}\tau_a U^{-1}$ and $B_{\imath\jmath}\to B_{\imath\jmath}$. The covariant derivative $D_{\imath}=\partial_{\imath}+i g\tau_aW_{a,\imath}+i g_{\mathrm Y}Y B_{\imath}$ transforms as $D_{\imath}\to U D_{\imath} U^{-1}$ on the doublet, so $(D_{\imath} H)^\dagger D_{\imath} H$ is invariant. These transformation laws are the definition of the gauge symmetry in the category and fix the relative sign and normalisation of the couplings.

The group is non-abelian because of the $\mathrm{SU}(2)_L$ factor; its structure constants are $\epsilon_{abc}$, and the curvature contains the quadratic term $g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$. The $\mathrm{U}(1)_Y$ factor is abelian, so $B_{\imath\jmath}$ has no self-interaction. The direct product is a product because $Y$ commutes with $\tau_a$; there is no mixed structure constant and no mixed curvature term. The absence of a mixed term is a consequence of the group, not of a choice of parameters.

## Representations, Hypercharge and Electric Charge

The field representations are the adjoint $\mathbf3$ for $W_{a,\imath}$ (hypercharge zero), the singlet $\mathbf1$ for $B_{\imath}$ (hypercharge zero), and the fundamental $\mathbf2$ with $Y_{\mathrm{hch}}=\tfrac12$ for the scalar doublet. The scalar components are

$$
H=\begin{pmatrix}H_{+}\\ H_{0}\end{pmatrix},
\qquad
T_3(H_{+})=\tfrac12,\quad T_3(H_{0})=-\tfrac12,
\qquad
Q=T_3+Y.
$$

Thus $Q(H_{+})=\tfrac12+\tfrac12=+1$ and $Q(H_{0})=-\tfrac12+\tfrac12=0$. The conjugate fields have the opposite charges: $Q(H_{-})=-1$, $Q(H^{0*})=0$. The neutral component $H_{0}$ is the only component that can acquire a real vacuum expectation value without breaking electric charge; a vacuum expectation value in $H_{+}$ would break $\mathrm{U}(1)_{\mathrm{em}}$ and give the photon a mass. The choice $v\ne0$ in the neutral direction therefore defines the residual symmetry.

The hypercharge assignment is an input of this category. In the parent Standard Model it is selected together with the chiral fermion representations by anomaly cancellation and by the known electric charges of the matter fields. Here there are no chiral spin-half fields, so the anomaly sums vanish identically and do not constrain $Y_{\mathrm{hch}}$. The normalisation $Y_{\mathrm{hch}}=\tfrac12$ is nevertheless the one that gives the observed quark and lepton charges in the parent and gives integer charges to the scalar components through $Q=T_3+Y$; changing it would change the photon coupling and the relation between $e$, $g$ and $g_{\mathrm Y}$. In the category it is part of the definition of the particular case.

## Curvatures, Signs and the Free Limit

The sign conventions in $D_{\imath}$ and $F_{a,\imath\jmath}$ are tied together. With $D_{\imath}=\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}YB_{\imath}$, one finds

$$
[D_{\imath},D_{\jmath}]H=ig\tau_aF_{a,\imath\jmath}H+ig_{\mathrm Y}Y B_{\imath\jmath}H,
$$

so the curvature defined above is the one that appears in the commutator. Under $g\to0$ and $g_{\mathrm Y}\to0$, the four connections become four independent abelian Maxwell fields; the covariant derivative becomes the ordinary derivative, the curvature becomes the abelian field strength, and the scalar kinetic term becomes the free kinetic term of four real massless scalars. The gauge symmetry is then absent, and the four connections have no self-interaction. At nonzero couplings the non-abelian curvature produces the two triple and four quartic gauge vertices; the abelian curvature produces no self-vertex. The gauge boson part of the action is therefore the standard Yang–Mills action for $\mathrm{SU}(2)_L$ plus Maxwell for $\mathrm{U}(1)_Y$.

The scalar kinetic term contains the interactions between the connections and the doublet. Writing $H=(\phi_1+i\phi_2,\phi_3+i\phi_4)^T/\sqrt2$ and expanding $(D_{\imath} H)^\dagger D_{\imath} H$ gives quadratic terms in the connections multiplied by $\phi_i\phi_j$ and linear terms in $W_{a,\imath}$ multiplied by $\phi_i\partial_{\imath}\phi_j$. The latter are the Goldstone–vector mixing terms that vanish in unitary gauge after the Goldstone fields are eaten; the former become the vector mass matrix after $\phi_3=v$. No independent gauge-scalar coupling appears, because the entire interaction is generated by the covariant derivative.

## The Broken Basis and the Residual Group

After the neutral component acquires $v$, the mass matrix for the neutral connections is

$$
\mathcal M_{\mathrm N}^2=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -g g_{\mathrm Y}\\
-g g_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix}
$$

in the $(W_{3},B)$ basis. It has eigenvalues $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$. The massless eigenvector is

$$
A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath},
\qquad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
$$

and the massive eigenvector is

$$
Z_{\imath}=\cos\theta_W W_{3,\imath}-\sin\theta_W B_{\imath},
\qquad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2}.
$$

The charged combinations $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$ have mass $M_W=\hat g\,v/2$. The surviving gauge transformation is generated by $Q=T_3+Y$; its coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W.
$$

The relation $M_W=M_Z\cos\theta_W$ follows from the two eigenvalues and defines the custodial parameter $\rho=M_W^2/(M_Z^2\cos^2\theta_W)=1$ at tree level. There is no independent mixing angle beyond $\theta_W$; it is fixed by the ratio of the two gauge couplings and runs only through their running.

## Quantum Consistency Without Colour or Spin-Half Fields

The gauge-fixing and ghost sector of the bosonic model has one ghost pair for each of the four connections in a covariant gauge, plus the standard Nielsen–Kallosh ghost if one chooses; these are unphysical anticommuting fields, not spin-half matter. They are required for the Slavnov–Taylor identity and for unitarity of the gauge-fixed amplitude, and they cancel the unphysical longitudinal and timelike polarisations. There are no matter ghosts and no colour ghosts.

The perturbative gauge anomaly is absent because there are no chiral spin-half fields. The Wess–Zumino consistency condition forces any gauge anomaly to be a local dimension-four polynomial in the curvatures, and the only possible terms are the three listed in the article on the gauge identity; each coefficient is a sum over chiral fermions. With no chiral fermions all coefficients vanish. The global $\mathrm{SU}(2)_L$ anomaly is also absent in the sense that $\pi_4(\mathrm{SU}(2))=Z_2$ does not lead to a perturbative anomaly; the bosonic theory is consistent as a gauge theory. The topological structure $\pi_3(\mathrm{SU}(2))=Z$ remains and gives the sphaleron and winding-number sectors, but it does not produce a gauge anomaly without fermions.

The category has no $\mathrm{SU}(3)_c$ factor: there are no colour generators, no colour-indexed connection, no colour curvature and no colour ghost. The only non-abelian structure is $\mathrm{SU}(2)_L$, with its three generators and its adjoint connection. The absence of colour also means there is no strong CP angle and no colour contribution to any beta function or thermal potential. These are not extra assumptions; they follow from the stated field content and gauge group, and they distinguish the model sharply from the parent Standard Model and from QCD.

## Additional Structural Notes

## Normalisation and Consistency Remarks

The generator conventions used throughout the category are fixed so that the Pauli matrices $\tau_{a}$ obey $\tau_{a}\tau_{b}=\delta_{ab}+i\epsilon_{abc}\tau_{c}$ and $\operatorname{Tr}(\tau_{a}\tau_{b})=2\delta_{ab}$, with the $\mathrm{SU}(2)_L$ generators in the fundamental representation equal to $\tau_{a}/2$ and the covariant derivative $D_{\imath}=\partial_{\imath}+ig(\tau_{a}/2)W_{a,\imath}+ig_{\mathrm Y}YB_{\imath}$. The scalar doublet has hypercharge $Y=1/2$, so its electric charge matrix is $Q=T^3+Y=\operatorname{diag}(1,0)$ in the convention where the upper component is the charged field and the lower component is neutral in the vacuum. The gauge couplings $g,g_{\mathrm Y}$ and the vacuum expectation value $v$ define the tree-level masses $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, and the electromagnetic coupling is $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$.

Because the bosonic content has no chiral spin-half fields, all triangle anomaly coefficients are identically zero: there are no fermion lines to trace and no left-right hypercharge asymmetry. The only fields in loops are the gauge connections, the ghosts and the scalar doublet, and the scalar is a real representation of the gauge group in the sense that its contribution to the gauge anomaly vanishes. The theory is therefore consistent without any anomaly-cancellation condition; the price is the absence of the fermion and Yukawa sectors that the Standard Model parent supplies.

## Standing

This is the Standard Model's electroweak group with the color factor and spin-half content deleted. The parent treatment is [The Symmetry Group SU(2)\_L × U(1)\_Y of the Electroweak Force](the-symmetry-group-su2l-times-u1y-of-the-electroweak-force.html) and [The Electroweak Symmetry Group and the Hypercharge Assignment](the-electroweak-symmetry-group-and-the-hypercharge-assignment.html).

## Checks

1. $\dim(\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y)=3+1=4$.
2. Four connections: $W_{1},W_{2},W_{3},B$.
3. One doublet of hypercharge $\tfrac12$, four real components.
4. $Q=T_3+Y$: charges $+1$ and $0$.
5. $Q H_0=0$: the vacuum preserves one $\mathrm{U}(1)$.
6. $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $M_A=0$.
7. No colour factor, no gluon and no spin-half representation.

## Summary

The bosonic electroweak model is an $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ gauge theory with four connections and one complex doublet of hypercharge $\tfrac12$. The electric charge is $Q=T_3+Y$; the neutral vacuum component is annihilated by $Q$, leaving $\mathrm{U}(1)_{\mathrm{em}}$ unbroken.

The mass basis is the photon $A$, the massive $Z$ and the charged pair $W_{\pm}$, with $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The group has no colour factor and no spin-half representation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tau_a$ | $\tfrac12\sigma_a$, the $\mathrm{SU}(2)_L$ generators |
| $Y$ | Hypercharge generator |
| $Q=T_3+Y$ | Electric charge |
| $W_{a,\imath}$, $B_{\imath}$ | The four connections |
| $\theta_W$ | Weinberg angle |
| $e$ | Electromagnetic coupling |

## Further Reading

- [The Electroweak Symmetry Group and the Hypercharge Assignment](the-electroweak-symmetry-group-and-the-hypercharge-assignment.html). The parent's derivation.
- [The Fields and Admissible Terms of the Bosonic Electroweak Model](the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list.html). The field and operator list.
- [Bosonic Electroweak Symmetry Breaking](bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The breaking and masses.
