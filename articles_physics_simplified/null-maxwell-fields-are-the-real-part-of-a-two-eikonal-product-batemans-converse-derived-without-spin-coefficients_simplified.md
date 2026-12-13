# __Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients (simplified)__

----> <a href="../articles_physics/null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every real null solution of the source-free Maxwell equations is the real part of $d\alpha\wedge d\beta$, and the three eikonal conditions are consequences of the field equations rather than hypotheses on a chosen pair. The proof is one application of Frobenius's theorem to the annihilator of the field; it uses no spin coefficients and no Newman–Penrose equations. A real null field also has a normal form of its own, $F=f\,du\wedge dv$ with real closed legs, one null and one spacelike; exactly one leg can be real, and it is real exactly when the principal direction has zero twist.

**Symbols:** $C$, $F$ the complex and real null two-forms, $F=\mathrm{Re}\,C$; $G=F+i\star F$ the duality-pure complexification, $\star G=-iG$; $\alpha,\beta$ Bateman's two eikonals; $u,v$ the real closed legs; $f(\alpha,\beta)$ the profile; $\theta,\psi$ the two legs of a simple form; $\ker C$ the two-dimensional annihilator; $k,s$ the null and spacelike legs of the real field; $I_1=\vec E^2-\vec B^2$, $I_2=\vec E\cdot\vec B$; $\vec N=\vec E+i\vec B$; $\star(\vec E,\vec B)=(\vec B,-\vec E)$, $\star^2=-1$.

## The Load-Bearing Ideas

### 1. Nullness makes the complexification simple
For a real form, $F\wedge F$ is proportional to $I_2$ and $F\wedge\star F$ to $I_1$, so a real null field is simple (rank two). For the complexification, $\vec E_G=\vec E+i\vec B$ and $\vec B_G=-i(\vec E+i\vec B)$, so $\star G=-iG$ identically and $\vec N_G=2\vec N$; hence $G\cdot G=2(I_1+2iI_2)$ and $G$ is null exactly when $F$ is. For a duality-pure form, $C\wedge C$ is proportional to $C\cdot\star C=\pm i\,C\cdot C$, so duality-purity plus nullness gives simplicity in one condition: the two legs of $G$ are null and orthogonal.

### 2. The annihilator is two-dimensional and totally null
For $C=\theta\wedge\psi$ the annihilator is spanned by the two raised legs, and the image is spanned by the legs. For the complex form the plane is totally null: every vector in it is null and any two are orthogonal, so which leg is principal is a choice of basis. For the real field the plane is only degenerate, one null direction and one spacelike, because for a null $k$ the quotient $k^\perp/\mathbb{R}k$ is positive definite; two real orthogonal null vectors are proportional, so a real totally null plane does not exist in this signature.

### 3. Closure makes the legs gradients
If $dC=0$ then $\ker C$ is integrable: for sections $X,Y$, Cartan's identity gives $i_{[X,Y]}C=L_Xi_YC-i_YL_XC=0$. Frobenius gives coordinates with $\ker C=\mathrm{span}\{\partial_p,\partial_q\}$, so $C=f\,du\wedge dv$, and $dC=0$ forces $f=f(u,v)$. In the complex case $du$, $dv$ span a totally null plane, so they are null and orthogonal automatically; then $\alpha=\int f\,du$, $\beta=v$ satisfy the three conditions and $C=d\alpha\wedge d\beta$ after absorbing $f$.

### 4. The three conditions are the field equations
Since $d(d\alpha\wedge d\beta)=0$ always, for a null field the Bateman representation is equivalent to $dC=0$. It is not an ansatz with three equations to solve; every null solution has a pair, and the pair is the field's own two-plane. The pair is unique up to $\mathrm{GL}(2,\mathbb{C})$ on that plane, the determinant going into the profile, and the profile $f(\alpha,\beta)$ is absorbed by $\alpha\mapsto\int f\,d\alpha$.

### 5. The real normal form, and why one leg must be complex
The real field's two closed legs span only a degenerate plane, so neither need be null. Two real null legs would be proportional, hence $F=0$; so at most one leg is real. A real null leg exists exactly when $k^\flat$ is proportional to a closed form, which for null $k$ is $k\wedge dk=0$, zero twist. The worked static example is the twist-free case, with $d\beta=dr'_t+dr$ real; a twisting principal direction has no real leg and both eikonals complex.

### 6. What the checks show
The plane wave and the profile family are exact. On the worked example the invariants and $C\wedge C$ vanish to $10^{-15}$ and $\star C=+iC$. The Frobenius step, computed from the components by singular-value decomposition, closes to $3.4\times10^{-11}$ for the null Maxwell field and fails at $0.19$–$0.61$ for a field that is null pointwise but does not solve Maxwell: nullness alone gives simplicity, closure gives the normal form. The complex kernel's Gram matrix vanishes to $1.4\times10^{-15}$; the real kernel's has eigenvalues below $7\times10^{-16}$ and at $1.00$.

## What the Article Does Not Claim

- It does not claim a new theorem of differential geometry: a simple closed $p$-form is locally a product of $p$ closed one-forms, and this is the case $p=2$.
- It does not globalise the result: Frobenius is local, and the twisting families have no such chart.
- It does not re-derive the Mariot–Robinson theorem, which is independent: geodesy and shear-freeness of the real direction is a statement about optical scalars, the normal form a statement about eikonals.
- It does not exhibit a twisting null solution, so the "no real leg" branch is stated as a criterion and not as an example.
- It says nothing about the profile's dynamics, the singular locus, or non-null fields.

## Five-Sentence Summary

1. A null real field's complexification $F+i\star F$ is duality-pure and null, hence simple, with two null orthogonal legs.
2. Its annihilator is a two-dimensional totally null plane, and $dC=0$ makes that plane integrable by one Cartan identity, so Frobenius gives coordinates in which $C=f(u,v)\,du\wedge dv$ with $du$, $dv$ null and orthogonal.
3. Setting $\alpha=\int f\,du$ and $\beta=v$ produces Bateman's pair, so the three eikonal conditions are consequences of the field equations, not hypotheses on them.
4. The real field's own normal form has two real closed legs spanning a degenerate plane, and at most one of them is null because two real orthogonal null vectors are proportional.
5. A real leg exists exactly when the principal direction is twist-free, which is the case of the worked static example; a twisting direction forces both eikonals complex.

## One-Sentence Version

A null Maxwell field is the real part of a two-eikonal product because its duality-pure complexification is a simple closed form whose totally null annihilator is integrable, and the three eikonal conditions are what that normal form says rather than what it assumes.

## What This Simplification Omits

- The full statements with their regularity hypotheses, the proof of the lemma in the general form used, the discussion of uniqueness and of the corpus's two profile freedoms as coordinate slices of $\mathrm{GL}(2,\mathbb{C})$, the numbers of the checks in full, the notation table and the further reading.
- The argument that the complex two-plane is the one the companion article's "null two-plane" phrasing must be read as naming.

Kept: the claim; the symbol list; the four algebraic steps (invariants, complexification, annihilator, Frobenius); the equivalence of the representation with the Maxwell equations; the real normal form and the twist criterion; the impossibility of two real null legs; and the separation of nullness from closure in the numerical check.
