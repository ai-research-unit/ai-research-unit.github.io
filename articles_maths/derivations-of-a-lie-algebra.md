
# __Derivations of a Lie Algebra__

## Introduction

A **derivation** of a Lie algebra $\mathfrak{g}$ is a linear operator $D:\mathfrak{g}\to\mathfrak{g}$ that satisfies the Leibniz rule for the bracket, $D([x,y])=[Dx,y]+[x,Dy]$. The Jacobi identity says that every adjoint operator $\operatorname{ad}_x=[x,-]$ is a derivation, and the derivations of this special form are the **inner** ones; the others, read modulo the inner ones, are the **outer** derivations. This article studies the derivation algebra $\operatorname{Der}(\mathfrak{g})$ as a Lie algebra of operators on $\mathfrak{g}$: the Leibniz rule as a commutation relation with the adjoint operators, the description of $\operatorname{Der}(\mathfrak{g})$ as the normaliser of $\operatorname{ad}(\mathfrak{g})$ with a matching induced operator, the exact sequence that separates the centre, the inner and the outer derivations, the identification of the outer derivations with the first cohomology group, the behaviour under direct sums, the restricted structure in positive characteristic, and the exact dimensions in the examples.

The structural facts are established in *Structure of Lie Algebras* and are cited, not reproved: that the derivations form a Lie subalgebra of $\operatorname{End}_K(\mathfrak{g})$, that the inner derivations are an ideal, that $\operatorname{Out}(\mathfrak{g})=\operatorname{Der}(\mathfrak{g})/\operatorname{Inn}(\mathfrak{g})$ is the quotient, and that a semisimple Lie algebra over a field of characteristic zero has no outer derivations. The bracket, the Jacobi identity, the centre and the adjoint map are *Lie Algebras*; the Chevalley–Eilenberg complex and its first cohomology are *Lie Algebra Cohomology*; the derivation of an associative algebra is *Automorphisms and Derivations of Algebras*.

The article stays inside Part I and reasons with no form and no distance: the Killing form is not used, and the semisimplicity criterion it carries is not invoked. The Lie algebra of the automorphism group, the exponential of a derivation and the correspondence between derivations and one-parameter subgroups are named as forward references and belong to Part II. The base is a field $K$, and $\mathfrak{g}$ is a Lie algebra of finite dimension over $K$; the characteristic is arbitrary and every characteristic-dependent statement is flagged.

## The Leibniz Rule as an Operator Identity

### The Definition, Recalled

**Definition.** A **derivation** of $\mathfrak{g}$ is a $K$-linear map $D:\mathfrak{g}\to\mathfrak{g}$ with

$$
D([x,y])=[Dx,y]+[x,Dy]\qquad\text{for all }x,y\in\mathfrak{g}.
$$

The set of derivations is a subspace of $\operatorname{End}_K(\mathfrak{g})$, written $\operatorname{Der}(\mathfrak{g})$, and a Lie subalgebra under the commutator $[D,E]=D\circ E-E\circ D$; the **inner derivations** are the operators $\operatorname{ad}_x$, forming the image $\operatorname{Inn}(\mathfrak{g})=\operatorname{ad}(\mathfrak{g})$. Both statements are from *Structure of Lie Algebras*, together with the fact that $\operatorname{Inn}(\mathfrak{g})$ is an ideal, so that $\operatorname{Out}(\mathfrak{g})=\operatorname{Der}(\mathfrak{g})/\operatorname{Inn}(\mathfrak{g})$ is a Lie algebra.

**Remark.** The identity operator is a derivation exactly when $\mathfrak{g}$ is abelian: the Leibniz rule for $\operatorname{id}$ reads $[x,y]=[x,y]+[x,y]$, that is $[x,y]=0$ for all $x,y$.

### The Commutation Form

**Proposition (the operator form of the Leibniz rule).** Let $D\in\operatorname{End}_K(\mathfrak{g})$. Then $D$ is a derivation if and only if

$$
[D,\operatorname{ad}_x]=\operatorname{ad}_{Dx}\qquad\text{for all }x\in\mathfrak{g},
$$

the bracket of operators being the commutator in $\operatorname{End}_K(\mathfrak{g})$.

