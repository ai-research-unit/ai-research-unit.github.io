# __The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)__

## Introduction

The operator algebra of the reduced biquaternion algebra is $V=\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$ with the commutator bracket $[F,G]=FG-GF$; it is the Lie algebra $\mathfrak{gl}_2(\mathbb C)$. A **derivation** of $V$ is a linear map $D\colon V\to V$ satisfying the Leibniz rule $D(FG)=D(F)G+FD(G)$. The **anti-Hermitian derivations** are the derivations $D$ satisfying $D^{*}=-D$ for the Hermitian trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ of the operator space. This article proves that they form, as a real Lie algebra, the compact form $\mathfrak{su}(2)$.

**The results.**
1. **Every derivation is inner.** For the algebra $V=M_2(\mathbb C)$: $\operatorname{Der}(V)=\{\operatorname{ad}_P:P\in V\}$; the kernel of $P\mapsto\operatorname{ad}_P$ is the scalars; hence $\operatorname{Der}(V)\cong\mathfrak{sl}_2(\mathbb C)$ (complex dimension $3$).
2. **The Lie algebra structure.** $[\operatorname{ad}_P,\operatorname{ad}_Q]=\operatorname{ad}_{[P,Q]}$; the map $\operatorname{ad}\colon\mathfrak{sl}_2\to\operatorname{Der}(V)$ is an isomorphism of Lie algebras.
3. **The derivations of the algebra $A$.** $A=\mathbb C\oplus\mathbb C$ is commutative, hence $\operatorname{Der}(A)=0$: at the level of the algebra there are no derivations; at the level of the operator algebra there are $3$ complex dimensions.
4. **The anti-Hermitian derivations.** $D=\operatorname{ad}_P$ is anti-Hermitian iff $P^{*}=-P$; hence the anti-Hermitian derivations are
$$
\mathfrak{su}(2)=\{\operatorname{ad}_P:P\in M_2(\mathbb C),\ P^{*}=-P,\ \operatorname{tr}P=0\},
$$
a real Lie algebra of dimension $3$, closed under the bracket.
5. **The compact form.** $\mathfrak{su}(2)=\{X\in M_2(\mathbb C):X^{*}=-X,\ \operatorname{tr}X=0\}$ is the compact real form of $\mathfrak{sl}_2(\mathbb C)$; the Killing form is $B(X,Y)=4\operatorname{tr}(XY)$ on $\mathfrak{sl}_2$ and $B(X,Y)=-4\operatorname{tr}(X^{*}Y)$ on $\mathfrak{su}(2)$, negative definite.
6. **The Pauli basis.** With the Pauli matrices $\sigma_1,\sigma_2,\sigma_3$ and $x_a=\tfrac{i}{2}\sigma_a$ ($a=1,2,3$): the $x_a$ form a real basis of $\mathfrak{su}(2)$ with
$$
[x_a,x_b]=-\varepsilon_{abc}\,x_c,
$$
$[x_1,x_2]=-x_3$ and cyclic permutations; equivalently $[ix_a,ix_b]=$ the standard relations with the opposite sign; with the signs reversed the basis $y_a=-x_a$ gives $[y_a,y_b]=\varepsilon_{abc}y_c$.
7. **The adjoint isomorphism.** $\mathfrak{su}(2)\cong\mathfrak{so}(3)$: the adjoint action of $\mathfrak{su}(2)$ on itself preserves the Killing form, an inner product; $\operatorname{ad}$ maps $\mathfrak{su}(2)$ isomorphically onto $\mathfrak{so}(\mathfrak{su}(2),\langle\cdot,\cdot\rangle_{\mathrm K})\cong\mathfrak{so}(3)$; the adjoint action of the group is the double cover $\mathrm{SU}(2)\to\mathrm{SO}(3)$, of kernel $\{\pm\mathrm I\}$.
8. **The orbits.** The adjoint orbits of $\mathrm{SU}(2)$ on $\mathfrak{su}(2)$ are the spheres $\{X:\operatorname{tr}(X^{*}X)=r^{2}\}$ ($r>0$) inside $\mathfrak{su}(2)\cong\mathbb R^{3}$, together with the origin; the invariant is the quadratic Casimir $c(X)=-\operatorname{tr}(X^{2})=\operatorname{tr}(X^{*}X)$; the orbit space is $[0,\infty)$.
9. **The decomposition under the adjoint action.** $V=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$; the $\mathfrak{su}(2)$-module $\mathfrak{sl}_2$ is the complexified adjoint module (the spin-$1$ representation of dimension $3$); the trace is invariant and the summands are orthogonal.
10. **The operator level.** For the operator algebra $\operatorname{End}(V)\cong M_4(\mathbb C)$: $\operatorname{Der}(\operatorname{End}(V))=\operatorname{ad}(\operatorname{End}(V))/\mathbb C\mathrm I\cong\mathfrak{sl}_4(\mathbb C)$ (complex dimension $15$); the anti-Hermitian derivations form $\mathfrak{su}(4)$ (real dimension $15$).

