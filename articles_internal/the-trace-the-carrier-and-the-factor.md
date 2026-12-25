# __The Trace: The Carrier and the Factor__

## Introduction

**Every use of the word trace in this corpus reduces to the trace of a matrix, and the matrix is never the one the reader assumes.**

A trace is a cyclic linear functional, $\tau(xy)=\tau(yx)$, and the matrix trace is its standard carrier: the sum of the diagonal entries of an array, basis independent as the coefficient of $\lambda^{n-1}$ in the characteristic polynomial. An element of an algebra is not an array. To speak of its trace one must first choose a carrier, that is, a linear map from the algebra into matrices, or a module on which the algebra acts. The corpus does this in several places, and each place has its own carrier, its own symbol and its own factor. The word is safe only when the carrier and the factor are named.

The counts fix the size of the problem. At the last committed state, $619$ mathematics articles and $301$ physics articles carry a trace symbol. The occurrences are $5{,}106$ in the mathematics tree, $1{,}869$ in the physics tree and $541$ in the internal tree, counted by the four spellings $\operatorname{tr}$, $\operatorname{tr}$, $\mathrm{tr}$ and $\mathrm{tr}$. The word *traceless* occurs $642$ times in $137$ physics articles, the *partial trace* $147$ times, and the *trace anomaly* $56$ times. These are counts of text, not of meaning, and the meanings are the subject of the article.

The claim is that the corpus is consistent but not self-explanatory. At least six carriers are in use: the $2\times2$ isomorphism, the $4\times4$ left regular representation, the $4\times4$ real-linear Dirac embedding, a Hilbert space, a representation of a group, and a field extension. Each carries a factor, and the factor is the dimension of the carrier. The corpus states the factors, but it states them in several places, and no single article collects them. A reader who carries the matrix intuition from one carrier to the next makes one of four mistakes: a wrong factor, a false positivity, a false linearity, or a false reading of *traceless* as *zero*. Each mistake has a counterexample in the corpus.

The article is an internal one. It proposes no notation. It reads the notation the corpus already uses, names the carrier behind each symbol, and states the rules that keep the readings apart.

## The Matrix Trace and the Five Statements That Define It

**Definition.** For $X\in M_n(k)$ the trace is

$$
\operatorname{tr}X=\sum_{i=1}^{n}X_{ii}.
$$

Five statements about it are used in the corpus, and each one is a different way of saying what the number is.

**The trace is the sum of the eigenvalues.** In a triangular basis the diagonal carries the eigenvalues, so $\operatorname{tr}X=\sum_k\lambda_k$, counted with multiplicity, and $\operatorname{tr}(X_{m})=\sum_k\lambda_k^m$.

**The trace is the first elementary symmetric function.** It is the coefficient of $\lambda^{n-1}$ in the characteristic polynomial, with a sign, and together with the determinant it generates the conjugation-invariant polynomials at $n=2$. The article *The Elementary Symmetric Functions: $\operatorname{tr}$ and $\det$ in Dimension Two* proves that the invariant ring is the free polynomial ring $\mathbb{C}[\operatorname{tr},\det]$.

**The trace is the only invariant linear functional.** A linear functional $f$ with $f(XY)=f(YX)$ for all $X,Y$ satisfies $f(X)=f(\mathrm{I})\operatorname{tr}(X)/n$. So the space of invariant linear functionals is one-dimensional, and the trace spans it. The proof is in *The Element: Rank, Trace, Determinant, Characteristic Polynomial*, by testing on matrix units.

**The trace is the derivative of the logarithm of the determinant.** At the identity,

$$
\frac{d}{dt}\Big|_{t=0}\log\det(\mathrm{I}+tH)=\operatorname{tr}H,
$$

and the identity is the infinitesimal form of $\det(\exp H)=\exp(\operatorname{tr}H)$. This is the statement that the trace is the additive character that the determinant becomes under the exponential.

**The trace is the unique-up-to-scale associative symmetric form.** Solving $B(XY,Z)=B(X,YZ)$ for a symmetric $B$ leaves a one-dimensional space, spanned by $\operatorname{tr}(XY)$. This is the trace form, and it is the subject of the next sections.

**The five statements are one statement.** Each identifies the same functional, and none of them needs a basis. The dependence on the basis is only apparent: the sum of the diagonal entries depends on the basis, the coefficient of the characteristic polynomial does not, and the cyclic identity is the proof.

**What the trace forgets.** The trace is one number out of $n^2$, and its kernel is the traceless part $\mathfrak{sl}_n$, of dimension $n^2-1$. The map $X\mapsto\tfrac1n(\operatorname{tr}X)\mathrm{I}$ is a projection onto the scalars, and $X-\tfrac1n(\operatorname{tr}X)\mathrm{I}$ is traceless. So *traceless* names a subspace of codimension one, not the origin.

**The four counterexamples that the corpus turns on.** They are worth stating here because each one is an error a reader can make by carrying the matrix intuition too far.

- The trace is not positive. At $n=2$ the matrix unit $E_{12}$ is nonzero and $\operatorname{tr}(E_{12}^2)=0$. The quadratic form $\operatorname{tr}(X^2)$ is indefinite, of signature $(3,1)$ at $n=2$ and $\bigl(n(n+1)/2,n(n-1)/2\bigr)$ in general.
- The trace is not multiplicative. For $X=\mathrm{I}_2$, $\operatorname{tr}(X^2)=2$ while $(\operatorname{tr}X)^2=4$.
- The trace does not separate points. The traceless matrices are a nonzero subspace, and the traceless part carries the Lie algebra of the group.
- The trace of a commutator is zero. So an element with nonzero trace is not a commutator, and this is the algebraic reason a finite-dimensional algebra cannot carry a canonical pair with $[a,b]=\mathrm{I}$.

