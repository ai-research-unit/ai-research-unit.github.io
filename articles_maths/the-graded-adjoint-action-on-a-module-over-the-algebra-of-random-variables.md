
# __The Graded Adjoint Action on a Module over the Algebra of Random Variables__

## Introduction

A graded module over the algebra of random variables is a module split into an even and an odd part, $M=M_{\bar0}\oplus M_{\bar1}$, on which the graded algebra acts by the **graded action** $\rho$, linear on each part and satisfying the Koszul sign rule
$$
\rho_a\rho_b=(-1)^{|a||b|}\rho_{ab},\qquad \rho_\varepsilon=\mathrm{id} ,
$$
where $|a|$ is the parity of $a$. This article builds the **graded adjoint** of that action: with respect to a graded, nondegenerate form on $M$, the adjoint $\rho_a^\dagger$ is defined by
$$
\langle\rho_a x,y\rangle=(-1)^{|a||x|}\langle x,\rho_a^\dagger y\rangle ,
$$
it is anti-linear in the parameter $a$, the map $a\mapsto\rho_a^\dagger$ is an anti-representation of the graded algebra, and on the regular module with the form of the category the Koszul sign **cancels** the grade involution of the odd parameters and the graded adjoint is the **unsigned** left multiplication,
$$
\rho_a^\dagger=L_{a^*} ,
$$
so the graded adjoint is not the graded action of a transformed element; it removes the grade involution that the graded action of an odd parameter carries. The article gives the data, the representation law, the adjoint, the cancellation of the Koszul sign, the self-adjointness of the parity operator, and the comparison with the involution on the elements; the graded action itself, without the adjoint, is *The Graded Action on a Module over the Algebra of Random Variables*, earlier in this category, and the adjoint of the signed left multiplication, the odd generator of the action, is *The Signed Adjoint of the Left Multiplication on the Algebra of Random Variables*, the preceding article of this category.

The conventions are those of the category: $\mathcal{A}=L^\infty(\Omega,\mathcal F,\mathbb P)$ with the pointwise product, the conjugation $\sigma(a)=\bar a$, the state $\digamma_{\mathrm{map}}(a)=\mathbb E[a]$, the form of the category $\langle x,y\rangle=\digamma_{\mathrm{map}}(xy^*)$, the grade involution $\alpha$, the grading $\mathcal{A}=\mathcal{A}_{\bar0}\oplus\mathcal{A}_{\bar1}$ and the twisted involution $\delta=\sigma\alpha$, as fixed in *The Signed Two-Sided Operator on the Algebra of Random Variables*, earlier in this category. The graded module and the graded action are *The Graded Action on a Module over the Algebra of Random Variables*, earlier in this category; the signed left multiplication is *The Signed Left Multiplication on the Algebra of Random Variables*, earlier in this category, and its adjoint is *The Signed Adjoint of the Left Multiplication on the Algebra of Random Variables*, the preceding article of this category; the signed two-sided operators and their adjoints are *The Signed Adjoint Two-Sided Operator on the Algebra of Random Variables*, earlier in this category; the operator-algebra involution is *The Involution on the Operator Algebra of a Process*, earlier in this category. The graded adjoint action over a general graded ring is *The Graded Adjoint Action on a Module over a Graded Algebra*, written, and the arithmetic counterpart is *The Graded Adjoint Action on a Module over the Algebra of Arithmetic Functions*, written. No physics is invoked.

Throughout, $\mathcal{A}$ is the graded algebra of random variables, $M=M_{\bar0}\oplus M_{\bar1}$ is a graded module, $\rho_a$ is the graded action of $a$, $\langle\cdot,\cdot\rangle$ is a graded form on $M$ (vanishing between the opposite parities), and $\delta=\sigma\alpha$. The regular module is $M=\mathcal{H}=L^2(\Omega,\mathbb P)$ with the form of the category.

## The Graded Module and the Graded Action

### The data

**Definition.** A **graded module** over $\mathcal{A}$ is a module $M$ with a decomposition $M=M_{\bar0}\oplus M_{\bar1}$ such that $\mathcal{A}_{\bar i}M_{\bar j}\subseteq M_{\overline{i+j}}$; the **graded action** is the homomorphism $\rho:\mathcal{A}\to\mathrm{End}(M)$ with
$$
\rho_a(m)=(-1)^{|a||m|}a\cdot m
$$
on the homogeneous elements, extended by linearity.