**The warning.** The derivation is a derivation of the **operator algebra**; the derivation algebra of the algebra $A$ itself is zero because $A$ is commutative. The derivation $\operatorname{ad}_P$ of $V$ corresponds to the operator $C_P$ of the Sylvester article; the anti-Hermitian ones are those with $P$ skew-Hermitian.

**The boundaries.** The operator space: *The Endomorphisms of the Reduced Biquaternion Algebra*; the commutator operator: *The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra*; the adjoint action: *The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space*; the structures of the operators: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the complex structures: *Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $V=M_2(\mathbb C)$; $\operatorname{ad}_P(F)=[P,F]$; $\operatorname{Der}(V)$ the derivations of the algebra $V$; $\sigma_a$ the Pauli matrices; $x_a=\frac{i}{2}\sigma_a$; $B$ the Killing form; $c(X)=-\operatorname{tr}(X^{2})$ the Casimir.

## Derivations of the Operator Algebra

**Definition (derivation).** A derivation of $V$ is a linear map $D\colon V\to V$ with $D(FG)=D(F)G+FD(G)$ for all $F,G\in V$.

**Theorem (every derivation of $M_2(\mathbb C)$ is inner).** For $V=M_2(\mathbb C)$, $\operatorname{Der}(V)=\{\operatorname{ad}_P:P\in V\}$; the kernel of $P\mapsto\operatorname{ad}_P$ is the scalars; $\operatorname{Der}(V)\cong\mathfrak{sl}_2(\mathbb C)$, complex dimension $3$.

*Proof.* $D(\mathrm I)=D(\mathrm I^{2})=2D(\mathrm I)$ gives $D(\mathrm I)=0$. Write $A=D(E_{++})$ and $H=D(E_{--})=-A$. From $E_{++}^{2}=E_{++}$: $A=AE_{++}+E_{++}A$, so $A=\begin{pmatrix}0&b\\c&0\end{pmatrix}$. From $E_{+-}=E_{++}E_{+-}$: $B=D(E_{+-})$ satisfies $B=AE_{+-}+E_{++}B$, so $B=\begin{pmatrix}p&q\\0&c\end{pmatrix}$. From $E_{-+}=E_{--}E_{-+}$: $C=D(E_{-+})=\begin{pmatrix}-b&0\\t&u\end{pmatrix}$. From $E_{+-}E_{-+}=E_{++}$: $A=BE_{-+}+E_{+-}C=\begin{pmatrix}q+t&u\\c&0\end{pmatrix}$, so $q+t=0$ and $u=b$. From $E_{-+}E_{+-}=E_{--}$: $H=CE_{+-}+E_{-+}B=\begin{pmatrix}0&-b\\p&q+t\end{pmatrix}$, so $p=-c$. Hence $D$ is determined by the three numbers $(b,c,q)$ and equals $\operatorname{ad}_P$ for $P=\begin{pmatrix}x&-b\\c&w\end{pmatrix}$ with $x-w=q$ (checked on the matrix units: $[P,E_{++}]=\begin{pmatrix}0&-b\\c&0\end{pmatrix}=A$, $[P,E_{+-}]=\begin{pmatrix}-c&x-w\\0&c\end{pmatrix}=B$ with $p=-c$, $q=x-w$); $P$ is determined up to a scalar. So $\operatorname{Der}(V)=\operatorname{ad}(V)$ and $\operatorname{ad}$ induces an isomorphism $V/\mathbb C\mathrm I\xrightarrow{\sim}\operatorname{Der}(V)$, of complex dimension $3$.

