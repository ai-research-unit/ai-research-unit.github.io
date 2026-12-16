# __The Zero Coefficient: Why the Free Layer Has No Beta Function__

----> <a href="../articles_physics_simplified/the-zero-coefficient-why-the-free-layer-has-no-beta-function_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The display has a one-loop coefficient, and the coefficient is the residue of the counterterm that
makes the coupling finite. What is that coefficient in the free layer, where every vertex is deleted? The answer is
not "small" and not "unknown"; it is zero, and the zero is exact.

**The answer.**

$$
\boxed{\;
b_0=0,\qquad
\beta(g)=0,\qquad
\text{no counterterm},\qquad
\text{no anomalous dimension}.\;}
$$

The one-loop coefficient vanishes because every diagram that would contribute it needs a vertex, and the free layer
has no vertex. The beta function vanishes because the coefficient vanishes. The zero is structural, not a
cancellation.

**Where the result sits.**
This is the tenth rung. [The Regulator
rung](the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html) states the vacuum divergence; this
rung states the coupling's divergence, and finds none. [The No Running
rung](no-running-what-the-free-layer-cannot-measure.html) states the observable consequence.

**What the article does not do.** It does not compute a loop; there is no loop. It does not cancel contributions
against each other; there are no contributions. It states the coefficient, the beta function and the exactness of the
zero.

## The Coefficient Formula

For a gauge theory with gauge group $G$, the one-loop coefficient is

$$
b_0=-\frac{11}{3}C_A+\frac{2}{3}\sum_f T_F+\frac{1}{3}\sum_s T_S ,
$$

where $C_A$ is the adjoint Casimir, $T_F$ the fermion index and $T_S$ the scalar index. The three terms are the
gauge, fermion and scalar contributions.

The formula is the display's. It is written here because the free layer is the display with the vertices deleted, and
the deletion is visible term by term.

**The gauge term.** The term comes from the gauge self-interaction and the ghost loop. It is proportional to
$C_A$. The free layer has deleted the gauge self-interaction, so the term is absent.

**The fermion term.** The term comes from the fermion loop with two gauge vertices. It is proportional to $T_F$ and
to the number of fermions. The free layer has deleted the gauge vertex, so the term is absent.

**The scalar term.** The term comes from the scalar loop with two gauge vertices. It is proportional to $T_S$. The
free layer has deleted the gauge vertex, so the term is absent.

## The Three Contributions

Each contribution is a diagram.

**The gauge contribution.** A gauge boson loop with two external gauge legs and one triple-gauge vertex. The diagram
has one loop and one vertex. The free layer has no triple-gauge vertex.

**The fermion contribution.** A fermion loop with two external gauge legs and two gauge vertices. The diagram has one
loop and two vertices. The free layer has no gauge vertex.

**The scalar contribution.** A scalar loop with two external gauge legs and two gauge vertices. The diagram has one
loop and two vertices. The free layer has no gauge vertex.

The three diagrams are the three terms of the formula. Each is a loop with at least one vertex; the free layer has
none.

## The Free Layer's Contributions

The free layer's contributions are zero, and the zero is not a cancellation.

| contribution | the diagram | the free layer |
|---|---|---|
| gauge | one loop, one triple-gauge vertex | no vertex, so zero |
| fermion | one loop, two gauge vertices | no vertex, so zero |
| scalar | one loop, two gauge vertices | no vertex, so zero |

The zero is structural. It is not the statement that the three terms cancel; it is the statement that each term is
absent. The distinction matters because a cancellation would be a fine-tuning of the matter content, and the free
layer's zero is not a fine-tuning.

The free layer's coefficient is therefore

$$
b_0=0+0+0=0 .
$$

The arithmetic is trivial, and the triviality is the point.

## The Zero

The coefficient is zero:

$$
b_0=0 .
$$

The zero is the residue of the counterterm. In the display the counterterm cancels the divergence of the loop; in the
free layer there is no loop and no counterterm, so the residue is zero.

The zero is not the statement that the theory is finite. The free layer has one divergence, the vacuum energy, and
the Regulator rung removes it by normal ordering. The zero is the statement that the coupling's divergence is absent,
because the coupling is absent.

## The Beta Function

The beta function is the derivative of the coupling with respect to the scale:

$$
\beta(g)=\mu\frac{\mathrm dg}{\mathrm d\mu}
=b_0g^3+b_1g^5+\cdots .
$$

In the free layer \(g=0\), so

$$
\beta(0)=0 .
$$

