# __The Sesquilinear Forms on the Reduced Biquaternion Space__

## Introduction

The reduced biquaternion space $\mathbb{B}_{\mathrm{red}}$ is a complex vector space of dimension two, with basis $e_{1}=1$, $e_{2}=\vec u_{\mathrm r}$ and product carried by $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$. A **sesquilinear form** on it is a map $h:\mathbb{B}_{\mathrm{red}}\times\mathbb{B}_{\mathrm{red}}\to\mathbb{C}$, linear in the first slot and antilinear in the second. Such a form is a $2\times2$ complex matrix $H$ in the basis, and the space of all of them has real dimension eight. This article describes that space: the matrix model, the change of basis, the Hermitian and the skew-Hermitian classes with the two involutions they define, non-degeneracy, the radical, the inertia, the unitary group of a form, the two identifications of the space with its dual, and the distinction between the transpose and the adjoint of an operator.

**The results.**
1. The space $\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})$ of all sesquilinear forms on the reduced space is $\{H\in M_{2}(\mathbb{C})\}$, of real dimension $8$; the form is $h(\breve X,\breve Y)=x^{\mathsf T}H\bar y$ in the coordinates $x=(X_1,X_2)^{\mathsf T}$ of $\breve X$ in the basis $e_1,e_2$.
2. A change of basis of matrix $S$ sends $H$ to $S^{\mathsf T}H\bar S=(\bar S)^{*}H\bar S$, so the congruence action of $\mathrm{GL}_{2}(\mathbb{C})$ preserves the rank, the signature and the unitary group of the form, and its orbits on the Hermitian forms are the three signatures $(2,0)$, $(1,1)$, $(0,2)$ on the non-degenerate locus.
3. The Hermitian forms $H=H^{*}$ form a real subspace of dimension $4$, the skew-Hermitian forms $H=-H^{*}$ a real subspace of dimension $4$, and $\mathrm{Sesq}=\mathrm{Herm}\oplus\mathrm{Skew}$ through the two parts $H\mapsto\tfrac12(H+H^{*})$, $H\mapsto\tfrac12(H-H^{*})$.
4. The radical of $h$ is $\ker H$; $h$ is non-degenerate iff $\det H\neq0$, and then the inertia $(p,q)$ of $H$ is well defined and Sylvester's law holds in each coordinate.
5. The unitary group of a non-degenerate Hermitian form is $U(2)$ for $H$ positive or negative definite, and $U(1,1)$ for the split form; the Lie algebra is $\mathfrak u(2)$ or $\mathfrak u(1,1)$, of real dimension four, and $\mathfrak u(1,1)$ contains the $\mathfrak{sl}_{2}(\mathbb R)$ of the traceless part.
6. A non-degenerate sesquilinear form gives a $\mathbb{C}$-linear bijection $\mathrm{End}_{\mathbb C}(\mathbb{B}_{\mathrm{red}})\to\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})$, $F\mapsto h(F\cdot,\cdot)$; the dual space is two-dimensional and the two identifications $\mathbb{B}_{\mathrm{red}}\to\mathbb{B}_{\mathrm{red}}^{\vee}$ are a $\mathbb{C}$-linear one by a bilinear form and a $\mathbb{C}$-antilinear one by a Hermitian form.
7. The transpose of an operator is defined by a bilinear form, the adjoint by a Hermitian form; they are different maps, related through the entrywise conjugation, and the two coincide only up to the slot map that separates the bilinear and the sesquilinear layer.
8. The four forms of the four products are four points of this space: the Gram matrices $\mathrm I_{2}$, $\operatorname{diag}(1,-1)$, $\operatorname{diag}(1,-1)$, $\mathrm I_{2}$ for $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$.

**The warning of this article.** A sesquilinear form on the reduced space is a form on a **complex two-dimensional space**, and its Hermitian class is governed by Sylvester's law of inertia in that space, with three signatures and no more. It is not a form on a four-dimensional complex space, and no inertia other than $(2,0)$, $(1,1)$, $(0,2)$ occurs on the non-degenerate locus.