**Theorem (the Lie algebra of the derivations).** $[\operatorname{ad}_P,\operatorname{ad}_Q]=\operatorname{ad}_{[P,Q]}$; hence $\operatorname{Der}(V)\cong\mathfrak{sl}_2(\mathbb C)$ as a complex Lie algebra.

*Proof.* The commutator of derivations is a derivation and $[\operatorname{ad}_P,\operatorname{ad}_Q](F)=[P,[Q,F]]-[Q,[P,F]]=[[P,Q],F]$ by the Jacobi identity.

**Theorem (the derivations of the algebra $A$ are zero).** $\operatorname{Der}(A)=0$ for $A=\mathbb C\oplus\mathbb C$.

*Proof.* $D(\mathrm I)=0$; $D(e_+)=D(e_+^{2})=2e_+D(e_+)$; for $D(e_+)=\alpha e_++\beta e_-$ this gives $\beta=0$; similarly $D(e_-)\in\mathbb Ce_-$; and $0=D(\mathrm I)=D(e_+)+D(e_-)$ forces both to vanish.

**Corollary (the contrast of the two levels).** $\operatorname{Der}(A)=0$ (dimension $0$), $\operatorname{Der}(V)=3$ (complex), $\operatorname{Der}(\operatorname{End}(V))\cong\mathfrak{sl}_4$ (complex dimension $15$): the derivation algebra of the operator algebra is nontrivial, that of the algebra is zero.

*Proof.* The three computed cases.

## The Anti-Hermitian Derivations

**Theorem (the adjoint of $\operatorname{ad}_P$).** For the Hermitian form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$: $(\operatorname{ad}_P)^{*}=\operatorname{ad}_{P^{*}}$ in the sense $\langle\operatorname{ad}_P(X),Y\rangle=\langle X,\operatorname{ad}_{P^{*}}(Y)\rangle$.

*Proof.* $\langle[P,X],Y\rangle=\operatorname{tr}((PX-XP)^{*}Y)=\operatorname{tr}((X^{*}P^{*}-P^{*}X^{*})Y)=\operatorname{tr}(X^{*}(P^{*}Y-YP^{*}))=\langle X,[P^{*},Y]\rangle$.

**Theorem (the anti-Hermitian derivations).** $\operatorname{ad}_P$ is anti-Hermitian iff $P^{*}=-P$; the anti-Hermitian derivations are
$$
\{\operatorname{ad}_P:P^{*}=-P\}=\mathfrak{su}(2),
$$
real dimension $3$, closed under the commutator: $[\operatorname{ad}_P,\operatorname{ad}_Q]=\operatorname{ad}_{[P,Q]}$ with $[P,Q]^{*}=-[P,Q]$ when $P^{*}=-P$, $Q^{*}=-Q$.

*Proof.* By the theorem above, $(\operatorname{ad}_P)^{*}=\operatorname{ad}_{P^{*}}=-\operatorname{ad}_P$ iff $P^{*}=-P$ (since $\operatorname{ad}$ is injective on the traceless part); the computation $[P,Q]^{*}=(PQ-QP)^{*}=Q^{*}P^{*}-P^{*}Q^{*}=QP-PQ=-[P,Q]$.

**Theorem (the compact form and the Killing form).** On $\mathfrak{sl}_2(\mathbb C)$ the Killing form is $B(X,Y)=4\operatorname{tr}(XY)$; on $\mathfrak{su}(2)$ it is $B(X,Y)=4\operatorname{tr}(XY)=-4\operatorname{tr}(X^{*}Y)$, negative definite; $\mathfrak{su}(2)$ is the compact real form of $\mathfrak{sl}_2(\mathbb C)$.

*Proof.* The Killing form of $\mathfrak{sl}_n$ is $B(X,Y)=2n\operatorname{tr}(XY)$; for $n=2$: $4\operatorname{tr}(XY)$; for $X,Y\in\mathfrak{su}(2)$: $\operatorname{tr}(XY)=-\operatorname{tr}(X^{*}Y)$, which is negative definite since $\langle X,X\rangle=\operatorname{tr}(X^{*}X)>0$ for $X\neq0$.

## The Pauli Basis

**Theorem (the basis and the relations).** With the Pauli matrices
$$
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad \sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
$$
the matrices $x_a=\tfrac{i}{2}\sigma_a$ form a real basis of $\mathfrak{su}(2)$; $\sigma_a^{2}=\mathrm I$, $\sigma_a\sigma_b=\delta_{ab}\mathrm I+i\varepsilon_{abc}\sigma_c$; hence
$$
x_a^{2}=-\tfrac14\mathrm I,\qquad [x_a,x_b]=-\varepsilon_{abc}x_c .
$$

