# __The Two Casimirs of the Lorentz Algebra (simplified)__

----> <a href="../articles_physics/the-two-casimirs-of-the-lorentz-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lorentz algebra has exactly two Casimir operators, with eigenvalues $m(m+1)+n(n+1)$ and $m(m+1)-n(n+1)$ on the carrier $(m,n)$ — the first symmetric in the two labels and therefore unable to tell $(m,n)$ from $(n,m)$, the second antisymmetric and therefore the chirality — and together they name the representation, which is what makes the $(m,n)$ table a classification rather than a list.

## The Load-Bearing Ideas

### 1. Where a Casimir lives, and why there are two

The Casimirs are not elements of the Lie algebra: a *product* of two generators exists only after the algebra is embedded in an associative algebra, the universal enveloping algebra $\mathcal{U}(\mathfrak{so}(1,3))$, whose elements are polynomials in the generators with the bracket imposed as a relation, $T_aT_b-T_bT_a=f_{abc}T_c$. Inside the biquaternion algebra the enveloping algebra is realised concretely, because the algebra is associative and the generators are its elements, so the Casimirs are products of biquaternions computed by ordinary multiplication. An element $C\in\mathcal{U}$ is a Casimir when $[C,T_a]=0$ for every generator, and by Schur's lemma its image in an irreducible representation is a scalar multiple of the identity — that scalar is the representation's label. There are two because the complexified algebra is $\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C})$, of rank $2$, and the rank of a semisimple algebra is the number of independent Casimirs — which is why the label is a *pair* and not a single number.

### 2. The two invariants

$$
\mathcal{C}_1=\tfrac12\bigl(\vec K^{2}-\vec J^{2}\bigr),\qquad \mathcal{C}_2=\tfrac{i}{2}\bigl\{\vec J,\vec K\bigr\},\qquad \{\vec J,\vec K\}=\sum_{\imath}(J_{\imath}K_{\imath}+K_{\imath}J_{\imath}),
$$

with $J_{\imath}=\tfrac12\vec e_{\imath}$ and $K_{\imath}=\tfrac12i\vec e_{\imath}$. The anticommutator is needed because $J_{\imath}$ and $K_{\imath}$ do not commute; the factor $i$ makes $\mathcal{C}_2$ Hermitian, since $J$ is anti-Hermitian and $K$ Hermitian; and the factor $\tfrac12$ makes its eigenvalues the integers and half-integers of the table below. $\mathcal{C}_1$ is rotation-invariant as a rotational scalar built from two vectors, and boost-invariant because the boost variation of $\vec K^{2}-\vec J^{2}$ is the cross term, which cancels. They are algebraically independent — no polynomial in one equals the other — which is the rank statement, and is why the pair, not either member, is the label.

### 3. The normalisation, fixed once, and the mixed-spelling error

The corpus's generators are anti-Hermitian $J$ and Hermitian $K$; the physicist's are all Hermitian, $\mathcal{J}_{\imath}=iJ_{\imath}$, $\mathcal{K}_{\imath}=iK_{\imath}$. Since $\mathcal{J}^{2}=-J^{2}$ and $\mathcal{K}^{2}=-K^{2}$, each Casimir has two spellings differing by one sign — $\mathcal{C}_1=\tfrac12(\vec K^{2}-\vec J^{2})=\tfrac12(\mathcal{J}^{2}-\mathcal{K}^{2})$ and $\mathcal{C}_2=\tfrac{i}{2}\{\vec J,\vec K\}=-\tfrac{i}{2}\{\mathcal{J},\mathcal{K}\}$ — and the two spellings of each line give the *same* numbers, the value on $(\tfrac12,\tfrac12)$ being $(\tfrac32,\,0)$ in both conventions. The error to avoid is a mixed spelling: substituting $\vec J\to i\mathcal{J}$ without also substituting $\vec K$ gives $-\tfrac12(\mathcal{J}^{2}-\mathcal{K}^{2})$, the negative of the Casimir — the defining representation would come out at $-\tfrac34$ instead of $+\tfrac34$, and the sign would look like a result rather than a mistake. A different book will have $\mathcal{C}_1$ differing by a factor of $2$ or a constant, and no physics is lost, but a numerical comparison between books requires the dictionary.

### 4. In terms of the two triples

With $\vec J_\pm=\tfrac12(\vec J\pm i\vec K)$,

