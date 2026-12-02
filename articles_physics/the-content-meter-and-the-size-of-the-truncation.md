# __The Content Meter and the Size of the Truncation__

----> <a href="../articles_physics_simplified/the-content-meter-and-the-size-of-the-truncation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** $b_0$ is a meter of the content, and the meter has a resolution set by the term that was left out. Reading the primordial content three ways — a real Hermitian $\mathbf{15}\oplus\mathbf{1}$, a complex one, and one further label — gives $b_0=\frac{34}{3},\frac{32}{3},\frac{28}{3}$, and moving the content moves $1/g_4^{2}(M_P)$ from $5.904$ to $5.637$ to $5.104$. The two-loop term that is omitted is of relative size $\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}$, which at the matching coupling is $1.7$ to $7.4$ per cent. The step and the omission are therefore *comparable*, and the corpus's claim that a content change costs more than the truncation is true at one end of that bracket and false at the other.

**Why the article exists.** [The primordial coupling](the-primordial-coupling.html) says a scalar doubling is "some three times the two-per-cent two-loop estimate", and that comparison does two things at once: it uses an order-of-magnitude heuristic as if it were a computation, and it uses the smallest end of the bracket as if it were the whole. Both are fixable, and the fix is this article: the same comparison done with the bracket stated.

**The standing.** One-loop arithmetic on the content, plus an estimate of the two-loop size that is explicitly an estimate. The article's contribution is the bracket and the honest verdict.

## The Meter

**What $b_0$ reads.** $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$. Fix the group and the fermions and the whole content dependence sits in the single number $T_Sn_s=\sum_{\text{real scalars}}T(R_i)$. So $b_0$ is a one-number summary of the scalar sector — a meter, and like any meter it has a scale and a resolution.

**The three readings.**

| content | $T_Sn_s$ | $b_0$ | $1/g_4^{2}(M_P)$ | $g_4^{2}(M_P)$ |
| --- | --- | --- | --- | --- |
| real Hermitian $\mathbf{15}\oplus\mathbf{1}$ | $4$ | $\frac{34}{3}=11.333$ | $5.904$ | $0.169$ |
| complex $\mathbf{15}\oplus\mathbf{1}$ | $8$ | $\frac{32}{3}=10.667$ | $5.637$ | $0.177$ |
| further label, or dimension used as index | $16$ | $\frac{28}{3}=9.333$ | $5.104$ | $0.196$ |

Each row is the same computation with $T_Sn_s$ changed: $1/g^{2}(M_P)=1.370+\frac{b_0}{8\pi^{2}}\times31.59$.

**The step per doubling.** A doubling adds $4$ to $T_Sn_s$ and subtracts $\frac16\times4=\frac23$ from $b_0$; in the slope that is $\frac{2/3}{8\pi^{2}}=0.00844$, and over the $31.59$ e-folds of the line it is $0.267$ in $1/g^{2}$. Relative to $5.904$ that is $4.5$ per cent of $1/g^{2}$, and $4.7$ per cent of $g_4^{2}(M_P)$ — the difference between the two denominators being which end of the step is quoted.

**The failure signature.** $T_Sn_s=16$ giving $\frac{28}{3}$ is what *any* content with sixteen real-scalar index units gives, whether the sixteen comes from a further label, from a complex matrix counted twice over, or from the adjoint dimension $15$ used where the index $4$ belongs. The number cannot tell those apart. Only the derivation can, which is why [the scalar-loop articles](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) exist and why the meter is a diagnostic and not a derivation.

## The Truncation

**The two-loop ratio, as a formula.** Carrying the next term, $\mu\,dg/d\mu=-\frac{b_0g^{3}}{16\pi^{2}}-\frac{b_1g^{5}}{(16\pi^{2})^{2}}$, gives for the slope of the reciprocal

$$
\frac{d(g^{-2})}{d\ln\mu}=\frac{b_0}{8\pi^{2}}\left(1+\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}\right),
$$

so the relative correction to everything the one-loop line predicts is

$$
\frac{b_1}{b_0}\cdot\frac{g^{2}}{16\pi^{2}} .
$$

**Its size at the matching scale.** $g_4^{2}/16\pi^{2}=0.730/157.91=0.00462$, so the bracket is

$$
0.00462\frac{b_1}{b_0}=
\begin{cases}
7.4\% & b_1/b_0=16 \ \text{(pure gauge)}\\
1.7\% & b_1/b_0=3.7 \ \text{(QCD-like)}
\end{cases}
$$

The coefficient $b_1$ has not been computed for this content, so the ratio $b_1/b_0$ is bounded by the two familiar cases and not computed. That is the honest statement, and [the second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) says the same thing in its own terms.

**The verdict, compared.** The content's step is $4.5$ per cent of $1/g^{2}$; the truncation is $1.7$ to $7.4$ per cent. So

- at the QCD-like end the step is about two and a half times the truncation, and the corpus's "three times" is the right order;
- at the pure-gauge end the step is smaller than the truncation, and a statement that the content matters more than the omitted term is false.

**What that means for the corpus's sentence.** "Each doubling is some three times the two-loop estimate" should read: *each doubling is between a half and two and a half times the truncation, depending on $b_1/b_0$; the content and the truncation are not separated by a large factor, and neither can be neglected relative to the other.* That is a weaker claim and a true one.