*Proof.* The Pauli relations $\sigma_a\sigma_b=\delta_{ab}+i\varepsilon_{abc}\sigma_c$; then $[x_a,x_b]=-\tfrac14[\sigma_a,\sigma_b]=-\tfrac14(2i\varepsilon_{abc}\sigma_c)=-\varepsilon_{abc}\tfrac{i}{2}\sigma_c=-\varepsilon_{abc}x_c$; the $x_a$ are skew-Hermitian ($x_a^{*}=\overline{(i/2)}\sigma_a^{*}=-\tfrac{i}{2}\sigma_a=-x_a$) and traceless, and real-linearly independent.

**Corollary (the sign convention).** With $y_a=-x_a=-\tfrac{i}{2}\sigma_a$ the relations are $[y_a,y_b]=\varepsilon_{abc}y_c$; both conventions are the standard presentation of $\mathfrak{su}(2)$.

*Proof.* $[y_a,y_b]=[x_a,x_b]=-\varepsilon_{abc}x_c=\varepsilon_{abc}y_c$.

**Corollary (the Casimir element).** $c=-\operatorname{tr}(X^{2})=\operatorname{tr}(X^{*}X)$ on $\mathfrak{su}(2)$; in the basis $X=\sum\xi_a x_a$: $c=\tfrac12(\xi_1^{2}+\xi_2^{2}+\xi_3^{2})$; $c$ is the $\mathfrak{su}(2)$-invariant quadratic form, the Killing form being $B=-8c$.

*Proof.* For $X=\sum\xi_a x_a\in\mathfrak{su}(2)$: $X^{2}=-\tfrac14\sum_{a,b}\xi_a\xi_b\sigma_a\sigma_b=-\tfrac14|\xi|^{2}\mathrm I$ using $\sigma_a\sigma_b+\sigma_b\sigma_a=2\delta_{ab}$; so $\operatorname{tr}(X^{2})=-\tfrac12|\xi|^{2}=-c(X)$ and $c(X)=\operatorname{tr}(X^{*}X)=\tfrac12|\xi|^{2}$; the Killing form is $B=4\operatorname{tr}(X^{2})=-4c$.

## The Adjoint Isomorphism and the Orbits

**Theorem ($\mathfrak{su}(2)\cong\mathfrak{so}(3)$).** The adjoint representation of $\mathfrak{su}(2)$ on itself preserves $c$; it gives the isomorphism $\operatorname{ad}\colon\mathfrak{su}(2)\xrightarrow{\sim}\mathfrak{so}(\mathfrak{su}(2),c)\cong\mathfrak{so}(3)$; on the group level $\mathrm{SU}(2)\to\mathrm{SO}(3)$ has kernel $\{\pm\mathrm I\}$ (the double cover).

*Proof.* $\operatorname{ad}$ is injective since $\mathfrak{su}(2)$ has trivial centre; $\operatorname{ad}_X$ is $c$-skew: $c([X,Y],Z)+c(Y,[X,Z])=0$ by the invariance of the trace; the dimensions agree ($3=3$); the kernel of $\mathrm{SU}(2)\to\mathrm{SO}(3)$ is the centre $\{\pm\mathrm I\}$.

**Theorem (the adjoint orbits).** The adjoint orbits of $\mathrm{SU}(2)$ on $\mathfrak{su}(2)$ are the spheres $\{X:c(X)=r^{2}\}$ ($r>0$, $2$-spheres) and the origin; the orbit space is $\mathfrak{su}(2)/\mathrm{SU}(2)\cong[0,\infty)$ with the invariant $r^{2}=c(X)$.

*Proof.* $\mathrm{SU}(2)$ is compact and acts transitively on each sphere $\{c=r^{2}\}$ (the sphere is the orbit of $r x_3$: the stabiliser is the circle $\mathrm{diag}(e^{i\theta},e^{-i\theta})$); the invariant $c$ separates the orbits.

**Theorem (the module decomposition).** As a complex $\mathfrak{su}(2)$-module, $V=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$: the scalars are the trivial module and $\mathfrak{sl}_2$ is the adjoint module (spin $1$, dimension $3$); the two summands are $\mathfrak{su}(2)$-stable and orthogonal for $\langle\cdot,\cdot\rangle$.

