# __The Matrix Groups on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the matrix groups are $\mathrm{GL}_{4}(\mathbb{R})$, $\mathrm{SL}_{4}(\mathbb{R})$, the orthogonal group $\mathrm{O}(4)$, $\mathrm{SO}(4)$ of the Euclidean form, the Lorentzian groups $\mathrm{O}(3,1)$, $\mathrm{SO}(3,1)$, $\mathrm{SO}^{+}(3,1)$, and the groups $\mathrm{O}(2,2)$, $\mathrm{SO}(2,2)$ of the split form. This article treats their dimensions, components, covers, Lie algebras and actions. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *Matrix Groups and Classical Groups*; the forms are *The Bilinear and Quadratic Forms on $\mathbb{R}^{4}$*.

## The Linear and the Special Linear Groups

**$\mathrm{GL}_{4}(\mathbb{R})$.** The invertible $4\times4$ matrices: open and dense in $M_{4}(\mathbb{R})$ of dimension $16$, with two connected components cut by $\operatorname{sgn}(\det A)=+1$ and $-1$. The polar decomposition $A=K H$ with $K\in\mathrm{O}(4)$ and $H$ symmetric positive definite gives $\mathrm{GL}_{4}(\mathbb{R})\simeq\mathrm{O}(4)$: two copies of $\mathrm{SO}(4)$.

**$\mathrm{SL}_{4}(\mathbb{R})$.** $\{A:\det A=1\}$, dimension $15$, connected; its Lie algebra $\mathfrak{sl}_{4}(\mathbb{R})$ (traceless matrices, dimension $15$) is simple. The determinant $\mathrm{GL}_{4}\to\mathbb{R}^{\times}$ has kernel $\mathrm{SL}_{4}$.

**The projective group.** The centre of $\mathrm{GL}_{4}(\mathbb{R})$ is $\mathbb{R}^{\times}I$; $\mathrm{PGL}_{4}(\mathbb{R})$ acts on $\mathbb{RP}^{3}$ by projective transformations.

## The Orthogonal Groups

**The Euclidean orthogonal group.** $\mathrm{O}(4)=\{A:A^{\mathsf T}A=I\}$ has dimension $6$ and two components:
- $\mathrm{SO}(4)=\{A\in\mathrm{O}(4):\det A=1\}$: dimension $6$, compact, connected; it has fundamental group $\mathbb{Z}/2$ and universal cover
$$
\mathrm{SU}(2)\times\mathrm{SU}(2)\longrightarrow\mathrm{SO}(4),\qquad (q_{1},q_{2})\mapsto(x\mapsto q_{1}xq_{2}^{-1}),
$$
the kernel being $\{(1,1),(-1,-1)\}$; equivalently $\mathrm{SO}(4)\cong(S^{3}\times S^{3})/\{\pm(1,1)\}$;
- the reflections in hyperplanes, $\det A=-1$: $A=I-2nn^{\mathsf T}$ for a unit normal $n\in S^{3}$, parametrised by $n\in\mathbb{RP}^{3}$; every improper element is a reflection composed with a rotation fixing the normal line.

**The Lie algebra $\mathfrak{so}(4)$.** The skew-symmetric $4\times4$ matrices, dimension $6$, with bracket the commutator. It is semisimple and
$$
\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3),
$$
the two factors being the self-dual and the anti-self-dual halves of $\Lambda^{2}(\mathbb{R}^{4})^{*}$ under the Hodge star (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*, *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*). Each factor has Killing form negative definite; the exponential map is surjective onto $\mathrm{SO}(4)$ as a composition of the two surjective exponentials of the factors.