**An independent handle on the same size.** Varying $\mu_0$ by a factor of two changes $1/g^{2}(M_P)$ by $\frac{b_0}{8\pi^{2}}\ln2=0.0995$, which is $1.7$ per cent — the same order as the low end of the bracket, from a computation that needs no $b_1$ at all. Two independent estimates of the same omission agreeing at $1.7$ per cent is the most that can be said without computing $b_1$.

## Why the Truncation Is Smallest Where the Extrapolation Is Longest

**Two small parameters in opposition.** The one-loop shift grows with $\ln(\mu/\mu_0)$; the two-loop correction's relative size grows with $g^{2}(\mu)$, which falls. Their product is largest where the coupling is largest — at the *start* of the line, not the end:

$$
\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}\bigg|_{M_X}=0.0046\frac{b_1}{b_0},
\qquad
\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}\bigg|_{M_P}=0.0011\frac{b_1}{b_0},
$$

a factor of four smaller at the Planck scale. So the corpus's longest extrapolation is its best-controlled one in the coupling, and the least trustworthy scale is the boundary. That is counterintuitive and worth stating, because it inverts the usual reason to distrust extrapolations: here the logarithm is exact and the coupling improves.

## What Would Make the Meter Sharp

**A second measurement.** One more $g^{2}$ at another scale turns the line into a two-point determination and tests $b_0$ rather than assuming it. [The running article](one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.html) notes that this is the only measurement that would discriminate the three rows of the table at all.

**A computed $b_1$.** The bracket collapses to a number: the two-loop coefficient for this content, which is a finite computation with the same machinery as $b_0$ and is not done anywhere in the corpus.

**A lattice determination.** A nonperturbative $g_4$ at a scale inside the phase would need no matching at all, and would remove the import's one-per-cent error from the ledger.

**None of these is done here.** The article is about the size of the gap between what the coefficient says and what the corpus's sentences claim it says.

## Checks

1. **The three $b_0$ values.** $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}$; the scalar term $-\frac23$ becomes $-\frac43$ at $T_Sn_s=8$ and $-\frac83$ at $16$, giving $\frac{32}{3}$ and $\frac{28}{3}$ ✓.
2. **The endpoints.** $1.370+0.14354\times31.59=5.904$; $1.370+0.13509\times31.59=5.637$; $1.370+0.11821\times31.59=5.104$ ✓.
3. **The step.** $\frac{2/3}{8\pi^{2}}=0.008440$; $\times31.59=0.267$; $/5.904=4.5\%$ ✓.
4. **The two-loop parameter.** $g_4^{2}/16\pi^{2}=0.00462$ ✓.
5. **The bracket.** $0.00462\times16=7.4\%$; $\times3.7=1.7\%$ ✓.
6. **The $\mu$-variation.** $0.14354\times\ln2=0.0995$; $/5.904=1.7\%$ ✓.
7. **The factor four.** $0.0046/0.0011=4.2$ ✓.
8. **The signature.** $\frac{28}{3}=9.333$ regardless of which of the three routes produced $T_Sn_s=16$ ✓.

## Summary

$b_0$ reads the scalar content: $\frac{34}{3}$, $\frac{32}{3}$, $\frac{28}{3}$ for $T_Sn_s=4,8,16$, each doubling worth $0.267$ in $1/g_4^{2}(M_P)$, which is $4.5$ per cent. The omitted two-loop term is $\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}$, which at the matching coupling is $1.7$ to $7.4$ per cent.

The two are comparable, so the meter is a diagnostic with a resolution about the size of the step it is trying to resolve; the corpus's "three times" is the upper end of the bracket and not the whole of it. The truncation is smallest where the coupling is smallest, so the longest extrapolation is the best controlled in $g^{2}$ and the boundary is the worst. Sharpening the meter needs a second scale, a computed $b_1$, or a lattice — none of which the corpus has.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $T_Sn_s$ | $\sum_{\text{real scalars}}T(R_i)$; $4$ for the Hermitian $\mathbf{15}\oplus\mathbf{1}$ |
| $0.267$ | the change in $1/g^{2}(M_P)$ per scalar doubling |
| $\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}$ | the relative size of the two-loop omission |
| $0.00462$ | $g_4^{2}/16\pi^{2}$ at the matching scale |

## Further Reading

- [The Primordial Coupling](the-primordial-coupling.html). The evaluation whose truncation this measures.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). How $T_Sn_s$ is fixed from the content, one real scalar at a time.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). $b_1$'s status, and the missing primordial value.
- [One Number, One Line](one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.html). The import's error, for comparison with the content's.
- [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html). Why $16\pi^{2}$ is the loop factor.

## A Remark on $\beta$ and $\alpha$

The two-loop equation above is written term by term, $\mu\,dg/d\mu=-\frac{b_0g^{3}}{16\pi^{2}}-\frac{b_1g^{5}}{(16\pi^{2})^{2}}$, and never as a $\beta$: the article's subject is the *size* of the second term relative to the first, and writing them out keeps that ratio visible. The name for their sum, where the literature uses one, is the beta function.

In the variable $\alpha=g^{2}/4\pi$ the three endpoints are $1/\alpha_4(M_P)=74.19,\ 70.84,\ 64.13$, i.e. $\alpha_4=0.0135,\ 0.0141,\ 0.0156$, and the step per doubling is $3.35$ in $1/\alpha$, which is the $4.5$ per cent above. The two-loop ratio becomes $\frac{b_1}{4\pi b_0}\alpha$, numerically identical. The content's step and the truncation are comparable in either variable, which is what one expects of a ratio.
