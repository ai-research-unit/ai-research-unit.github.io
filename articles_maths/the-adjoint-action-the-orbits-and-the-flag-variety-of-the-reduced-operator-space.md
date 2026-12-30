# __The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space__

## Introduction

The operator space of the reduced biquaternion algebra is $V=\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$ in the idempotent frame; it is also the Lie algebra $\mathfrak{gl}_2(\mathbb C)$ with the commutator bracket $[F,G]=FG-GF$. The group $\mathrm{GL}_2(\mathbb C)$ acts on $V$ by conjugation, the **adjoint action** $g\cdot F=gFg^{-1}$; its infinitesimal form is $\operatorname{ad}_P(F)=[P,F]$. This article studies the action, its orbits, and the **flag variety** of the algebra $A=\mathbb C^2$, the projective line $\mathbb P^{1}$. Here the group is the group of the algebra, $\mathrm{GL}_2(\mathbb C)$, acting on the operator space $V=M_2(\mathbb C)$ of complex dimension $4$.

**The results.**
1. **The Lie algebra structure.** $V=\mathfrak{gl}_2(\mathbb C)=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$; $\mathfrak{sl}_2$ is the traceless part (dimension $3$), simple; the induced adjoint action of $\mathrm{SL}_2(\mathbb C)$ on $\mathfrak{sl}_2$ is the standard $3$-dimensional one.
2. **The invariant functions.** $\operatorname{tr}F$ and $\det F$ are invariant under conjugation; the map $\chi=(\operatorname{tr},\det)\colon V\to\mathbb C^{2}$ is constant on the orbits, and its fibres are the similarity classes.
3. **The orbits: the classification.** The $\mathrm{GL}_2$-orbits of $V$ are the similarity classes (Jordan normal form): the point $\{\lambda\mathrm I\}$ (dimension $0$, for each $\lambda\in\mathbb C$); the orbit of $\operatorname{diag}(\lambda_1,\lambda_2)$ with $\lambda_1\neq\lambda_2$ (dimension $2$); and the orbit of the Jordan block $\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$ (dimension $2$, the shifted nilpotent cone).
4. **The nilpotent cone.** $\mathcal N=\{F:F^{2}=0\}=\{F:\operatorname{tr}F=\det F=0\}$: the quadric cone $\{x_{++}+x_{--}=x_{++}x_{--}-x_{+-}x_{-+}=0\}\subset\mathbb C^{3}$ of dimension $2$ with a singular point at $0$; $\mathcal N\setminus\{0\}$ is a single orbit ($\mathrm{GL}_2$).
5. **The adjoint orbits of $\mathrm{SL}_2$.** Every semisimple orbit of $\mathrm{SL}_2$ on $\mathfrak{sl}_2$ is the fibre $\chi^{-1}(\xi)$ of the invariant map modulo the Weyl group; the $\mathrm{SL}_2$-orbits of $\mathfrak{sl}_2$: $0$; the semisimple $\{\text{diag}(a,-a),a\neq0\}$ (dimension $2$), the nilpotent $\mathcal N\setminus\{0\}$ (dimension $2$); the orbit space $\mathfrak{sl}_2/\mathrm{SL}_2\cong\mathbb C$ (the invariant $a^{2}=\tfrac12\operatorname{tr}F^{2}$, double-valued in the eigenvalues, single-valued in the invariant).
6. **The unitary orbit space.** For $G=U(2)$ acting by conjugation: every orbit is represented by an upper-triangular matrix $T=\begin{pmatrix}\lambda_1&b\\0&\lambda_2\end{pmatrix}$ (Schur triangularisation), and the unitary similarity class of a matrix with distinct eigenvalues is determined by $(\lambda_1,\lambda_2,|b|)$; the orbit space is $5$-real-dimensional.
7. **The flag variety.** $\operatorname{Fl}(A)=\operatorname{Fl}(\mathbb C^{2})=\mathbb P^{1}$: the set of complete flags $0\subset L\subset A$; $\dim_{\mathbb C}\operatorname{Fl}=1$; for a regular $F$ (distinct eigenvalues) the eigenspaces give a point of $\mathbb P^{1}$, and the map $V_{\mathrm{reg}}\to\mathbb P^{1}$ is the "eigenline" map.
8. **The flag variety of the operator space.** $\operatorname{Fl}(V)$ with $\dim V=4$: the variety of complete flags $0\subset V_{1}\subset V_{2}\subset V_{3}\subset V$, of complex dimension $6$, the projective homogeneous space $\mathrm{GL}_4/B$.
9. **The Springer resolution.** The cotangent bundle $T^{*}\mathbb P^{1}$ is isomorphic to the space $\{(F,L)\in\mathcal N\times\mathbb P^{1}:L\subset\ker F\}$; the projection $T^{*}\mathbb P^{1}\to\mathcal N$ is a resolution of the nilpotent cone (it is an isomorphism over $\mathcal N\setminus\{0\}$); $\dim T^{*}\mathbb P^{1}=2$.
10. **The commutator table and the orbits.** The adjoint orbits of the group are the integral curves of the commutator vector fields $\operatorname{ad}_F$; the tangent space to the orbit at $F$ is $\operatorname{im}\operatorname{ad}_F=\operatorname{im}C_F$, and the stabiliser is the centraliser $\mathbb C[F]$ (dimension $2$ generically); hence $\dim(\text{orbit})=4-2=2$.

