# __The Physics Triple and the Maths Triple of $\mathfrak{su}(2)$: One Factor of Two__

## What the Two Lists Are

Two articles print the same six four-row arrays, in two normalisations.

| source | arrays |
| --- | --- |
| [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html) | $T^{L}_{a}=\tfrac12 L_{\vec e_a}$, $T^{R}_{a}=\tfrac12 R_{\vec e_a}$ |
| [The Anti-Hermitian Derivations of $M_2(\mathbb{C})$ as $\mathfrak{su}(2)$](../../articles_maths/the-anti-hermitian-derivations-of-m2c-as-su2.html), *The Axis-Free Representation, $4\times4$* | $\ell_a=L_{\vec e_a}$, $r_a=R_{\vec e_a}$ |

**The change of basis is one number.**
$$
T^{L}_{a}=\tfrac12\,\ell_a,\qquad T^{R}_{a}=\tfrac12\,r_a,\qquad C=\tfrac12\mathrm I_6 .
$$

## Why the Half

**It is a choice, and nothing forces it.** Any nonzero scalar multiple of the six arrays is a basis of the same two $\mathfrak{su}(2)$'s, with the same brackets up to that scalar. The half is inherited from the maths article, which defines $G_k:=\tfrac12\mathsf M_2(\vec e_k)$, and that is the usual physics doublet normalisation $T_a=\tfrac12\sigma_a$. **Inherited, not derived.**

**What this choice buys.**

| | whole | halved |
| --- | --- | --- |
| bracket | $2\epsilon_{abc}$ | $\epsilon_{abc}$ |
| $\operatorname{tr}X^{2}$ | $-4$ | $-1$ |
| $\det$ | $1$ | $1/16$ |
| coefficients of $A_{ta},A_{bc}$ in the six | $\pm\tfrac12$ | $\pm1$ |

**What it does not buy.** The six stay in $\mathfrak{su}(4)$ at any normalisation: they are anti-Hermitian and traceless whatever the scalar. What the half changes is the **coordinates**, not the membership. With the halves, each of the six planes $A_{ta}$ and $A_{bc}$ is an integer combination of the six with coefficients $\pm1$; with the arrays whole, the same two lines carry $\pm\tfrac12$. **So the halved six put those six planes inside the $\mathbb{Z}$-span of the six, and the whole six do not.** The other nine of the fifteen lie outside that span either way. That is the precise content of
$$
A_{ta}=-(T^{L}_{a}+T^{R}_{a}),\qquad A_{bc}=-(T^{L}_{a}-T^{R}_{a}),
$$
and it is the only line in this note that a different normalisation would falsify.

**And $\tfrac12$ is not the only choice that does it.** Every $\lambda=1/(2n)$ gives integer coordinates: $n=1$ gives $\pm1$, $n=2$ gives $\pm2$, and so on without end. **The half is simply the largest $\lambda$ of that family**, the one with the smallest integers, and that together with the standard structure constant $\epsilon_{abc}$ and the rational trace $-1$ is the whole of the argument. A convention, and a reasonable one, not a theorem.

## Section A. My Six, Each as the Half of Its Maths Partner

### The Three Left

**$T^{L}_{x}=\tfrac12\ell_x$.**

$$
T^{L}_{x}=\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&-\tfrac12\\0&0&\tfrac12&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
$$

**$T^{L}_{y}=\tfrac12\ell_y$.**

$$
T^{L}_{y}=\begin{pmatrix}0&0&-\tfrac12&0\\0&0&0&\tfrac12\\\tfrac12&0&0&0\\0&-\tfrac12&0&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

**$T^{L}_{z}=\tfrac12\ell_z$.**

$$
T^{L}_{z}=\begin{pmatrix}0&0&0&-\tfrac12\\0&0&-\tfrac12&0\\0&\tfrac12&0&0\\\tfrac12&0&0&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}
$$

### The Three Right

**$T^{R}_{x}=\tfrac12 r_x$.**

$$
T^{R}_{x}=\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&\tfrac12\\0&0&-\tfrac12&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$

**$T^{R}_{y}=\tfrac12 r_y$.**

$$
T^{R}_{y}=\begin{pmatrix}0&0&-\tfrac12&0\\0&0&0&-\tfrac12\\\tfrac12&0&0&0\\0&\tfrac12&0&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix}
$$

**$T^{R}_{z}=\tfrac12 r_z$.**

$$
T^{R}_{z}=\begin{pmatrix}0&0&0&-\tfrac12\\0&0&\tfrac12&0\\0&-\tfrac12&0&0\\\tfrac12&0&0&0\end{pmatrix}=\tfrac12\,\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$