**Proof.** For every $y$, $[D,\operatorname{ad}_x](y)=D([x,y])-[x,Dy]$; the Leibniz rule says exactly that this equals $[Dx,y]=\operatorname{ad}_{Dx}(y)$ for all $x,y$.

**Corollary.** A derivation $D$ commutes with $\operatorname{ad}_x$ exactly when $Dx$ is central; in particular $D(\mathfrak z(\mathfrak{g}))\subseteq\mathfrak z(\mathfrak{g})$.

**Proof.** $[D,\operatorname{ad}_x]=0$ is $\operatorname{ad}_{Dx}=0$, whose kernel is the centre; apply this to a central $z$.

### The Derivation Algebra as a Normaliser

**Definition.** The **normaliser** of the subspace $\operatorname{ad}(\mathfrak{g})\subseteq\operatorname{End}_K(\mathfrak{g})$ is

$$
\mathfrak n=\{\,T\in\operatorname{End}_K(\mathfrak{g}) : [T,\operatorname{ad}(\mathfrak{g})]\subseteq\operatorname{ad}(\mathfrak{g})\,\}.
$$

It is the largest subspace of $\operatorname{End}_K(\mathfrak{g})$ in which $\operatorname{ad}(\mathfrak{g})$ is an ideal, and it is a Lie subalgebra.

**Theorem.** $\operatorname{Der}(\mathfrak{g})\subseteq\mathfrak n$, and a member $T$ of $\mathfrak n$ lies in $\operatorname{Der}(\mathfrak{g})$ if and only if $[T,\operatorname{ad}_x]=\operatorname{ad}_{Tx}$ for all $x$.

**Proof.** A derivation satisfies this by the proposition, hence lies in $\mathfrak n$. Conversely a member of $\mathfrak n$ satisfies $[T,\operatorname{ad}_x]=\operatorname{ad}_{\digamma_{\mathrm{map}}(x)}$ for some linear $\digamma_{\mathrm{map}}$ determined up to an element of the centre; the displayed condition says $\digamma_{\mathrm{map}}=T$, which by the proposition is the Leibniz rule.

**Proposition (the inclusion is proper).** If $\mathfrak{g}$ is not abelian and has nonzero centre then $\operatorname{Der}(\mathfrak{g})\neq\mathfrak n$.

**Proof.** The identity lies in $\mathfrak n$, because $[\operatorname{id},\operatorname{ad}_x]=0$, and it is not a derivation by the remark.

**Example.** In the Heisenberg algebra the identity lies in $\mathfrak n$ and not in $\operatorname{Der}(\mathfrak{g})$; the discrepancy measures the centre, through which every operator commutes with $\operatorname{ad}(\mathfrak{g})$.

## Inner and Outer Derivations

### The Adjoint Map and the Exact Sequence

**Proposition (the basic exact sequence).** The adjoint map $\operatorname{ad}:\mathfrak{g}\to\operatorname{Der}(\mathfrak{g})$ is a Lie algebra homomorphism with kernel $\mathfrak z(\mathfrak{g})$, hence $\operatorname{Inn}(\mathfrak{g})\cong\mathfrak{g}/\mathfrak z(\mathfrak{g})$ and

$$
\boxed{\;0\longrightarrow\mathfrak z(\mathfrak{g})\longrightarrow\mathfrak{g}\xrightarrow{\operatorname{ad}}\operatorname{Der}(\mathfrak{g})\longrightarrow\operatorname{Out}(\mathfrak{g})\longrightarrow0\;} .
$$

**Proof.** The homomorphism property is $\operatorname{ad}_{[x,y]}=[\operatorname{ad}_x,\operatorname{ad}_y]$, which is the Jacobi identity; the kernel is the centre; the image is $\operatorname{Inn}(\mathfrak{g})$; the quotient is $\operatorname{Out}(\mathfrak{g})$.

**Corollary.** $\operatorname{Inn}(\mathfrak{g})\cong\mathfrak{g}$ exactly when $\mathfrak{g}$ has trivial centre, and $\operatorname{Inn}(\mathfrak{g})=0$ exactly when $\mathfrak{g}$ is abelian.

### The Identification with the First Cohomology

**Theorem.** With coefficients in the adjoint module $\mathfrak{g}$,

