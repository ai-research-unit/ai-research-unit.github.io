# __The Census Rule Above $M_{\mathrm{VR}}$: Four Conditions, Two Counting Conventions and the Eighteen Candidates (simplified)__

----> <a href="../articles_physics/the-census-rule-above-m-c-four-conditions-two-counting-conventions-and-the-eighteen-candidates.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Nineteen candidates become eighteen admissible because of one condition — a structure must not be a total derivative — and the structure that condition removes here is $\theta_4$, whose removal is not a judgement about importance but the statement that a total derivative integrates to a surface term:

$$
19\ \xrightarrow{\ \text{not a total derivative}\ }\ 18 .
$$

## The Load-Bearing Ideas

### 1. The four conditions, and the fourth is the one that works

A structure is admissible when all four hold: it is a Lorentz scalar; it is invariant under the local $\mathrm{SU}(4)$; it has dimension four or below; and it is not a total derivative. The first condition excludes anything carrying a free vector or spinor index, and $A_{\imath}$ alone fails it and fails invariance as well; the third excludes higher-dimension operators such as $F^3$ and the Pauli term; and the fourth excludes surface terms and with them $\theta_4$. The fourth condition is the one that does work here: the first three are shared with every effective field theory, and the fourth is what makes the census a list of operators rather than a list of integrands, applied identically above and below $M_{\mathrm{VR}}$.

Dimension four or below is a counting fact: a derivative has dimension one, a vector field one, a scalar one, a fermion $\tfrac32$, and with $d\le4$ the field count is bounded, so the candidate set is finite. Locality is the hidden fourth-and-a-half: the density depends on the fields and finitely many derivatives, which is what stops an infinite tower of $\partial^n$ terms from qualifying.

### 2. The two counting conventions, and where counts go wrong

Two conventions sit on top of the four conditions and neither is a condition. The hermitian conjugate counts once: $\mathcal{O}^{\dagger}$ is not a second structure but the same structure's conjugate, and the pair is written as one row with $+\text{h.c.}$ A structure counts once per field it can be built on, and the coefficient is not looked at — a row exists because the group admits it, and whether its coefficient is zero is a second question answered in a different column, which is why the census can print six zeros as rows and still count what exists.

These two conventions are where most miscounts happen: a count that double-counted conjugates would report thirty-eight, and a count that dropped zero-coefficient rows would report eleven and call it the group's number — the error the census's ladder is designed to expose.

### 3. The eighteen, by class, and the potential is eleven of the nineteen

| class | count | rows |
|---|---|---|
| curvature square | $1$ | $1$ |
| total derivative | $1$ | $\theta_4$ |
| fermion kinetic | $1$ | $2$ |
| fermion mass | $1$ | $12$ |
| scalar kinetic | $2$ | $3$, and $(\partial\operatorname{tr}\Xi)^2$ |
| scalar potential | $11$ | $4$–$9$, $13$–$17$ |
| Yukawa | $2$ | $10$, $11$ |
| total | $\mathbf{19}$ | |

The class sum is $1+1+1+1+2+11+2=19$, and the potential's eleven is the whole story of the count: a doublet's potential has two monomials at degree four or below and a Hermitian $4\times4$ has eleven, by the partition count $1,2,3,5$ for degrees $1,2,3,4$. And there are two kinetic terms for one scalar, of which only one survives normalisation: both are invariant, both dimension four, neither a total derivative, so both are admissible and the second is removed at the next rung — the rule admits it, the normalisation declines it, and the two are related by one field redefinition.

### 4. The one removal: $\theta_4$ is admissible by three conditions and excluded by the fourth

$$
\mathcal{L}_{\theta}=\theta_4\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}=\theta_4\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}K_{\imath},
$$

$$
K_{\imath}=2\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}\bigl(A_{\jmath}\partial_{\kappa}A_{\lambda}-\tfrac{2i}{3}g_4A_{\jmath}A_{\kappa}A_{\lambda}\bigr).
$$

It is a Lorentz scalar, it is invariant, and it is dimension four — and it is a total derivative, so it integrates to a surface term, and a surface term is a boundary condition and not a coupling. The broken phase does exactly the same with $\theta_{\mathrm{QCD}}$: there the parameter is "present as a parameter and absent as a row", and $\theta_4$ is that object above $M_{\mathrm{VR}}$, the phrase transferring unchanged. So the parameter stays and the row goes: $\theta_4$ is one of the parameters and none of the rows.

### 5. Why the rule is not modified here

One could add a fifth condition — "not a topological term" — or subtract the fourth — "total derivatives allowed". Both would produce a different census, and neither would be this one. The rule is stated once and applied twice: above $M_{\mathrm{VR}}$ and below it the same four conditions run on different content, and the difference in the answer comes from the content and not from the rule — which is what makes the two censuses comparable, a rule that changed with the phase making them incomparable. Its provenance is the broken phase's, and the article says so rather than deriving it again.

## Five-Sentence Summary

1. Four conditions define admissibility — Lorentz scalar, local $\mathrm{SU}(4)$ invariant, dimension four or below, not a total derivative — and the fourth is the one that moves the count here.
2. Dimension and locality together bound the candidate set, so the list is finite rather than an infinite tower of derivative terms.
3. Two conventions sit on top and are not conditions: conjugates count once and rows exist whatever their coefficient, and miscounting either gives thirty-eight or eleven instead of nineteen.
4. The nineteen split as $1+1+1+1+2+11+2$, with the potential's eleven monomials being the whole story and the second scalar kinetic term admitted by the rule but removed by normalisation.
5. $\theta_4$ passes the first three conditions and fails the fourth because it integrates to a surface term, exactly as $\theta_{\mathrm{QCD}}$ is present as a parameter and absent as a row below $M_{\mathrm{VR}}$.

## One-Sentence Version

One condition — no total derivative — turns nineteen candidates into eighteen by removing $\theta_4$, and the rule is the broken phase's applied unchanged to smaller content.

## What This Simplification Omits

- The checks list of seven items, the summary, and the notation table and further reading.

Kept: all four conditions with their examples; the dimension and locality bounds; both counting conventions with the thirty-eight and eleven miscounts; the class table with the sum; the eleven-monomial explanation; the two kinetic terms and their normalisation; the $\theta_4$ display with $K_{\imath}$; the $\theta_{\mathrm{QCD}}$ parallel; and the argument against modifying the rule.