The first three are checked directly. The null vector $X=E_{11}-E_{22}+E_{12}-E_{21}$ satisfies $\operatorname{tr}(X^2)=0$ and $X\neq0$; for $X=\mathrm{I}_2$ the two numbers are $2$ and $4$; and the traceless part of $M_2(\mathbb{C})$ has complex dimension $3$. The fourth is the identity $\operatorname{tr}([A,B])=0$.

## Why an Algebra Needs a Carrier

**An abstract element has no diagonal.** The definition of the trace uses entries, and an element of an algebra is not an entry. There are three standard repairs, and the corpus uses all three.

**The first repair is a split representation.** A central simple algebra $A$ of degree $n$ becomes $M_n(F')$ after a base change to a splitting field $F'$. The **reduced trace** is

$$
\operatorname{Trd}(a)=\operatorname{tr}(a\otimes1),
$$

and the value lies in the base field and does not depend on the splitting. This is the canonical trace of the algebra, and it is the one the corpus uses when it writes $\operatorname{tr}$ on an element of $\mathbb{B}$.

**The second repair is the regular representation.** The algebra acts on itself by left multiplication, $L(a)(x)=ax$, and the **regular trace** is $\operatorname{tr}_{\mathrm{reg}}(a)=\operatorname{tr}L(a)$. The carrier is the algebra as a vector space, and the factor is its dimension.

**The third repair is a module.** The algebra acts on a module $V$, and the **trace in the representation** is $\operatorname{tr}\rho(a)$. The carrier is $V$, and the factor is $\dim V$. The character of a group representation is the same construction, read on the group.

**The three repairs differ by factors.** For a central simple algebra of degree $n$ the regular trace is $n$ times the reduced trace. The representation trace is the reduced trace times the dimension of the representation, divided by the degree. So the same element has several traces, and the number in front of the scalar part is the size of the carrier. This is the whole content of the next sections.

**The objection.** A reader may say that the trace is a matrix notion and that the corpus should simply write matrices. The answer is that a trace is a cyclic functional and the matrix is its standard carrier: the corpus writes the carrier, but not always the same one, and the interesting statements are those in which the choice of carrier is the point. The $2\times2$ image is the reduced trace; the $4\times4$ left matrix is the regular trace; the $4\times4$ Dirac matrix is neither, because its embedding is real-linear. An article that named only *the trace* would hide the distinction that its own result depends on.

## The Three Carriers of the Biquaternion Algebra

**The algebra.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t=1$ and $\vec e_k^2=-e_t$, and a general element is $\tilde Q=\sum_{\imath} Q_{\imath} e_{\imath}$ with $Q_{\imath}\in\mathbb{C}$. It is a complex algebra of complex dimension $4$ and real dimension $8$.

### The $2\times2$ Image and the Reduced Trace

**The isomorphism.** $\mathsf{M}_2\colon\mathbb{B}\to M_2(\mathbb{C})$ sends the units to $\mathrm{I}_2,-i\sigma_1,-i\sigma_2,-i\sigma_3$. It is complex-linear, and it is an isomorphism of algebras.

**The trace.** The corpus writes

$$
\operatorname{tr}(\tilde Q):=\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t.
$$

On the units, $\operatorname{tr}(e_t)=2$ and $\operatorname{tr}(\vec e_k)=0$. The factor $2$ is the size of the matrix and the degree of the algebra, and it cannot be divided out without changing the symbol. This is the **reduced trace** of $\mathbb{B}$, because $\mathbb{B}$ is split and the splitting field is $\mathbb{C}$ itself.

**What it sees.** The trace is $2Q_t$, a complex number. It retains the complex time coordinate and forgets the three vector coordinates: the kernel is $\{Q_t=0\}$, of complex dimension $3$ and real dimension $6$.

**The determinant companion.** $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, the multiplicative norm. The pair $(\operatorname{tr},\det)$ is the pair of elementary symmetric functions of the two eigenvalues $Q_t\pm iB$, with $B^2=Q_x^2+Q_y^2+Q_z^2$. This is the reading of *The Four Kinds of Frame Transformation*, where the classifier of a conjugacy class is $\tau=2Q_t$.

### The Regular Representation and the Factor Four

**The left and right matrices.** $L(\tilde Q)$ and $R(\tilde Q)$ are the $4\times4$ matrices of left and right multiplication in the coordinate basis. They are complex-linear, and they are the two regular representations of *Families of Matrix Representations*.

**The trace.** For both families,

$$
\operatorname{tr}L(\tilde Q)=\operatorname{tr}R(\tilde Q)=4Q_t.
$$

The factor $4$ is the complex dimension of the carrier. It is twice the reduced trace, as the degree-count predicts.

**The pairing and the determinant.** Within one family,

$$
\operatorname{tr}\bigl(L(\tilde Q_2)L(\tilde Q)\bigr)=4\operatorname{Sc}(\tilde Q_2\tilde Q),\qquad
\det L(\tilde Q)=\langle\tilde Q\rangle_{\natural}^2.
$$

Across the two families,

$$
\operatorname{tr}\bigl(L(\tilde Q_2)R(\tilde Q)\bigr)=4Q_{2t}Q_t.
$$

So the two sides are orthogonal for the trace form exactly when one scalar part vanishes, and what couples them is the centre alone.

### The Dirac Embedding and the Pair of Traces

**The embedding is real-linear.** The map $\mathsf{M}_4\colon\mathbb{B}\to\mathrm{Cl}_{+}(1,3)\subset M_4(\mathbb{C})$ sends the four real units to the identity and the three bivectors, and it sends the central imaginary $i$ to the pseudoscalar basis operator, not to $i\mathrm{I}_4$. Hence

$$
\mathsf{M}_4(i\tilde Q)\neq i\,\mathsf{M}_4(\tilde Q)
$$

in general, and the matrix trace of the image is not the complex trace of the element.

**The vector trace.** It is

$$
\operatorname{tr}_\Delta(b)=\operatorname{tr}\mathsf{M}_4(b)=4\operatorname{Re}b_0.
$$

**The axial trace.** It is

$$
\operatorname{tr}_{\Delta,5}(b)=\operatorname{tr}\bigl((-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z})\mathsf{M}_4(b)\bigr)=4i\operatorname{Im}b_0.
$$

