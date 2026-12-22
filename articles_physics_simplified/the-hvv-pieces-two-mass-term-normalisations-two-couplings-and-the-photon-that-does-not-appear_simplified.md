# __The $hVV$ Pieces: Two Mass-Term Normalisations, Two Couplings, and the Photon That Does Not Appear (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-hvv-pieces-two-mass-term-normalisations-two-couplings-and-the-photon-that-does-not-appear.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The list has two pieces in which the scalar multiplies a pair of vectors,

$$
\mathcal{L}_{hVV}=-\frac{\hat g^2 v}{2}\,h\,W_{+,\imath}W_{-,\imath}-\frac{(\hat g^2+\hat g_{\mathrm Y}^2)v}{4}\,h\,Z_{\imath} Z_{\imath},
$$

with coefficients $2M_W^2/v$ and $M_Z^2/v$, and no $hAA$ piece and no $h\gamma Z$ piece at tree level:

$$
\bigl[hW_{+}W_-\bigr]=\frac{2M_W^2}{v},\qquad \bigl[hZZ\bigr]=\frac{M_Z^2}{v},\qquad \frac{[hW_{+}W_-]}{[hZZ]}=\frac{2M_W^2}{M_Z^2}=2\cos^2\theta_W.
$$

This is the one place in the category where a normalisation convention creates an apparent physical discrepancy: writing the $ZZ$ term with the conventional $\tfrac12$ puts a factor of two into the coupling so both couplings read $2M_V^2/v$, while writing it without the $\tfrac12$ takes the factor out so the coefficients read $2$ and $1$.

**The block.** These two rows are part of $\mathcal L_0$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. The one line they come from

The scalar kinetic term in the unitary chart,

$$
-\sum_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)\supset-\frac{(v+h)^2}{8}\Bigl[\hat g^2(W_1^2+W_2^2)+(\hat gW_3-\hat g_{\mathrm Y}B)^2\Bigr],
$$

with the linear level of the square, writing $(v+h)^2=v^2+2vh+h^2$ and keeping the $2vh$ term,

$$
-\frac{vh}{4}\Bigl[2\hat g^2W_{+,\imath}W_{-,\imath}+(\hat g^2+\hat g_{\mathrm Y}^2)Z_{\imath} Z_{\imath}\Bigr],
$$

where $W_1^2+W_2^2=2W_+W_-$ and $(gW_3-g_{\mathrm Y}B)^2=(g^2+g_{\mathrm Y}^2)Z^2$ have been used.

Reading off the couplings: the charged piece is $-\frac{\hat g^2 v}{2}hW_{+}W_-$, so with the convention $\mathcal{L}\supset-g_{hWW}hW_{+}W_-$ the coupling is $g^2v/2$; the neutral piece is $-\frac{(\hat g^2+\hat g_{\mathrm Y}^2)v}{4}hZ^2$, so with $\mathcal{L}\supset-\frac12g_{hZZ}hZ^2$ the coupling is $\frac{(g^2+g_{\mathrm Y}^2)v}{2}$. Both are $2M_V^2/v$, with one line of arithmetic each:

$$
\frac{\hat g^2 v}{2}=2\,\frac{\hat g^2v^2}{4v}=\frac{2M_W^2}{v},\qquad \frac{(g^2+g_{\mathrm Y}^2)v}{2}=2\,\frac{(\hat g^2+\hat g_{\mathrm Y}^2)v^2}{4v}=\frac{2M_Z^2}{v}.
$$

### 2. The convention that creates the appearance of a discrepancy

For a real field the vertex from $\frac12c\,hZ_{\imath} Z_{\jmath}$ is $ic\,\delta_{\imath\jmath}$, and the vertex from $c'\,hZ_{\imath} Z_{\jmath}$ is $2ic'\delta_{\imath\jmath}$ — so the same Lagrangian term carries a coupling differing by a factor of two between the two conventions.

| Reading | $hW_{+}W_-$ | $hZZ$ |
|---|---|---|
| coefficient in $\mathcal{L}$ | $2M_W^2/v$ | $M_Z^2/v$ |
| coupling with $\tfrac12$ in $\mathcal{L}$ | $2M_W^2/v$ | $2M_Z^2/v$ |

The charged row has no $\tfrac12$ because $W_+$ and $W_-$ are distinct fields, so the two ways of writing it coincide; the neutral row has one because $Z$ is its own conjugate, so the $\tfrac12$ convention and the coefficient convention differ by two.