**The warning.** There are two adjoint actions in play: the action of the group $\mathrm{GL}_2(\mathbb C)$ on the algebra $M_2$ (the similarity action, on $4$-dimensional space), and the adjoint action of the Lie algebra $M_2$ on itself (the commutator). They are the group and the infinitesimal versions of the same action: the orbits are the same, and the tangent space is the commutator image.

**The boundaries.** The operator space: *The Endomorphisms of the Reduced Biquaternion Algebra*; the structures of the operators: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the commutator operator: *The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra*; the derivations: *The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)*; the real structures: *Classification of the Real Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups*.

**Notation.** $A=\mathbb C\oplus\mathbb C$; $V=M_2(\mathbb C)$; $\mathrm{ad}_F(G)=[F,G]$; $\mathcal N$ the nilpotent cone; $\operatorname{Fl}(A)=\mathbb P^{1}$; $\operatorname{Fl}(V)$ the flag variety of $\mathbb C^{4}$; $\mathrm{GL}_2$ acts by $g\cdot F=gFg^{-1}$.

## The Lie Algebra Structure

**Theorem ($\mathfrak{gl}_2$ and $\mathfrak{sl}_2$).** $V=\mathfrak{gl}_2(\mathbb C)=\mathbb C\mathrm I\oplus\mathfrak{sl}_2(\mathbb C)$, with $\mathfrak{sl}_2=\{F:\operatorname{tr}F=0\}$ of dimension $3$; $[\mathfrak{gl}_2,\mathfrak{gl}_2]=\mathfrak{sl}_2$; $\mathfrak{sl}_2$ is simple.

*Proof.* The trace decomposition; the commutator has trace zero; $\mathfrak{sl}_2$ is simple (its only ideals are computed from the basis $H=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$, $E=E_{+-}$, $F=E_{-+}$: the standard computation).

**Theorem (the adjoint action of the group).** The map $\mathrm{Ad}\colon\mathrm{GL}_2(\mathbb C)\to\mathrm{GL}(V)$, $\mathrm{Ad}(g)F=gFg^{-1}$, is a group homomorphism with kernel the scalars; its differential at the identity is $\operatorname{ad}\colon V\to\operatorname{End}(V)$, $\operatorname{ad}_P(F)=[P,F]$; $\mathrm{Ad}$ preserves $\operatorname{tr}$ and $\det$.

*Proof.* $\mathrm{Ad}(gg')=\mathrm{Ad}(g)\mathrm{Ad}(g')$; the derivative $\frac{d}{dt}gFg^{-1}$ at $t=0$ for $g=e^{tP}$ is $[P,F]$; the invariance of the trace and the determinant under similarity.

**Corollary (the infinitesimal orbits).** The tangent space to the orbit $\mathrm{Ad}(\mathrm{GL}_2)F$ at $F$ is $\mathfrak{gl}_2\cdot F=\operatorname{im}\operatorname{ad}_F=\operatorname{im}C_F$; the stabiliser is the centraliser $\{P:[P,F]=0\}=\mathbb C[F]$.

*Proof.* The tangent space to a group orbit is the image of the infinitesimal action; the stabiliser is the kernel of $P\mapsto[P,F]$; the centraliser of $2\times2$ matrices is the polynomial algebra.

## The Invariants and the Orbits

**Theorem (the invariant map).** $\chi=(\operatorname{tr},\det)\colon V\to\mathbb C^{2}$ is constant on the orbits of $\mathrm{GL}_2$; the fibre $\chi^{-1}(\tau,\delta)$ is the set of matrices with characteristic polynomial $t^{2}-\tau t+\delta$, a two-dimensional variety; $\chi^{-1}(\tau,\delta)$ is the closure of a single orbit except for the discriminant $\tau^{2}-4\delta=0$.