$$
\boxed{\;\operatorname{Der}(\mathfrak{g})=Z^1(\mathfrak{g};\mathfrak{g}),\qquad
\operatorname{Inn}(\mathfrak{g})=B^1(\mathfrak{g};\mathfrak{g}),\qquad
\operatorname{Out}(\mathfrak{g})=H^1(\mathfrak{g};\mathfrak{g})\;}.
$$

**Proof.** The differential on a one-cochain $\delta:\mathfrak{g}\to\mathfrak{g}$ is $d\delta(x,y)=[x,\delta(y)]-[y,\delta(x)]-\delta([x,y])$; its vanishing is the Leibniz rule read with one argument transposed. The coboundaries are the inner derivations, by the identification recorded in *Lie Algebra Cohomology*, and the quotient is $\operatorname{Out}(\mathfrak{g})$.

**Corollary.** $\operatorname{Out}(\mathfrak{g})=0$ for a semisimple $\mathfrak{g}$ over a field of characteristic zero, by the vanishing of the first cohomology with coefficients in the adjoint module, which is the first Whitehead lemma of *Lie Algebra Cohomology* and the cohomological form of the theorem of *Structure of Lie Algebras* that every derivation of such an algebra is inner.

## Derivations and the Operations

### Direct Sums

**Proposition.** Let $\mathfrak{g}_1$ and $\mathfrak{g}_2$ be Lie algebras. Then $\operatorname{Der}(\mathfrak{g}_1\oplus\mathfrak{g}_2)$ contains $\operatorname{Der}(\mathfrak{g}_1)\oplus\operatorname{Der}(\mathfrak{g}_2)$, and in addition contains the operators with a single cross component $\digamma_{\mathrm{map}}:\mathfrak{g}_1\to\mathfrak{g}_2$ or $Ξ_{\mathrm{wfn}}:\mathfrak{g}_2\to\mathfrak{g}_1$ that kills the derived subalgebra of the source and takes values in the centre of the target.

**Proof.** A derivation $D$ of the direct sum has four components, and the diagonal ones are derivations of the summands. For a single cross component $D(x_1,x_2)=(0,\digamma_{\mathrm{map}}(x_1))$ the Leibniz rule reads $\digamma_{\mathrm{map}}([x_1,y_1])=[\digamma_{\mathrm{map}}(x_1),y_2]+[x_2,\digamma_{\mathrm{map}}(y_1)]$; taking $x_2=y_2=0$ forces $\digamma_{\mathrm{map}}([x_1,y_1])=0$, so $\digamma_{\mathrm{map}}$ kills the derived subalgebra, and then the right-hand side must vanish for all $x_2,y_2$, so $\digamma_{\mathrm{map}}$ takes values in the centre. The converse is immediate.

**Corollary.** If both summands are perfect with trivial centre then $\operatorname{Der}(\mathfrak{g}_1\oplus\mathfrak{g}_2)=\operatorname{Der}(\mathfrak{g}_1)\oplus\operatorname{Der}(\mathfrak{g}_2)$.

### The Restricted Structure in Characteristic $p$

**Proposition (the iterated Leibniz rule).** For a derivation $D$ and all $x,y$ and all $n\geq0$,

$$
\boxed{\;D^n([x,y])=\sum_{i=0}^{n}\binom{n}{i}\,[D^ix,D^{n-i}y]\;},
$$

with $D^0=\operatorname{id}$.

**Proof.** Induction on $n$ using $D([u,v])=[Du,v]+[u,Dv]$ and Pascal's rule.

**Corollary (the $p$-th power of a derivation).** Let $K$ have characteristic $p>0$. If $D$ is a derivation then $D^p$ is a derivation.

**Proof.** With $n=p$ the binomial coefficient $\binom{p}{i}$ is divisible by $p$, hence zero in $K$, for $0<i<p$, so only the end terms survive: $D^p([x,y])=[D^px,y]+[x,D^py]$.

**Remark.** The corollary makes $\operatorname{Der}(\mathfrak{g})$ a restricted Lie algebra under the $p$-map $D\mapsto D^p$ when $K$ has characteristic $p$; the restricted structure is treated with the graded Lie algebras in characteristic $p$, later in this Part. If a derivation is nilpotent then $\exp(D)$ is an automorphism, the nilpotent instance of the correspondence between the derivation algebra and the automorphism group of Part II.