**The identity.** For every $b\in\mathbb{B}$,

$$
\operatorname{tr}_{\mathrm{reg}}(b)=\operatorname{tr}_\Delta(b)+\operatorname{tr}_{\Delta,5}(b).
$$

The regular trace is complex-linear; each of the two Dirac traces is real-linear; their sum is the complex-linear trace. The odd sector is invisible to both, and the pair $(\operatorname{tr}_\Delta,\operatorname{tr}_{\Delta,5})$ is what the anomaly needs. The computation and the signs are *The Vector and the Axial Traces of $M_4(\mathbb{C})$*.

### The Carriers in One Table

| carrier | symbol | value on $\tilde Q$ | linearity | factor | kernel |
|---|---|---|---|---|---|
| the $2\times2$ isomorphism | $\operatorname{tr}$ | $2Q_t$ | $\mathbb{C}$-linear | $2$ | $Q_t=0$ |
| the $4\times4$ regular representation | $\operatorname{tr}L$, $\operatorname{tr}R$ | $4Q_t$ | $\mathbb{C}$-linear | $4$ | $Q_t=0$ |
| the $4\times4$ Dirac embedding | $\operatorname{tr}_\Delta$, $\operatorname{tr}_{\Delta,5}$ | $4\operatorname{Re}b_0$, $4i\operatorname{Im}b_0$ | $\mathbb{R}$-linear | $4$ | $b_0$ real, resp. imaginary |
| a Hilbert space | $\mathrm{tr}$ | $\sum_k\langle e_k,T e_k\rangle$ | $\mathbb{C}$-linear | $\dim\mathcal{H}$ | trace class only |
| a representation $\rho$ | $\operatorname{tr}\rho$ | character | $\mathbb{C}$-linear | $\dim V$ | depends on $\rho$ |
| a field extension $L/k$ | $\operatorname{tr}_{L/k}$ | trace of $m_x$ | $k$-linear | $[L:k]$ | depends on $x$ |

**The table is the answer to the naming question.** The three biquaternion carriers are not conventions for one number. They are three matrices, and the values are $2Q_t$, $4Q_t$ and the pair $4\operatorname{Re}b_0$, $4i\operatorname{Im}b_0$. The first two are proportional, and only because the regular carrier is the algebra itself.

**The numerical check.** On $100$ random complex elements, the identity $\operatorname{tr}(\tilde Q)=2Q_t$ holds to $1.1\times10^{-16}$, the identities $\operatorname{tr}L(\tilde Q)=\operatorname{tr}R(\tilde Q)=4Q_t$ hold to $9.2\times10^{-16}$, the products hold to $1.4\times10^{-14}$, and $\operatorname{tr}_\Delta+\operatorname{tr}_{\Delta,5}=4b_0$ holds to $9.9\times10^{-16}$. The sharp counterexample to complex linearity is exact: $\operatorname{tr}\mathsf{M}_4(i\,e_t)=0$ while $i\operatorname{tr}\mathsf{M}_4(e_t)=4i$.

## The Factor Is the Dimension of the Carrier

**The rule.** The number in front of the scalar part is the size of the matrix that carries the trace. For $M_n$ it is $n$. For the reduced trace of a degree-$n$ algebra it is $n$, because the splitting representation has size $n$. For the regular representation it is $n^2$, the dimension of the algebra. For a representation it is $\dim V$. For a field extension it is $[L:k]$. For a tensor product it is the product of the factors.

**The tensor product.** The corpus uses

$$
\operatorname{tr}(x\otimes y)=\operatorname{tr}(x)\operatorname{tr}(y),\qquad
\operatorname{tr}(e_t)=2,\qquad \operatorname{tr}(\vec e_k)=0.
$$

So $\operatorname{tr}(e_t\otimes e_t)=4$, and a subscript names the factor, $\operatorname{tr}_{\mathbb{B}}(e_t)=2$. This is the trace of the $4\times4$ image of $\mathbb{B}\otimes\mathbb{B}$, and it needs no second convention.

**The factor cancels in a ratio and does not cancel in a normalisation.** The Born weight is a ratio,

$$
p=\frac{\operatorname{tr}(\tilde{Ϛ}_\Psi\tilde H_\Psi)}{\operatorname{tr}\tilde{Ϛ}_\Psi},
$$

and the factor $2$ cancels. But the normalisation itself is $\operatorname{tr}\tilde{Ϛ}_\Psi=1$, which is $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi)=1$, not $\mathrm{Sc}=1$. Dropping the factor from the trace, or inserting it in the ratio, are the two opposite mistakes that *Norm and Pairing Conventions* names.

**The rule of thumb.** A trace statement has three parts: the carrier, the symbol, and the factor. An article that writes the symbol and omits either of the other two has written an equation that is true only in the carrier its author had in mind.

## The Trace Form Is Not the Trace