**The boundaries.** The algebra and the basis are *Reduced Biquaternion Space*; the four forms that come from the four products are *The Forms of the Algebra of the Reduced Biquaternions*; the involutions are *The Two Involutions and the Group of Involutions of the Reduced Biquaternions*; the operators are *Introduction to the Operators of the Reduced Biquaternion Algebra*.

**Notation.** $\breve X=X_t+X_r\vec u_{\mathrm r}=X_1e_1+X_2e_2$ with $e_1=1$, $e_2=\vec u_{\mathrm r}$, so $X_1=X_t$, $X_2=X_r$; $A^{*}=\bar A^{\mathsf T}$ is the conjugate transpose of a matrix; $\bar A$ is the entrywise conjugate and $A^{\mathsf T}$ the transpose. The inner product of the coefficient field is written $\bar b a$ for $a,b\in\mathbb C$.

## The Space of Sesquilinear Forms

**Definition (sesquilinear).** A map $h:\mathbb{B}_{\mathrm{red}}\times\mathbb{B}_{\mathrm{red}}\to\mathbb{C}$ is **sesquilinear** when
$$
h(\lambda\breve X+\mu\breve X',\breve Y)=\lambda h(\breve X,\breve Y)+\mu h(\breve X',\breve Y),\qquad
h(\breve X,\lambda\breve Y+\mu\breve Y')=\bar\lambda h(\breve X,\breve Y)+\bar\mu h(\breve X,\breve Y').
$$

**Proposition (the matrix model).** The map $h\mapsto H$ with $H_{ij}=h(e_i,e_j)$ is a bijection of $\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})$ onto $M_{2}(\mathbb{C})$, and
$$
h(\breve X,\breve Y)=x^{\mathsf T}H\bar y=\sum_{i,j=1}^{2}H_{ij}X_i\bar Y_j .
$$

*Proof.* A sesquilinear form is determined by its values on the four pairs of basis vectors, which are the four entries of $H$, so the map is injective; conversely, given $H$, the formula defines a map linear in $x$ and antilinear in $\bar y$ with the four prescribed values, so the map is surjective. Writing $\breve X=\sum_i X_ie_i$, $\breve Y=\sum_j Y_je_j$ and using the two linearity clauses gives the display.

**Corollary (dimension).** $\dim_{\mathbb C}\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})=4$ and $\dim_{\mathbb R}\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})=8$.

*Proof.* The matrix model identifies the space with $M_2(\mathbb C)$, of complex dimension four and real dimension eight.

**Proposition (change of basis).** Let $S\in\mathrm{GL}_{2}(\mathbb{C})$ be the matrix of a change of basis, so that a vector of coordinates $x$ in the old basis has coordinates $x'=S^{-1}x$ in the new one. Then the matrix of $h$ in the new basis is
$$
H'=S^{\mathsf T}H\bar S=(\bar S)^{*}H\bar S .
$$
The congruence $H\mapsto A^{*}HA$ with $A\in\mathrm{GL}_{2}(\mathbb{C})$ is the induced action, since $A=\bar S$ runs through the whole group.

*Proof.* $h(\breve X,\breve Y)=x^{\mathsf T}H\bar y=(Sx')^{\mathsf T}H\overline{Sy'}=x'^{\mathsf T}(S^{\mathsf T}H\bar S)\bar y'$, which is the matrix in the new basis. Since $(\bar S)^{*}=\overline{\bar S}^{\mathsf T}=S^{\mathsf T}$, the matrix of the congruence is $A=\bar S$, and $S\mapsto\bar S$ is a bijection of $\mathrm{GL}_2(\mathbb C)$.

## The Two Classes: Hermitian and Skew-Hermitian

**Definition and Proposition (the two involutions).** For a form $h$ define its **conjugate-transpose** $h^{*}$ by $h^{*}(\breve X,\breve Y)=\overline{h(\breve Y,\breve X)}$. Then $({}^{*})$ is a real-linear involution of $\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})$ whose matrix is the conjugate transpose $H^{*}$. The form is **Hermitian** when $h^{*}=h$ and **skew-Hermitian** when $h^{*}=-h$.