## Worked Cases

### The Abelian Algebra

**Proposition.** If $\mathfrak{g}$ is abelian then every linear operator is a derivation and

$$
\operatorname{Der}(\mathfrak{g})=\operatorname{End}_K(\mathfrak{g}),\qquad
\operatorname{Inn}(\mathfrak{g})=0,\qquad
\operatorname{Out}(\mathfrak{g})=\operatorname{End}_K(\mathfrak{g}).
$$

**Proof.** The bracket vanishes identically, so the Leibniz rule is vacuous; the adjoint operators are all zero.


### The Two-Dimensional Non-Abelian Algebra

Let $\mathfrak l$ have basis $x,y$ with $[x,y]=x$. Then $\mathfrak l$ has trivial centre and every derivation is inner.

**Proposition.** $\operatorname{Der}(\mathfrak l)=\operatorname{Inn}(\mathfrak l)$ has dimension $2$, so $\operatorname{Out}(\mathfrak l)=0$.

**Proof.** For $Dx=ax+cy$ and $Dy=bx+dy$ the Leibniz rule on the single bracket gives $Dx=(a+d)x$, so $c=d=0$; the derivations form the two-dimensional space killing $y$ and sending $x$ into $\operatorname{span}(x,y)$. The inner derivations $\operatorname{ad}_x,\operatorname{ad}_y$ are independent and span this space.


### The Heisenberg Algebra

Let $\mathfrak h$ have basis $x,y,z$ with $[x,y]=z$ and $z$ central.

**Proposition.** $\operatorname{Der}(\mathfrak h)$ has dimension $6$, $\operatorname{Inn}(\mathfrak h)$ has dimension $2$, and $\operatorname{Out}(\mathfrak h)$ has dimension $4$.

**Proof.** Write $Dx=a_1x+a_2y+a_3z$, $Dy=b_1x+b_2y+b_3z$, $Dz=c_1x+c_2y+c_3z$. The Leibniz rule on $[x,y]=z$ reads $Dz=[Dx,y]+[x,Dy]=a_1z+b_2z$, so $c_1=c_2=0$ and $c_3=a_1+b_2$, the six remaining coefficients being free. The inner derivations $\operatorname{ad}_x(y)=z$ and $\operatorname{ad}_y(x)=-z$ have dimension $2$ and kill $z$, so $\dim\operatorname{Out}(\mathfrak h)=6-2=4$.

**Example.** The derivation $D_0=\operatorname{diag}(1,1,2)$ is not inner, since every inner derivation kills $z$; its class is a nonzero outer derivation.


### The Lie Algebra $\mathrm{SL}(2,K)$

Let $\mathrm{SL}(2,K)$ have basis $e,h,f$ with $[e,f]=h$, $[h,e]=2e$ and $[h,f]=-2f$; the notation is that of *Structure of Lie Algebras*, where the Lie algebra carries the name of the group.

**Proposition.** Every derivation of $\mathrm{SL}(2,K)$ is inner, $\operatorname{Der}(\mathrm{SL}(2,K))=\operatorname{Inn}(\mathrm{SL}(2,K))$ has dimension $3$, and $\operatorname{Out}(\mathrm{SL}(2,K))=0$.

**Proof.** This is the semisimple case of the theorem of *Structure of Lie Algebras*; the inner derivations already have dimension $3$ because the centre is zero, and direct solution of the derivation equations gives dimension $3$ as well.


## Summary

