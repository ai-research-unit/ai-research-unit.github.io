# __The Connection Carrier of the Material Sector: Why the Action Is One-Sided (simplified)__

----> <a href="../articles_physics/the-connection-carrier-of-the-material-sector-why-the-action-is-one-sided.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The matter field of this framework is an element of the algebra and the connection acts on it by left multiplication, and that single fact decides everything else: the carrier is a plane whose first closure is a minimal left ideal, the action is a module action and not an automorphism, and a one-sided action cannot be chiral.

## The Load-Bearing Ideas

### 1. The carrier is a plane, and the module is its first closure

The connection action is left multiplication, so the carrier must be closed under it; a left ideal is exactly a subspace closed under left multiplication, and a *minimal* left ideal is one with no proper such subspace — so the carrier is minimal by the demand that the representation be irreducible. For $\mathbb{B}\cong M_2(\mathbb{C})$ the minimal left ideals have complex dimension two, so the carrier is $\mathbb{C}^2$ as a complex vector space; this is the spinor module, and the spin representation is what acts on it.

The rotor picture: a unit real quaternion — an element of $\mathrm{SU}(2)=\mathrm{Spin}(3)$, the double cover of the spatial rotations — does two different things, and the difference is the whole of this article. It can turn, which is the Hermitian pair $\mathrm{Sd}_{\tilde u}(\vec v)=\tilde u\vec v\tilde u^{*}$ on the vector part, a two-sided map, a similarity, the spatial rotation; or it can carry, which is left multiplication $L_{\tilde u}$ on the module. The matter field is carried and not turned.

Why one side and not two: a right multiplication does not preserve a left ideal, since $\Xi_{\mathrm{wfn}}a$ need not lie in $I$ when $\Xi_{\mathrm{wfn}}$ does. So the action that carries the ideal is one-sided by necessity, and a two-sided action on a minimal ideal is not available — the structural reason the framework's matter coupling is a left multiplication and cannot be made symmetric in the two sides.

### 2. First result: the left family is multiplicative in its parameter

For elements $a,b$ of the algebra, $L_a\circ L_b=L_{ab}$, so $a\mapsto L_a$ is multiplicative: it is a representation of the algebra on itself, the regular one. This matters because a local transformation must compose as the group composes: since the parameter multiplies, a product of two local transformations is the local transformation of the product parameter, and the coupling can be written as a single element multiplying the field — which is what makes

$$
D_{\imath}\tilde\Xi=\frac{\partial\tilde\Xi}{\partial R_{\imath}}+i\kappa\,\mathcal{A}_{\imath}\tilde\Xi
$$

a covariant derivative rather than a formal symbol. What it does not say: being multiplicative in the parameter does not make the left family an *algebra* endomorphism, and that is the second result.

### 3. Second result: the single operator is not an endomorphism

$L_a(xy)=a\,xy$, whereas $L_a(x)L_a(y)=a\,x\,a\,y$, and the two agree only when $a$ is central; so $L_a$ is a linear map of the algebra to itself, multiplicative in its parameter, and not a homomorphism of the algebra's own product. Consequence for the group: restricted to the unit elements, left multiplication gives a group acting on a module, not a group of automorphisms of the algebra — a symmetry in the automorphism sense, preserving the algebraic structure and hence both sectors and the star, is conjugation, and conjugation is not what the connection does.

This is the technical form of the sector's central claim: a connection in a non-central generator acts on matter by an operator that is not an automorphism, so the "internal symmetry" reading fails at the level of the definition and not at the level of the physics. The field is a connection on a module, and the geometric reading follows: a connection in the adjoint of $\mathrm{Spin}(3)$ is the spatial part of a spin connection.

### 4. Third result: the left action is the spin representation

Restricted from the algebra to the spin group, left multiplication is the representation that carries the spinors: it is irreducible, because the ideal is simple, and its commutant is a division algebra, because the module is simple. The word "spin" is not decorative: the representation a field carries is fixed by its spin, since the group is the spin group, so the carrier is not a choice among representations but the module the algebra has for spin half.