*Proof.* $\overline{h(\breve Y,\breve X)}=\overline{y^{\mathsf T}H\bar x}=\bar y^{\mathsf T}\bar H x=x^{\mathsf T}\bar H^{\mathsf T}\bar y$, so the matrix of $h^*$ is $\bar H^{\mathsf T}=H^*$; the map $H\mapsto H^*$ is real linear, and $(H^*)^*=H$. The two classes are the fixed space and the anti-fixed space of this involution.

**Theorem (the direct sum).** $\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})=\mathrm{Herm}\oplus\mathrm{Skew}$ and the two summands are real subspaces of dimension $4$ each, with
$$
\dim_{\mathbb R}\mathrm{Herm}=4,\qquad \dim_{\mathbb R}\mathrm{Skew}=4,\qquad \mathrm{Herm}\cap\mathrm{Skew}=\{0\}.
$$

*Proof.* The two projections $H\mapsto\tfrac12(H+H^{*})$ and $H\mapsto\tfrac12(H-H^{*})$ are real linear and add to the identity; their images lie in the two classes and their kernels are the opposite classes. A Hermitian matrix has four real parameters, $\begin{pmatrix}a&b\\ \bar b&c\end{pmatrix}$ with $a,c\in\mathbb R$, $b\in\mathbb C$; the skew-Hermitian ones are $i$ times them, with three real diagonal entries of the form $\begin{pmatrix}ia&b\\ -\bar b&ic\end{pmatrix}$, $a,c\in\mathbb R$, $b\in\mathbb C$.

**Proposition (the two distinguished Hermitian forms).** The two Hermitian forms carried by the algebra itself have the Gram matrices $\operatorname{diag}(1,-1)$ and $\mathrm I_{2}$ in the basis $e_1,e_2$: they are $\langle\breve X,\breve Y\rangle_{*}=X_t\bar Y_t-X_r\bar Y_r$ and $\langle\breve X,\breve Y\rangle_{\mathrm{ts}*}=X_t\bar Y_t+X_r\bar Y_r$. The first has inertia $(1,1)$, the second $(2,0)$.

*Proof.* Evaluate at the four pairs of basis vectors, using $\vec u_{\mathrm r}\bar{\vec u_{\mathrm r}}$ read through the coefficient conjugation: $\langle e_1,e_1\rangle_*=1$, $\langle e_1,e_2\rangle_*=0$, $\langle e_2,e_2\rangle_*=-1$; and $\langle e_2,e_2\rangle_{\mathrm{ts}*}=+1$. The signs are the two diagonal entries.

## Non-Degeneracy, the Radical, the Inertia

**Proposition (radical and degeneracy).** The **radical** of $h$ is
$$
\operatorname{rad}(h)=\{\breve X: h(\breve X,\breve Y)=0\ \text{for all }\breve Y\}=\ker H,
$$
and $h$ is non-degenerate iff $\det H\neq0$. For a Hermitian form the radical is the kernel of the Hermitian form and the rank is the rank of $H$.

*Proof.* $h(\breve X,\breve Y)=0$ for all $\breve Y$ iff $x^{\mathsf T}H\bar y=0$ for all $y$, iff $x^{\mathsf T}H=0$, iff $H^{\mathsf T}x=0$, iff $x\in\ker H^{\mathsf T}$; $\det H=\det H^{\mathsf T}$ and the kernel of a matrix and of its transpose have the same dimension. For a Hermitian form the map $\breve X\mapsto h(\breve X,\cdot)$ is antilinear, and its kernel is $\ker H$ again.

**The rank ladder, the first statement.** For a sesquilinear form the rank is $0$, $1$ or $2$:
$$
\mathrm{rank}\,H=2:\ h\ \text{non-degenerate};\qquad \mathrm{rank}\,H=1:\ \operatorname{rad}(h)\ \text{a complex line};\qquad \mathrm{rank}\,H=0:\ h=0 .
$$

*Proof.* Rank-nullity in $\mathbb C^2$.