*Proof.* The commutator with traceless matrices preserves $\mathbb C\mathrm I$ and $\mathfrak{sl}_2$ (trace); $\langle \mathrm I,F\rangle=\operatorname{tr}(F)=0$ for $F$ traceless.

## The Operator Level

**Theorem (the derivations of the operator algebra).** For $\operatorname{End}(V)\cong M_4(\mathbb C)$: $\operatorname{Der}(\operatorname{End}(V))=\operatorname{ad}(\operatorname{End}(V))\cong\mathfrak{sl}_4(\mathbb C)$ (complex dimension $15$); the anti-Hermitian derivations form $\mathfrak{su}(4)$ (real dimension $15$); the Killing form is $B(X,Y)=8\operatorname{tr}(XY)$.

*Proof.* The same theorems with $n=4$: every derivation of $M_n$ is inner, $\operatorname{ad}$ has kernel the scalars, $\dim\mathfrak{sl}_n=n^{2}-1=15$.

**Corollary (the comparison of the derivation algebras).** The table:

| algebra | derivations | dimension | compact form |
|---|---|---|---|
| $A=\mathbb C\oplus\mathbb C$ | $0$ | $0$ | — |
| $V=M_2(\mathbb C)$ | $\mathfrak{sl}_2(\mathbb C)$ | $3$ | $\mathfrak{su}(2)$ |
| $\operatorname{End}(V)=M_4(\mathbb C)$ | $\mathfrak{sl}_4(\mathbb C)$ | $15$ | $\mathfrak{su}(4)$ |

*Proof.* The theorems above.

## Summary

| object | value |
|---|---|
| $\operatorname{Der}(V)$ | $\{\operatorname{ad}_P\}=\mathfrak{sl}_2(\mathbb C)$, dim $3$ |
| $\operatorname{Der}(A)$ | $0$ |
| anti-Hermitian derivations | $\operatorname{ad}_P$ with $P\in\mathfrak{su}(2)$, dim $3$ |
| Pauli basis | $x_a=\frac{i}{2}\sigma_a$, $[x_a,x_b]=-\varepsilon_{abc}x_c$ |
| Killing form | $B(X,Y)=4\operatorname{tr}(XY)=-4\operatorname{tr}(X^{*}Y)$ on $\mathfrak{su}(2)$ |
| compact form | $\mathfrak{su}(2)$ is the compact form of $\mathfrak{sl}_2(\mathbb C)$ |
| isomorphism | $\mathfrak{su}(2)\cong\mathfrak{so}(3)$; $\mathrm{SU}(2)\to\mathrm{SO}(3)$ double cover |
| orbits | spheres $\{c=r^{2}\}$; orbit space $[0,\infty)$ |
| module | $V=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$, spin $1$ |
| operator level | $\mathfrak{sl}_4$, $\mathfrak{su}(4)$, dim $15$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\operatorname{Der}(V)$ | the derivations of the operator algebra | this article |
| $\operatorname{ad}_P$ | the inner derivation $[P,\cdot]$ | this article |
| $\sigma_a$ | the Pauli matrices | this article |
| $x_a=\frac{i}{2}\sigma_a$ | the Pauli basis of $\mathfrak{su}(2)$ | this article |
| $c(X)$ | the Casimir $-\operatorname{tr}X^{2}$ | this article |

## Further Reading

- Nathan Jacobson, *Lie Algebras* (Interscience, 1962), for the theorem that every derivation of a full matrix algebra is inner.
- William Fulton and Joe Harris, *Representation Theory* (Springer, 1991), for $\mathfrak{sl}_2$, $\mathfrak{su}(2)$ and the adjoint representations.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$.
- [The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra](the-sylvester-operator-and-the-kronecker-sum-in-the-reduced-biquaternion-algebra.html), for the commutator operator $C_P$.
- [The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space](the-adjoint-action-the-orbits-and-the-flag-variety-of-the-reduced-operator-space.html), for the adjoint orbits.
- [Classification of the Structures of the Operators of the Reduced Biquaternion Algebra](classification-of-the-structures-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the Lie subalgebras of the operator space.
- [The Clebsch–Gordan Decomposition of the Operators of the Reduced Biquaternion Algebra](the-clebsch-gordan-decomposition-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the companion article of this section.

