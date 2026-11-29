
# __The Signed Adjoint Two-Sided Operator on a Topological Vector Space__

## Introduction

The trace form of the category is invariant under the grade involution, $\langle\alpha(x), z\rangle = \langle x, \alpha(z)\rangle$, and that invariance computes the adjoint of every signed two-sided operator on a topological algebra: the adjoint of $\mathrm{Sd}^{\alpha}_{a,b}$ is the signed two-sided operator $\mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}$, obtained by applying the grade involution to both parameters and exchanging them. The adjoint of the signed left multiplication, which is the case $b = 1$, is therefore the signed right multiplication $\mathrm{Sd}^{\alpha}_{1,\alpha(a)}$, the unsigned case being the familiar adjointness of the left and right multiplications. The list includes a **unitarity criterion:** the two products of a signed two-sided operator with its adjoint are the unsigned inner conjugations $\digamma_{\mathrm{tsd},u,u}$ and $\digamma_{\mathrm{tsd},w,w}$ of the parameters $u = \alpha(b)\alpha(a)$ and $w = ab$, so the two-sided operator is unitary exactly when those parameters are central involutions, which is the signed form of the element condition $u^{*}u = uu^{*} = 1$.

This article develops the adjoint of the signed two-sided operator for the trace form. The signed two-sided operator and its composition law are *The Signed Two-Sided Operator on a Topological Vector Space*; the trace form and the adjoint of the unsigned two-sided operator are *The Adjoint of the Left Multiplication on a Topological Vector Space*; the module-level variant is *The Graded Adjoint Action on a Module over a Topological Vector Space*; the reflection case is *The Signed Adjoint of the Reflection on a Topological Vector Space*. The forms are Part III.

Throughout, $E$ is a Hausdorff locally convex algebra over $\mathbb{K}$ with a unit and jointly continuous multiplication, $\tau$ is a continuous trace and $\langle x, y\rangle = \tau(xy)$ the trace form of the category, assumed non-degenerate, $\alpha$ is a continuous involutive algebra automorphism preserving the trace, $\digamma_{\mathrm{tsd},a,b}(x) = axb$ is the unsigned two-sided operator, $\mathrm{Sd}^{\alpha}_{a,b}(x) = a\alpha(x)b$ is the signed two-sided operator, and ${}^{\dagger}$ is the trace-adjoint. The grade invariance used throughout is

$$
\langle \alpha(x), z\rangle = \langle x, \alpha(z)\rangle ,
$$

which holds by *The Adjoint of the Left Multiplication on a Topological Vector Space* because $\alpha$ is a trace-preserving involution.

## The Adjoint of the Signed Two-Sided Operator

**Theorem (the adjoint computation).** For all $a, b \in E$ the signed two-sided operator has the trace-adjoint

$$
\boxed{\;(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}\;} ,
$$

obtained from $\mathrm{Sd}^{\alpha}_{a,b}$ by applying the grade involution to both parameters and exchanging them; in particular the adjoint of a signed two-sided operator is again a signed two-sided operator, and the assignment is an involution of the signed family.

**Proof.** For $x, y \in E$, $\langle \mathrm{Sd}^{\alpha}_{a,b}x, y\rangle = \langle a\alpha(x)b, y\rangle = \tau(a\alpha(x)by) = \tau(\alpha(x)\,bya)$ by the cyclicity of the trace; by the grade invariance this is $\tau(x\,\alpha(bya)) = \tau(x\,\alpha(b)\alpha(y)\alpha(a)) = \langle x, \mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}y\rangle$. Uniqueness of the adjoint in the non-degenerate trace form gives the identity, and applying it twice returns $\mathrm{Sd}^{\alpha}_{a,b}$ because $\alpha^{2} = \mathrm{id}$.

**Corollary (the adjoint of the signed left multiplication).** The signed left multiplication $\Lambda^{\alpha}_{a} = \mathrm{Sd}^{\alpha}_{a,1}$ has the adjoint

$$
(\Lambda^{\alpha}_{a})^{\dagger} = \mathrm{Sd}^{\alpha}_{1,\alpha(a)} = R_{\alpha(a)}\alpha ,
$$

the signed right multiplication by $\alpha(a)$, mapping $x$ to $\alpha(x)\alpha(a)$; the adjoint of the one-sided signed operator is one-sided, with the parameter imaged by the grade involution and the side exchanged.