**Two arities, one symbol.** The trace is a functional, $\operatorname{tr}\colon M_n\to k$. The **trace form** is a bilinear form, $(X,Y)\mapsto\operatorname{tr}(XY)$. The two are different objects, and the corpus writes both with the same word. The form is symmetric because $\operatorname{tr}(XY)=\operatorname{tr}(YX)$, and it is associative because $\operatorname{tr}(XYZ)$ can be read with either bracket.

**The form is nondegenerate and indefinite.** On $M_n(\mathbb{R})$, in the matrix-unit basis, the Gram matrix is the permutation matrix of the transposition $(i,j)\mapsto(j,i)$, whose eigenvalues are $+1$ on the diagonal units and $\pm1$ on each pair. So the signature is

$$
\Bigl(\frac{n(n+1)}{2},\frac{n(n-1)}{2}\Bigr).
$$

At $n=2$ it is $(3,1)$, and the null vector is $E_{11}-E_{22}+E_{12}-E_{21}$. The form is positive on the symmetric half and negative on the antisymmetric half, and the two halves are orthogonal.

**The form is not an inner product.** The Hilbert–Schmidt form $\operatorname{tr}(X^{*}Y)$ is the inner product. The trace form is the invariant one, and the price of invariance is indefiniteness: no positive definite form is invariant under the inner derivations. At $n=2$, taking $A=E_{11}$ and $X=Y=E_{12}$ in the invariance identity forces $2B(E_{12},E_{12})=0$.

**The Killing form is the trace of a trace.** The Killing form is

$$
\mathrm{K}(X,Y)=\operatorname{tr}(\mathrm{ad}_X\mathrm{ad}_Y)=2n\operatorname{tr}(XY)-2\operatorname{tr}(X)\operatorname{tr}(Y).
$$

It is the trace of the adjoint representation, that is, the trace form of a second carrier. Its radical is the centre, and on $\mathfrak{sl}_n$ it is $2n$ times the trace form.

**The four forms of the biquaternion algebra are four half-traces.** The four forms of *Comparison of the Four Products, Their Forms and Their Halves* are

$$
P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2),\quad
N(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2),\quad
H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*}),\quad
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*}).
$$

Each is one half of the trace of the corresponding product in the $2\times2$ carrier:

$$
P=\tfrac12\operatorname{tr}(\tilde Q_1\tilde Q_2),\quad
N=\tfrac12\operatorname{tr}(\tilde Q_1^{\natural}\tilde Q_2),\quad
H=\tfrac12\operatorname{tr}(\tilde Q_1\tilde Q_2^{*}),\quad
\mathrm{Kr}=\tfrac12\operatorname{tr}(\tilde Q_1^{\natural}\tilde Q_2^{*}).
$$

The four differ only in where the conjugation sits: in neither slot, in the first, in the second, in both. So the four forms are the four readings of one trace pairing, and the trace is the reason there are exactly four and not more.

**The four algebraic norms are the diagonals.** Read at equal arguments, the four forms give $\langle\tilde Q\rangle$, $\langle\tilde Q\rangle_{\natural}$, $\langle\tilde Q\rangle_{*}$ and $\langle\tilde Q\rangle_{\natural*}$, which are $P$, $N$, $H$ and $\mathrm{Kr}$. The quaternionic one is the determinant, $\langle\tilde Q\rangle_{\natural}=\det\mathsf{M}_2(\tilde Q)$; the Hermitian one is positive definite and its square root is the unique topological norm.

**The trace gives none of the four norms by itself.** $\operatorname{tr}(\tilde Q)=2Q_t$ is complex and forgets the vector part. $P(\tilde Q)=\tfrac12\operatorname{tr}(\tilde Q^2)$ is complex and vanishes on the plain-form null cone $Q_t^2=(\vec Q,\vec Q)$. $H(\tilde Q)=\tfrac12\operatorname{tr}(\tilde Q\tilde Q^{*})$ is real and positive, and it is the square of the topological norm. So the trace is one functional, the form is one bilinear map, and the norm is one function of one argument. The three are related and none is the other.

**The check.** At $n=2$ the trace-form null vector has $\operatorname{tr}(X^2)=0$ exactly, and the trace form's Gram matrix has signature $(3,1)$. The biquaternion identities hold to $1.4\times10^{-14}$ on $100$ random pairs.

## Traceless Is Not Zero

**The kernel is a subspace.** The traceless part of $M_n$ is $\mathfrak{sl}_n$, of dimension $n^2-1$. For $\mathbb{B}$ it is $\{Q_t=0\}$, of complex dimension $3$ and real dimension $6$. So *traceless* removes one complex number and leaves six real ones.

**The physics uses the word in this sense.** A **traceless** stress tensor has $T_{\imath,\imath}=0$, which is the classical statement of conformal invariance. A **symmetric traceless** quadrupole has $\mathcal{Q}_{ii}=0$, which removes the $l=0$ part and leaves the five components of $D^{(2)}$. A **transverse traceless** gravitational wave has both conditions, and those are the two polarisations. The **traceless generators** span $\mathfrak{sl}(2,\mathbb{C})$, the six-dimensional Lie algebra of the Lorentz group.

**The traceless part can carry everything interesting.** In linearized gravity the most obvious single-biquaternion packaging of $h_{{\imath}{\jmath}}$ collapses to $h\,e_t$, the trace. It is blind to the traceless part, which is nine of the ten components and carries the two gravitational-wave polarisations. The computation is *Linearized Gravity in Biquaternionic Form*.

**The commutator obstruction.** A commutator is traceless, and $\operatorname{tr}(e_t)=2$. So there is no pair $a,b\in\mathbb{B}$ with $[a,b]=e_t$. This is the algebraic reason the finite-dimensional algebra carries no bosonic mode, and it is the argument of *The Bell Inequality for Continuous Variables in Biquaternionic Form*. It is not a defect of the framework; it is the trace doing its job.

