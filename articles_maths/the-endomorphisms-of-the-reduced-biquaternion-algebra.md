# __The Endomorphisms of the Reduced Biquaternion Algebra__

## Introduction

An **endomorphism** of the reduced biquaternion algebra is a $\mathbb C$-linear map $F\colon\mathbb B_{\mathrm{red}}\to\mathbb B_{\mathrm{red}}$ that is a homomorphism of the algebra: $F(xy)=F(x)F(y)$ and $F(1)=1$. The space of all $\mathbb C$-linear endomorphisms of the algebra is $\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$, of complex dimension $4$; the endomorphisms that are multiplicative form a much smaller set, the group $\{\mathrm{id},\mathrm{ts}\}$. This article treats the two objects separately: the **linear** endomorphisms (the matrix algebra $M_2(\mathbb C)$), whose structure theorem is the content of the article, and the **multiplicative** ones (the automorphisms, an order-two group).

**The results.**
1. **The endomorphism algebra.** $\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$: in the idempotent basis $e_+,e_-$ an endomorphism is a $2\times2$ complex matrix, and the matrix algebra is simple, of centre $\mathbb C\cdot\mathrm I$.
2. **The multiplication by an element.** The multiplication operators $L_{\breve Q}$ are the **diagonal** matrices $\operatorname{diag}(Q_+,Q_-)$ in the idempotent frame; they form a commutative subalgebra of dimension $2$, isomorphic to $A$; the off-diagonal entries are the "exchange" operators.
3. **The four basis endomorphisms.** The matrix units $E_{\sigma\tau}$ ($\sigma,\tau\in\{+,-\}$) in the idempotent frame: $E_{\sigma\tau}(e_\tau)=e_\sigma$; the algebra is $M_2(\mathbb C)$ with the matrix product; the diagonal family is the multiplication algebra.
4. **The centre.** $\{F\in\operatorname{End}_{\mathbb C}(A):FG=GF\ \forall G\}=\mathbb C\cdot\mathrm I$; the centre of $M_2(\mathbb C)$ is the scalar line.
5. **The rank and the spectrum.** The rank takes the values $0,1,2$; the rank-one matrices are the decomposable $u\otimes\varphi$; the characteristic polynomial is $\lambda^{2}-(\operatorname{tr}F)\lambda+\det F$; the eigenvalues are the roots; the trace-form adjoint is the conjugate transpose.
6. **The involutions of the algebra and their induced operators.** $\mathrm{ts}$ induces the swap $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ by conjugation; the star and the coefficient conjugation induce the antilinear maps $\sigma_*$ and $\sigma_{\bar{\cdot}}$, which are the entrywise conjugations composed with $S$ and with $\mathrm I$.
7. **The automorphisms of the operator algebra.** Every $\mathbb C$-algebra automorphism of $M_2(\mathbb C)$ is inner: $\operatorname{Aut}(M_2(\mathbb C))\cong\mathrm{PGL}_2(\mathbb C)=\mathrm{GL}_2(\mathbb C)/\mathbb C^{*}\mathrm I$, by $F\mapsto G F G^{-1}$.
8. **The diagonal torus.** $\mathrm{PGL}_2(\mathbb C)$ contains the diagonal torus $T=(\mathbb C^{*})^{2}/\mathbb C^{*}\cong\mathbb C^{*}$ (the image of the diagonal matrices); it is the group that acts on the idempotent frame by scaling the two idempotents, that is the group of the module category acting on the frame.
9. **The automorphisms of the algebra acting on the operators.** The order-two group $\{\mathrm{id},\mathrm{ts}\}$ acts on $M_2(\mathbb C)$ by $F\mapsto SFS$; the antilinear involutions act by conjugation and transposition.
10. **The two-sided operators.** $L_{\breve Q}R_{\breve P}=L_{\breve Q\breve P}$, so the two-sided operators on the algebra are the multiplication operators themselves: the diagonal algebra of complex dimension $2$ inside the endomorphism algebra of dimension $4$.

**The warning.** $\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ is the algebra of all linear endomorphisms, not the algebra of multiplicative endomorphisms. The multiplicative ones are two; the linear ones are the four-dimensional matrix algebra. The two uses of the word "endomorphism" must be kept apart by the article.