$$
\vec J_+^{2}=\tfrac14\bigl(\vec J^{2}-\vec K^{2}\bigr)+\tfrac{i}{4}\{\vec J,\vec K\},\qquad \vec J_-^{2}=\tfrac14\bigl(\vec J^{2}-\vec K^{2}\bigr)-\tfrac{i}{4}\{\vec J,\vec K\},
$$

so $\mathcal{C}_1=-(\vec J_+^{2}+\vec J_-^{2})$ and $\mathcal{C}_2=\vec J_+^{2}-\vec J_-^{2}$. The minus sign is not a mistake: with the corpus's anti-Hermitian generators the quadratic Casimir of a triple is negative, $\vec J_+^{2}=-m(m+1)$, because a product of two anti-Hermitian generators is negative semidefinite; with the physicist's generators it is positive and $\mathcal{C}_1=\vec J_+^{2}+\vec J_-^{2}$ — the two statements are one statement and the sign travels with the generator. Any statement about the pair can be read as a statement about the two summands: "the pair labels the representation" becomes "one label for each summand", and "the second Casimir is the chirality operator" becomes "the difference of the two spins".

### 5. The eigenvalues

$$
\mathcal{C}_1=m(m+1)+n(n+1),\qquad \mathcal{C}_2=m(m+1)-n(n+1).
$$

| $(m,n)$ | dimension | $\mathcal{C}_1$ | $\mathcal{C}_2$ |
|---|---|---|---|
| $(0,0)$ | $1$ | $0$ | $0$ |
| $(\tfrac12,0)$ | $2$ | $\tfrac34$ | $\tfrac34$ |
| $(0,\tfrac12)$ | $2$ | $\tfrac34$ | $-\tfrac34$ |
| $(\tfrac12,\tfrac12)$ | $4$ | $\tfrac32$ | $0$ |
| $(1,0)$ | $3$ | $2$ | $2$ |
| $(0,1)$ | $3$ | $2$ | $-2$ |
| $(1,\tfrac12)$ | $6$ | $\tfrac{11}{4}$ | $\tfrac54$ |
| $(1,1)$ | $9$ | $4$ | $0$ |

Both are Hermitian in the corpus's convention — $\vec J^{2}$ because $J$ is anti-Hermitian, $\vec K^{2}$ because $K$ is Hermitian, and $\{\vec J,\vec K\}$ with the compensating $i$ — so the eigenvalues are real and the eigenvectors can be chosen orthogonal, which matters because a complex algebra's Casimirs could in principle take complex values on a complex carrier; they do not, and the reason is the real form's star. Checked numerically on three carriers to machine precision: the defining $2\times2$ representation, where $\mathcal{C}_1=\mathcal{C}_2=\tfrac34$; the four-vector congruence representation, where $\mathcal{C}_1=\tfrac32$ and $\mathcal{C}_2=0$; and the eight-dimensional adjoint, where $\mathcal{C}_1=0$ on the two central directions and $\mathcal{C}_1=\pm2$ on the traceless part with $\mathcal{C}_2=\pm2$, the signs running together.

### 6. What the pair decides, and what one alone cannot

$\mathcal{C}_1$ is symmetric under $m\leftrightarrow n$, so $\mathcal{C}_1(\tfrac12,0)=\mathcal{C}_1(0,\tfrac12)=\tfrac34$, $\mathcal{C}_1(1,0)=\mathcal{C}_1(0,1)=2$, $\mathcal{C}_1(\tfrac32,\tfrac12)=\mathcal{C}_1(\tfrac12,\tfrac32)$ — every carrier is degenerate with its mirror image, and a classification by $\mathcal{C}_1$ alone names representations only up to the parity of the labels, which is exactly the chirality operator a physicist wants to know. $\mathcal{C}_2$ is antisymmetric, so the pair separates each carrier from its mirror; conversely, from $(c_1,c_2)$ one recovers $m(m+1)=\tfrac12(c_1+c_2)$ and $n(n+1)=\tfrac12(c_1-c_2)$, and each quadratic determines its non-negative half-integer — so the map from carriers to pairs is injective and the Casimirs are a complete set of labels. The sign of the second Casimir is the chirality operator: $(\tfrac12,0)$ gives $(\tfrac34,\tfrac34)$ and is the left-handed Weyl spinor, $(0,\tfrac12)$ gives $(\tfrac34,-\tfrac34)$ and is the right-handed one — the distinction is a sign, and a single Casimir cannot carry it. Verified on both carriers, where the computations differ in the sign of $K$'s action, which is what conjugating a representation does.