**The rule.** *Traceless* means *in the kernel of a named trace*. It never means zero, and it never means *has no scalar part* unless the scalar part is the trace of the carrier in use.

## The Other Traces

The corpus uses the word in seven further senses. Each is a matrix trace of a carrier, and each has a different domain.

### The Operator Trace on a Hilbert Space

**The trace is a sum over an orthonormal basis.** For a positive operator $T$,

$$
\operatorname{tr}T=\sum_k\langle e_k,Te_k\rangle,
$$

and the sum is independent of the basis when it converges. The operators for which it converges are the **trace class** $\mathcal{B}_1(\mathcal{H})$. The identity of $B(\mathcal{H})$ is not trace class, so the trace is not defined on the whole algebra. This is the infinite-dimensional caveat to the matrix statement.

**The physics.** A state is a positive trace-class operator with trace one. The thermal state is $\rho=\exp(-\beta H)/Z$ with $Z=\operatorname{tr}\exp(-\beta H)$. A unit-weight state is the normalisation that makes the Born weight a probability. The corpus uses this in *Quantum Thermodynamics in Biquaternionic Form*, *Curved Spacetime, KMS and Modular Flow* and *Quantum Physics Foundations and Structure*.

**The defect.** In infinite dimension the trace is not a linear functional on all operators, and it is not continuous in the operator norm. The correct statement is that the trace is a faithful normal semifinite trace on a von Neumann algebra, or a functional on the trace ideal. The article *Infinite-Dimensional Hermitian Operators and CAR* states this and replaces the trace by a state where the trace is not available.

### The Partial Trace

**The partial trace reduces a tensor factor.** For $T$ on $\mathcal{H}_1\otimes\mathcal{H}_2$,

$$
\operatorname{tr}_2T=\sum_k(\mathrm{I}\otimes\langle f_k|)T(\mathrm{I}\otimes|f_k\rangle),
$$

with $\{f_k\}$ an orthonormal basis of $\mathcal{H}_2$. The result acts on $\mathcal{H}_1$. It is the unique map with $\operatorname{tr}((\operatorname{tr}_2T)A)=\operatorname{tr}(T(A\otimes\mathrm{I}))$.

**The physics.** Entanglement, reduced states and the irreversible part of a quantum channel are read through $\operatorname{tr}_2$. The corpus uses it in *Quantum Gates and Circuits in Biquaternionic Form*, *Quantum Channels and the Reversible–Irreversible Dichotomy* and *The Four Products: Composition, Probability, Causality and the Indefinite Form*.

**The carrier.** The carrier is the tensor square, and the factor of the partial trace is the dimension of the factor that is summed. It is not the dimension of the whole space.

### The Character of a Representation

**The character is the trace of the image.** For a representation $\rho\colon G\to\mathrm{GL}(V)$,

$$
\chi_V(g)=\operatorname{tr}\rho(g).
$$

It is a class function because the trace is conjugation invariant, it is additive on direct sums, and it is multiplicative on tensor products because $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\operatorname{tr}B$. The irreducible characters are orthonormal, and the regular representation has character $|G|\delta_{g,1}$.

**The carrier.** The carrier is $V$, and the factor is $\dim V$. The trace is what makes the representation theory a theory of numbers rather than of matrices, and *Representations of Groups* is where the corpus uses it.

### The Reduced Trace

**The reduced trace is the canonical one.** For a central simple algebra of degree $n$, $\operatorname{Trd}(a)=\operatorname{tr}(a\otimes1)$ in a splitting field. It is independent of the splitting, it is additive, and it satisfies $\operatorname{Trd}(xy)=\operatorname{Trd}(yx)$. It is the trace the corpus means by $\operatorname{tr}$ on an element of $\mathbb{B}$, and its value is $2Q_t$.

**The semi-trace.** In characteristic two the symmetric and antisymmetric parts coalesce, and the involution alone no longer classifies. The repair adds a linear functional $f$ on the symmetric part with $f(a+\sigma(a))=\operatorname{Trd}(a)$. This is the **semi-trace**, and the pair $(\sigma,f)$ is a quadratic pair. So the reduced trace is not only a reading of an element; it is a datum used to define another object. The construction is *Quadratic Pairs and Semi-Traces on an Algebra with Involution*.

### The Field Trace

**The field trace is the trace of multiplication.** For a finite separable extension $L/k$ and $x\in L$, let $m_x\colon L\to L$ be multiplication by $x$. Then

$$
\operatorname{tr}_{L/k}(x)=\operatorname{tr}(m_x),
$$

and the **trace form** of the extension is $\mathfrak{Q}(x,y)=\operatorname{tr}_{L/k}(xy)$. The carrier is $L$ as a $k$-vector space, and the factor is $[L:k]$. The form is nondegenerate exactly when the extension is separable, and its multiplicative companion is the norm $N_{L/k}(x)=\det(m_x)$. This is *The Weil Restriction and the Trace Form*.

**The two uses of the word *trace form*.** The trace form of an algebra with an involution, $(x,y)\mapsto\operatorname{Trd}(xy)$, and the trace form of a field extension, $(x,y)\mapsto\operatorname{tr}_{L/k}(xy)$, are different objects with the same name. The first is the trace of a product in a central simple algebra; the second is the trace of a product in a field extension. Both are $\operatorname{tr}(xy)$ in a carrier, and the carrier is what separates them.

### The Tensor Contraction

**The trace of a tensor is a matrix trace after raising an index.** For a rank-two tensor $T_{{\imath}{\jmath}}$ the contraction is $T_{\imath,\imath}=(g^{-1})_{\imath\jmath}T_{{\imath}{\jmath}}$. Define the endomorphism $T_{\imath,\jmath}=(g^{-1})_{\imath\rho}T_{\rho{\jmath}}$; then