The vanishing is not a cancellation of the terms; it is the statement that every term carries a power of \(g\), and
\(g\) is zero. The beta function is zero at the free layer's coupling, and the coupling does not run.

The statement is exact. There is no scale at which the free layer's coupling becomes nonzero, because there is no
coupling. The question "what does the coupling run to?" has no answer, and the absence of an answer is the case's
content.

## The Exactness

The zero is structural. A display can have $b_0=0$ for a special matter content, and that zero is a cancellation: the
gauge term is cancelled by the fermion and scalar terms. The free layer's zero is not that. It is the statement that
each term is absent, not that the terms cancel.

The distinction is visible in the ledger. A cancellation would have three nonzero entries summing to zero; the free
layer has three zero entries. The arithmetic is different, and the difference is the case's.

The exactness is the reason the zero coefficient is a rung of its own. The No Running rung states the observable
consequence; this rung states the structural reason.

## The Counterterm

The counterterm is the local term that cancels the divergence:

$$
\mathcal L_{\mathrm{ct}}=-\frac{b_0}{16\pi^2}\frac{1}{\epsilon}\tfrac14F_{\imath\jmath}F_{\imath\jmath}.
$$

In the free layer \(b_0=0\), so the counterterm is zero. The field strength renormalisation is also zero, because the
fermion and scalar loops that would produce it need a vertex.

The absence of the counterterm is the statement that the free layer's couplings are not renormalised. The masses are
not renormalised either, because the mass renormalisation needs a Yukawa or gauge vertex. The free layer's parameters
are the bare parameters, and they are the physical ones.

## The Anomalous Dimension

The anomalous dimension is the derivative of the field's wave-function renormalisation:

$$
\gamma=\frac12\mu\frac{\mathrm d\ln Z}{\mathrm d\mu}.
$$

In the free layer $Z=1$, because there is no loop to renormalise the field. Therefore

$$
\gamma=0 .
$$

The fields do not scale anomalously. The statement is the field's version of the zero coefficient: the free layer's
fields are the bare fields, and their scaling is the classical one.

## The Ledger

| column | the display | the free layer |
|---|---|---|
| gauge contribution | nonzero | zero |
| fermion contribution | nonzero | zero |
| scalar contribution | nonzero | zero |
| $b_0$ | nonzero | zero |
| $\beta(g)$ | nonzero | zero |
| counterterm | nonzero | zero |
| anomalous dimension | nonzero | zero |

The ledger is the case's coupling content. Every entry is zero, and every zero has the same reason: the vertex is
absent.

## Five Checks

**The contribution check.** The gauge, fermion and scalar contributions are each zero, because each needs a vertex.
The check is the diagram.

**The coefficient check.** \(b_0=0+0+0=0\). The check is the arithmetic.

**The beta check.** \(\beta(0)=0\), because every term carries a power of \(g\). The check is the evaluation.

**The counterterm check.** The counterterm is zero, because the coefficient is zero. The check is the residue.

**The anomalous-dimension check.** $Z=1$ and $\gamma=0$, because there is no loop. The check is the wave function.

## The Zero's Radius

The zero coefficient's radius is the coupling's absence.

**Inside the radius.** The masses, the propagators and the free flows. These do not need a running coupling.

**Outside the radius.** The running coupling, the asymptotic freedom, the Landau pole and every scale-dependent
statement about a coupling. The free layer has no coupling, so these are outside.

**The boundary.** The boundary is the coupling. A quantity built from a coupling is outside; a quantity built from a
mass is inside.

## Summary

The free layer's one-loop coefficient is zero, because every contribution needs a vertex and the free layer has no
vertex. The beta function is zero, the counterterm is zero and the anomalous dimension is zero. The zero is
structural, not a cancellation, and it is the reason the free layer's couplings do not run.

## Summary of Notation

| symbol | meaning |
|---|---|
| $b_0$ | the one-loop coefficient |
| $\beta(g)$ | the beta function |
| $C_A,T_F,T_S$ | the Casimir and indices |
| $Z$ | the wave-function renormalisation |
| $\gamma$ | the anomalous dimension |

## Further Reading

- David J. Gross and Frank Wilczek, “Ultraviolet Behavior of Non-Abelian Gauge Theories,” *Physical Review Letters* 30 (1973), for asymptotic freedom and the one-loop coefficient.
- H. David Politzer, “Reliable Perturbative Results for Strong Interactions?”, *Physical Review Letters* 30 (1973), for the same coefficient.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the beta function and the counterterm.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. II (Cambridge University Press, 1996), for the renormalisation group and the anomalous dimension.