**Theorem (Sylvester's law in each coordinate).** Let $h$ be a non-degenerate Hermitian form on $\mathbb{B}_{\mathrm{red}}$. There is a basis in which $H=\operatorname{diag}(1,\ldots,1,-1,\ldots,-1)$ with $p$ entries $+1$ and $q$ entries $-1$, $p+q=2$, and the pair $(p,q)$ does not depend on the basis. The pair is the **inertia**.

*Proof.* Diagonalise $H$ by the Gram–Schmidt process in the sesquilinear setting: if $h(\breve X,\breve X)\neq0$ for some $\breve X$ one splits off the line $\mathbb C\breve X$ and its orthogonal complement, which is a complex line because the ambient has dimension two; the two cases $h(\breve X,\breve X)>0$ and $<0$ give a diagonal entry of the corresponding sign; the process terminates in two steps. Uniqueness is the inertia theorem: $p$ is the maximal dimension of a subspace on which $h$ is positive definite, an invariant of the congruence class.

**Corollary (three non-degenerate classes and the degenerate strata).** The non-degenerate Hermitian forms fall into the three classes $(2,0)$, $(1,1)$, $(0,2)$, and the degenerate ones into the three ranks $1$ (of either sign) and the zero form. The representatives are $\mathrm I_2$, $\operatorname{diag}(1,-1)$ and $-\mathrm I_2$.

## The Unitary Group of a Form

**Definition.** For a non-degenerate Hermitian form $h$ the **unitary group** of $h$ is
$$
U(h)=\{A\in\mathrm{GL}_{2}(\mathbb{C}): A^{*}HA=H\}.
$$

**Proposition (the three groups).** In the three signatures:
$$
H=\mathrm I_2:\ U(h)=U(2);\qquad H=\operatorname{diag}(1,-1):\ U(h)=U(1,1);\qquad H=-\mathrm I_2:\ U(h)=U(2).
$$
The group is a real Lie group of real dimension $4$ in each case, and the map $A\mapsto \bar A$ sends $U(h)$ to $U(\bar H)$, so the definite form and its negative have conjugate groups.

*Proof.* $A^*A=\mathrm I$ is the definition of $U(2)$; $A^{*}\operatorname{diag}(1,-1)A=\operatorname{diag}(1,-1)$ is the definition of $U(1,1)$; the equation for $-\mathrm I$ is the equation for $\mathrm I$ multiplied by $-1$. On the Lie algebra the defining equation linearises to $X^{*}H+HX=0$. The map $X\mapsto X^{*}H+HX$ is real linear from $M_2(\mathbb C)$, of real dimension $8$, onto the Hermitian matrices, of real dimension $4$, and it is onto: for a Hermitian $K$ the choice $Y=\tfrac12 H^{-1}K$ gives $Y^{*}H+HY=\tfrac12 K+\tfrac12 K=K$, because $Y^{*}H=\tfrac12 K^{*}H^{-*}H=\tfrac12 K$ and $HY=\tfrac12 HH^{-1}K=\tfrac12 K$, using $K^{*}=K$ and $H^{*}=H$. The Lie algebra is the kernel of that surjective map, so its real dimension is $8-4=4$.

**Proposition (the split group and its compact part).** For $H=\operatorname{diag}(1,-1)$ write $A=\begin{pmatrix}\alpha&\beta\\ \gamma&\delta\end{pmatrix}$. Then $A\in U(1,1)$ iff
$$
|\alpha|^{2}-|\gamma|^{2}=1,\qquad |\delta|^{2}-|\beta|^{2}=1,\qquad \bar\alpha\beta-\bar\gamma\delta=0,\qquad \det A\in U(1)\ \text{with }|\det A|=1 .
$$
The subgroup of determinant $1$ is $\mathrm{SU}(1,1)\cong\mathrm{SL}_{2}(\mathbb R)$, and $U(1,1)\cong(\mathrm{SU}(1,1)\times U(1))/\mathbb Z_2$.

*Proof.* Expanding $A^{*}HA=H$ gives $\bar\alpha\alpha-\bar\gamma\gamma=1$, $\bar\alpha\beta-\bar\gamma\delta=0$, $\bar\beta\beta-\bar\delta\delta=-1$ and $\bar\beta\alpha-\bar\delta\gamma=0$; the last is the conjugate of the second, and $|\delta|^2-|\beta|^2=1$ is the third rearranged. The determinant satisfies $|\det A|^2=\det A^{*}HA/\det H=1$. The identification $\mathrm{SU}(1,1)\cong\mathrm{SL}_2(\mathbb R)$ is the standard Cayley transform; the determinant gives the central $U(1)$.

**Corollary (the stabiliser of a form).** The orbit of a non-degenerate Hermitian form under $\mathrm{GL}_2(\mathbb C)$ is the congruence class of its signature, of real dimension $8-4=4$, and the stabiliser of each point of the orbit is the unitary group of the form.

*Proof.* Orbit–stabiliser: $\dim_{\mathbb R}\mathrm{GL}_2(\mathbb C)=8$, $\dim_{\mathbb R}U(h)=4$, so the orbit of a non-degenerate form has dimension four. The orbit is the set of forms of the signature, by Sylvester's law.

## The Dual Space and the Two Identifications

**Definition.** The dual space is $\mathbb{B}_{\mathrm{red}}^{\vee}=\mathrm{Hom}_{\mathbb C}(\mathbb{B}_{\mathrm{red}},\mathbb C)$, with dual basis $e^{1},e^{2}$ defined by $e^{i}(e_{j})=\delta^{i}_{j}$.

**Proposition (the two identifications).** Let $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ be the tessarine bilinear and tessarine sesquilinear forms, of Gram matrices $\mathrm I_2$ in the basis $e_1,e_2$. Then
$$
\breve X\mapsto \langle\breve X,\cdot\rangle_{\mathrm{ts}}\ \text{is a }\mathbb C\text{-linear isomorphism }\mathbb{B}_{\mathrm{red}}\to\mathbb{B}_{\mathrm{red}}^{\vee},\qquad
\breve X\mapsto \langle\breve X,\cdot\rangle_{\mathrm{ts}*}\ \text{is a }\mathbb C\text{-antilinear isomorphism}.
$$
In the dual basis the first sends $\breve X=X_1e_1+X_2e_2$ to the covector $(X_1,X_2)$ and the second to $(\bar X_1,\bar X_2)$.

*Proof.* $\langle\breve X,\breve Y\rangle_{\mathrm{ts}}=X_1Y_1+X_2Y_2$ is linear in $\breve Y$, and it is linear in $\breve X$; $\langle\breve X,\breve Y\rangle_{\mathrm{ts}*}=X_1\bar Y_1+X_2\bar Y_2$ is antilinear in $\breve Y$, and linear in $\breve X$ with the coefficients conjugated when $\breve X$ is rescaled by $\lambda$: at $\lambda\breve X$ the form is $\lambda\bar Y\cdot$, so the map $\breve X\mapsto h(\breve X,\cdot)$ is $\mathbb C$-linear for the bilinear form and $\mathbb C$-antilinear for the Hermitian one (since a Hermitian form is linear in the first slot). Non-degeneracy gives injectivity, and equal dimensions give bijectivity. The coordinate displays are the Gram matrices.

**The third statement, the pairing of the two slots.** For a sesquilinear form the map $\breve X\mapsto h(\breve X,\cdot)$ is $\mathbb C$-linear, and the map $\breve Y\mapsto h(\cdot,\breve Y)$ is $\mathbb C$-antilinear; the first is the identification through $h$ itself, the second the identification through the conjugate form $\bar h$. The dual space therefore receives two maps from the space, one linear and one antilinear, and the antilinear one is the one that carries the Hermitian structure.

*Proof.* Both assertions are the two linearity clauses of the definition, read with the scalar in the opposite slot.

**Proposition (the dual of a sesquilinear form).** Each sesquilinear form $h$ is a linear map $\mathbb{B}_{\mathrm{red}}\to\mathbb{B}_{\mathrm{red}}^{\vee}$ tensored with the conjugation, that is $h\in\mathbb{B}_{\mathrm{red}}^{\vee}\otimes_{\mathbb C}\mathbb{B}_{\mathrm{red}}^{\vee}$ with the second factor read in its conjugate; $\dim_{\mathbb C}\mathrm{Sesq}=4=2\times2$.

*Proof.* The matrix $H=(H_{ij})$ is the array of the coefficients of $h(e_i,\cdot)$ on $e^{j}$; a form is determined by the two covectors $h(e_1,\cdot)$, $h(e_2,\cdot)$, and the array of two covectors is an element of $\mathbb C^2\otimes\mathbb C^2$ of complex dimension four.

## Transpose and Adjoint Kept Apart

**Definition (the transpose).** Let $b$ be a non-degenerate **bilinear** form on $\mathbb{B}_{\mathrm{red}}$. The **transpose** of $F\in\mathrm{End}_{\mathbb C}(\mathbb{B}_{\mathrm{red}})$ with respect to $b$ is the unique operator $F^{\mathsf T_b}$ with
$$
b(F\breve X,\breve Y)=b(\breve X,F^{\mathsf T_b}\breve Y).
$$

**Definition (the adjoint).** Let $h$ be a non-degenerate **Hermitian** form on $\mathbb{B}_{\mathrm{red}}$. The **adjoint** of $F$ with respect to $h$ is the unique operator $F^{*_h}$ with
$$
h(F\breve X,\breve Y)=h(\breve X,F^{*_h}\breve Y).
$$

**Proposition (the matrices).** With $B$ the Gram matrix of $b$ and $H$ that of $h$,
$$
F^{\mathsf T_b}=B^{-1}F^{\mathsf T}B,\qquad F^{*_h}=H^{-1}F^{*}H .
$$
The transpose is $\mathbb C$-linear in $F$, the adjoint is $\mathbb C$-antilinear: $(\lambda F)^{*_h}=\bar\lambda F^{*_h}$.

*Proof.* $b(F\breve X,\breve Y)=(Fx)^{\mathsf T}B\bar y=x^{\mathsf T}F^{\mathsf T}B\bar y$ and $b(\breve X,G\breve Y)=x^{\mathsf T}BG\bar y$; the equality for all $x,y$ is $F^{\mathsf T}B=BG$, hence $G=B^{-1}F^{\mathsf T}B$. The same computation with $H$ in place of $B$ gives the adjoint, with $H^*=H$ used in the second slot. The antilinearity of the adjoint is the antilinearity of $h$ in its second slot.

**Theorem (the two are different maps).** The transpose of $F$ with respect to the bilinear form $b$ and the adjoint of $F$ with respect to the Hermitian form $h$ are two maps of two different linearity types and two different formulas:
$$
F^{\mathsf T_b}=B^{-1}F^{\mathsf T}B\quad(\mathbb C\text{-linear in }F),\qquad F^{*_h}=H^{-1}F^{*}H\quad(\mathbb C\text{-antilinear in }F).
$$
They agree for every $F$ only if every operator is real, which is false; they agree for a given $F$ when $H^{-1}F^{*}H=B^{-1}F^{\mathsf T}B$, in particular for $F\in\mathbb R\cdot\mathrm I$. The transpose needs a bilinear form and the adjoint a Hermitian one, and the two differ by the entrywise conjugation on the matrix model.

*Proof.* The two formulas are the proposition. For a bilinear form there is no conjugate in the defining equation, which is $\mathbb C$-bilinear in its two slots, so the solution is $\mathbb C$-linear in $F$. For a Hermitian form the second slot is antilinear, the linearity of the defining equation in $F$ is reversed, and the solution is $\mathbb C$-antilinear in $F$. With $B=H=\mathrm I_2$ the two formulas read $F^{\mathsf T}$ and $F^{*}=\bar F^{\mathsf T}$, which differ as soon as $F$ has a non-real entry; equality for every $F$ would make every matrix real. The agreement for one operator is the displayed condition, satisfied by the real scalars.

**Remark (the concrete pair).** For $b=\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $h=\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$, both of Gram matrix $\mathrm I_2$, the transpose is $F^{\mathsf T}$ and the adjoint is $F^{*}=\bar F^{\mathsf T}$, so the adjoint is the entrywise conjugate of the transpose. For $b=\langle\cdot,\cdot\rangle$ and $h=\langle\cdot,\cdot\rangle_{*}$, both of Gram matrix $N=\operatorname{diag}(1,-1)$, the transpose is $N^{-1}F^{\mathsf T}N$ and the adjoint is $N^{-1}F^{*}N$; the two are again related by the entrywise conjugation of the middle matrix.

## Summary

| object | value |
|---|---|
| $\mathrm{Sesq}(\mathbb{B}_{\mathrm{red}})$ | $M_2(\mathbb C)$; real dimension $8$ |
| $h(\breve X,\breve Y)$ | $x^{\mathsf T}H\bar y$ |
| change of basis | $H\mapsto S^{\mathsf T}H\bar S=(\bar S)^*H\bar S$ |
| Hermitian / skew | $H=H^*$ / $H=-H^*$; real dimensions $4$ and $4$ |
| non-degenerate | $\det H\neq0$; radical $\ker H$ |
| inertia | $(2,0)$, $(1,1)$, $(0,2)$; representatives $\mathrm I_2$, $\operatorname{diag}(1,-1)$, $-\mathrm I_2$ |
| unitary group | $U(2)$ for definite, $U(1,1)$ for split; real dimension $4$; $\mathrm{SU}(1,1)\cong\mathrm{SL}_2(\mathbb R)$ |
| orbit | a congruence class of forms, real dimension $4$ |
| dual | $(\mathbb B_{\mathrm{red}})^\vee$, basis $e^1,e^2$; linear via $\langle\cdot\rangle_{\mathrm{ts}}$, antilinear via $\langle\cdot\rangle_{\mathrm{ts}*}$ |
| bijection | $F\mapsto h(F\cdot,\cdot)$: $\mathrm{End}_{\mathbb C}(\mathbb B_{\mathrm{red}})\cong\mathrm{Sesq}(\mathbb B_{\mathrm{red}})$ |
| transpose | $F^{\mathsf T_b}=B^{-1}F^{\mathsf T}B$ (bilinear form) |
| adjoint | $F^{*_h}=H^{-1}F^*H$ (Hermitian form), antilinear in $F$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathbb B_{\mathrm{red}}$ | the reduced biquaternion space over $\mathbb C$ | *Reduced Biquaternion Space* |
| $e_1,e_2$ | the basis $1,\vec u_{\mathrm r}$ | this article |
| $\mathrm{Sesq}(\mathbb B_{\mathrm{red}})$ | all sesquilinear forms, $\cong M_2(\mathbb C)$ | this article |
| $H$ | the Gram matrix, $H_{ij}=h(e_i,e_j)$ | this article |
| $b,h$ | a bilinear form, a Hermitian form | this article |
| $B,K$ | the Gram matrices $N=\operatorname{diag}(1,-1)$, $\mathrm I_2$ | *The Forms of the Algebra of the Reduced Biquaternions* |
| $F^{\mathsf T_b},F^{*_h}$ | the transpose and the adjoint | this article |
| $U(h)$ | the unitary group of $h$ | this article |

## Further Reading

- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, 2013), for bilinear and sesquilinear forms, the inertia theorem and the unitary groups of a form.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces* (Springer, 1974), for the dual space, the dual basis and the two identifications of a space with its dual.
- Serge Lang, *Algebra* (Springer, 2002), for the congruence action of $\mathrm{GL}_n$ on Hermitian forms and for the group $U(1,1)$.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the space, its basis and its product.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms of the four products with their Gram matrices.
- [The Two Involutions and the Group of Involutions of the Reduced Biquaternions](the-two-involutions-and-the-group-of-involutions.html), for the star and the bar used in the two slots.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for the operator side of the bijection $F\mapsto h(F\cdot,\cdot)$.
- [The Unitary Group of the Reduced Biquaternion Algebra](the-unitary-group-of-the-reduced-biquaternion-algebra.html), for the group of the definite form as a subgroup of $\mathrm{GL}_2(\mathbb C)$.
- [Hermitian Forms over the Reduced Biquaternion Algebra and the Unitary Witt Group](hermitian-forms-over-the-reduced-biquaternion-algebra-and-the-unitary-witt-group.html), for the companion article of this section.