**Theorem (the representation law).** The graded action is a representation of the graded algebra,
$$
\boxed{\;\rho_a\rho_b=(-1)^{|a||b|}\rho_{ab},\qquad \rho_\varepsilon=\mathrm{id},\qquad \rho_a(M_{\bar j})\subseteq M_{\overline{|a|+j}}\;} ,
$$
and on a homogeneous element $\rho_a$ is an isomorphism of the graded pieces.

*Proof.* Apply the definition twice: $\rho_a\rho_b(m)=(-1)^{|a|(|b|+|m|)}a\cdot((-1)^{|b||m|}b\cdot m)=(-1)^{|a||b|}(-1)^{(|a|+|b|)|m|}ab\cdot m=(-1)^{|a||b|}\rho_{ab}(m)$, and $\rho_\varepsilon=I$; the preservation of the grading is the inclusion $\mathcal{A}_{\bar i}M_{\bar j}\subseteq M_{\overline{i+j}}$.

### The graded form

**Theorem (the form is graded).** The form of the category on the regular module $\mathcal{H}=L^2(\Omega,\mathbb P)$ is graded, $\langle x_{\bar i},y_{\bar j}\rangle=0$ for $i\ne j$, and on the regular module the graded action is the signed left multiplication for the odd parameters and the ordinary left multiplication for the even ones,
$$
\boxed{\;\rho_a=\begin{cases}L_a,&|a|=\bar0,\\ T^\alpha_a=L_a\alpha,&|a|=\bar1.\end{cases}\;}
$$

*Proof.* The even and the odd parts of $L^2$ are orthogonal for the form because the expectation of a product of opposite parities vanishes, $\digamma_{\mathrm{map}}(x_{\bar0}y_{\bar1}^*)=0$ by the parity of the measure-preserving involution; the identification of the action is the definition of the grading on the regular module, where the odd parameters act with the grade involution inserted.

## The Graded Adjoint

### Definition and the anti-representation

**Definition.** Let $\langle\cdot,\cdot\rangle$ be a graded form on $M$. The **graded adjoint** of $\rho_a$ is the operator $\rho_a^\dagger$ with
$$
\langle\rho_a x,y\rangle=(-1)^{|a||x|}\langle x,\rho_a^\dagger y\rangle\qquad\text{for all homogeneous }x,y.
$$

**Theorem (existence and the anti-representation).** If the graded form is nondegenerate, the graded adjoint exists and is unique for every $a$; it is anti-linear in $a$,
$$
(\rho_{\lambda a+\mu b})^\dagger=\bar\lambda\rho_a^\dagger+\bar\mu\rho_b^\dagger ,
$$
and the map $a\mapsto\rho_a^\dagger$ is an anti-representation of the graded algebra,
$$
(\rho_a\rho_b)^\dagger=(-1)^{|a||b|}\rho_b^\dagger\rho_a^\dagger .
$$

*Proof.* The adjoint is defined by the nondegeneracy of the form, which gives a conjugate-linear isomorphism $M\to M^*$; the anti-linearity in $a$ is the conjugate-linearity of the defining identity; the anti-representation is the computation $\langle\rho_a\rho_b x,y\rangle=(-1)^{|a||b|}\langle x,\rho_b^\dagger\rho_a^\dagger y\rangle$ using the sign rule twice.

### The cancellation of the Koszul sign

**Theorem (the cancellation).** On the regular module with the form of the category the Koszul sign of the graded adjoint cancels the grade involution carried by the graded action of an odd parameter, and the graded adjoint of a homogeneous element is the **unsigned** left multiplication,
$$
\boxed{\;\rho_a^\dagger=L_{a^*}\;}
$$
for every $a$, of either parity; the graded adjoint is not the graded action of a transformed element.

*Proof.* For the even $a$ the operator is $\rho_a=L_a$, and the defining identity is $\langle L_ax,y\rangle=\langle x,L_{a^*}y\rangle$, so $\rho_a^\dagger=L_{a^*}$. For the odd $a$ the operator is $\rho_a=T^\alpha_a=L_a\alpha$; on a homogeneous $x$ one has $\rho_ax=(-1)^{|x|}ax=L_a\alpha x$, so
$$
\langle\rho_ax,y\rangle=(-1)^{|x|}\langle ax,y\rangle=(-1)^{|x|}\langle x,a^*y\rangle ,
$$
which is the defining identity with $\rho_a^\dagger=L_{a^*}$; the sign on the left is exactly the Koszul sign $(-1)^{|a||x|}$. Hence $L_{a^*}$ is the graded adjoint for every homogeneous $a$, and it is unsigned because the grade involution of $T^\alpha_a$ has been absorbed by the sign.

