# __The Lagrangian and the Eight: The Kinetic Term and the Yukawa Coupling__


----> <a href="../articles_physics_simplified/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.

**The question.** What do the eight Weyl fields contribute to the $\mathrm{SU}(4)$ action, and what does the scalar couple to them through?

**The answer.** Two pieces and two coefficients, three numbers.

$$
\boxed{\;\mathcal{L}_{\xi}=-\sum_{f=1}^{8}\sum_{\imath}\bar\xi_{f}\,\vec e_{\imath}\,(D_{\imath}\xi_{f})\,\vec e_{\mathrm{spt}(\imath)},
\qquad
\mathcal{L}_{\mathrm{Yuk}}=y\,\bar\xi\,Ξ_{0}\,\xi+y'\,\bar\xi\,\tfrac14(\operatorname{tr}Ξ)\,\xi+\text{h.c.}\;}
$$

One covariant derivative with fifteen matrices of each kind, and one complex coefficient per Yukawa structure. The kinetic term is fixed by the representation and carries no free number; the Yukawa block carries three real numbers, and they are phases and moduli rather than singular values.

**What this article does.** It writes both pieces, counts the states and the vertices, derives why the Yukawa operator is a trace, extracts the mass matrix after the condensate, and computes the one ratio the sector predicts — the ratio that falsifies it.

What it does not do. It does not diagonalise the Yukawa matrix or run the masses; that is [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html)'s, and this article stops where that one begins. Nor does it repeat the masslessness argument, which is [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html)'s.

## The Kinetic Term

Eight Weyl fields, two representations, one derivative.

$$
D_{\imath}\xi_{i}=\partial_{\imath}\xi_{i}-ig_4A_{a,\imath}\sum_{j}\bigl(t_{a}\bigr)_{ij}\xi_{j},
\qquad
D_{\imath}\bar\xi_{i}=\partial_{\imath}\bar\xi_{i}+ig_4A_{a,\imath}\sum_{j}\bar\xi_{j}\bigl(t_{a}\bigr)_{ji},
$$

with $t_{a}$ the fifteen generators in whichever representation the field sits in, and the sign difference the statement that the two fields sit in conjugate representations.

Why the coupling is the same $g_4$ and not a second one. A local symmetry has one coupling per simple factor, and $\mathrm{SU}(4)$ is one factor. The identity of the coupling across representations is what makes the sector a sector, and it is the sense in which the primordial force is one force.

The content and the state count.

| representation | Weyl fields | states | the generator matrices |
| --- | --- | --- | --- |
| $\mathbf4$ | $4$ | $8$ | $t_{a}$, $4\times4$ |
| $\bar{\mathbf4}$ | $4$ | $8$ | $-t_{a}^{T}$, $4\times4$ |
| total | $8$ | $\mathbf{16}$ | |

Sixteen states, eight fields, and the pair is what makes a mass possible. A Dirac mass needs a left-handed and a right-handed field of the same charge, and the content supplies them in conjugate pairs — which is why the corpus's choice not to write a bare mass is a choice and not a prohibition. [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html) states what that choice costs.

The current the kinetic term produces.

$$
j_{\xi,a,\imath}=\sum_{f=1}^{8}\bar\xi_{f}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\xi_{f},
$$

a vector current, bilinear in the fields, and the only source of the connection above $M_{\mathrm{VR}}$ apart from the scalar's. Its ordinary divergence is not zero; its covariant divergence is. So no symmetry charge exists in this phase, and the corpus's conserved charges are properties of the residual group below $M_{\mathrm{VR}}$.

**The vertices, counted.** Each of the fifteen generators gives one vertex per Weyl field it acts on, and the count is read off the representation:

| vertex | count | why |
| --- | --- | --- |
| $\bar\xi A\xi$ for $\xi\in\mathbf4$ | $15$ | one per generator, per field, summed over the four |
| $\bar\xi A\xi$ for $\xi\in\bar{\mathbf4}$ | $15$ | the conjugate matrices, the same count |
| distinct Lorentz structures | $1$ | $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, no $S_{\imath\jmath}$ at dimension four |

At dimension four there is no Pauli term and no dipole coupling, because $\bar\xi S_{\imath\jmath}F_{\imath\jmath}\xi$ has dimension five. The kinetic term is therefore minimal and the connection vertex is fixed by the representation alone, with no free coefficient to adjust.

## The Yukawa Operator

The operator is forced to be a trace, and the trace fixes its form.

$$
\bar\xi\,Ξ\,\xi\to\mathbf1
\quad\Longleftrightarrow\quad
\bar{\mathbf4}\otimes\bigl(\mathbf{15}\oplus\mathbf1\bigr)\otimes\mathbf4\supset\mathbf1 .
$$

The singlet exists for the whole matrix, and what is unique is the pairing. $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ is exactly the space $Ξ$ occupies, so $\bar\xi\Xi\xi$ is invariant for all sixteen components — the trace and the fifteen traceless ones alike, the traceless ones being the part the condensate uses, since $\operatorname{tr}D=0$ and the mass matrix below is $y\,v_C D$. One $\bar\xi$ and one $\xi$ and one $Ξ$, and the contraction is complete.

The quartet would have given nothing at all. $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ has no singlet because $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$, and neither summand is $\bar{\mathbf4}$. A scalar in the fundamental has no Yukawa coupling to these eight fermions, so the operator's existence is an argument for the trace and not a convention about it.

**One coefficient per structure, and no index to carry.** The matter is $\mathbf4\oplus\bar{\mathbf4}$ and nothing else, so $y$ and $y'$ are complex numbers and not matrices: there is no label for a coefficient to act on. That is not a restriction imposed here but a consequence of the content, and it is why the count below is a count of phases and not of singular values.

**The count.** Two complex coefficients are four real numbers. The Dirac pair rephased by one axial phase — $\xi\to e^{i\alpha}\xi$ and $\bar\xi\to e^{i\alpha}\bar\xi$ — multiplies both structures by $e^{2i\alpha}$, so one rotation removes one number and three remain: $\lvert y\rvert$, $\lvert y'\rvert$ and $\arg(y'/y)$. The relative phase is where a $CP$ question would live if the phase had a second mass term to interfere with; with one quartet and one condensate it does not, and [The Yukawa Block](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html) shows the invariant count in full.

