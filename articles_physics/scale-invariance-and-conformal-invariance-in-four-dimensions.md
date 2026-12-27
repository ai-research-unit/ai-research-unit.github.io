# __Scale and Conformal Invariance in Four Dimensions__

----> <a href="../articles_physics_simplified/scale-invariance-and-conformal-invariance-in-four-dimensions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Dilations rescale the coordinates by a constant; conformal transformations rescale by a position-dependent factor. In dimensions $d\ge3$ every conformal transformation is a dilation times a finite sequence of translations, rotations and special conformal transformations (Liouville); in $d=2$ the conformal group is infinite-dimensional. A dilation is conformal in every dimension, so conformal invariance implies scale invariance; the converse is the question. The corpus's *The Conformal Group in Biquaternionic Form*, *The Conformal Anomaly in Biquaternionic Form* and *Conformal Invariance and the Massless Limit in Biquaternionic Form* fix the symmetry group and its anomaly; this article writes the implication and its status in four dimensions.

## The Two Invariances

The **dilation** sends $x^\mu\mapsto\lambda x^\mu$ and a field of scaling dimension $\Delta$ to $\lambda^{-\Delta}\phi(\lambda^{-1}x)$. A theory is **scale invariant** when its action or equations are invariant under the dilation. A **special conformal transformation** is
$$
x^\mu\mapsto\frac{x^\mu+a^\mu x^2}{1+2a\cdot x+a^2x^2},
$$
which is an inversion, a translation and an inversion; it is the generator $K^\mu$ of the conformal algebra. A theory is **conformal invariant** when it is invariant under dilations and special conformal transformations (and translations and rotations). The two algebras are the conformal group of *The Conformal Group in Biquaternionic Form*; the special conformal generators $K^\mu$ are the ones that the dilation alone lacks.

## The Implication and Its Status

**Conformal invariance implies scale invariance** in every dimension; this is a statement about the algebras. **Scale invariance implies conformal invariance** is proved in two dimensions under assumptions (Zamolodchikov; standard literature, cited) and in higher dimensions under a set of hypotheses: unitarity, a discrete spectrum, a local stress tensor, and the absence of a dimension-two symmetric traceless operator (Polchinski's conditions; standard literature, cited). In four dimensions the implication in general — for a unitary local quantum field theory with a stress tensor, without the extra conditions — is open (question).

The standard obstruction is a dimension-two vector operator $V_\mu$: the trace of a virial current contributes a total derivative to the trace of the stress tensor, and the theory can be scale invariant without the stress tensor being traceless. Whether such a current must exist or must vanish in four dimensions is the question.

## Conditions in Four Dimensions

In four dimensions the hypotheses under which the implication is known are: the theory is unitary; the spectrum is discrete (a gap); there is a local stress-energy tensor; and the theory's operator spectrum has no dimension-two symmetric traceless operator that could carry the obstruction. Each is a condition of the standard theorem (cited); the article names them and does not weaken them.

## The Stress-Tensor Improvement

The **improvement** of the stress tensor is the addition of a local term to make the tensor traceless on shell. In the conformal case the improvement exists: the trace of the stress tensor vanishes when the virial current vanishes. The standard relation is
$$
T^\mu_{\ \mu}\propto \partial_\mu V^\mu ,
$$
so the trace is a total derivative of the virial current; the improvement removes it when the current is itself a derivative. The corpus's *The Conformal Anomaly in Biquaternionic Form* writes the trace of the stress tensor with the anomaly term; the four-dimensional trace is the anomaly plus this total derivative. The relation is the standard one (cited).

## The Corpus's Position on the Imported Quantization

The corpus's conformal articles are written in the biquaternion algebra and its massless limit; they import the standard quantisation of the conformal group and the trace anomaly. The question of the implication is imported as a question: the corpus does not prove scale-to-conformal in four dimensions, and it does not claim a counterexample. The position is recorded here as an open question with the standard hypotheses named.

## Summary

Conformal invariance implies scale invariance; scale invariance implies conformal invariance in two dimensions under standard assumptions and in four dimensions only under Polchinski's conditions. The obstruction is a dimension-two vector operator (the virial current); the stress-tensor trace is a total derivative plus the anomaly. The general four-dimensional implication is open.

## Summary of Notation

| symbol | meaning |
|---|---|
| $x^\mu$ | spacetime coordinate |
| $\lambda$ | dilation factor |
| $K^\mu$, $V_\mu$ | special conformal generator, virial current |
| $T^\mu_{\ \mu}$ | trace of the stress-energy tensor |
| $\Delta$ | scaling dimension |

## Further Reading

- Joseph Polchinski, *Scale and Conformal Invariance in Quantum Field Theory*, Nuclear Physics B (1988), for the conditions of the implication.
- Alexander Zamolodchikov, *Irreversibility of the Flux of the Renormalization Group in a 2D Field Theory* (1986), for the two-dimensional case.
- Yu Nakayama, *Scale Invariance vs Conformal Invariance* (Springer Briefs in Physics, 2015), for the review of the hypothesis and its status in each dimension.