*Proof.* The characteristic polynomial is a similarity invariant; the fibre is cut by two equations in $4$ variables (dimension $\ge2$; and the fibre of a flat map with two independent invariants: the dimension is $2$); for $\tau^{2}\neq4\delta$ the eigenvalues are distinct and the fibre is the orbit of $\operatorname{diag}(\lambda_1,\lambda_2)$ (dimension $2$); for $\tau^{2}=4\delta$ the fibre is $\{\lambda I\}\cup\{$the Jordan block orbit$\}$: the closure of the regular orbit.

**Theorem (the $\mathrm{GL}_2$-orbits).** The orbits of $\mathrm{GL}_2(\mathbb C)$ on $V$:
- $\{\lambda\mathrm I\}$ (dimension $0$) for $\lambda\in\mathbb C$;
- the orbit $\mathcal O_{\lambda}$ of $\operatorname{diag}(\lambda_1,\lambda_2)$, $\lambda_1\neq\lambda_2$, of dimension $2$;
- the orbit $\mathcal O^{\mathrm{reg}}_{\lambda}$ of $\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$, of dimension $2$ (the nilpotent cone shifted by $\lambda\mathrm I$);
and the classification is complete: every matrix is similar to exactly one of these normal forms (the Jordan normal form).

*Proof.* The Jordan normal form of a $2\times2$ complex matrix; the orbit dimension via the stabiliser: $4-\dim\operatorname{centraliser}=4-2=2$ for nonscalar $F$; $\dim\operatorname{centraliser}=4$ for scalar $F$.

**Theorem (the nilpotent cone).** $\mathcal N=\{F\in V:F^{2}=0\}=\{F:\operatorname{tr}F=0,\ \det F=0\}$; in the coordinates $F=\begin{pmatrix}a&b\\c&d\end{pmatrix}$: $a+d=0$ and $ad-bc=0$, i.e.
$$
d=-a,\qquad a^{2}+bc=0 ;
$$
$\mathcal N$ is a quadric cone in $\mathbb C^{3}$ with vertex $0$; $\mathcal N\setminus\{0\}$ is one $\mathrm{GL}_2$-orbit, of dimension $2$; $\mathcal N$ is the closure of that orbit.

*Proof.* The equivalence $F^{2}=0\iff\operatorname{tr}=\det=0$ for $2\times2$ matrices (Cayley–Hamilton: $F^{2}-\operatorname{tr}F\,F+\det F\,\mathrm I=0$); the equations; the rank-one nilpotents are exactly the nonzero elements of $\mathcal N$ (a nonzero $2\times2$ nilpotent has rank $1$), and $\mathrm{GL}_2$ acts transitively on rank-one matrices: every rank-one nilpotent is conjugate to $E_{+-}$ (a rank-one matrix with square zero has image in the kernel: with the basis $(e_+,e_-)$ it is $E_{+-}$).

**Theorem (the orbits of $\mathrm{SL}_2$ on $\mathfrak{sl}_2$).** The $\mathrm{SL}_2(\mathbb C)$-orbits on $\mathfrak{sl}_2$: $\{0\}$; the semisimple orbits $\mathcal S_{a}=\{F:F^{2}=a^{2}\mathrm I,\ F\neq\pm a\mathrm I\}$ ($a\neq0$), of dimension $2$; and the nilpotent orbit $\mathcal N\setminus\{0\}$; the orbit space is $\mathfrak{sl}_2/\mathrm{SL}_2\cong\mathbb C$, via the invariant $\kappa(F)=\tfrac12\operatorname{tr}(F^{2})$.

*Proof.* $\mathrm{SL}_2$ preserves $\operatorname{tr}F^{2}$; the fibres of $\kappa$: for $F\in\mathfrak{sl}_2$, $F^{2}=\kappa(F)\mathrm I$ by Cayley–Hamilton (the characteristic polynomial $t^{2}-\kappa$); for $\kappa\neq0$ the eigenvalues are $\pm\sqrt\kappa$ distinct and the fibre is the orbit of $\operatorname{diag}(\sqrt\kappa,-\sqrt\kappa)$; for $\kappa=0$ the fibre is $\mathcal N$.

**Theorem (the unitary orbit space).** For $G=U(2)$ acting on $V$ by conjugation, every orbit meets the upper-triangular matrices (Schur); for a matrix with distinct eigenvalues the orbit through $T=\begin{pmatrix}\lambda_1&b\\0&\lambda_2\end{pmatrix}$ is determined by $(\lambda_1,\lambda_2,|b|)$: the phases of $b$ are removed by the diagonal torus, and the stabiliser of $T$ (with $b\neq0$) is the scalars; the orbit space is $5$-real-dimensional, parametrised by the two eigenvalues and $|b|\ge0$, modulo the interchange $\lambda_1\leftrightarrow\lambda_2$.