**The Lorentzian orthogonal group.** For $G=\operatorname{diag}(1,1,1,-1)$, $\mathrm{O}(3,1)=\{A:A^{\mathsf T}GA=G\}$ has dimension $6$ and four components; $\mathrm{SO}(3,1)$ has two, and the identity component (preserving the time orientation) is
$$
\mathrm{SO}^{+}(3,1)\cong\mathrm{PSL}_{2}(\mathbb{C}),
$$
the proper orthochronous Lorentz group, of dimension $6$; its universal cover is $\mathrm{SL}_{2}(\mathbb{C})$ (simply connected), and $\pi_{1}(\mathrm{SO}^{+}(3,1))=\mathbb{Z}/2$. The Lie algebra $\mathfrak{so}(3,1)$ (dimension $6$) is isomorphic to $\mathfrak{sl}_{2}(\mathbb{C})$ as a real Lie algebra; its complexification is $\mathfrak{sl}_{2}(\mathbb{C})\oplus\mathfrak{sl}_{2}(\mathbb{C})$, with real forms $\mathfrak{so}(4)$ (compact), $\mathfrak{so}(3,1)$ (the realification of $\mathfrak{sl}_{2}(\mathbb{C})$) and $\mathfrak{so}(2,2)$ ($\mathfrak{sl}_{2}(\mathbb{R})\oplus\mathfrak{sl}_{2}(\mathbb{R})$) (*The Lorentzian Metric on $\mathbb{R}^{3,1}$*).

**The split form of inertia $(2,2)$.** $\mathrm{O}(2,2)$ has dimension $6$ and four components; $\mathrm{SO}(2,2)$ has two; the identity component has Lie algebra $\mathfrak{so}(2,2)\cong\mathfrak{sl}_{2}(\mathbb{R})\oplus\mathfrak{sl}_{2}(\mathbb{R})$ and is the identity component of the isometry group of the product of two hyperbolic planes. The Hodge star on $2$-forms at $(2,2)$ has square $+1$ and the same self-dual split as the Euclidean case.

**The groups defined by a form.** For a form of inertia $(4,0)$ the isometry group is $\mathrm{O}(4)$ with identity component $\mathrm{SO}(4)$; for $(3,1)$ the group $\mathrm{O}(3,1)$ with identity component $\mathrm{SO}^{+}(3,1)$; for $(2,2)$ the group $\mathrm{O}(2,2)$ with identity component the connected part; for $(1,3)$ and $(0,4)$ the same after changing the sign of the form.

## The Lie Algebras and the Actions

**The Lie algebras.** $\mathfrak{gl}_{4}$ dimension $16$; $\mathfrak{sl}_{4}$ dimension $15$ simple; $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ dimension $6$; $\mathfrak{so}(3,1)\cong\mathfrak{sl}_{2}(\mathbb{C})$ dimension $6$ simple over $\mathbb{R}$; $\mathfrak{so}(2,2)\cong\mathfrak{sl}_{2}(\mathbb{R})\oplus\mathfrak{sl}_{2}(\mathbb{R})$ dimension $6$. The last two are the non-compact real forms of the complex $\mathfrak{sl}_{2}\oplus\mathfrak{sl}_{2}$, while $\mathfrak{so}(4)$ is the compact one.

**The actions.** $\mathrm{SO}(4)$ acts transitively on $S^{3}$ with stabiliser $\mathrm{SO}(3)$ (the rotations fixing a point); $\mathrm{SO}^{+}(3,1)$ acts on the hyperboloid $\{x:q(x)=-1\}\cong\mathbb{H}^{3}$ as its isometry group; $\mathrm{SO}(4)$ also acts on the two families of planes: the factors $\mathrm{SU}(2)$ act on the two sphere factors; the self-dual and anti-self-dual planes are the two orbits (*The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*).

**The rotations at $n=4$.** A rotation of $\mathbb{R}^{4}$ has two characteristic angles; the simple rotations fix a plane and the isoclinic rotations act with equal angles on orthogonal planes. The double cover $(q_{1},q_{2})\mapsto(x\mapsto q_{1}xq_{2}^{-1})$ expresses this through the left and right multiplications by unit quaternions.

**Summary.** On $\mathbb{R}^{4}$: $\mathrm{GL}_{4}(\mathbb{R})$ has dimension $16$ and two components; $\mathrm{SL}_{4}(\mathbb{R})$ is connected of dimension $15$; $\mathrm{O}(4)$ has dimension $6$ and two components with $\mathrm{SO}(4)\cong(S^{3}\times S^{3})/\{\pm(1,1)\}$ and $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$; $\mathrm{O}(3,1)$ has four components with $\mathrm{SO}^{+}(3,1)\cong\mathrm{PSL}_{2}(\mathbb{C})$ covered by $\mathrm{SL}_{2}(\mathbb{C})$; $\mathrm{O}(2,2)$ has $\mathfrak{so}(2,2)\cong\mathfrak{sl}_{2}(\mathbb{R})\oplus\mathfrak{sl}_{2}(\mathbb{R})$.