**Where the eight numbers are.** They are one rung down. At the restructuring the stage doublet $\Delta_R\in(\mathbf4,\mathbf1,\mathbf2)$ arrives beside the matrix vacuum, the two-dimensional internal space is announced, and each structure becomes a $2\times2$ matrix: $8-8+2=2$ per matrix and $16-8=8$ for the pair. [Rank Five From Three](rank-five-from-three-the-weak-factors-as-a-condensate-index.html) proves why the doubling is real, and the eight are counted there and not here.

## The Mass Matrix After the Condensate

Substitute $Ξ=Ξ_{0}+\delta Ξ$ with $Ξ_{0}=v_{C}D$ and the Yukawa term becomes a mass term plus a coupling.

$$
\mathcal{L}_{\mathrm{Yuk}}\supset y\,\bar\xi\,\bigl(v_{C}D\bigr)\,\xi+\text{h.c.}
=y\,v_{C}\,\bar\xi_{i}D_{ij}\xi_{j}+\text{h.c.}
$$

The condensate enters as a diagonal matrix with entries $(-3,1,1,1)$, so a fermion on the lepton line gets $-3v_{C}$ times the Yukawa coefficient and a fermion on a spatial line gets $+v_{C}$ times its own.

The ratio is three, and it is the sector's only prediction.

| line | the condensate entry | the mass |
| --- | --- | --- |
| lepton | $-3$ | $3\lvert y\rvert v_{C}$ |
| spatial, each of three | $+1$ | $\lvert y\rvert v_{C}$ |

So a lepton and a down-type quark have masses in the ratio $3:1$, which is the statement $m_{e}=3m_{d}$ **with no identification to make**: one coefficient multiplies all four lines, the lepton line and the spatial lines are entries of one quartet, and the ratio is the ratio of two diagonal entries of $D$. The one qualifier is the vacuum: the entries $(-3,1,1,1)$ are the traceless direction, which the potential reaches only for $\lambda_{5}=-\lambda_{1}$ ([the trace direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html)), so the ratio is forced *given* a traceless condensate and is a one-parameter function otherwise. There is no second copy in which the two could sit differently, and the phase has no second coefficient for them to differ through.

That is a stronger statement than the one the corpus used to make here, and it is worth naming the difference. An earlier reading put the lepton and the down quark in the same copy of a doubled content and *identified* them; the identification was a weak point. With the content at $\mathbf4\oplus\bar{\mathbf4}$ there is no copy, so the identification is not needed and the prediction is forced.

**The number.** With $m_{d}=1.5269\times10^{-22}$ and $m_{e}=1.6697\times10^{-23}$ at the scales where they are quoted,

$$
\frac{3m_{d}}{m_{e}}=\frac{3\times1.5260\times10^{-22}}{1.6698\times10^{-23}}=27.4 .
$$

The model says $1$ and the world says $27.4$, so the traceless reading misses by a factor of twenty-seven and the miss is not an arithmetic slip. It is the model's, and the trace direction does not remove it: the traceless point needs $\lambda_{5}=-\lambda_{1}$, and freeing that coefficient moves $\kappa=(\tau-3)/(\tau+1)$ by less than a factor, to $-2.1$ at the boundedness edge, while the measured ratios need a positive $\kappa$. The article that owns this comparison says the same number and treats it as the model's sharpest failure; this article's contribution is to show that the factor comes from the condensate's entries and from nowhere else.


## The Scale the Yukawa Sector Sits At

Two numbers tie the pieces together, and both are computed from the matching.

$$
v_{C}=\frac{M_X}{4g_4}=\frac{7.6136\times10^{-15}}{4\times0.8544}=2.2285\times10^{-15},
\qquad
M_X^{2}=16\,g_4^{2}v_{C}^{2} .
$$