**Proof.** This is the theorem with $b = 1$, using $\alpha(1) = 1$ and the identification $\mathrm{Sd}^{\alpha}_{1,\alpha(a)}(x) = \alpha(x)\alpha(a)$.

**Corollary (the unsigned case).** When $\alpha = \mathrm{id}$ the signed two-sided operator is the unsigned two-sided operator and the adjoint computation reduces to

$$
(\digamma_{\mathrm{tsd},a,b})^{\dagger} = \digamma_{\mathrm{tsd},b,a} ,
$$

in agreement with *The Adjoint of the Left Multiplication on a Topological Vector Space*; the signed case therefore specialises to the unsigned one, and the sign enters only through the two applications of $\alpha$ to the parameters.

**Proof.** Set $\alpha = \mathrm{id}$ in the theorem.

## The Unitarity Criterion

**Theorem (the products with the adjoint).** For all $a, b \in E$ the two products of the signed two-sided operator with its adjoint are the unsigned inner conjugations

$$
\boxed{\;(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger}\,\mathrm{Sd}^{\alpha}_{a,b} = \digamma_{\mathrm{tsd},u,u}, \qquad
\mathrm{Sd}^{\alpha}_{a,b}\,(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \digamma_{\mathrm{tsd},w,w}\;} ,
$$

with the parameters

$$
u = \alpha(b)\alpha(a) , \qquad w = ab .
$$

**Proof.** For the first, $(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger}\mathrm{Sd}^{\alpha}_{a,b}(x) = \mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}(a\alpha(x)b) = \alpha(b)\,\alpha(a\alpha(x)b)\,\alpha(a) = \alpha(b)\alpha(a)\,x\,\alpha(b)\alpha(a) = uxu$, using $\alpha^{2} = \mathrm{id}$. The second is the same computation with the order of the two factors exchanged, or the first applied to the pair $(b,a)$ read in the reversed algebra; it gives $wxw = abxb a$ with $w = ab$.

**Corollary (the unitarity criterion).** The signed two-sided operator $\mathrm{Sd}^{\alpha}_{a,b}$ is unitary for the trace form,

