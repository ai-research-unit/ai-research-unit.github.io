# __Distance Changes Forced by Probes__

## Introduction

Inside the compression argument of *Modular Spectral Flats and Cube-Exclusion Acceleration*, a network of gates is shortened by replacing wires and rerouting permutations. A distance test decides which substitutions are allowed: if the local distances fail, a wire substitution decreases the potential that estimates route lengths; if the distances are consistent but too large, adding links forces the distances to change. This article states the metric test and its use in the convergence of potential minimisers (Theorem 12.1 and the probe read-off lemmas). The surrounding compression is in *The Modular Two-Error Bound and Cube-Exclusion Compression*.

## Probes and local distances

Let $G$ be a network with open pins placed at points of a finite metric space, and let the lengths of the wires be read off from a spectral functional: a wire joining $x$ and $y$ with label of size $q$ contributes $\|x-y\|\log_2q$. A **probe** at a vertex $v$ reads the local distances from $v$ to a bounded set of nearby pins.

**Definition.** A network is **metrically consistent** with a placement $x$ if every path from a pin $u$ to a pin $v$ has length at least the labelled distance $\|x_u-x_v\|$. A **distance test** compares the sum of the local distances read at a vertex with the length of the shortest path through the vertex.

**Theorem 12.1 (distance change forced by a probe).** Suppose a probe at $v$ reads local distances $d_v(u)$ and the placement satisfies the triangle inequality. If the read distances fail to satisfy the triangle inequality at the scale of the labels, or if the distances are consistent but strictly exceed the path length, then there is a wire substitution that decreases the potential

$$
\Phi=\sum_{\text{wires }e}\|x_{\partial e}\|\log_2q_e
-\sum_{\text{labels }u,v}\|x_u-x_v\| .
$$

Conversely, a substitution that does not decrease $\Phi$ preserves the triangle inequalities at the pins. The proof is the local comparison of the two sides of the triangle inequality: if the read value of one side is larger, replacing the corresponding wire by the shorter path strictly lowers the sum; if the loop distances are too large, adding links through the probe creates a shorter route and forces the distance to change.

## The potential and convergence

The potential $\Phi$ is bounded below (the distances are nonnegative) and decreases at each allowed substitution step. A sequence of substitutions either terminates at a locally minimal network or produces a sequence of placements whose distances converge; in the limit every probe reads the exact distances and the triangle inequalities are equalities on the relevant paths.

**Lemma (probe read-off).** After at most a bounded number of substitutions, every probe either has read off the exact local distance or the network has been shortened by a fixed fraction. Applying the lemma to the layers of a trivalent program proves Lemma 13.1 (one layer of tagged routing). Repeating over the layers proves Lemma 14.1 (descent to a smaller trivalent stage), which supplies the compressed form in Theorem 9.1.

**Proposition (monotonicity of the potential).** The potential $\Phi$ is unchanged by adding or deleting trivial factors and is decreased by a wire substitution that strictly shortens a route; summands with sufficiently low spectral value are collected into the term $C$ of the two-error decomposition, while truncation of the distances yields the terms $G$ and $L$.

## Summary

A probe reads the local distances of a network. If the local distances fail the triangle inequality or exceed the available path length, a wire substitution lowers the potential $\Phi$. The potential is bounded below, so repeated substitutions terminate or converge; the probe read-off lemma yields one layer of tagged routing and descends to a smaller trivalent stage. This is the metric input to the cube-exclusion compression.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| probe | Device reading distances at a vertex |
| $x_v$ | Placement of pin $v$ |
| $q_e$ | Label size of wire $e$ |
| $\Phi$ | Route-length potential |
| tagged routing | Routing that records address information |
| Theorem 12.1 | Distance change forced by a probe |

## Further Reading

- The corpus articles *Modular Spectral Flats and Cube-Exclusion Acceleration* and *The Modular Two-Error Bound and Cube-Exclusion Compression*.
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