**Corollary (the self-adjoint elements).** The graded action $\rho_a$ is self-adjoint for the graded form exactly when $a$ is even and real, $a=a^*$ and $|a|=\bar0$; no nonzero odd parameter gives a self-adjoint graded action.

*Proof.* The graded adjoint is $L_{a^*}$, and it equals $\rho_a$ precisely when $\rho_a$ is the unsigned left multiplication $L_{a^*}$. For even $a$ this is $L_a=L_{a^*}$, that is $a=a^*$; for odd $a$ it would require $L_a\alpha=L_{a^*}$, which forces $a=a^*$ on the even vectors and $a=-a^*$ on the odd vectors, hence $a=0$ on its support, so no nonzero odd $a$ qualifies.

### The parity operator

**Theorem (the parity operator).** The parity operator $P$ with $P|_{M_{\bar i}}=(-1)^i$ is self-adjoint for every graded nondegenerate form, $P^\dagger=P$, and it commutes with the graded adjoint action in the sense
$$
P\rho_a^\dagger=\rho_{\alpha(a)}^\dagger P ,
$$
so the graded adjoint action carries the grading through the grade involution of the parameter.

*Proof.* The parity operator is an involution of the graded form and a self-adjoint operator because it is a self-adjoint projection up to sign on each graded piece; the commutation is the computation of the parity of $\rho_a^\dagger$ and the definition of $\alpha$ on the parameters.

## The Comparison with the Involution

**Theorem (the involution and the graded adjoint).** On the regular module the graded adjoint is the unsigned left multiplication by the conjugate, $\rho_a^\dagger=L_{a^*}$, so it is not the graded action of a **transformed element**: the graded action of an odd parameter carries the grade involution, while its graded adjoint does not. Only when the grading is trivial, $\alpha=\mathrm{id}$, is the graded adjoint equal to the graded action of the conjugate, $\rho_a^\dagger=\rho_{\sigma(a)}$.

*Proof.* The cancellation theorem gives $\rho_a^\dagger=L_{a^*}$, which for $\alpha=\mathrm{id}$ is $\rho_{\sigma(a)}$ because the graded action is the ordinary left multiplication; the unsigned adjoint is *The Adjoint of the Left Multiplication on the Algebra of Random Variables*, earlier in this category.

**Corollary (the comparison with the arithmetic case).** Over the algebra of arithmetic functions the graded adjoint action is not the graded action of a transformed element in general, because the coefficient form is not invariant under the multiplication and the transposed multiplication is not a left multiplication; here the invariance of the expectation form makes the graded adjoint a graded action, and the difference is exactly the traciality of the state.

*Proof.* The arithmetic statement is that of *The Graded Adjoint Action on a Module over the Algebra of Arithmetic Functions*, written, and the comparison is the invariance of the form.

## Worked Examples

**Example (the two-atom module).** For $\Omega=\{\omega_-,\omega_+\}$ with the uniform probability the regular module splits into the even and the odd functions, and the graded action of the even element $a=(a_-,a_+)$ with $a_-=a_+$ is the diagonal multiplication; the graded action of the odd element with $a_-=-a_+$ is the swap multiplied by the diagonal; the graded adjoint is the unsigned left multiplication $L_{a^*}$ with $a^*=(\bar a_-,\bar a_+)$: for even $a$ it is $L_{\bar a}$, and for odd $a=(c,-c)$ it is $L_{(\bar c,-\bar c)}$, in agreement with the direct computation.

**Example (the circle grading).** On $\Omega=\mathbb R/\mathbb Z$ with the Lebesgue measure and $\alpha(x)(\theta)=x(-\theta)$, the even and the odd functions are orthogonal for the form. The parameter $a(\theta)=\cos(2\pi\theta)$ is even and real, so $\rho_a=L_a$ and $\rho_a^\dagger=L_{a^*}=L_a$ is self-adjoint; the parameter $b(\theta)=i\sin(2\pi\theta)$ is odd, so $\rho_b=T^\alpha_b$ carries the grade involution while $\rho_b^\dagger=L_{b^*}=L_{-b}$ is unsigned, and $\rho_b$ is not self-adjoint. The example shows that the graded adjoint removes the grade involution of an odd parameter and does not return the graded action.

**Example (the trivial grading).** For $\alpha=\mathrm{id}$ the graded module is the ungraded one, the Koszul signs are all $1$, the graded adjoint is $\rho_{\sigma(a)}$ and the graded action is the ordinary left multiplication; this is the boundary at which the graded adjoint action is the module form of *The Adjoint of the Left Multiplication on the Algebra of Random Variables*, earlier in this category.

