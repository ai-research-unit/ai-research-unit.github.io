# __The Multi-Qubit Boundary: What $\mathbb{B}\otimes\mathbb{B}$ Would Require (simplified)__

----> <a href="../articles_physics/the-multi-qubit-boundary-what-b-tensor-b-would-require.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The state of one system is an element of the algebra, but the state of two systems is not: composition requires the tensor product $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$, a central simple algebra of degree four whose Hermitian part has fifteen parameters of which nine — the correlations, the part entanglement needs — have no representative in $\mathbb{B}$, so the object that composes is the module, and the corpus builds higher-spin carriers as tensor powers $S^{\otimes 2s}$ of the spinor module instead.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$, central simple of degree two; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ the state with Bloch vector $\vec s_\Psi$; $\tilde A$ an observable, $a$ its vector part; $\operatorname{Sc}$ the scalar part; $\langle\tilde A\rangle_{\tilde\varpi_\Psi}=\operatorname{Sc}(\tilde\varpi_\Psi\tilde A)$ the Born weight; $^{*}$ the involution, extending as $(\tilde Q\otimes\tilde Q^{\prime})^{*}=\tilde Q^{*}\otimes\tilde Q^{\prime*}$; $S=\mathbb C^{2}$ the spinor module; $s$ the spin; $\mathbb B_\Psi$ the Hermitian sector.

## The Load-Bearing Ideas

### 1. On one system the algebra is the system, not a notation for it

A state has three real parameters, an observable four of which the trace part is a normalisation and the traceless part three, and a channel four with the phase quotiented out; the weight is $\langle\tilde A\rangle_{\tilde\varpi_\Psi}=\operatorname{Sc}(\tilde\varpi_\Psi\tilde A)=\frac12(\operatorname{Sc}\tilde A+\vec s_\Psi\cdot\vec a)$, one real number bilinear in state and observable. The counting matches — three, three and three — which is why the construction closes, and no column, tensor index or basis enters: $\tilde\varpi_\Psi$ is an element of $\mathbb B_\Psi$, its $2\times2$ image only a representative, and the product $\tilde\varpi_\Psi\tilde A$ an element whose scalar part is the weight.

### 2. Composition forces the tensor product, and the tensor product is degree four

Two states compose to a state on the tensor product: in matrix language a positive trace-one operator on $\mathbb C^{2}\otimes\mathbb C^{2}=\mathbb C^{4}$, an element of the Hermitian part of $M_4(\mathbb C)$, of real dimension sixteen with the trace constraint leaving fifteen. The tensor product of central simple algebras of degrees $m$ and $n$ is central simple of degree $mn$, so $\mathbb B\otimes_\mathbb C\mathbb B\cong M_4(\mathbb C)$, of complex dimension sixteen. The isomorphism is not a relabelling: $M_4(\mathbb C)$ has no two-dimensional irreducible module, so it is not $M_2$ of anything and not $\mathbb C\otimes_{\mathbb R}\mathbb H$. The obstruction is a class and not a convention: in the Brauer group of $\mathbb C$ every central simple algebra is trivial, so the statement is the degree count; over $\mathbb R$ it is that the quaternion class has order two, so two copies of $\mathbb H$ make a matrix algebra over $\mathbb R$ and not a quaternion algebra.

### 3. The star survives, the slice does not

The involution extends to the tensor product as an anti-automorphism, reversing order in both factors, so the thirty-two-dimensional real algebra splits canonically into a sixteen-dimensional Hermitian and a sixteen-dimensional anti-Hermitian part — an eight-plus-eight splitting after the trace is accounted for. What does not survive is the identification of the fixed space with a four-dimensional slice carrying a product: a state must be a positive trace-one element of the Hermitian part with fifteen parameters, the two marginal six being the two Bloch vectors and the remaining nine the correlations. Those nine have no representative in $\mathbb B$: an element has four parameters, a pair of elements eight, and the ninth — the one entanglement needs — is exactly what the tensor product adds.

### 4. The three requirements are one statement

Requirement one, a degree-two algebra closed under composition: none exists, because the degree is multiplicative and the only degree-two central simple complex algebra is $M_2(\mathbb C)$ — a theorem, not a limitation of the construction. Requirement two, a real structure selecting a biquaternion factor: the real forms $M_4(\mathbb R)$, $M_2(\mathbb H)$ and $M_2(\mathbb C)$ read over $\mathbb R$ are the candidates, and none is $\mathbb C\otimes_{\mathbb R}\mathbb H$ — the first two have no complex scalar, the third is the algebra of the complex structure. Requirement three, a product the Born weight respects: in $M_4(\mathbb C)$ the product of two states is a state only if they commute and the scalar part is not positive on the whole cone; the one-system case works because the trace is the scalar part of a single product within a four-dimensional slice. Read three ways, the dimension count says the same thing: a two-qubit system is not an element of a biquaternion algebra.

### 5. The corpus composes modules instead

The higher-spin carriers are tensor powers $S^{\otimes 2s}$ of the spinor module, so a two-qubit system is a state on $S\otimes S=\mathbb C^{4}$, described by a density operator in $M_4(\mathbb C)$, with the algebra entering through its action on the module and the spin generators it supplies. What survives the route: the Lorentz action, because the same rotor acts on each factor; the spin structure; the Born weight, because it is a trace on the module; and the one-product advantage for each subsystem separately. What does not: the identification of the state with an element; the reading of the trace as the doubled scalar part of one element; the sector vocabulary, since the tensor product's Hermitian part is not a sector of a biquaternion algebra; and the exceptional-point reading of the maximally mixed state, which becomes a property of $M_4$ and not of the algebra. The price, stated and not hidden: for one system the corpus is not a notation for quantum mechanics; for two it is a notation for the Lorentz action on a many-body module, which is what everyone else has.

## Five-Sentence Summary

1. On one system the state, the observable and the channel are all elements of the algebra, with three, three and three parameters read from one product.
2. Two systems require the tensor product, which is $M_4(\mathbb C)$, a central simple algebra of degree four.
3. The star extends as an anti-automorphism and splits the thirty-two real dimensions into two sixteens, but no four-dimensional slice carries a product.
4. The fifteen two-qubit parameters include nine correlations, and those nine have no representative in the biquaternion algebra.
5. The corpus therefore composes modules, $S^{\otimes 2s}$, keeping the Lorentz action, the spin structure and the Born weight but losing the identification of state with element.

## One-Sentence Version

The biquaternion algebra carries exactly one qubit because its degree is two, and a second qubit forces the tensor product $M_4(\mathbb C)$ whose nine correlation parameters lie outside the algebra, so composition must be done on modules rather than on elements.

## What This Simplification Omits

- The introduction's framing; the detailed parameter counting for observables and channels; the Brauer-group paragraph's algebra; the discussion of the corpus's verdict on quaternionic quantum theory; the notation table and the further-reading list.

Kept: the claim; the symbol list; the one-system counting and weight; the tensor-product degree count; the star's splitting and the nine correlations; the three requirements; and the module-composition route with what it keeps and loses.
