# __The Matrix Groups on $\mathbb{R}^{3}$__

## Introduction

On $\mathbb{R}^{3}$ the matrix groups are $\mathrm{GL}_{3}(\mathbb{R})$, $\mathrm{SL}_{3}(\mathbb{R})$, and the orthogonal groups $\mathrm{O}(3)$, $\mathrm{SO}(3)$ of the Euclidean form and $\mathrm{O}(2,1)$, $\mathrm{SO}(2,1)$ of the Lorentzian form. This article treats their dimensions, components, parametrisations, Lie algebras and actions. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *Matrix Groups and Classical Groups*; the forms are *The Bilinear and Quadratic Forms on $\mathbb{R}^{3}$*.

## The Linear and the Special Linear Groups

**$\mathrm{GL}_{3}(\mathbb{R})$.** The invertible $3\times3$ matrices: open and dense in $M_{3}(\mathbb{R})$ of dimension $9$, two connected components cut by $\operatorname{sgn}(\det A)$. The polar decomposition $A=K H$ with $K\in\mathrm{O}(3)$ and $H$ positive definite symmetric gives $\mathrm{GL}_{3}(\mathbb{R})\simeq\mathrm{O}(3)$.

**$\mathrm{SL}_{3}(\mathbb{R})$.** $\{A:\det A=1\}$, dimension $8$, connected; its Lie algebra $\mathfrak{sl}_{3}(\mathbb{R})$ (traceless matrices, dimension $8$) is simple. The determinant $\mathrm{GL}_{3}\to\mathbb{R}^{\times}$ has kernel $\mathrm{SL}_{3}$.

**The centre and the action.** The centre of $\mathrm{GL}_{3}(\mathbb{R})$ is $\mathbb{R}^{\times}I$; the group of scalars acts on the projective plane trivially, and $\mathrm{PGL}_{3}(\mathbb{R})$ acts on $\mathbb{RP}^{2}$ by projective transformations.

## The Orthogonal Groups

**The Euclidean orthogonal group.** $\mathrm{O}(3)=\{A:A^{\mathsf T}A=I\}$ has dimension $3$ and two components:
- $\mathrm{SO}(3)=\{A\in\mathrm{O}(3):\det A=1\}$: dimension $3$, compact, connected; it is the group of rotations of $\mathbb{R}^{3}$, and $\mathrm{SO}(3)\cong\mathbb{RP}^{3}$ with $\pi_{1}(\mathrm{SO}(3))=\mathbb{Z}/2$, universal cover $\mathrm{SU}(2)\cong S^{3}$ (*The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*);
- the reflections in planes, $\det A=-1$: the matrices $A=I-2nn^{\mathsf T}$ for a unit normal $n$, parametrised by $n\in\mathbb{RP}^{2}$; every element of $\mathrm{O}(3)\setminus\mathrm{SO}(3)$ is a reflection in a plane composed with a rotation about the normal line (the improper rotations).

**The Lie algebra $\mathfrak{so}(3)$.** The skew-symmetric $3\times3$ matrices, dimension $3$, spanned by the generators of rotations about the axes, with bracket the cross product and Killing form negative definite; $\mathfrak{so}(3)$ is simple and compact, and is identified with $\mathbb{R}^{3}$ by $v\mapsto[v]_{\times}$ ($v\mapsto [v]_{\times}w=v\times w$) (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*). The exponential map $\exp:\mathfrak{so}(3)\to\mathrm{SO}(3)$ is surjective with kernel the angles of $2\pi$.

**The Lorentzian orthogonal group.** For $G=\operatorname{diag}(1,1,-1)$, $\mathrm{O}(2,1)=\{A:A^{\mathsf T}GA=G\}$ has dimension $3$ and four components; $\mathrm{SO}(2,1)$ has two components; the identity component $\mathrm{SO}^{+}(2,1)$ (preserving the time orientation) is connected and is isomorphic to $\mathrm{PSL}_{2}(\mathbb{R})$ via the adjoint action on the space of traceless $2\times2$ matrices. Its Lie algebra $\mathfrak{so}(2,1)\cong\mathfrak{sl}_{2}(\mathbb{R})$ is simple and non-compact: the two rotations generate a compact subgroup $\mathrm{SO}(2)$ and the boosts a non-compact part.

**The groups defined by a form.** For a form of inertia $(3,0)$ the isometry group is $\mathrm{O}(3)$ with identity component $\mathrm{SO}(3)$; for inertia $(2,1)$ it is $\mathrm{O}(2,1)$ with identity component $\mathrm{SO}^{+}(2,1)$; for inertia $(1,2)$ the same group after changing the sign of the form.

## The Lie Algebras and the Actions

**The Lie algebras.** $\mathfrak{gl}_{3}$ dimension $9$; $\mathfrak{sl}_{3}$ dimension $8$ simple; $\mathfrak{so}(3)$ dimension $3$ simple compact; $\mathfrak{so}(2,1)$ dimension $3$ simple non-compact. $\mathfrak{so}(3)$ and $\mathfrak{so}(2,1)$ are real forms of the complex simple algebra $\mathfrak{sl}_{2}(\mathbb{C})$ but are not isomorphic over $\mathbb{R}$: the Killing form of the first is negative definite, of the second indefinite.

**The actions.** $\mathrm{SO}(3)$ acts transitively on the unit sphere $S^{2}$, with stabiliser the rotations about the axis ($\mathrm{SO}(2)$); $\mathrm{SO}^{+}(2,1)$ acts on the hyperboloid $\{x:q(x)=-1\}\cong\mathbb{H}^{2}$ with stabiliser $\mathrm{SO}(2)$, identifying it with the isometry group of the hyperbolic plane; $\mathrm{SL}_{3}(\mathbb{R})$ acts transitively on $\mathbb{R}^{3}\setminus\{0\}$.

**Summary.** On $\mathbb{R}^{3}$: $\mathrm{GL}_{3}(\mathbb{R})$ has dimension $9$ and two components; $\mathrm{SL}_{3}(\mathbb{R})$ is connected of dimension $8$; $\mathrm{O}(3)$ has dimension $3$ and two components with $\mathrm{SO}(3)\cong\mathbb{RP}^{3}$ the rotations and universal cover $\mathrm{SU}(2)\cong S^{3}$; $\mathrm{O}(2,1)$ has dimension $3$ and four components with identity component $\mathrm{SO}^{+}(2,1)\cong\mathrm{PSL}_{2}(\mathbb{R})$.