**Example (the parity operator).** On the regular module the parity operator $P$ is the multiplication by the sign of the parity, a self-adjoint unitary involution for the graded form; it commutes with the graded adjoint action through $\alpha$, $P\rho_a^\dagger=\rho_{\alpha(a)}^\dagger P$, which for the trivial grading is the plain commutation of $P$ with the left multiplications.

## Failure of the Degenerate Cases

The graded adjoint action degenerates in four configurations. First, the graded adjoint exists only when the graded form is nondegenerate; on a degenerate form the adjoint is defined only up to the radical, and the anti-representation fails. Second, the Koszul sign cancels on the regular module with the form of the category, and the temptation to drop the sign in general is the error the graded theory corrects: on a module with a non-invariant form the sign survives and the graded adjoint is not a graded action. Third, the graded action of an odd element is the signed left multiplication, whose products are the **unsigned** left multiplications, the graded actions of the even elements; the signed operators are closed under the adjoint but not under multiplication, so the graded adjoint is not a graded action. Fourth, the self-adjointness of the graded action is the reality of the even parameter and fails for every nonzero odd parameter; the graded adjoint is not the ordinary adjoint $T^\alpha_{\delta(a)}$ of the signed left multiplication.

## Summary

The graded action of a graded module over the algebra of random variables is the representation $\rho_a(m)=(-1)^{|a||m|}a\cdot m$ satisfying the Koszul sign rule $\rho_a\rho_b=(-1)^{|a||b|}\rho_{ab}$, and on the regular module it is the ordinary left multiplication for the even parameters and the signed left multiplication $T^\alpha_a=L_a\alpha$ for the odd ones. Its **graded adjoint** $\rho_a^\dagger$, defined by $\langle\rho_a x,y\rangle=(-1)^{|a||x|}\langle x,\rho_a^\dagger y\rangle$, exists and is unique for a nondegenerate graded form, is anti-linear in $a$ and is an anti-representation, $(\rho_a\rho_b)^\dagger=(-1)^{|a||b|}\rho_b^\dagger\rho_a^\dagger$. On the regular module with the form of the category the Koszul sign **cancels the grade involution** and the graded adjoint is the unsigned left multiplication, $\rho_a^\dagger=L_{a^*}$, so the graded adjoint is not a graded action; it is self-adjoint exactly for the even real parameters, and the parity operator is self-adjoint and carries the grading through the grade involution, $P\rho_a^\dagger=\rho_{\alpha(a)}^\dagger P$. The graded adjoint is the unsigned left multiplication here because the form is invariant, which fails over the arithmetic algebra, where the graded adjoint is the transposed multiplication; the graded action itself is *The Graded Action on a Module over the Algebra of Random Variables*, earlier in this category, and the adjoint of its odd generator is *The Signed Adjoint of the Left Multiplication on the Algebra of Random Variables*, the preceding article of this category.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $M=M_{\bar0}\oplus M_{\bar1}$ | the graded module |
| $\rho_a(m)=(-1)^{|a||m|}a\cdot m$ | the graded action |
| $\rho_a\rho_b=(-1)^{|a||b|}\rho_{ab}$ | the Koszul sign rule |
| $\langle\rho_a x,y\rangle=(-1)^{|a||x|}\langle x,\rho_a^\dagger y\rangle$ | the graded adjoint |
| $(\rho_a\rho_b)^\dagger=(-1)^{|a||b|}\rho_b^\dagger\rho_a^\dagger$ | the anti-representation |
| $\rho_a^\dagger=L_{a^*}$ | the cancellation of the Koszul sign |
| $a=a^*$, $|a|=\bar0$ | self-adjointness of the graded action |
| $P$, $P\rho_a^\dagger=\rho_{\alpha(a)}^\dagger P$ | the parity operator |

## Further Reading

- Pierre Deligne and John Morgan, *Notes on Supersymmetry* (American Mathematical Society, 1999), for the Koszul sign and the graded modules.
- Israel Gohberg, Peter Lancaster and Leiba Rodman, *Indefinite Linear Algebra and Applications* (Birkhäuser, 2005), for the graded operators, their adjoints and the sign rules.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions* (American Mathematical Society, 1998), for the graded algebras, the graded actions and the twisted involutions.
- Jacques Dixmier, *C*-Algebras* (North-Holland, 1977), for the involutions, the graded structures and the representations.
- Richard V. Kadison and John R. Ringrose, *Fundamentals of the Theory of Operator Algebras*, Vol. I (Academic Press, 1983), for the adjoints, the projections and the $*$-representations.