$$
T_{\imath,\imath}=\operatorname{tr}(T_{\imath,\jmath}).
$$

So the *trace of a tensor* is the matrix trace of the associated endomorphism, and the carrier is the tangent space at a point. This is the reading behind $T_{\imath,\imath}=0$ for a conformal theory, behind the trace-reversed perturbation $\bar h_{{\imath}{\jmath}}=h_{{\imath}{\jmath}}-\tfrac12h\,g_{{\imath}{\jmath}}$ of linearized gravity, and behind the traceless quadrupole.

**The rule.** A tensor trace needs a metric to raise the index. A matrix trace does not. The two agree only after the metric has been used, and the metric is a chosen datum.

### The Symmetry Trace

**The trace on a representative factor is representation-dependent.** For a Lie algebra element $X=X_{a}T_{a}$ in a representation $R$,

$$
\operatorname{tr}_R(T_{a}T_{b})=T(R)\delta_{ab},
$$

with $T(R)$ the Dynkin index, equal to $\tfrac12$ for the fundamental of $\mathrm{SU}(2)$. The trace in the adjoint is the Killing form, up to normalization. So the value of $\operatorname{tr}(F\wedge F)$ depends on the representation and on the normalization, and the topological charge is normalized by the index.

**The corpus keeps this apart from the informational trace.** *Instantons and Solitons in Biquaternionic Form* states explicitly that its $\operatorname{tr}$ is the matrix trace on the $\mathrm{SU}(2)$ representative factor, not the informational trace $\operatorname{tr}(\tilde Q_1\tilde Q_2)=2\operatorname{Sc}(\tilde Q_1\tilde Q_2)$. The two traces have different carriers and different factors, and the article says so.

## Three Places Where the Distinction Decides an Argument

### The Conformal Anomaly

**The anomaly was a statement about an operator trace, and it is now a statement about a determinant.** A classically Weyl-invariant theory has a vanishing diagonal sum $\sum_{{\imath},{\jmath}}g_{{\imath}{\jmath}}T_{{\imath}{\jmath}}$. The regulated one-loop effective action produces a non-vanishing response, and the coefficient is fixed by the heat-kernel coefficient $a_{d/2}$. The article writes the one-loop action as $\tfrac12\log\det S^{(2)}$ and the heat kernel as a sum over the spectrum; what it counts is the dimension of the fibre, which is four. Neither is the scalar part of a state.

**The corpus states the separation.** *The Conformal Anomaly in Biquaternionic Form* says that the algebra contributes the operator on which the determinant is taken and the dimension of the space it acts on, and that the state pairing of the Hermitian sector, $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi)$, is a different object. This is the clearest case in which using the wrong carrier would produce a wrong number, because the anomaly's coefficient counts the dimensions of the fibre and the pairing counts something else.

### The Classifier of a Frame

**The trace classifies the conjugacy classes of $\mathrm{SL}(2,\mathbb{C})$.** For $\tilde U$ of unit norm, $\tau=\operatorname{tr}\mathsf{M}_2(\tilde U)=2Q_t$ is a conjugacy invariant, and the four classes — elliptic, hyperbolic, parabolic and loxodromic — are the four positions of $\tau$ relative to the real line and the interval $[-2,2]$. The central elements $\pm e_t$ are the one patch the classifier needs. The determinant is fixed at one by the unit-norm condition, so the trace is the only continuous invariant.

**Why it works.** The trace is conjugation invariant, and the characteristic polynomial is $\lambda^2-\tau\lambda+1$. The classifier is a matrix trace in the $2\times2$ carrier, and its factor $2$ is what makes the interval $[-2,2]$ and not $[-1,1]$. The article *The Four Kinds of Frame Transformation* uses $\tau=2Q_t$ throughout.

### The Vector and the Axial Traces

**The real-linear embedding splits the trace.** The algebra's complex trace is $4b_0$ in the regular carrier. The Dirac carrier is real-linear, and its matrix trace is $4\operatorname{Re}b_0$; the axial trace is $4i\operatorname{Im}b_0$; the sum is the regular trace. The odd sector has zero trace in both.

**Why the pair is needed.** The anomaly and the chiral statements need the vector and axial parts separately. Using the regular trace as if it were the axial trace adds $4\operatorname{Re}b_0$ to $4i\operatorname{Im}b_0$. The article *The Vector and the Axial Traces of $M_4(\mathbb{C})$* states the identity, the two coordinates that carry the pair, and the vanishing on the odd sector.

**The sharpest illustration.** For $b=i$, $\operatorname{tr}_\Delta(i)=0$ and $\operatorname{tr}_{\Delta,5}(i)=4i$, while $\operatorname{tr}_{\mathrm{reg}}(i)=4i$. The vector trace does not see the central imaginary; the axial trace sees only it. A reader who assumes that the matrix trace is complex-linear in the Dirac carrier predicts $4i$ for the vector trace and gets the anomaly wrong.

## After the Pass: What the Rewritten Articles Say Instead

**The short statement of the reading is *The Trace Is a Matrix Notion***, with the definition superseded by *Trace Suggestions*: a trace is a cyclic functional. It gives the one carrier of this corpus, the factor $2$ and the four forms as half-traces, in the space of a single sitting; this article is the inventory behind it.

**A reader who meets a migrated article meets $\mathrm{Sc}$ where the older text had $\operatorname{tr}$.** The change is a spelling of rule 1 and rule 2, not a change of mathematics. The substitution is fixed, and it is worth writing out once.

