# __Spectral Bounds for Matrix Products__

## Introduction

A matrix-product circuit computes a tensor by contracting a sequence of local matrices acting on a product-basis memory. To apply the arithmetic transfer theorem to a proposed approximant produced by such a circuit, one needs a certificate bound strictly below the geometric value of the target shared-index tensor. This article states the matrix-product criterion of Section 17: a circuit whose reads have a stated structure yields a certificate of bound $w-g$ with a polynomial gap $g$, so the transfer theorem excludes it. The arithmetic transfer is in *Arithmetic Rate Transfer Across Places*; the circuit constructions belong to the tensor-network material of Part I.

## Slices of a matrix-product circuit

Let the memory have a product basis indexed by bits, and let $L_{\mathrm{in}}, L_{\mathrm{out}}, M_1,\dots,M_r$ be local linear maps, with $P_{\jmath}(y)$ projecting a designated coordinate factor according to the output bit $y_{\jmath}$. For an output string $y=(y_1,\dots,y_r)$ the **slice** of the circuit tensor is

$$
V_y=L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}} .
$$

The target tensor $X$ copies preassigned output values, with slices

$$
X_y e_{h,x}=1_{x=y}e_{h,x}
$$

indexed by an endpoint label $h$ and output strings $x$.

## The geometric placement and the naive certificate

The endpoints are placed at $O=(0,0)$ and $T=(1,0)$, and the output points are placed in time order on the line

$$
y=\delta(1-x),\qquad \delta^2=\frac{s^{-50}}{N},\qquad s=J^\epsilon,
$$

where $N$ is the memory size in bits. Sending the whole memory through the output points has weighted wire length at most $N(1+O(\delta^2))$, while

$$
w=P(X)\ge N-s^{-60}.
$$

All matrix entries as independent variables therefore give a certificate with bound $w+1$. To obtain a bound strictly below $w$, the reads must satisfy a structural constraint.

## Structured reads and the gap

The memory splits into two controllers $C,D$, two followers $E,F$ (lists of scalars in finite cyclic groups), and an auxiliary factor with a slot coordinate. In **phase A** the read preserves the slot and its action may depend only on $(k,E+\mu(k,C),F+\tau(k,C,D))$; in **phase B** it may depend only on $(C,E)$ and may mix slots. The formal model is fixed in [Structured-Read Matrix-Product Circuits: The Model and the Hypotheses](structured-read-matrix-product-circuits-the-model-and-the-hypotheses.html).

**Lemma 17.1 (spectral bound for structured matrix products).** Suppose the circuit parameters satisfy

$$
n_{\mathrm{aux}}\le\frac{N}{s^2},\qquad
n_D\ge\frac{N}{s},\qquad
n_F\le Mn_D,\qquad
(1+m)\log J=o(n_D),
$$

together with the budget inequalities

$$
b_A\ge n_E+n_F-cn_D,\qquad
b_A+b_B\ge N-cn_D,
$$

polynomially bounded prime divisors, and each step is a read followed by a correction of relative rank at most $s^{-3000}$. Then the circuit tensor has a certificate with bound

$$
w-g,\qquad g=s^{-52}.
$$

The proof compares the number of distinct read functions allowed by the two phases with the total number of memory states, and bounds the tensor entries by the rank of the correction at each step; the parameter budgets ensure that the omitted patterns have total measure at most $s^{-50}$, while the slack $s^{-52}$ is the geometric gap between the target cost and the cost of the memory routing. The details are in Section 17 of the paper.

**Consequence.** A fast matrix-multiplication circuit whose reads meet the Lemma 17.1 hypotheses would supply certificates of bound $w-g$ at every place; the arithmetic transfer theorem of *Arithmetic Rate Transfer Across Places* forbids such a sequence. Thus the two-error geometry gives a lower-bound criterion for matrix-product approximants, independent of the algebraic rank of the tensor.

## Summary

A matrix-product circuit produces slices of the form $L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}}$. On the standard placement the naive certificate has bound $w+1$; if the reads split into two controllers, two followers and an auxiliary factor with the stated budgets and small correction rank, the circuit has a certificate with bound $w-g$, $g=s^{-52}$. This strict gap is what the transfer theorem excludes and is the matrix-product input to the arithmetic obstruction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $V_y$ | Circuit slice for output $y$ |
| $X_y$ | Target slice |
| $N$ | Memory size in bits |
| $s=J^\epsilon$ | Scaling parameter |
| $\delta$ | Output-line displacement |
| $g=s^{-52}$ | Certified gap |
| $C,D,E,F$ | Controllers, followers |
| $b_A,b_B$ | Phase budgets |

## Further Reading

- The corpus article *Arithmetic Rate Transfer Across Places*.
- The corpus article [Structured-Read Matrix-Product Circuits: The Model and the Hypotheses](structured-read-matrix-product-circuits-the-model-and-the-hypotheses.html).
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152, for the algebraic theory of tensor rank and matrix-product flattenings.