### 7. Not the Poincaré Casimirs

The Poincaré algebra also has two, $P^{2}$ and $W^{2}$ (with $W$ the Pauli–Lubanski vector), and on a massive one-particle space $\tilde P^{2}=m^{2}$ and $\tilde W^{2}=-m^{2}s(s+1)$, so the pair is mass and spin. They cannot be built from the Lorentz generators alone, because $P_{\imath}$ is not in the Lorentz algebra: they are Casimirs of a larger algebra, labelling orbits of a larger group. The Lorentz pair names the *field*, the Poincaré pair the *particle* — a field of type $(m,n)$ can be used to build a particle of some mass and spin, and which field builds which particle is a statement about the field equations, not the algebra. "The Lorentz Casimirs are mass and spin" is wrong on both counts: mass is not a Lorentz label, because the Lorentz group acts transitively on the mass hyperboloid's directions and not on its mass; and spin is not one of the two Lorentz labels, because the two labels are a pair of independent half-integers and the spin $s$ is a diagonal combination of them. The finite carriers $(1,0)$, $(0,1)$ and $(\tfrac12,\tfrac12)$ are not Wigner modules at all.

### 8. Why this makes the table a classification

Completeness — the two Casimirs separate every carrier; invariance — they are constant on each irreducible representation, so no two carriers share a pair unless they are the same carrier; constructivity — each carrier can be built, with dimension $(2m+1)(2n+1)$, so the classification is effective. A list of representations is a list of matrices someone wrote down; a classification is a set of invariants that decides membership and equality, and the two Casimirs are what move the $(m,n)$ table from the first to the second.

## What the Article Does Not Claim

- The two spellings are not interchangeable letter for letter, and a mixed spelling produces the negative of the Casimir.
- The sign of the second Casimir is a convention, not a result; the magnitudes and the splitting are not conventional.
- The Lorentz Casimirs are not mass and spin, and the finite carriers are not Wigner modules.
- A different book's normalisation may differ by a factor of $2$ or a constant, with no physics lost.

## Five-Sentence Summary

1. The Casimirs live in the universal enveloping algebra and are products of biquaternions, commuting with every generator, and there are exactly two because the complexified algebra has rank two.
2. They are $\tfrac12(\vec K^{2}-\vec J^{2})$ and $\tfrac{i}{2}\{\vec J,\vec K\}$, Hermitian in the corpus's convention with real eigenvalues, and each has a physicist's spelling that differs by one sign but gives the same numbers.
3. In terms of the two triples they are $-(\vec J_+^{2}+\vec J_-^{2})$ and $\vec J_+^{2}-\vec J_-^{2}$, the minus sign travelling with the anti-Hermitian generators.
4. Their eigenvalues on $(m,n)$ are $m(m+1)+n(n+1)$ and $m(m+1)-n(n+1)$, checked to machine precision on the defining, four-vector and adjoint carriers, and the pair is injective, the second Casimir's sign being the chirality.
5. They are not the Poincaré mass and spin, because they label the field rather than the particle, and their completeness, invariance and constructivity are what make the $(m,n)$ table a classification.

## One-Sentence Version

Two independent Casimirs, symmetric and antisymmetric in the half-integer pair, give the Lorentz algebra a complete set of labels — one number for the field's size and one sign for its value — and nothing about mass or spin.

## What This Simplification Omits

- The direct verification of commutation from the table, the derivation of the triple expansion, the detailed spinor-side convention discussion, and the Summary of Notation and Further Reading.

Kept: the enveloping-algebra construction and the Schur-lemma reading; the rank argument for two; both invariants with the anticommutator and the roles of $i$ and $\tfrac12$; the invariance argument in one clause each; algebraic independence; both spellings with the value on $(\tfrac12,\tfrac12)$; the mixed-spelling error with $-\tfrac34$; the book-comparison caveat; both triple expansions with the full formulas; the negative-quadratic-Casimir explanation; the translation of statements into summand language; the eigenvalue formulas; the eight-row table; the reality argument with the body of the Hermiticity checks; the three-carrier numerical check with all values; the symmetric-degeneracy examples; the injectivity with both recovery formulas; the chirality sign with both carriers and the conjugation remark; the Poincaré pair with $m^{2}$ and $-m^{2}s(s+1)$; all three contrasts; the field-versus-particle statement; the double refutation of "mass and spin" with the Wigner-module caveat; and the three properties that make the table a classification.