A **derivation** of a Lie algebra $\mathfrak{g}$ is a linear operator satisfying the Leibniz rule for the bracket, equivalently an operator with $[D,\operatorname{ad}_x]=\operatorname{ad}_{Dx}$ for every $x$. In this form the Leibniz rule says that $D$ normalises the subspace $\operatorname{ad}(\mathfrak{g})$ with the induced operator equal to $D$ itself; the normaliser is a Lie subalgebra containing the derivations and strictly larger as soon as $\mathfrak{g}$ is non-abelian with nonzero centre, the identity being the witness. The derivations form a Lie subalgebra of $\operatorname{End}_K(\mathfrak{g})$, the inner derivations are an ideal, and $\operatorname{Out}(\mathfrak{g})=\operatorname{Der}(\mathfrak{g})/\operatorname{Inn}(\mathfrak{g})$ is the quotient. The adjoint map is a homomorphism with kernel the centre, giving $\operatorname{Inn}(\mathfrak{g})\cong\mathfrak{g}/\mathfrak z(\mathfrak{g})$ and the exact sequence $0\to\mathfrak z(\mathfrak{g})\to\mathfrak{g}\to\operatorname{Der}(\mathfrak{g})\to\operatorname{Out}(\mathfrak{g})\to0$. The derivations are the one-cocycles of the Chevalley–Eilenberg complex with coefficients in the adjoint module, the inner ones are the one-coboundaries, and $\operatorname{Out}(\mathfrak{g})=H^1(\mathfrak{g};\mathfrak{g})$; in particular a semisimple $\mathfrak{g}$ over a field of characteristic zero has no outer derivations.

A derivation carries the centre into itself. In characteristic $p$ the iterated Leibniz rule makes the $p$-th power $D^p$ a derivation, so $\operatorname{Der}(\mathfrak{g})$ is restricted. The abelian algebra has $\operatorname{Der}=\operatorname{End}_K$ and $\operatorname{Inn}=0$; the two-dimensional non-abelian algebra is complete, with $\operatorname{Der}=\operatorname{Inn}$ of dimension $2$; the Heisenberg algebra has $\operatorname{Der}$ of dimension $6$, $\operatorname{Inn}$ of dimension $2$ and $\operatorname{Out}$ of dimension $4$; and $\mathrm{SL}(2,K)$ has dimension $3$ in both $\operatorname{Der}$ and $\operatorname{Inn}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$ | the base field, of arbitrary characteristic |
| $\mathfrak{g}$ | a finite-dimensional Lie algebra over $K$ |
| $[x,y]$ | the bracket |
| $\operatorname{ad}_x(y)=[x,y]$ | the adjoint operator |
| $\mathfrak z(\mathfrak{g})$ | the centre, the kernel of $\operatorname{ad}$ |
| $D,E$ | derivations |
| $\operatorname{Der}(\mathfrak{g})$ | the Lie algebra of derivations |
| $\operatorname{Inn}(\mathfrak{g})=\operatorname{ad}(\mathfrak{g})$ | the inner derivations |
| $\operatorname{Out}(\mathfrak{g})=\operatorname{Der}(\mathfrak{g})/\operatorname{Inn}(\mathfrak{g})$ | the outer derivations |
| $\mathfrak n$ | the normaliser of $\operatorname{ad}(\mathfrak{g})$ in $\operatorname{End}_K(\mathfrak{g})$ |
| $Z^1,B^1,H^1$ | cocycles, coboundaries and cohomology of the adjoint module |
| $D^p$ | the $p$-th power, a derivation in characteristic $p$ |
| $\mathfrak l$, $\mathfrak h$ | the two-dimensional non-abelian algebra and the Heisenberg algebra |

## Further Reading

- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for the derivation algebra, the inner and outer derivations and the restricted structure in positive characteristic.
- Nicolas Bourbaki, *Lie Groups and Lie Algebras*, Chapters 1–3 (Springer, 1989), for derivations as the infinitesimal automorphisms and the exact sequence of the adjoint map.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory*, Graduate Texts in Mathematics 9 (Springer, 1972), for the theorem that a semisimple Lie algebra over a field of characteristic zero has no outer derivations.
- Jean-Pierre Serre, *Lie Algebras and Lie Groups*, Lecture Notes in Mathematics 1500 (Springer, 1992), for the identification of the outer derivations with the first cohomology of the adjoint module.
- Richard S. Pierce, *Associative Algebras*, Graduate Texts in Mathematics 88 (Springer, 1982), for the derivation algebra of an associative algebra, its normaliser and the Leibniz rule in operator form.
- Charles A. Weibel, *An Introduction to Homological Algebra*, Cambridge Studies in Advanced Mathematics 38 (Cambridge University Press, 1994), for the Chevalley–Eilenberg complex and the low-degree identifications.