So the condensate is $2.2285\times10^{-15}$, and a fermion with $y=1$ has a mass of order $v_{C}$. Every fermion in the model that is not protected is therefore at the restructuring scale, and the corpus's light fermions are light because their Yukawa entries are small and not because their scale is.

The check is the inverse. $16(0.730)(2.2279\times10^{-15})^{2}=5.7973\times10^{-29}$, whose square root is $7.6140\times10^{-15}$ — the matching scale the coupling article uses. The two numbers are the same number twice, and that is what a matching relation is.

What the Yukawa sector does not fix. $v_{C}$ is fixed by the matching and not by the Yukawa; $y$'s three numbers are free; and the light fermion masses come from small entries and not from a hierarchy mechanism. The model has a hierarchy problem and this article does not solve it: it states that the ratio $m_e/m_d$ is a group prediction and that the smallness of all the masses is not.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the Weyl count | $\mathbf4\oplus\bar{\mathbf4}$ | $8$ |
| the state count | $2$ per Weyl | $16$ |
| the connection vertices per representation | one per generator per field | $15$ |
| Lorentz structures at dimension four | $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ only | $1$ |
| the Yukawa singlets | $\bar{\mathbf4}\otimes(\mathbf{15}\oplus\mathbf1)\otimes\mathbf4$ | exactly $1$, from the $\mathbf1$ |
| the quartet's singlets | $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ | $0$ |
| the Yukawa parameters | $4$ real minus $1$ axial rotation | $3$ |
| the mass ratio from the condensate | $\lvert-3\rvert:\lvert+1\rvert$ | $3:1$ |
| the predicted ratio against the measured | $3m_{d}/m_{e}$ | $27.4$ $\Rightarrow$ falsified |
| $v_{C}$ from the matching | $M_X/(4g_4)$ | $2.2285\times10^{-15}$ |

## Summary

The kinetic term is minimal and fixed: eight Weyl fields, two representations, fifteen matrices of each kind, sixteen states, one vertex per generator per field, and no free coefficient at dimension four.

The Yukawa operator exists only for the trace. $\bar{\mathbf4}\otimes(\mathbf{15}\oplus\mathbf1)\otimes\mathbf4$ has one singlet and $\bar{\mathbf4}\otimes\mathbf4\otimes\mathbf4$ has none, so the quartet reading would leave the fermions with no mass operator anywhere in the theory.

The matter carries no second index, so the two coefficients are numbers: four real parameters less one axial rotation is three, and the eight that the literature quotes are the doubling's, written at the rung where the index exists.

The condensate's entries $(-3,1,1,1)$ give a $3:1$ mass ratio with no identification to make, so $m_{e}=3m_{d}$ is forced at the traceless point and wrong by a factor $27.4$. That number is the sector's whole output and it is a refutation, not a fit.

And the scale is not a prediction, but it is not free either. $v_{C}$ is not fixed by the model — [Matching at $M_{\mathrm{VR}}$](matching-at-m-c.html) says so, and this article earlier quoted $2.2220\times10^{-15}$ as if it were, which that article contradicts. What fixes $v_{C}$ is the kaon channel, through the leptoquark mass $M_{X}^{2}=2(\kappa-1)^{2}v_{C}^{2}$: the bound $M_{X}\gtrsim8.1691\times10^{-15}$ becomes $v_{C}\gtrsim M_{X}/(g_{4}\lvert\kappa-1\rvert)$, which is $2.5814\times10^{-15}$ at $\kappa=-3$ and $1.1600\times10^{-14}$ at the measured ratio, with $g_{4}=0.854$ at the matching scale — a factor $4.5$ in the scale, for a ratio the vacuum does not actually reach ([the trace direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html)). The three Yukawa numbers are free, and the lightness of the observed fermions is an input the model reproduces by small entries and does not explain.


## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\xi_{f}$, $\bar\xi_{f}$ | the eight Weyl fields, $f=1,\dots,8$, of $\mathbf4\oplus\bar{\mathbf4}$ |
| $t_{a}$ | the fifteen generators in the $\mathbf4$; $-t_{a}^{T}$ in the $\bar{\mathbf4}$ |
| $y$, $y'$ | the two Yukawa coefficients, one per singlet structure; three real parameters together |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the condensate's shape |
| $v_{C}$ | the condensate's magnitude, $2.2285\times10^{-15}$ |
| $M_X$ | $\sqrt{16g_4^{2}v_{C}^{2}}=7.6136\times10^{-15}$ |

## Further Reading

- [The Yukawa Sector of the Primordial Model](the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html). The diagonalisation this article stops short of, and the falsification in full.
- [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html). Why the content is massless above the restructuring, and what the vector-like pairing costs.
- [The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html). Both pieces inside the full display.
- [The Primordial Coupling](the-primordial-coupling.html). $g_4$ at $M_X$, from which $v_{C}$ is computed here.