*Proof.* Schur triangularisation: after a unitary conjugation $F=T$ is upper triangular; the eigenvalues are invariants; the diagonal conjugation $\operatorname{diag}(e^{i\theta},e^{i\varphi})T\operatorname{diag}(e^{-i\theta},e^{-i\varphi})=\begin{pmatrix}\lambda_1&e^{i(\theta-\varphi)}b\\0&\lambda_2\end{pmatrix}$ removes the phase of $b$; the stabiliser of $T$ (with $b\neq0$) is the scalars; the real orbit dimension is $4-1=3$, the real dimension of $V$ is $8$, so the orbit space is $8-3=5$ real: the parameters $(\lambda_1,\lambda_2)\in\mathbb C^{2}$ and $|b|\ge0$.

## The Flag Variety of the Algebra

**Definition (the flag variety).** $\operatorname{Fl}(A)=\{L\subset A:\dim L=1\}=\mathbb P(A)=\mathbb P^{1}$: the set of complete flags $0\subset L\subset A$ of the two-dimensional space $A$.

**Theorem (the flag variety is a projective line).** $\operatorname{Fl}(A)\cong\mathbb P^{1}$, of complex dimension $1$; the group $\mathrm{GL}_2(\mathbb C)$ acts transitively on $\mathbb P^{1}$; the stabiliser of the line $\mathbb C e_+$ is the Borel group $B$ of upper-triangular matrices; $\mathbb P^{1}=\mathrm{GL}_2/B$.

*Proof.* The projective line of a two-dimensional space is $\mathbb P^{1}$; the action of $\mathrm{GL}_2$ is transitive (a matrix maps $e_+$ to any vector); the stabiliser of the line $\mathbb C e_+$ is the set of matrices whose first column is a multiple of $e_+$: the upper-triangular matrices.

**Theorem (the eigenvalue flag).** On the open set $V_{\mathrm{reg}}=\{\operatorname{disc}\chi\neq0\}$ of matrices with distinct eigenvalues (the complement of the quadric $\{\tau^{2}=4\delta\}$), the eigenlines define the **eigenflag map**
$$
\varphi\colon V_{\mathrm{reg}}\longrightarrow\operatorname{Fl}(A)=\mathbb P^{1},\qquad F\longmapsto\mathbb C e(F)
$$
where $e(F)$ is an eigenvector of $F$ (defined up to the two choices of the eigenvalue). The map is rational, invariant under the Borel group $B$ in the sense $\varphi(bFb^{-1})=b\varphi(F)$, and its fibre over the line $L$ is the set of matrices having $L$ as an eigenline.

*Proof.* An eigenvector of $F$ is determined by a line, unless the eigenvalue is the scalar case; the invariance: $Fv=\lambda v\implies (bFb^{-1})(bv)=\lambda(bv)$.

## The Flag Variety of the Operator Space

**Definition (the flag variety of $V$).** $\operatorname{Fl}(V)$: the variety of complete flags $0\subset V_{1}\subset V_{2}\subset V_{3}\subset V=\mathbb C^{4}$, $\dim V_{i}=i$.

**Theorem (the dimension and the homogeneity).** $\dim_{\mathbb C}\operatorname{Fl}(V)=\binom{4}{2}=6$: the flag variety of $\mathbb C^{4}$ has dimension $6$, is projective, smooth, and $\mathrm{GL}(V)$-homogeneous: $\operatorname{Fl}(V)=\mathrm{GL}_4/B$, with $B$ the Borel subgroup of upper-triangular matrices.

*Proof.* The flag variety is the quotient $\mathrm{GL}_n/B$; $\dim\mathrm{GL}_n=n^{2}$, $\dim B=n(n+1)/2$ (the upper-triangular matrices form an algebra of dimension $n(n+1)/2$), so $\dim=n^{2}-n(n+1)/2=n(n-1)/2$; for $n=4$: $6$.

**Corollary (the Grassmannians).** The Grassmannian $\operatorname{Gr}(k,V)$ of $k$-planes in $V=\mathbb C^{4}$ has dimension $k(4-k)$: $\mathbb P^{3}$ ($k=1$), $\operatorname{Gr}(2,4)$ of dimension $4$ (the Klein quadric in $\mathbb P^{5}$), $\mathbb P^{3}$ ($k=3$).

*Proof.* The dimension formula $k(n-k)$; $\operatorname{Gr}(2,4)$ is the Klein quadric of dimension $4$.