### 5. The trace discriminator

A unit quaternion $\tilde Q$ can rotate an element, $\tilde QX\tilde Q^{-1}$, or carry it, $\tilde QX$; both are linear, both invertible, and they are not the same operation.

| Property | Conjugation $\tilde QX\tilde Q^{-1}$ | Left product $\tilde QX$ |
|---|---|---|
| multiplicative in the pair | yes, an inner automorphism | no, not an endomorphism |
| preserves the trace | yes | no |
| preserves the star | yes | no |
| preserves Hermiticity | yes | no |

Over two thousand random elements and random rotors the trace is preserved by conjugation to a residual of $2\times10^{-15}$, while the left product returns a trace that is generically nonzero — of order one on a normally distributed element; the star is preserved by conjugation for every unitary $\tilde Q$, and never by the left product unless the element is central. Why the trace and not something else: it is the shortest invariant that separates the two, and it separates them exactly, since the trace of a commutator vanishes so any conjugation preserves it while the left product changes it whenever the multiplier is non-central — the discriminator is a proof and not a numerical accident.

### 6. What the carrier supplies and what it does not

Supplied: a carrier for spin-half matter, irreducible and uniquely determined; a connection action that composes; and the trace criterion identifying it as a module action rather than an automorphism. Imported: nothing — the three results are computations about the algebra. Not supplied: a chiral carrier, because the action is left multiplication and left multiplication ignores the letter, so both chiral values are carried by one module and acted on by one matrix. The carrier is therefore vector-like: the material sector has a carrier, a plane invariant under one circle whose first closure is a minimal left ideal, the action is left multiplication, and an action that is one-sided cannot be chiral.

## Five-Sentence Summary

1. The carrier's closure must be closed under left multiplication, so that closure is a minimal left ideal of $\mathbb{B}\cong M_2(\mathbb{C})$, of complex dimension two — the spinor module — and a right multiplication would not preserve it, so the action is one-sided by necessity.
2. The left family is multiplicative in its parameter, $L_a\circ L_b=L_{ab}$, which is what makes the covariant derivative $D_{\imath}\tilde\Xi=\partial_{\imath}\tilde\Xi+i\kappa\mathcal{A}_{\imath}\tilde\Xi$ a genuine covariant derivative.
3. Yet a single $L_a$ is not an algebra endomorphism, since $L_a(xy)=a\,xy$ differs from $L_a(x)L_a(y)=a\,x\,a\,y$ unless $a$ is central, so the connection acts as a module action and not as an automorphism.
4. Restricted to the spin group the left action is the irreducible spin representation, whose commutant is a division algebra.
5. The trace discriminator separates the two operations exactly — conjugation preserves the trace, the star and Hermiticity, the left product preserves none of them, with a residual of $2\times10^{-15}$ over two thousand random cases — so the carrier is a module carrier and not a chiral one.

## One-Sentence Version

The matter carrier is a plane whose first closure is the minimal left ideal on which left multiplication acts, and because that action composes but is not an automorphism and cannot read the chirality operator letter, the material sector has a carrier that is vector-like rather than chiral.

## What This Simplification Omits

- The summary, notation table, further reading, the section "Where the Alternative Filing Is" and the corpus's filing argument, and the citations of the three mathematics articles where the proofs live.

Kept: the claim; the rotor turn-versus-carry contrast with $\mathrm{Sd}_{\tilde u}$; the minimal-ideal argument with complex dimension two; the right-multiplication obstruction; the multiplicativity result with the covariant derivative display; the non-endomorphism result with both products; the automorphism-versus-module reading and the spin-connection remark; the spin-representation result with simplicity and division-algebra commutant; the full four-row trace table; the two-thousand-case numbers with $2\times10^{-15}$ and order one; the commutator argument; and the supplied/imported/not-supplied ledger.
