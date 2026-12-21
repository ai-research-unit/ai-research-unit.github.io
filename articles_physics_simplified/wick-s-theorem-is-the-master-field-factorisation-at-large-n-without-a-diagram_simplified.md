# __Wick's Theorem Is the Master Field: Factorisation at Large $N$ Without a Diagram__ (simplified)

----> <a href="../articles_physics/wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a Gaussian measure the colour-singlet four-point function factorises at **finite** $N_c$, not merely at leading order: factorisation is Wick's theorem applied to $N_c$ independent copies, not a resummation of planar diagrams. The $1/N$ series terminates at its first term and $F=N_cF_1$ exactly.

$$
\boxed{\;\langle\phi_1\phi_2\phi_3\phi_4\rangle
=\langle\phi_1\phi_2\rangle\langle\phi_3\phi_4\rangle
+\langle\phi_1\phi_3\rangle\langle\phi_2\phi_4\rangle
+\langle\phi_1\phi_4\rangle\langle\phi_2\phi_3\rangle
\quad\text{exactly}.\;}
$$

## The Load-Bearing Ideas

### 1. The measure is the theorem

$$
Z[J]=\exp\left(\tfrac12 J\,G\,J\right),
$$

so every correlator is a derivative of a Gaussian. All connected correlators above the second vanish identically: the fourth cumulant is zero. That is Wick's theorem, and it is a property of the measure, not of a limit.

### 2. Three pairings, no correction

Four points have three pairings, so the four-point function has three terms and no more. The $1/N$ series' second term would need a colour loop joining the factors, and a colour loop needs a vertex. There is none.

### 3. The free energy is exact

$$
F=N_cF_1,\qquad F_1=\tfrac12\mathrm{Tr}\ln G^{-1}.
$$

At $N_c=3$ the total is three times the one-colour value, exactly. QCD's corresponding statement holds only as $N\to\infty$.

### 4. The informational reading

A colour singlet restricted to colour is maximally mixed, so

$$
S_{\mathrm{colour}}=\ln N_c=\ln3=1.0986 .
$$

The entropy is additive across the factors for the same reason the correlator factorises: nothing couples them. A non-planar diagram would add a correlation of weight $1/N^{2}=0.111$; here the coefficient is zero.

### 5. The master field is the measure

In QCD the master field is the $N\to\infty$ saddle: one configuration reproducing all singlet correlators. Here the master field is the Gaussian's mean and covariance — one configuration, exactly, at every $N$. The object usually reserved for the limit is available at finite $N$.

### 6. The corner's smallest role

The identity holds at every $N_c$. The corner supplies the *name* — "large-$N$ factorisation" — and not the result. That is a different relation between corner and result from every other article in the series, and it is why this one is the element-to-fluid article.

### 7. The series has two terms, and the second one is known

With $\mathcal O=\sum_i\bar q_iq_i$ and $\langle\bar q_iq_j\rangle=\delta_{ij}G$,

$$
\langle\mathcal O\mathcal O\rangle=N_c^{2}G^{2}\mp N_cG^{2}
=N_c^{2}G^{2}\left(1\mp\frac{1}{N_c}\right).
$$

The first term is disconnected and the second connected, so the connected piece is $O(N_c)$ and the relative size is
$1/N_c=0.333$. Factorisation is asymptotic in the free theory too, with a coefficient that is exactly known.

What differs from QCD is the length of the series: here it stops at the second term, because a Gaussian has no
vertices to build a third. The free energy is separately exact, $F=N_cF_1$, with no correction at all.

## What the Article Does Not Claim

- It does not claim QCD's factorisation is exact; there it is asymptotic.
- It does not claim the master field is trivial in QCD; it is trivial here because the measure is Gaussian.
- It does not claim $1/N$ is meaningless; it is the entropy's parameter, $\ln N_c$.
- It does not claim the identity needs the corner; the corner only names it.

## Five-Sentence Summary

1. A Gaussian measure has no connected correlators above the second, which is Wick's theorem.
2. So the colour-singlet four-point function factorises into three pairings at finite $N_c$.
3. The $1/N$ series therefore terminates at its first term, and $F=N_cF_1$ exactly.
4. The colour entropy is $\ln N_c$, additive for the same reason.
5. What QCD reaches only asymptotically, the free layer has as an identity.

## One-Sentence Version

Because the free measure is Gaussian, colour-singlet correlators factorise exactly at finite $N_c$ by Wick's theorem, so the large-$N$ factorisation QCD approaches asymptotically is here an identity with a terminating series.

## What This Simplification Omits

- The conventions preamble, the generating-functional derivation, the fluid-hierarchy reading, the particular cases at $N=1$ and $N\to\infty$, the origin section, the six checks, the notation table and the further reading.

Kept: the Gaussian measure; the three pairings; the exact free energy; the colour entropy; the master field's identity; the corner's minimal role.