**The boundaries.** The algebra: *Reduced Biquaternion Space*; the idempotents: *The Peirce Decomposition of the Reduced Biquaternion Algebra*; the operators of the algebra (the framework, the envelope, the two-sided operators): *Introduction to the Operators of the Reduced Biquaternion Algebra*; the multiplication operators: *The Multiplication Operators of the Algebra of the Reduced Biquaternions*; the structures of the operators: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the SVD: *The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra*; the automorphisms of the algebra: *Reduced Biquaternion Automorphisms and Derivations*.

**Notation.** $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$; $e_\pm=\Pi_{\mathrm{id},\pm}$; the idempotent frame $(e_+,e_-)$; the matrix of $F$ in the frame is $[F]=\begin{pmatrix}F_{++}&F_{+-}\\F_{-+}&F_{--}\end{pmatrix}$ with $F(e_\tau)=\sum_\sigma F_{\sigma\tau}e_\sigma$; $E_{\sigma\tau}$ the matrix units; $L_{\breve Q}(x)=\breve Q x$; $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$.

## The Endomorphism Algebra

**Theorem (the identification).** The map $\operatorname{End}_{\mathbb C}(A)\to M_2(\mathbb C)$ that sends $F$ to its matrix in the idempotent basis $(e_+,e_-)$ is an isomorphism of complex algebras, where the product on $\operatorname{End}_{\mathbb C}(A)$ is composition.

*Proof.* A linear map is determined by its values on a basis; the assignment to the matrix is bijective and $\mathbb C$-linear; composition corresponds to matrix product; the identity corresponds to $\mathrm I$. The injectivity and the surjectivity follow from the dimension: $\dim_{\mathbb C}\operatorname{End}_{\mathbb C}(A)=4=\dim M_2(\mathbb C)$.

**Corollary (the matrix of a multiplication).** For $\breve Q=Q_+e_++Q_-e_-$ the multiplication operator $L_{\breve Q}\colon x\mapsto\breve Q x$ has the diagonal matrix $\operatorname{diag}(Q_+,Q_-)$.

*Proof.* $L_{\breve Q}(e_+)=\breve Q e_+=Q_+e_+$ and $L_{\breve Q}(e_-)=Q_-e_-$: the first column is $(Q_+,0)^{T}$, the second $(0,Q_-)^{T}$.

