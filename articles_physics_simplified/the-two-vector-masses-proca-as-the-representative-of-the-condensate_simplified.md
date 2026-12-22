# __The Two Vector Masses: Proca as the Representative of the Condensate (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-two-vector-masses-proca-as-the-representative-of-the-condensate.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two pieces of the list give the vector fields their masses,

$$
\mathcal{L}_{\mathrm{mass},V}=-M_W^2W_{+,\imath}W_{-,\imath}-\tfrac12M_Z^2Z_{\imath} Z_{\imath},
$$

and they are the only rows of the forty-nine with no counterpart in the invariant enumeration of the unbroken theory — not added terms, but what the scalar kinetic piece becomes when the scalar sits at its minimum, written in the gauge in which the Goldstones are zero.

$$
M_W=\tfrac12\hat g\,v,\qquad M_Z=\tfrac12\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v=\frac{M_W}{\cos\theta_W}.
$$

The qualification matters: the corpus argues that a mass term for a connection is never an invariant term, and that argument is correct and not contradicted here — what changes is the representative, since the same theory written around the vacuum has a mass term in it, and the term is the residue of a piece that is invariant.

**The block.** These two rows are the constant level of $\mathcal L_0$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html); they lie outside its table of forty-seven and are its rows $48$ and $49$.

## The Load-Bearing Ideas

### 1. The two pieces, and the factor of two

| Field | Piece | Coefficient | Why that normalisation |
|---|---|---|---|
| charged pair | $-M_W^2W_{+,\imath}W_{-,\imath}$ | one | $W_+W_-$ is the modulus squared of one complex field |
| neutral | $-\tfrac12M_Z^2Z_{\imath} Z_{\imath}$ | $\tfrac12$ | $Z_{\imath} Z_{\imath}$ is the square of one real field |

The same factor of two appears in the kinetic pieces and in the propagators, with the kinetic pieces carrying $\tfrac12$ against $-\tfrac14$. The photon and the gluon have no such row because their masses are zero: $M_\gamma^2A_{\imath} A_{\imath}$ would break the $\mathrm{U}(1)_{\mathrm{em}}$ the photon gauges, and $M_g^2G_{a,\imath}G_{a,\imath}$ would break colour — the two zeros are the statement that the vacuum is neutral under both groups.

### 2. The obstruction and its resolution

The obstruction in one line: under a gauge transformation the connection shifts by a derivative, $\delta A_{\imath}=\partial_{\imath}\alpha$, so $\delta(A_{\imath} A_{\imath})=2A_{\imath}\partial_{\imath}\alpha$ summed with the weight, which is not zero and is not a total derivative unless $\partial\cdot A=0$ — a mass term therefore cannot be invariant.

The resolution in one line: the mass term is not in the invariant Lagrangian; it is in the expansion of $-\sum_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)$ about $H=(0,(v+h)/\sqrt2)$, and the field that would have made it non-invariant — the Goldstone — has been removed by the gauge choice. The two statements are one statement: in a general gauge the mass term is accompanied by the mixing term $M_W\partial_{\imath} G_+W_{-,\imath}$ and by the Goldstone's own kinetic term, and the combination is invariant; in unitary gauge the mixing term and the Goldstone are gone and the mass term stands alone, which is why it looks like a Proca term added by hand.

What a reader should not conclude: that these two rows are exceptions to the audit of the complete Lagrangian density — the audit is of the unbroken expression, where they do not appear; the broken expression has them because it is a different basis for the same function.

### 3. The Proca equation and the constraint

Varying $W_{+,\imath}$ in the two pieces plus its kinetic piece gives

$$
\partial_{\jmath} W_{+,\jmath\imath}+M_W^2W_{+,\imath}=0,
$$

and taking the divergence gives $M_W^2\partial_{\imath} W_{+,\imath}=0$, so $\partial\cdot W_+=0$: the constraint is what reduces four components to three. A massless vector has two transverse polarisations, and the constraint removes the longitudinal one when $M=0$ and permits it when $M\neq0$ — the permitted one is the Goldstone mode, and the count $2\to3$ is the count of the eaten scalar.

The equation has no gauge invariance left: the Proca equation is not invariant under $W_{\imath}\mapsto W_{\imath}+\partial_{\imath}\alpha$, because the mass term breaks it — and that is not a defect of the broken description but the statement that the gauge symmetry is realised non-linearly, with the Goldstone absorbed.

### 4. The masses are one number and one angle

Two masses from three constants, since

$$
\frac{M_W^2}{M_Z^2}=\frac{\hat g^2}{\hat g^2+\hat g_{\mathrm Y}^2}=\cos^2\theta_W,
$$

with $M_W=\tfrac12\hat g\,v$ and $M_Z=\tfrac12\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v$ — the ratio is the content: the two masses are not independent, one vacuum value $v$ and one angle $\theta_W$ fix both, and the ratio is $1$ in the variable $\rho=M_W^2/(M_Z^2\cos^2\theta_W)$, the tree-level custodial relation.

What the framework does not supply is any of $g$, $v$ or $\theta_W$: the three are imported, and the two masses are three constants in two combinations. The dimensions check as they should — $M_W^2W_+W_-$ has dimension four, $2+1+1$ — and the two rows are numbered 48 and 49 in the display, the only two outside the forty-seven.

## Five-Sentence Summary

1. Two rows give the vector masses, and they are the only rows of the forty-nine with no invariant counterpart above them.
2. They are not added by hand: they are the expansion of the scalar kinetic piece about the vacuum in the gauge where the Goldstones vanish, which is why a mass term that cannot be invariant can nevertheless stand alone in the broken description.
3. The factor of two is the difference between the modulus squared of a complex field and the square of a real one, and the photon's and gluon's zero masses are the statement that the vacuum is neutral under both groups.
4. The Proca equation implies $\partial\cdot W=0$ for $M\neq0$, reducing four components to three, the third being the eaten Goldstone, so $2\to3$.
5. The two masses are one vacuum value and one angle in two combinations, with $M_W^2/M_Z^2=\cos^2\theta_W$ and $\rho=1$, and the framework supplies none of the three constants.

## One-Sentence Version

The two vector masses are what the scalar kinetic term becomes at the minimum in unitary gauge, so a mass term that no invariant enumeration could contain stands as the residue of one — with $M_W=\tfrac12\hat g\,v$, $M_Z=M_W/\cos\theta_W$ and $\rho=1$.

## What This Simplification Omits

- The summary, notation table, further reading, the six numbered checks, and the cross-references to the obstruction, $W$–$Z$, symmetry-breaking, $hVV$, custodial-symmetry and full-Lagrangian articles.

Kept: the claim with both boxed displays; the only-two-rows status; the standing; the two-line obstruction argument with the derivative shift and the $\partial\cdot A=0$ caveat; the resolution with the expansion point and the removed Goldstone; the general-gauge combination with the $M_W\partial_{\imath} G_+W_{-,\imath}$ mixing term; the not-an-exception caution; the Proca variation and its divergence constraint; the $2\to3$ count with the eaten scalar; the non-linear-realisation reading; the ratio computation with $\cos^2\theta_W$ and $\rho$; the no-supplied-constants statement; the dimension count; the factor-of-two origin; and the photon and gluon zeros.