| argument of the old symbol | the migrated text | the factor | why |
|---|---|---|---|
| one element $\tilde X$ of $\mathbb{B}$ | $2\,\mathrm{Sc}(\tilde X)$ | $2$ | the $2\times2$ image |
| two factors $x\otimes y$ | $4\,\mathrm{Sc}(x)\,\mathrm{Sc}(y)$ | $4$ | the product of two carriers |
| $n$ factors | $2^n\,\mathrm{Sc}(\cdots)$ | $2^n$ | one factor of $2$ per factor collapsed |
| a partial trace in the factor $B$ | $2\,\mathrm{Sc}_B(\cdots)$ | $2$ | the dimension of the discarded factor |
| a matrix $M$, $\rho$, $U$, a generator, a field strength | unchanged | $1$ | the argument is already an array |

**The factor is the whole content of the rewrite.** Deleting $\operatorname{tr}$ and writing $\mathrm{Sc}$ alone would halve every entropy, every purity and every normalisation. The pass therefore writes the factor out on every line, and a line without one is a defect.

**The four forms survive the pass unchanged, because they were half-traces all along.** $P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ is what remains of $\operatorname{tr}(\tilde Q_1\tilde Q_2)$ after the factor $2$ is absorbed, and the other three forms sit the conjugation in the first slot, the second or both. So a migrated article that writes $2\,\mathrm{Sc}(\tilde X\tilde Y)$ writes twice the plain form, and the four norms $P$, $N$, $H$ and $\mathrm{Kr}$ are read off the same product with the conjugation moved.

**The pass does not touch a matrix.** Where the article declares a $4\times4$ density matrix, a coefficient matrix or a generator of a representation, the symbol stays and the carrier is the array itself. The two exercises on the partial trace keep their matrix solutions for exactly this reason, and *Strong Subadditivity* keeps the trace on $\rho_{AB}$.

**The surviving uses are therefore findable.** After the pass the string `\operatorname{tr}\tilde` returns nothing in the migrated articles, and every remaining occurrence of a trace symbol in those files has a matrix or another named carrier in its argument.

**The migration is recorded file by file.** *Trace Migration: The Purge of the Informational Trace*, the internal companion, holds the substitution map, the traps, the per-file counts and the order of the passes. This article holds the reading that makes the map correct.

## The Rules

The corpus is consistent when the following nine rules are kept. Each rule is a sentence that can be checked against an article.

1. **Name the carrier.** A trace is a trace of a matrix, an operator, a representation or a field extension. Write which one.
2. **Write the factor.** $1$ for a matrix, $2$ for the $2\times2$ image, $4$ for a $4\times4$ carrier, $\dim V$ for a representation, $[L:k]$ for a field extension, the product for a tensor product.
3. **Do not use one symbol for two carriers in one article.** If both are needed, subscript them, as $\operatorname{tr}_\Delta$, $\operatorname{tr}_{\Delta,5}$, $\operatorname{tr}L$, $\operatorname{tr}_1$, $\operatorname{tr}_2$ already do.
4. **The trace is not a norm.** $\operatorname{tr}(\tilde Q)$ is complex; $\operatorname{tr}(X^2)$ is indefinite; only the Hermitian algebraic norm is positive, and only its square root is a topological norm.
5. **The trace form is not the trace.** $\operatorname{tr}(XY)$ is bilinear, $\operatorname{tr}X$ is linear. The first can be indefinite and can have null vectors.
6. **Traceless is not zero.** It is the kernel of a named trace, of codimension one.
7. **A tensor trace needs a metric.** $T_{\imath,\imath}$ is the matrix trace of $T_{\imath,\jmath}$, and the index was raised with $g$.
8. **In infinite dimension, the trace needs the trace class.** The identity of $B(\mathcal{H})$ is not trace class, and the sum over a basis must converge.
9. **The factor cancels in a ratio and stays in a normalisation.** The Born weight is a ratio; the unit-weight condition is not.

**The strongest objection.** A reader may say that these rules are obvious and that the corpus already follows them. The corpus does follow them, and the rules are not the contribution. The contribution is the inventory: the carriers, three linearity properties, the factors $1$, $2$, $4$ and $\dim V$, and four counterexamples that decide real arguments. An article that knows only *the trace* will still be right most of the time; it will be wrong at the anomaly, at the Dirac pair and at the frame classifier, and those are the places where the corpus's own results live.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

A trace is a cyclic functional, and every use of it in the corpus is the trace of a named carrier; the matrix trace is its standard carrier. The carriers are the $2\times2$ isomorphism, the $4\times4$ regular representation, the $4\times4$ real-linear Dirac embedding, a Hilbert space, a representation of a group, a central simple algebra, a field extension, a representative factor and a tangent space. The factor in front of the scalar part is the dimension of the carrier: $2$ for the $2\times2$ image, $4$ for a $4\times4$ carrier, $\dim V$ for a representation, $[L:k]$ for a field extension, and the product for a tensor product.

The trace is the sum of the eigenvalues, the first elementary symmetric function, the only invariant linear functional, the derivative of $\log\det$ at the identity, and the unique associative symmetric form up to scale. It forgets the traceless part, which is a subspace and not the origin. It is not positive, not multiplicative and not injective, and its kernel is where the Lie algebra lives.

The trace form is a different object from the trace. It is bilinear, nondegenerate and indefinite, and up to a factor two it is the first of the four forms of the biquaternion algebra. The four forms are the four half-traces of the four products, and the four algebraic norms are their diagonals. The trace gives none of the norms by itself; the Hermitian norm is the only positive one, and its square root is the only topological norm.

Three results turn on the carrier. The conformal anomaly counts the dimension of the fibre of the field, not the scalar part of a state. The classifier of a frame is $\tau=2Q_t$, a $2\times2$ trace. The Dirac module needs the vector and the axial traces separately, because its embedding is real-linear and its matrix trace is only the real part of the complex trace.