**Proposition (the matrix units).** The endomorphisms $E_{\sigma\tau}$ defined by $E_{\sigma\tau}(e_\tau)=e_\sigma$, $E_{\sigma\tau}(e_{\tau'})=0$ for $\tau'\neq\tau$, satisfy $E_{\sigma\tau}E_{\tau\rho}=E_{\sigma\rho}$ and $E_{\sigma\tau}E_{\tau'\rho}=0$ for $\tau\neq\tau'$; they form a basis of $\operatorname{End}_{\mathbb C}(A)$.

*Proof.* Compute on the basis: the matrix units.

**Corollary (the exchange operators).** The two off-diagonal units $E_{+-},E_{-+}$ exchange the idempotents: $E_{+-}(e_-)=e_+$ and $E_{+-}(e_+)=0$, $E_{-+}(e_+)=e_-$ and $E_{-+}(e_-)=0$; their sum $S=E_{+-}+E_{-+}$ is the swap of the two idempotents, the matrix of $\mathrm{ts}$.

*Proof.* The definitions and the addition of matrices.

**Theorem (the centre).** The centre of $\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ is the scalar line $\mathbb C\cdot\mathrm I$: an operator commuting with every operator is $\lambda\,\mathrm{id}$.

*Proof.* If $F$ commutes with every $E_{\sigma\tau}$: the condition $FE_{++}=E_{++}F$ forces $F_{+-}=0$ (the $(+,+)$-entry of $FE_{++}$ is $F_{++}$, of $E_{++}F$ is $F_{++}$, the $(-,+)$-entry of $FE_{++}$ is $F_{-+}$ and that of $E_{++}F$ is $0$) and $F_{-+}=0$ (from $FE_{--}=E_{--}F$); $FE_{+-}=E_{+-}F$ then forces $F_{++}=F_{--}$. Conversely a scalar matrix commutes with everything.

**Theorem (simplicity).** $M_2(\mathbb C)$ is simple: its only two-sided ideals are $0$ and the whole algebra; it is the direct sum of its two minimal left ideals (the two columns), each of complex dimension $2$.

*Proof.* A nonzero ideal $I$ contains a nonzero matrix $F$, hence there are $\sigma,\tau$ with $F_{\sigma\tau}\neq0$; then $E_{\sigma\sigma}FE_{\tau\tau}=F_{\sigma\tau}E_{\sigma\tau}\in I$, so $E_{\sigma\tau}\in I$; then every matrix unit $E_{\rho\mu}=E_{\rho\sigma}E_{\sigma\tau}E_{\tau\mu}$ is in $I$; so $I=M_2$. The left ideals of the form $\{*\text{first column}\}$ and $\{*\text{second column}\}$ are minimal (a nonzero element of a column generates the column by matrix multiplication on the left by arbitrary $2\times2$ matrices).

## The Multiplicative Endomorphisms

**Theorem (the multiplicative ones).** The $\mathbb C$-algebra endomorphisms of $A$ that are bijective are the two maps $\mathrm{id}$ and $\mathrm{ts}$; the multiplicative endomorphisms that are not bijective are the projections $x\mapsto x_+e_+$, $x\mapsto x_-e_-$, and the zero map (and the maps obtained by composing the projections with the two automorphisms).

*Proof.* A unital homomorphism fixes $1$ and permutes $e_+,e_-$: two choices, both bijective. A non-unital homomorphism sends $1$ to an idempotent $p\in\{0,e_+,e_-,1\}$; the image lies in $pA$ and $f(x)=f(px)=f(p)f(x)$: for $p=e_+$ the image is $\mathbb C e_+$ and $f$ is the projection composed with an automorphism (two choices); similarly for $e_-$; for $p=0$ the map is zero.

**Corollary (the group).** The group of algebra automorphisms is $\{\mathrm{id},\mathrm{ts}\}\cong\mathbb Z/2$; its action on $\operatorname{End}_{\mathbb C}(A)$ is $F\mapsto SFS$ (with $S$ the swap matrix).

*Proof.* The automorphisms are the two maps; the conjugation $F\mapsto\mathrm{ts}\circ F\circ\mathrm{ts}^{-1}$ on endomorphisms is the conjugation by the matrix $S$ since $\mathrm{ts}$ is $S$ in the idempotent frame.

## The Involutions of the Algebra as Operators

**Definition (the induced operator, C-linear case).** For the $\mathbb C$-linear involution $\mathrm{ts}$ of $A$, define $\Phi_{\mathrm{ts}}(F)=\mathrm{ts}\circ F\circ\mathrm{ts}$ on $\operatorname{End}_{\mathbb C}(A)$.

**Definition (the induced operator, antilinear case).** For an antilinear involution $\psi$ (namely $*$ or $\bar{\cdot}$), define $\Phi_\psi(F)=\psi\circ F\circ\psi$; the composition is $\mathbb C$-linear because the two conjugations of $\psi$ cancel on the scalars: for $\lambda\in\mathbb C$, $\psi\circ F\circ\psi(\lambda x)=\psi(F(\bar\lambda\,\psi(x)))=\psi(\bar\lambda F(\psi(x)))=\lambda\,\psi(F(\psi(x)))$.

**Theorem (the three operators).** Let $S$ be the swap matrix and $c$ the entrywise conjugation $F\mapsto\bar F$ of matrices. Then:
- for $\mathrm{ts}$: $\Phi_{\mathrm{ts}}(F)=SFS$ (a $\mathbb C$-linear involution);
- for $*$: $\Phi_{*}(F)=S\bar F S$ (an antilinear involution);
- for $\bar{\cdot}$: $\Phi_{\bar{\cdot}}(F)=\bar F$ (an antilinear involution).

*Proof.* In the idempotent frame $\mathrm{ts}$ is the swap $S$ and the composition $\mathrm{ts}\circ F\circ\mathrm{ts}$ is $SFS$ because $S^{2}=\mathrm I$; the coefficient conjugation $\bar{\cdot}$ acts on the matrix entries by conjugation: $\bar{\cdot}\circ F\circ\bar{\cdot}=\bar F$; and $*=\mathrm{ts}\circ\bar{\cdot}$ gives the composition of the two: $S\bar F S$.

**Corollary (the fixed spaces of the operators).** $\operatorname{Fix}(\Phi_{\mathrm{ts}})=\{\begin{pmatrix}a&b\\c&a\end{pmatrix}:a,b,c\in\mathbb C\}$, of complex dimension $3$; the fixed space of the antilinear $\Phi_{\bar{\cdot}}$ is $\operatorname{Fix}(\Phi_{\bar{\cdot}})=\{F:\bar F=F\}=M_2(\mathbb R)$, a real form of dimension $4$ over $\mathbb R$; and $\operatorname{Fix}(\Phi_*)=S\,M_2(\mathbb R)\,S$.

*Proof.* The condition $SFS=F$: writing $SFS=\begin{pmatrix}F_{--}&F_{-+}\\F_{+-}&F_{++}\end{pmatrix}$, equality gives $F_{++}=F_{--}$ with the off-diagonal free: three complex parameters. $\Phi_{\bar{\cdot}}(F)=F$ is $\bar F=F$, that is $F\in M_2(\mathbb R)$; and $\Phi_*=S\Phi_{\bar{\cdot}}S$.

## The Automorphisms of the Operator Algebra

**Theorem (the inner automorphisms).** Every $\mathbb C$-algebra automorphism $\alpha$ of $M_2(\mathbb C)$ is inner: there is $G\in\mathrm{GL}_2(\mathbb C)$ with $\alpha(F)=GFG^{-1}$; $G$ is determined up to a nonzero scalar, and $\operatorname{Aut}(M_2(\mathbb C))\cong\mathrm{PGL}_2(\mathbb C)=\mathrm{GL}_2(\mathbb C)/\mathbb C^{*}\mathrm I$.

*Proof.* An automorphism permutes the minimal left ideals (the two columns); it takes the matrix units to a full set of matrix units, hence there is $G$ with $\alpha(E_{\sigma\tau})=GE_{\sigma\tau}G^{-1}$ (choose $G$ mapping the basis vectors as the images of $E_{++}$ prescribe); two such $G$ differ by a scalar.

**Corollary (the diagonal torus).** The subgroup of $\mathrm{PGL}_2(\mathbb C)$ of the diagonal matrices is $T=(\mathbb C^{*})^{2}/\mathbb C^{*}\cong\mathbb C^{*}$; it acts on the endomorphism algebra by $F\mapsto DFD^{-1}$, that is rescaling $F_{+-}\mapsto (a/b)F_{+-}$, $F_{-+}\mapsto(b/a)F_{-+}$, and it is the group of the frame rescalings.

*Proof.* $D=\operatorname{diag}(a,b)$, $DFD^{-1}$ has entries $F_{\sigma\tau}a_\sigma/a_\tau$.

**Theorem (the automorphisms of the algebra and those of the operator algebra).** The group of the algebra automorphisms of $A$ is $\mathbb Z/2$ and acts on $\operatorname{End}_{\mathbb C}(A)$ by conjugation by $S$; the group of the algebra automorphisms of $\operatorname{End}_{\mathbb C}(A)$ is $\mathrm{PGL}_2(\mathbb C)$; the two groups are different in size and role, and the first is embedded in the second as the class of $S$.

*Proof.* The first group is $\{\mathrm{id},\mathrm{ts}\}$; the embedding sends the non-trivial element to the class of $S$ in $\mathrm{PGL}_2(\mathbb C)$; the conjugation action on the matrix algebra is the inner action of that class.

## The Rank, the Spectrum and the Canonical Forms

**Theorem (the rank).** The rank of $F\in\operatorname{End}_{\mathbb C}(A)$ takes the values $0,1,2$. Rank $0$: $F=0$. Rank $1$: $F=u\otimes\varphi$ for $u\in A$ and $\varphi\in A^{*}$ nonzero (the decomposable tensors). Rank $2$: invertible.

*Proof.* The rank of a matrix; a matrix of rank one is the outer product of a column and a row.

**Theorem (the characteristic polynomial).** For $F$ with matrix in the idempotent frame,
$$
\chi_F(\lambda)=\lambda^{2}-(\operatorname{tr}F)\lambda+\det F,
\qquad \det F=F_{++}F_{--}-F_{+-}F_{-+},
$$
and the eigenvalues are the roots of $\chi_F$; the spectrum is $\{0\}$ for the nilpotent class, $\{0,\lambda\}$ for the rank-one non-nilpotent, and $\{\lambda,\mu\}$ (possibly equal) for the invertible.

*Proof.* The characteristic polynomial of a $2\times2$ matrix; the cases by the rank.

**Corollary (the four similarity classes of $M_2(\mathbb C)$).** Up to similarity (the conjugation by $\mathrm{GL}_2(\mathbb C)$): the scalar matrices $\lambda\mathrm I$; the diagonalisable with distinct eigenvalues $\operatorname{diag}(\lambda,\mu)$; the single Jordan class $\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$ ($\lambda$ with a Jordan block); the nilpotent nonzero class $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. The zero matrix and the invertibles belong to the first two classes.

*Proof.* The Jordan normal form of a $2\times2$ matrix.

## The Two-Sided Operators on the Algebra

**Definition (the two-sided operator).** A **two-sided operator** on $A$ is the map $x\mapsto\breve Q\,x\,\breve P$ for $\breve Q,\breve P\in A$; since $A$ is commutative it is $L_{\breve Q\breve P}$.

**Theorem (the two-sided family is the multiplication algebra).** $\{L_{\breve Q}R_{\breve P}\}=\{L_{\breve Q}:\breve Q\in A\}$, of complex dimension $2$; it is the diagonal subalgebra of $\operatorname{End}_{\mathbb C}(A)$.

*Proof.* $L_{\breve Q}R_{\breve P}(x)=\breve Q(\breve P x)=\breve Q\breve P x=L_{\breve Q\breve P}(x)$; the diagonal matrices form the two-dimensional space $\{\operatorname{diag}(a,b)\}$.

**Corollary (the two subspaces).** The endomorphism algebra is the direct sum of the diagonal algebra $\{\operatorname{diag}(a,b)\}$ (the two-sided operators) and the off-diagonal span $\{E_{+-},E_{-+}\}$ (the exchange operators); the second is not an algebra (the product of two exchange units is diagonal).

*Proof.* The matrix decomposition; $E_{+-}E_{-+}=E_{++}$.

## Summary

| object | value |
|---|---|
| $\operatorname{End}_{\mathbb C}(A)$ | $M_2(\mathbb C)$, complex dimension $4$ |
| multiplication operators $L_{\breve Q}$ | diagonal matrices $\operatorname{diag}(Q_+,Q_-)$ |
| centre | $\mathbb C\cdot\mathrm I$ |
| simplicity | $M_2(\mathbb C)$ simple; minimal left ideals: the two columns |
| multiplicative endomorphisms | $\mathrm{id}$, $\mathrm{ts}$ (bijective); the two projections and the zero map |
| induced operators | $\Phi_{\mathrm{ts}}(F)=SFS$, $\Phi_*(F)=S\bar F S$, $\Phi_{\bar{\cdot}}(F)=\bar F$ |
| fixed space of $\Phi_{\mathrm{ts}}$ | $\{\begin{pmatrix}a&b\\c&a\end{pmatrix}\}$, dimension $3$ |
| $\operatorname{Aut}(M_2(\mathbb C))$ | $\mathrm{PGL}_2(\mathbb C)$; diagonal torus $T\cong\mathbb C^{*}$ |
| rank | $0,1,2$; rank one: $u\otimes\varphi$ |
| characteristic polynomial | $\lambda^{2}-(\operatorname{tr}F)\lambda+\det F$ |
| two-sided operators | $L_{\breve Q\breve P}$, the diagonal algebra (dimension $2$) |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $e_\pm=\Pi_{\mathrm{id},\pm}$ | the idempotents, the frame $(e_+,e_-)$ | *The Peirce Decomposition of the Reduced Biquaternion Algebra* |
| $[F]$ | the matrix of $F$ in the idempotent frame | this article |
| $E_{\sigma\tau}$ | the matrix unit, $e_\tau\mapsto e_\sigma$ | this article |
| $S=E_{+-}+E_{-+}$ | the swap, the matrix of $\mathrm{ts}$ | this article |
| $\Phi_\varphi$ | the operator induced by an involution $\varphi$ | this article |

## Further Reading

- Charles W. Curtis and Irving Reiner, *Representation Theory of Finite Groups and Associative Algebras* (Interscience, 1962), for the structure of $M_n(\mathbb C)$, its ideals and its automorphisms.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, second edition, 2013), for rank, spectral and similarity normal forms.
- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the idempotent frame and the coordinates.
- [Introduction to the Operators of the Reduced Biquaternion Algebra](introduction-to-the-operators-of-the-reduced-biquaternion-algebra.html), for the framework of the operators and the envelope.
- [The Multiplication Operators of the Algebra of the Reduced Biquaternions](the-multiplication-operators-of-the-algebra-of-the-reduced-biquaternions.html), for $L_{\breve Q}$ as an operator.
- [The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra](the-svd-decomposition-of-endomorphisms-of-the-reduced-biquaternion-algebra.html), for the singular-value decomposition of $F$.
- [Classification of the Structures of the Operators of the Reduced Biquaternion Algebra](classification-of-the-structures-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the subalgebras of $M_2(\mathbb C)$.