**Pairing is by label and by side.** $T^{L}_{a}$ pairs with $\ell_a$, $T^{R}_{a}$ with $r_a$; no left array is a half of a right array, because $\ell_a\neq r_a$ for every $a$.

## Section B. The Maths Six, Each as Twice One of Mine

### The Three Left

**$\ell_x=2\,T^{L}_{x}$.**

$$
\ell_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}=2\,\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&-\tfrac12\\0&0&\tfrac12&0\end{pmatrix}
$$

**$\ell_y=2\,T^{L}_{y}$.**

$$
\ell_y=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix}=2\,\begin{pmatrix}0&0&-\tfrac12&0\\0&0&0&\tfrac12\\\tfrac12&0&0&0\\0&-\tfrac12&0&0\end{pmatrix}
$$

**$\ell_z=2\,T^{L}_{z}$.**

$$
\ell_z=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}=2\,\begin{pmatrix}0&0&0&-\tfrac12\\0&0&-\tfrac12&0\\0&\tfrac12&0&0\\\tfrac12&0&0&0\end{pmatrix}
$$

### The Three Right

**$r_x=2\,T^{R}_{x}$.**

$$
r_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}=2\,\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&\tfrac12\\0&0&-\tfrac12&0\end{pmatrix}
$$

**$r_y=2\,T^{R}_{y}$.**

$$
r_y=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix}=2\,\begin{pmatrix}0&0&-\tfrac12&0\\0&0&0&-\tfrac12\\\tfrac12&0&0&0\\0&\tfrac12&0&0\end{pmatrix}
$$

**$r_z=2\,T^{R}_{z}$.**

$$
r_z=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}=2\,\begin{pmatrix}0&0&0&-\tfrac12\\0&0&\tfrac12&0\\0&-\tfrac12&0&0\\\tfrac12&0&0&0\end{pmatrix}
$$

**Both directions are the same scalar read twice.** $C=\tfrac12\mathrm I_6$ forward, $C^{-1}=2\mathrm I_6$ back, $|\det C|=1/64$, and no off-diagonal entry: this is a rescaling, not a rotation of the six-space.

## The One Thing the Half Does Not Reach

**The two-row triple $G_a=\tfrac12\mathsf M_2(\vec e_a)$ is not a linear combination of my six.** A combination of four-row arrays is four-row. The bridge is a similarity, $\tfrac12S^{-1}\ell_aS=\mathrm I_2\otimes G_a$, with $S$ the Peirce change of frame; the invariant that can be checked without building $S$ is the characteristic polynomial, $(\lambda^{2}+\tfrac14)^{2}$ on both sides.

## Checks

| check | result |
| --- | --- |
| $T^{L}_{a}=\tfrac12\ell_a$, $T^{R}_{a}=\tfrac12 r_a$ / the inverse | $6/6$, $6/6$ |
| anti-Hermitian and traceless | $12/12$ |
| $[\ell_a,\ell_b]=2\epsilon_{abc}\ell_c$ / $[r_a,r_b]=-2\epsilon_{abc}r_c$ | $3/3$, $3/3$ |
| $[T^{L}_{a},T^{L}_{b}]=\epsilon_{abc}T^{L}_{c}$ / $[T^{R}_{a},T^{R}_{b}]=-\epsilon_{abc}T^{R}_{c}$ | $3/3$, $3/3$ |
| $\operatorname{tr}X^{2}$ whole / halved | $-4$, $-1$ |
| $\det$ whole / halved | $1$, $1/16$ |
| $A_{ta}=-(T^{L}_{a}+T^{R}_{a})$ | $3/3$ |
| the same line with whole arrays has coefficients $-\tfrac12$ | $3/3$ |
| $\lambda=1/(2n)$, $n=1,2,3,4$, all give integer coordinates | $4/4$ |
| $P=\tfrac12 M$ on the six columns | exact |

## Related

- [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html). My six, one to a display.
- [The Anti-Hermitian Derivations of $M_2(\mathbb{C})$ as $\mathfrak{su}(2)$](../../articles_maths/the-anti-hermitian-derivations-of-m2c-as-su2.html). The maths six and the two-row three.
- [Two Bases of $\mathfrak{su}(4)$](structure-SU4-basis-comparison.html). The same question one algebra up, where the change of basis is not a scalar.
- [The Axis-Free Arrays of the Fifteen and the Six Halves](../the-axis-free-arrays-fifteen-generators-six-halves-and-a-cartan.html). The inventory and the six relations.