**Theorem (the flag variety and the nilpotent cone).** Let
$$
\widetilde{\mathcal N}=\{(F,L)\in\mathcal N\times\mathbb P^{1}:L\subset\ker F\}.
$$
Then $\widetilde{\mathcal N}\cong T^{*}\mathbb P^{1}$ (the cotangent bundle of the projective line); the projection $\pi\colon\widetilde{\mathcal N}\to\mathcal N$, $(F,L)\mapsto F$, is an isomorphism over $\mathcal N\setminus\{0\}$ and the fibre over $0$ is $\mathbb P^{1}$; $\widetilde{\mathcal N}$ is smooth of dimension $2$.

*Proof.* $T^{*}\mathbb P^{1}$: the cotangent bundle of $\mathbb P^{1}$ is the total space of $\mathcal O(-2)$; the map $(F,L)\mapsto F$ sends a nilpotent matrix with a marked kernel line; over a nonzero nilpotent the kernel is the unique line (the image) so the fibre is a point; over $0$ the condition $L\subset\ker0=A$ imposes nothing, so the fibre is $\mathbb P^{1}$; $\dim\widetilde{\mathcal N}=\dim\mathcal N=2$ (generically a bijection) and it is smooth: $T^{*}\mathbb P^{1}$.

**Corollary (the resolution).** $\pi\colon\widetilde{\mathcal N}\to\mathcal N$ is a resolution of singularities of the nilpotent cone; the exceptional divisor is the $\mathbb P^{1}$ over $0$; the resolution is crepant (the canonical bundle of $T^{*}\mathbb P^{1}$ is trivial).

*Proof.* The resolution of a surface with a rational double point of type $A_{1}$: $T^{*}\mathbb P^{1}$ is the minimal resolution of $\{a^{2}+bc=0\}$; the canonical bundle of $T^{*}\mathbb P^{1}$ is trivial since $T^{*}\mathbb P^{1}$ is a symplectic manifold.

## Summary

| object | value |
|---|---|
| $V$ | $\mathfrak{gl}_2=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$ |
| adjoint action | $g\cdot F=gFg^{-1}$; $\operatorname{ad}_P=[P,\cdot]$ |
| invariants | $\operatorname{tr}$, $\det$; $\chi$; $\kappa=\tfrac12\operatorname{tr}F^{2}$ on $\mathfrak{sl}_2$ |
| orbits | scalars; $\operatorname{diag}(\lambda_1,\lambda_2)$; Jordan block; dimension $0$ or $2$ |
| nilpotent cone | $\{F^{2}=0\}=\{a+d=0,\ a^{2}+bc=0\}$, dimension $2$ |
| orbit tangent | $\operatorname{im}\operatorname{ad}_F$; stabiliser $\mathbb C[F]$ |
| flag variety | $\operatorname{Fl}(A)=\mathbb P^{1}$; $\dim\operatorname{Fl}(V)=6$ |
| Grassmannians | $\dim\operatorname{Gr}(k,4)=k(4-k)$; $\operatorname{Gr}(2,4)$ the Klein quadric |
| resolution | $T^{*}\mathbb P^{1}\to\mathcal N$, crepant, exceptional $\mathbb P^{1}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathrm{Ad}$, $\operatorname{ad}$ | the adjoint action and its differential | this article |
| $\mathcal N$ | the nilpotent cone | this article |
| $\operatorname{Fl}(A)$, $\operatorname{Fl}(V)$ | the flag varieties | this article |
| $\widetilde{\mathcal N}$ | the resolution $T^{*}\mathbb P^{1}$ | this article |

## Further Reading

- James E. Humphreys, *Linear Algebraic Groups* (Springer, 1975), for the adjoint action, the flag varieties and $\mathrm{GL}_n/B$.
- Neil Chriss and Victor Ginzburg, *Representation Theory and Complex Geometry* (Birkhäuser, 1997), for the Springer resolution $T^{*}\mathbb P^{1}\to\mathcal N$.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$ and the idempotent frame.
- [Classification of the Structures of the Operators of the Reduced Biquaternion Algebra](classification-of-the-structures-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the Lie subalgebras of the operator space.
- [The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra](the-sylvester-operator-and-the-kronecker-sum-in-the-reduced-biquaternion-algebra.html), for the commutator operator $C_F$.
- [The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)](the-anti-hermitian-derivations-of-the-operators-of-the-reduced-biquaternion-algebra-as-su-2.html), for the derivations and the compact form.
- [Classification of the Real Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups](classification-of-the-real-structures-of-the-reduced-biquaternion-algebra-including-lie-algebras-and-lie-groups.html), for the real forms.