## Summary of Notation

| Symbol | Carrier | Value | Factor |
|---|---|---|---|
| $\operatorname{tr}$ | an $n\times n$ matrix | $\sum_iX_{ii}$ | $1$ |
| $\operatorname{tr}$ | the $2\times2$ image of $\mathbb{B}$ | $2Q_t$ | $2$ |
| $\operatorname{tr}L$, $\operatorname{tr}R$ | the $4\times4$ regular representation | $4Q_t$ | $4$ |
| $\operatorname{tr}_\Delta$ | the $4\times4$ Dirac image | $4\operatorname{Re}b_0$ | $4$ |
| $\operatorname{tr}_{\Delta,5}$ | the $4\times4$ Dirac image, axial | $4i\operatorname{Im}b_0$ | $4$ |
| $\operatorname{tr}_{\mathrm{reg}}$ | the regular trace | $4b_0$ | $4$ |
| $\operatorname{tr}_{L/k}$ | the field $L$ as a $k$-space | $\operatorname{tr}(m_x)$ | $[L:k]$ |
| $\operatorname{tr}\rho$ | the representation $V$ | $\chi_V(g)$ | $\dim V$ |
| $\operatorname{Trd}$ | a splitting representation | $\operatorname{tr}(a\otimes1)$ | $n$ |
| $\operatorname{tr}_2$ | a tensor factor | partial trace | $\dim\mathcal{H}_2$ |
| $T_{\imath,\imath}$ | the endomorphism $T_{\imath,\jmath}$ | $\operatorname{tr}(T_{\imath,\jmath})$ | $1$ |
| $2\,\mathrm{Sc}$ | one element of $\mathbb{B}$ | $2Q_t$ | $2$ |
| $4\,\mathrm{Sc}$ | two factors $x\otimes y$ | $4x_ty_t$ | $4$ |
| $2^n\,\mathrm{Sc}$ | the tensor power $\mathbb{B}^{\otimes n}$ | $2^n$ times the scalar part | $2^n$ |
| $2\,\mathrm{Sc}_B$ | a tensor factor | reduction onto the rest | $2$ |
| $\operatorname{tr}(XY)$ | the trace form | bilinear, indefinite | $1$ |

## Further Reading

- [The Trace Form and Its Indefinite Signature](../articles_maths/the-trace-form-and-its-indefinite-inertia.html). The Gram matrix, the signature $\bigl(n(n+1)/2,n(n-1)/2\bigr)$, the null vector and the Krein structure.
- [The Two Halves as Orthogonal Complements for the Trace Form](../articles_maths/the-two-halves-as-orthogonal-complements-for-the-trace-form.html). The symmetric and antisymmetric halves as the positive and negative parts.
- [The Element: Rank, Trace, Determinant, Characteristic Polynomial](../articles_maths/the-element-rank-trace-determinant-characteristic-polynomial.html). The trace as the only invariant linear functional, and its failure to determine the element.
- [The Elementary Symmetric Functions: $\operatorname{tr}$ and $\det$ in Dimension Two](../articles_maths/the-elementary-symmetric-functions-trace-and-determinant-in-dimension-two.html). The invariant ring, Newton's identities and the Jacobian of the pair.
- [The Four Forms and Their Algebraic Norms over $\mathbb{R}$](../articles_maths/the-four-forms-and-their-algebraic-norms-over-r.html). The trace form, the Hilbert–Schmidt form, the Killing form and the determinant side by side.
- [The Four Algebraic Norms of the Biquaternions](../articles_maths/the-four-algebraic-norms-of-the-biquaternions.html). The letters $P$, $N$, $H$, $\mathrm{Kr}$ and the four norms.
- [The Vector and the Axial Traces of $M_4(\mathbb{C})$](../articles_maths/the-vector-and-the-axial-traces-of-m4c.html). The real-linear embedding and the identity $\operatorname{tr}_{\mathrm{reg}}=\operatorname{tr}_\Delta+\operatorname{tr}_{\Delta,5}$.
- [Families of Matrix Representations](../articles_maths/families-of-matrix-representations.html). The regular trace $4Q_t$ and the trace pairing of the two families.
- [Matrix Representations Conventions](../articles_physics/matrix-representations-conventions.html). The $2\times2$ trace, the $4\times4$ trace and the factor between them.
- [Norm and Pairing Conventions](../articles_physics/norm-and-pairing-conventions.html). The unit-weight normalisation, the Born ratio and the domains of the three pairings.
- [Quadratic Pairs and Semi-Traces on an Algebra with Involution](../articles_maths/quadratic-pairs-and-semi-traces-on-an-algebra-with-involution.html). The reduced trace as a datum, and the semi-trace in characteristic two.
- [The Weil Restriction and the Trace Form](../articles_maths/the-weil-restriction-and-the-trace-form.html). The field trace, the trace form of an extension and the norm.
- [The Conformal Anomaly in Biquaternionic Form](../articles_physics/the-conformal-anomaly-in-biquaternionic-form.html). The determinant, the spectral sum, the dimension of the fibre, and the separation from the state pairing.
- [The Four Kinds of Frame Transformation](../articles_physics/the-four-kinds-of-frame-transformation.html). The classifier $\tau=2Q_t$ and the four conjugacy classes.
- [Infinite-Dimensional Hermitian Operators and CAR](../articles_maths/infinite-dimensional-hermitian-operators-and-car-with-hermitian-adjoint.html). The trace class, the trace on $\mathcal{B}_1(\mathcal{H})$ and the replacement by a state.
- [Representations of Groups](../articles_maths/representations-of-groups.html). The character as a trace and the orthogonality relations.