$$
\boxed{\;(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger}\mathrm{Sd}^{\alpha}_{a,b} = \mathrm{Sd}^{\alpha}_{a,b}(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \mathrm{id}\;} ,
$$

exactly when the parameters $u = \alpha(b)\alpha(a)$ and $w = ab$ are central involutions of $E$; equivalently, when $\digamma_{\mathrm{tsd},u,u} = \digamma_{\mathrm{tsd},w,w} = \mathrm{id}$, that is when $u, w \in Z(E)$ and $u^{2} = w^{2} = 1$. In particular a signed two-sided operator with $u$ a central involution and $a, b$ commuting is unitary.

**Proof.** $\digamma_{\mathrm{tsd},c,c} = \mathrm{id}$ means $cxc = x$ for all $x$, that is $c \in Z(E)$ and $c^{2} = 1$; applying this to the two products of the theorem gives the criterion, and the sufficient condition follows because $ab = ba$ makes $\alpha(b)\alpha(a) = \alpha(ab)$ central together with $ab$ when the latter is.

**Corollary (the unitarity of the signed left multiplication).** The signed left multiplication $\Lambda^{\alpha}_{a}$ is unitary exactly when $a$ is such that $\alpha(a)$ and $a$ are central involutions; in the unsigned case $\Lambda_{\mathrm{id},a} = L_{a}$ is unitary exactly when $a$ is a central involution, the operator-theoretic form of the element condition $a^{2} = 1$, $a \in Z(E)$.

**Proof.** Apply the criterion with $b = 1$: $u = \alpha(a)$ and $w = a$.

## Examples

**Example (the inner conjugation of an involution).** If $r$ is an involution, $\alpha = \alpha_{r}$ the inner grade involution and $\mathrm{Sd}^{\alpha_{r}}_{r,r^{-1}} = \mathrm{id}$ is the inner conjugation of $r$, then its adjoint is $\mathrm{Sd}^{\alpha_{r}}_{\alpha_{r}(r^{-1}),\alpha_{r}(r)} = \mathrm{Sd}^{\alpha_{r}}_{r^{-1},r}$, which is again the identity two-sided operator, so the inner conjugation is self-adjoint and unitary; its parameters satisfy $u = \alpha_{r}(r^{-1})\alpha_{r}(r) = r^{-1}r = 1$, a central involution, in agreement with the criterion.

**Example (the signed two-sided operator of a homogeneous pair).** In a graded algebra with the grade involution and $a, b$ homogeneous and invertible, the parameters are $u = \alpha(b)\alpha(a) = (-1)^{p+q}ba$ and $w = ab$; the two-sided operator is unitary exactly when both are central involutions, which for central $a, b$ reduces to the single sign condition $(-1)^{p+q}(ab)^{2} = 1$.

**Example (the finite-dimensional instance).** For $E = \mathrm{End}_F(V)$ with $\operatorname{tr}$ the criterion becomes that the signed two-sided operator is unitary exactly when $\alpha(b)\alpha(a)$ and $ab$ are central involutions of the matrix algebra, that is scalar signs; the unitary group it defines is the group of signed two-sided operators with central-involution parameters.

## Summary

For the trace form of the category the grade invariance $\langle\alpha(x),z\rangle = \langle x,\alpha(z)\rangle$ computes the adjoint of the signed two-sided operator, $(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}$, so the adjoint of a signed two-sided operator is the signed two-sided operator with the parameters imaged by the grade involution and exchanged; the unsigned case is $(\digamma_{\mathrm{tsd},a,b})^{\dagger} = \digamma_{\mathrm{tsd},b,a}$ and the signed left multiplication has adjoint $\mathrm{Sd}^{\alpha}_{1,\alpha(a)} = R_{\alpha(a)}\alpha$. The products of a signed two-sided operator with its adjoint are the unsigned inner conjugations $\digamma_{\mathrm{tsd},u,u}$ and $\digamma_{\mathrm{tsd},w,w}$ of $u = \alpha(b)\alpha(a)$ and $w = ab$, so the two-sided operator is unitary exactly when those parameters are central involutions, the signed form of $u^{*}u = uu^{*} = 1$; in particular the signed left multiplication is unitary exactly when $\alpha(a)$ and $a$ are central involutions. The inner conjugation of an involution is the basic self-adjoint unitary example. The reflection case is *The Signed Adjoint of the Reflection on a Topological Vector Space*, and the module-level variant is *The Graded Adjoint Action on a Module over a Topological Vector Space*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $E$, $\tau$, $\langle x,y\rangle = \tau(xy)$ | the algebra, the trace and the trace form |
| $\alpha$ | trace-preserving grade involution |
| $\mathrm{Sd}^{\alpha}_{a,b}(x) = a\alpha(x)b$ | signed two-sided operator |
| $(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \mathrm{Sd}^{\alpha}_{\alpha(b),\alpha(a)}$ | the adjoint |
| $(\Lambda^{\alpha}_{a})^{\dagger} = \mathrm{Sd}^{\alpha}_{1,\alpha(a)} = R_{\alpha(a)}\alpha$ | the signed left multiplication |
| $(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger}\mathrm{Sd}^{\alpha}_{a,b} = \digamma_{\mathrm{tsd},u,u}$ | $u = \alpha(b)\alpha(a)$ |
| $\mathrm{Sd}^{\alpha}_{a,b}(\mathrm{Sd}^{\alpha}_{a,b})^{\dagger} = \digamma_{\mathrm{tsd},w,w}$ | $w = ab$ |
| $u, w$ central involutions | the unitarity criterion |

## Further Reading

- Richard V. Kadison and John R. Ringrose, *Fundamentals of the Theory of Operator Algebras I* (Academic Press, 1983), for the involutions, the traces and the adjointable operators.
- Jacques Dixmier, *von Neumann Algebras* (North-Holland, 1981), for the trace forms and the unitary elements of an operator algebra.
- Serge Lang, *Algebra* (Springer, third edition, 2002), for the graded algebras, the grade involution and the two-sided operators.
- Gottfried Köthe, *Topological Vector Spaces II* (Springer, 1979), for the topological algebras and their pairings.
- Helmut H. Schaefer and Manfred P. Wolff, *Topological Vector Spaces* (Springer, second edition, 1999), for the topological algebras and the bilinear forms.
