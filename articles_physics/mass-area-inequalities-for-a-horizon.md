# __Mass–Area Inequalities for a Horizon__

----> <a href="../articles_physics_simplified/mass-area-inequalities-for-a-horizon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*Black-Hole Thermodynamics in Biquaternionic Form* states that the entropy of a horizon is its area and that the first law and the Smarr relation hold; its *Open Questions* record the mass–area comparison as a gap. The present article writes the comparison: the vocabulary (initial data set, ADM mass, apparent horizon, outermost minimal surface, enclosing surface) and the standard inequalities, with the hypotheses and the equality cases. The geometric analysis is the corpus's *Mean-Curvature Flow and the Mass–Area Inequality* and *Minimal Surfaces*; the horizon ledger is *Horizons Without a Global Structure*. No inequality is proved here.

## The Vocabulary

An **initial data set** for the Einstein equations is a triple $(M,g,K)$: a Riemannian three-manifold, a metric $g$ and a symmetric second fundamental form $K$, satisfying the constraint equations. The data set is **asymptotically flat** when, outside a compact set, $g$ approaches the Euclidean metric up to a decay
$$
g_{ij}=\delta_{ij}+O(r^{-1}),\qquad \partial g_{ij}=O(r^{-2}),
$$
and the ADM mass is the limit
$$
m_{\mathrm{ADM}}=\frac{1}{16\pi}\lim_{r\to\infty}\int_{S_r}\bigl(g_{ij,i}-g_{ii,j}\bigr)n^j\,dA .
$$
A surface $\Sigma$ is an **apparent horizon** when the outgoing null expansion vanishes on it; the outermost minimal surface $\Sigma_0$ is the outermost minimal surface of the initial data set. The horizon ledger of *Horizons Without a Global Structure* records the area as the integral of the frame field over the surface and the event horizon as out of reach of the local objects; the minimal surface is the object on the initial-data side.

## The Riemannian Inequality

When $K=0$, the Riemannian Penrose inequality states
$$
m_{\mathrm{ADM}}\ge\sqrt{\frac{|\Sigma_0|}{16\pi}},
$$
for an asymptotically flat three-dimensional initial data set with nonnegative scalar curvature and outermost minimal surface $\Sigma_0$; equality holds if and only if the data set is the Schwarzschild slice outside $\Sigma_0$ (Huisken–Ilmanen; Bray; standard literature, cited). The proof is the inverse-mean-curvature-flow and conformal-flow argument of *Mean-Curvature Flow and the Mass–Area Inequality*. The charged and rotating cases are not the Riemannian inequality; they are the spacetime versions.

## The Spacetime Version

For a general initial data set with $K\ne0$, the **spacetime Penrose inequality** compares the mass of the data set with the area of a **trapped surface** $\Sigma$: a two-surface on which every outgoing null normal and every ingoing null normal has non-positive expansion (standard literature, cited for the definition). The inequality is
$$
m_{\mathrm{ADM}}\ge\sqrt{\frac{|\Sigma|}{16\pi}}
$$
for the trapped surface of a spacetime satisfying the dominant energy condition; the inequality is not a theorem of the general three-dimensional initial-data theory, and the standard literature states it as a conjecture with a long list of exceptions and local versions (cited). The article states it as a question.

## The Charged Version

For the charged case, the comparison includes the charge $Q$ of the surface:
$$
m_{\mathrm{ADM}}\ge\frac12\sqrt{\frac{|\Sigma|}{4\pi}}\Bigl(\sqrt{\frac{|\Sigma|}{4\pi}}+\frac{Q^2}{\sqrt{|\Sigma|/(4\pi)}}\Bigr)
$$
in the Reissner–Nordström case, and the charged inequality is the statement that the same comparison holds for general charged initial data (standard literature, cited). The equality case is the Reissner–Nordström slice; the body of the theorem and its hypotheses are the standard literature's, not quoted in full here.

## Asymptotically Hyperbolic and Cosmological Versions

The **asymptotically hyperbolic** version has a different mass (the hyperbolic ADM mass) and a different area term, because the reference geometry is hyperbolic space; the **cosmological-constant** version has a positive $\Lambda$ term in the inequality. Both are questions in this corpus: the standard literature contains results and partial versions (cited), and the article states the questions and does not claim the inequalities.

## The Local Version

The **local** (small-perturbation) version asks for the inequality for a surface close to a round sphere in a Schwarzschild slice, in terms of the perturbation. It is the version in which the analytic estimates are weakest and the hypotheses are fewest; the standard literature has a linearised statement (cited). The article records it as a question.

## Summary

The mass–area comparison is: the ADM mass of an asymptotically flat initial data set is at least the horizon area scale $\sqrt{|\Sigma_0|/16\pi}$. The Riemannian inequality with equality iff Schwarzschild is a theorem (Huisken–Ilmanen, Bray). The charged, spacetime, asymptotically hyperbolic, cosmological and local versions are stated as questions or are the standard literature's, with the hypotheses named.

## Summary of Notation

| symbol | meaning |
|---|---|
| $(M,g,K)$ | initial data set |
| $m_{\mathrm{ADM}}$ | ADM mass |
| $\Sigma_0$ | outermost minimal surface |
| $\Sigma$ | trapped surface |
| $Q$ | charge of the surface |

## Further Reading

- Gerhard Huisken and Tom Ilmanen, *The Inverse Mean Curvature Flow and the Riemannian Penrose Inequality*, and Hubert Bray, *Proof of the Riemannian Penrose Inequality Using the Positive Mass Theorem*, for the Riemannian case.
- Pieter Blue and the Penrose-inequality literature, and the reviews of the Riemannian Penrose inequality, for the spacetime statement.
- Robert M. Wald, *General Relativity* (Chicago, 1984), for the initial-data vocabulary and the ADM mass.