In units of $M^2/v$ the two coefficients are $2$ and $1$, and that factor of two is not a discrepancy but the statement that the charged pair contributes two real fields to the square and the $Z$ contributes one. The physical statement in either reading: the coefficients are $2M_W^2/v$ and $M_Z^2/v$, the $\tfrac12$-normalised couplings are twice each mass squared over $v$, and the two readings are the same Lagrangian.

### 3. Why the photon does not appear

The charge of the vacuum is zero: the combinations in the square are $W_1^2+W_2^2$ and $(gW_3-g_{\mathrm Y}B)^2$, while the photon is the orthogonal combination $A=\sin\theta_WW_3+\cos\theta_WB$, whose direction the mass matrix has as its null direction — a term $hA_{\imath} A_{\imath}$ would require the vacuum to carry charge, which it does not.

No $h\gamma Z$ either: the neutral mass matrix is rank one, the outer product of one vector with itself, and a rank-one matrix has no off-diagonal term between its eigenvector and its null direction, so the mixed piece is absent for the same reason the photon mass is. What this predicts: the $h\gamma\gamma$ and $h\gamma Z$ vertices exist at one loop and not at tree level — the tree-level zeros are pieces of the list, while the loop-induced vertices are not, because the list is the tree-level Lagrangian.

### 4. The ratio and the $\rho$ variable

$$
\frac{[hW_{+}W_-]}{[hZZ]}=\frac{2M_W^2}{M_Z^2}=2\cos^2\theta_W,\qquad \frac{g_{hWW}}{g_{hZZ}}=\frac{M_W^2}{M_Z^2}=\cos^2\theta_W.
$$

The first compares the coefficients in $\mathcal{L}$, the second the $\tfrac12$-normalised couplings: they differ by the factor of two of the neutral row, and each is $\rho\cos^2\theta_W$ with $\rho=1$ once the comparison is made at the same level.

The custodial relation appears twice because the ratio of the couplings is the ratio of the masses squared, and the ratio of the masses is the statement $\rho=1$ — the two statements are one, seen on the mass pieces and on the couplings. A scalar multiplet with a different isospin would change both ratios by the same factor, so measuring the two $hVV$ couplings is a second, independent measurement of $\rho$. The two rows are the seventh and eighth of the forty-seven, and $hVV$ has dimension $1+1+1=3$, the coefficient carrying the missing unit.

## Five-Sentence Summary

1. Two pieces, $hW_{+}W_-$ and $hZZ$, come from the linear level of $(v+h)^2$ in the scalar kinetic term, with coefficients $2M_W^2/v$ and $M_Z^2/v$.
2. The apparent factor-of-two discrepancy is a convention: with $\tfrac12$ in front of the $ZZ$ term both couplings read $2M_V^2/v$, and without it the coefficients read $2$ and $1$.
3. The factor of two is physical bookkeeping, the charged pair contributing two real fields to the square and the $Z$ contributing one.
4. The photon and the $h\gamma Z$ mixing are absent because the mass matrix is rank one and the photon lies along its null direction, so $h\gamma\gamma$ and $h\gamma Z$ exist only at one loop.
5. The coefficient ratio is $2\cos^2\theta_W$ and the coupling ratio is $\cos^2\theta_W$, which is $\rho=1$ seen twice — making the $hVV$ couplings a second, independent measurement of $\rho$.

## One-Sentence Version

Two $hVV$ pieces, with coefficients $M^2/v$ in the ratio two to one because the charged pair counts two real fields and the $Z$ one, and with the photon absent because it lies along the null direction of a rank-one mass matrix.

## What This Simplification Omits

- The summary, notation table, further reading, the five numbered checks, and the cross-references to the symmetry-breaking and custodial-symmetry articles.

Kept: the claim with both boxed displays; the two-readings remark; the standing; the scalar kinetic term with both combinations; the linear-level expansion with both substitutions; both coupling readings and both arithmetic identities; the $ic$ versus $2ic'$ vertex comparison; the full two-row readings table; the distinct-fields versus self-conjugate explanation; the units remark; the physical statement in either reading; the vacuum-charge argument; the rank-one argument for $h\gamma Z$; the loop-versus-tree statement; both ratios; the $\rho=1$ readings; the isospin-multiplet deviation; and the row numbering with the dimension count.
