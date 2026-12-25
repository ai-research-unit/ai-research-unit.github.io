# __The Functional Determinant in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-functional-determinant-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **functional determinant** is what a Gaussian functional integral leaves behind. Integrating out a field with the quadratic operator of the second variation, $S^{(2)}$, produces the factor
$$
\big(\det S^{(2)}\big)^{-1/2},
$$
and the one-loop effective action of the previous article is its logarithm,
$$
\Gamma_1 = \tfrac12\,\mathrm{tr}\log S^{(2)} .
$$
The determinant is a formal infinite product of the operator's eigenvalues, and its meaning depends on a regularization: the product diverges in the continuum, and the physical content lies in its regularized, renormalized value. This article asks what the biquaternion algebra $\mathbb{B}$ contributes to the determinant, and it separates the contributions that are the algebra's from the regularization that is not.

The findings are these.

- **Established (algebra): the fundamental determinant is the biquaternion norm.** In the isomorphism $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ the determinant of the image of $\tilde Q$ is the scalar part of the biquaternion norm,
$$
\det\mathsf{M}_2(\tilde Q) = \mathrm{Sc}\big(\tilde Q\tilde Q^{\natural}\big) = \langle\tilde Q\rangle_{\natural},
$$
a central scalar. Left multiplication and right multiplication by $\tilde Q$ on $\mathbb{B}$ regarded as a four-complex-dimensional space therefore have the same determinant, the square of the fundamental one:
$$
\det\big(L_{\tilde Q}\big) = \det\big(R_{\tilde Q}\big) = \langle\tilde Q\rangle_{\natural}^2 .
$$
This is the framework's algebraic determinant; it is checked below and it is the reason the biquaternion norm, and not an auxiliary object, is the determinant of an algebra element.
- **Established (algebra): the determinant on an ideal is a square, and on the field's fibre a fourth power.** A biquaternion field's fluctuation operator acts on the algebra's four complex dimensions — eight real — per mode, and the algebra is the direct sum of two closed subspaces, each of complex dimension two. For a central operator $S^{(2)}=\kappa e_t$ the determinant on one ideal is the square of the operator's value on a single complex dimension, and the determinant on the field's fibre is the product over the two ideals,
$$
\det\big(S^{(2)}\big)\Big|_{\text{ideal}} = \kappa^2 ,
\qquad
\det\big(S^{(2)}\big)\Big|_{\mathbb{B}} = \kappa^4 ,
$$
the exponents being the complex dimensions, two and four. The real form then enters with the dimension eight, and the Gaussian power is the fourth. When $S^{(2)}$ is not central — the value-mixing Dirac mass is the example — the two values mix and the determinant does not factor.
- **Standard, and transcribed.** The zeta-function regularization
$$
\log\det S^{(2)} = -\left.\frac{d\zeta_{S^{(2)}}}{ds}\right|_{s=0},
\qquad
\zeta_{S^{(2)}}(s) = \sum_n \eta_n^{-s},
$$
the heat-kernel and Seeley–DeWitt expansion that evaluates $\zeta(0)$ and $\left.\frac{d\zeta}{ds}\right|_{s=0}$, and the proper-time representation. None of these is the algebra's; the algebra supplies the operator on which they act.
- **The physical faces.** Two structural consequences are recorded here because later articles use them: the **phase** of a non-Hermitian determinant (the fermion determinant of a chiral or $\theta$-dependent operator) is the framework's route to the $\theta_{\mathrm{vac}}$ vacuum of *The Theta Vacuum in Biquaternionic Form*, and the **conformal variation** of the determinant is the conformal anomaly of *The Conformal Anomaly in Biquaternionic Form*.

The article proceeds as follows. A section defines the determinant of a module operator and the fundamental determinant of an algebra element. A section proves the regular-representation identity and verifies it. A section connects the determinant to the Gaussian integral and the one-loop action. A section treats regularization, and a section the fermionic determinant and its phase. A section treats the conformal variation, and a section separates what is established from what is interpretation.

## The Determinant of a Module Operator

Let $S^{(2)}$ be a linear operator on the biquaternion module, and suppose for the moment that its spectrum is discrete and its determinant exists. Then
$$
\det S^{(2)} = \prod_n \eta_n ,
\qquad
\log\det S^{(2)} = \sum_n \log\eta_n = \mathrm{tr}\log S^{(2)} ,
$$
the second equality making sense on the principal branch. On one ideal the operator acts on $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^2$ per mode, so each $\eta_n$ there is a two-fold object; on the field's fibre, the algebra $\mathbb{B}$ itself, it acts on four complex dimensions, and the determinant is the product of the two ideals' determinants.

**The central case.** If $S^{(2)}=\kappa\,e_t$ is a central scalar (for instance the free kinetic operator at a given mode, $\kappa=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+4\pi^{2}\nu_m^{2}=\mathcal{M}(\tilde Q_{\Phi})$, whose Lorentzian continuation differs from the action's operator $\Box_\Phi-4\pi^{2}\nu_m^{2}$ only by the overall sign that the fibre's even dimension absorbs), then on one ideal it is multiplication by $\kappa$ on $\mathbb{C}^2$, and
$$
\boxed{\;\det\big(\kappa\,e_t\big)\Big|_{\text{ideal}} = \kappa^2 ,
\qquad
\det\big(\kappa\,e_t\big)\Big|_{\mathbb{B}} = \kappa^4\;}.
$$
The factor $\kappa^2$ is the ideal's two complex dimensions and $\kappa^4$ the field's four; equivalently, the central eigenvalue contributes once per complex dimension, and the second ideal doubles the count. The framework's determinant is defined once the fibre is chosen, and the fibre is the algebra on which the field takes its values.

**The non-central case.** If $S^{(2)}$ is not central, it mixes the two values (the minimal left ideals) and the determinant does not factor. The mass term's right-multiplication form is the standard instance: the Dirac operator
$$
\mathcal{F} = \tilde\nabla_\Phi + 2\pi\nu_m ,
$$
with $2\pi\nu_m$ the mass in wave-number units, $\nu_m=m$, is an operator on the fibre whose determinant carries both a magnitude and a **phase**; the phase is the physically new object and is treated in a later section. The general principle is that the determinant of a central operator is a product of scalars and the determinant of a non-central one is not.

## The Fundamental Determinant and the Biquaternion Norm

The determinant of a *single* algebra element is an algebraic quantity, and it turns out to be the biquaternion norm.

**Proposition.** For every $\tilde Q\in\mathbb{B}$,
$$
\boxed{\;\det\mathsf{M}_2(\tilde Q) = \mathrm{Sc}\big(\tilde Q\tilde Q^{\natural}\big) = \langle\tilde Q\rangle_{\natural}\;},
$$
where $\mathsf{M}_2$ is the isomorphism onto $M_2(\mathbb{C})$ and $\langle\cdot\rangle_{\natural}$ is the biquaternion norm.

**Proof.** Both sides are polynomial functions of the four coefficients of $\tilde Q$, so it suffices to check on a basis. On $\mathsf{M}_2(e_t)=I_2$ both sides are $1$; on $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\det(-i\sigma_{\imath})=1$ while $\langle \vec e_{\imath}\rangle_{\natural}=\vec e_{\imath} \vec e_{\imath}^{\natural}=-\vec e_{\imath}^2=e_t$, giving $1$; and both sides are multiplicative, $\det(\mathsf{M}_2(\tilde Q_3)\mathsf{M}_2(\tilde Q_1))=\det\mathsf{M}_2(\tilde Q_3)\det\mathsf{M}_2(\tilde Q_1)$ and $\langle\tilde Q_3\tilde Q_1\rangle_{\natural}=\tilde Q_3\tilde Q_1(\tilde Q_3\tilde Q_1)^{\natural}=\tilde Q_3\,\langle\tilde Q_1\rangle_{\natural}\,\tilde Q_3^{\natural}=\tilde Q_3\tilde Q_3^{\natural}\,\langle\tilde Q_1\rangle_{\natural}=\langle\tilde Q_3\rangle_{\natural}\langle\tilde Q_1\rangle_{\natural}$ using the centrality of $\langle\tilde Q_1\rangle_{\natural}$. A basis check plus multiplicativity on a generating set establishes the identity on the whole algebra.

The determinant of its $2\times2$ image is thus the **biquaternion norm**, the same object that supplies the Minkowski interval of *Four-Vectors and the Interval*.

**Proposition (regular representation).** Left multiplication $L_{\tilde Q}:\tilde Q_2\mapsto\tilde Q\tilde Q_2$ and right multiplication $R_{\tilde Q}:\tilde Q_2\mapsto \tilde Q_2\tilde Q$ on $\mathbb{B}$ regarded as a four-complex-dimensional space both have determinant
$$
\boxed{\;\det L_{\tilde Q} = \det R_{\tilde Q} = \langle\tilde Q\rangle_{\natural}^2\;}.
$$

**Proof.** Under the isomorphism $\mathsf{M}_2$, left multiplication becomes left multiplication by the matrix $P=\mathsf{M}_2(\tilde Q)$ on $M_2(\mathbb{C})$, which is $P\otimes I_2$ in the basis $E_{ij}$ of matrix units; its determinant is $(\det P)^2$. Right multiplication becomes right multiplication by $P$, which is $I_2\otimes P^T$ in the same basis, with the same determinant $(\det P)^2$. By the previous proposition $\det P=\langle\tilde Q\rangle_{\natural}$, so both determinants equal $\langle\tilde Q\rangle_{\natural}^2$.

For $\tilde Q=(0.7+0.2i)\,e_t+(0.3-0.5i)\,\vec e_x+(-0.2+0.4i)\,\vec e_y+(0.1+0.6i)\,\vec e_z$,
$$
\det\mathsf{M}_2(\tilde Q) = -0.180000-0.060000\,i = \mathrm{Sc}\big(\tilde Q\tilde Q^{\natural}\big),
$$
to the accuracy shown, confirming the first proposition, and the $4\times4$ left and right multiplication matrices give
$$
\det L_{\tilde Q} = 0.0288000+0.0216000\,i = \det R_{\tilde Q} = \big(\det\mathsf{M}_2(\tilde Q)\big)^2 ,
$$
confirming the second. The eigenvalues of $\mathsf{M}_2(\tilde Q)$ are $1.520333+0.407233i$ and $-0.120333-0.007233i$, whose product is $-0.18-0.06i$, as required.

**Interpretation of the result.** The determinant of the element is the biquaternion norm, read on the $2\times2$ image, $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, so a vanishing determinant — a zero divisor — is a vanishing norm, i.e. an element of the zero-divisor cone. In the material reading $Q_t=i r'_t$ the condition is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2=0$, the light cone of *Four-Vectors and the Interval*, so there the singular locus and the light cone are the same set. Over the whole algebra the identification is not literal: $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ has real solutions forming a six-real-dimensional set for general complex coefficients, strictly larger than the three-dimensional light cone, and the light cone is the material-sector section of the zero-divisor cone. The regular-representation determinant being the square is the algebraic statement that the left and right actions see the same norm; there is no separate "left determinant" and "right determinant".

## The Determinant in the Gaussian Integral

The determinant's function in the formalism is to normalize the Gaussian integral, and its one-loop role follows from the same computation.

**The Gaussian.** For a quadratic action $S[\tilde{Ξ}]=\tfrac12\langle\tilde{Ξ},W_{\mathrm{kinetic}}\tilde{Ξ}\rangle_{\mathbb{R}}$ the functional-integral article gives
$$
\int\mathcal{D}\tilde{Ξ}\;\exp\big(-\tfrac12\langle\tilde{Ξ},W_{\mathrm{kinetic}}\tilde{Ξ}\rangle_{\mathbb{R}}\big)
= \big(\det W_{\mathrm{kinetic}}\big)^{-1/2},
$$
the determinant taken on the field's eight real dimensions. The factor $-\tfrac12$ is the inverse square root appropriate to a real field (one self-conjugate under the pairing), and the power is fixed by the dimension rather than chosen: the determinant of a central operator is the eighth power of its value, so its inverse square root is the fourth power, $\kappa^{-4}$ per mode. Four real dimensions per sector give the power $-2$, and the two sectors multiply to $-4$.

**The two routes agree, and that is the check on the count.** The complex Gaussian on the four complex dimensions gives $1/\det W=\kappa^{-4}$ and $\Gamma_1=\log\det W=4\log\kappa$; the real Gaussian on the eight real dimensions gives $(\kappa^{8})^{-1/2}=\kappa^{-4}$ and $\Gamma_1=\tfrac12\log\kappa^{8}=4\log\kappa$. For a central positive operator these are the same number, because $(\det_{\mathbb{R}})^{-1/2}=\lvert\det_{\mathbb{C}}\rvert^{-1}$; only the intermediate powers differ, and only in the normalisation of $Z_0$. What would *not* be consistent is $\kappa^{2}$ beside $\tfrac12\log\kappa^{2}$: that product is the count of one complex dimension — the centre — and the field is not the centre.

**The one-loop action.** Expanding about a classical field as in the previous article,
$$
S[\tilde{Ξ}_{\mathrm{cl}}+\delta\tilde{Ξ}] = S[\tilde{Ξ}_{\mathrm{cl}}]+\tfrac12\big\langle\delta\tilde{Ξ},S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]\delta\tilde{Ξ}\big\rangle+\cdots ,
$$
the Gaussian integration of $\delta\tilde{Ξ}$ gives the one-loop effective action
$$
\Gamma_1[\tilde{Ξ}_{\mathrm{cl}}] = \tfrac12\,\mathrm{tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] ,
$$
where $\mathrm{tr}$ is the trace on the field's fibre. The determinant and the effective action are thus the same object, and the determinant's regularization is the effective action's regularization.

**The free case.** For the free biquaternion scalar, $S^{(2)}=W_{\mathrm{kinetic}}$ is central and mode-diagonal, and
$$
\Gamma_1 = \frac12\sum_{\text{modes}}\log\big(\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+4\pi^{2}\nu_m^{2}\big)^{8}
= 4\sum_{\text{modes}}\log\big(4\pi^{2}\nu_{\mathrm{eu}}^2+4\pi^{2}\nu_m^{2}\big)
\qquad\text{(Euclidean)},
$$
the exponent $8$ being the field's eight real dimensions, so that the $\tfrac12$ leaves four logarithms per mode: eight times the free energy of a real scalar, whose own is $\tfrac12\log\kappa$, and four times that of a complex one, the eight-real count in its standard form. This is the biquaternion scalar's one-loop free energy; its divergence and renormalization are standard and are the subject of the renormalization-group article.

### The Determinant as a Product over Modes, and Its Ratio

In a translation-invariant background the operator is diagonal in momentum, and the determinant becomes a product over modes. For the central scalar operator on the field's fibre,
$$
\det\big(\Box_\Phi-4\pi^{2}\nu_m^{2}\big)\Big|_{\mathbb{B}}
= \prod_{\imath}\Big(\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+4\pi^{2}\nu_m^{2}\Big)^{8}
= \prod_{\imath}\big(4\pi^{2}\nu_{\mathrm{eu}}^2+4\pi^{2}\nu_m^{2}\big)^{8}
$$
in the Euclidean continuation, the exponent eight being the field's eight real dimensions and the overall sign of the continuation cancelling because the dimension is even. The product diverges, and only **ratios** of determinants of operators of the same type are scheme-independent. The ratio
$$
\frac{\det S^{(2)}_1}{\det S^{(2)}_2} = \frac{\prod_n \eta_n^{(1)}}{\prod_n \eta_n^{(2)}}
$$
is the finite, physical content of the determinant. It is the Ray–Singer torsion in the precise sense when the operators are the Laplacians of a de Rham complex on a fixed manifold, where the torsion is the alternating product $\prod_p(\det{}'\Delta_p)^{(-1)^{p}}$ and not the quotient of two Laplacians; for a general pair of Laplacians the quotient is the analytic torsion of the pair in the wider sense. In the framework the ratio is taken on a fixed fibre — the algebra — so the fibre's dimension cancels between numerator and denominator: the scheme-independent content does not depend on the component count, and only the unnormalised determinant does.

### The Determinant and the Propagator

The determinant's variation is the trace of the propagator against the variation of the operator,
$$
\frac{\delta}{\delta\xi}\log\det S^{(2)}[\xi] = \mathrm{tr}\left( \big(S^{(2)}[\xi]\big)^{-1}\,\frac{\delta S^{(2)}[\xi]}{\delta\xi}\right),
$$
where $\xi$ is a background field and $(S^{(2)})^{-1}$ is the propagator. This is the identity that makes the determinant the generating functional of one-loop bubbles: differentiating $\log\det$ any number of times produces the connected one-loop graphs with insertions of $\delta S^{(2)}/\delta\xi$. In the biquaternion framework the inverse is the propagator of *The Feynman Propagator in Biquaternionic Form*, taken on the module, and the trace is taken on the module. The identity is standard and is recorded because it is the practical route by which the framework's determinants are computed: one computes the propagator and integrates the trace, rather than the product.

## Regularization

The determinant is a divergent product, and its regularized value is defined through the zeta function of the operator.

**Zeta-function regularization.** For an operator $S^{(2)}$ with discrete spectrum $\{\eta_n\}$,
$$
\zeta_{S^{(2)}}(s) = \sum_n \eta_n^{-s} = \mathrm{tr}\big(S^{(2)}\big)^{-s},
\qquad
\log\det S^{(2)} = -\left.\frac{d\zeta_{S^{(2)}}}{ds}\right|_{s=0},
$$
the second relation being the analytic continuation of the first to $s=0$. In this scheme the determinant is finite by construction, and the regularization dependence appears as an additive constant that is fixed by renormalization. For a single mode with eigenvalue $\eta$ the definition gives $\zeta(s)=\eta^{-s}$ and $-\left.\frac{d\zeta}{ds}\right|_{s=0}=\log\eta$, i.e. the ordinary logarithm; the scheme reduces to the ordinary determinant when the product is finite.

**Heat-kernel evaluation.** The zeta function is evaluated from the heat kernel of the previous article,
$$
\zeta_{S^{(2)}}(s) = \frac{1}{\Gamma(s)}\int_0^\infty dr'_t\;{r'_{t}}^{s-1}\,G_{\mathrm{prop}}(r'_t),
\qquad
G_{\mathrm{prop}}(r'_t) = \mathrm{tr}\,\exp(-r'_t S^{(2)}),
$$
and the small-$r'_t$ expansion $G_{\mathrm{prop}}(r'_t)\sim(4\pi r'_t)^{-d/2}\sum_n a_n {r'_{t}}^n$ gives $\zeta(0)$ and $\left.\frac{d\zeta}{ds}\right|_{s=0}$ in terms of the Seeley–DeWitt coefficients $a_n$. In the biquaternion framework $S^{(2)}$ acts on the module and the coefficients $a_n$ carry the module's dimension and the geometry of the sector on which the operator lives. This is the machinery that *The Conformal Anomaly in Biquaternionic Form* uses; here it is recorded as the regularization that gives the determinant its meaning. The heat-kernel method is standard (Seeley, DeWitt, Gilkey) and is cited rather than rebuilt.

**A remark on scheme dependence.** Different regularizations (zeta function, proper time with a cutoff, dimensional regularization) differ by local counterterms, and the *ratios* of determinants of operators of the same type are scheme-independent. In the framework, a scheme-independent statement is one that compares two determinants taken on the same module; this is the same caveat that attends any statement about the biquaternion norm's normalization.

## The Fermionic Determinant and Its Phase

The determinant of a fermionic fluctuation operator is the place where the framework's non-central mass term has its clearest consequence.

**The Grassmann integral.** Integrating out a fermion gives a determinant rather than an inverse square root. The operator below is the module representative of the chiral pair $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$, written as the two-by-two array of its two lines; the algebra-level determinant is an open point.
$$
\int\mathcal{D}\tilde{Ξ}^{\natural}\,\mathcal{D}\tilde{Ξ}\;\exp\big(-\,\tilde{Ξ}^{\natural}\mathcal{F}\tilde{Ξ}\big) = \det\mathcal{F},
\qquad
\mathcal{F} = \begin{pmatrix} -2\pi\nu_m & \mathcal{F}_R \\ \mathcal{F}_L & -2\pi\nu_m \end{pmatrix},
$$
which is standard. In the framework the spinor field is carried by the spinor module and the mass term is the value-mixing, right-multiplication operator of the conventions article; the determinant is therefore that of a module operator whose chiral structure is nontrivial. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

**The chiral block structure.** In the chirality basis of that array the blocks act between the two minimal left ideals. The mass acts within each block and the derivative terms carry one block into the other, so the two values are coupled. In the simplified case where the blocks are scalars the determinant is the elementary $\nu_m^{2}-\mathcal{F}_R\mathcal{F}_L$, checked numerically: for $2\pi\nu_m=1.3$, $\mathcal{F}_R=0.7+0.4i$, $\mathcal{F}_L=0.9-0.2i$, $\det\mathcal{F}=0.980000-0.220000i=4\pi^{2}\nu_m^{2}-\mathcal{F}_R\mathcal{F}_L$. In general the mass couples the two values and the determinant is a **product over the chiralities** modified by the mass: $\det\mathcal{F}=\det(\mathcal{F}_L\mathcal{F}_R-4\pi^{2}\nu_m^{2})$ up to a sign fixed by the dimension. For the pure off-diagonal (massless) case the block determinant formula gives $\det\begin{pmatrix}0&A\\B&0\end{pmatrix}=(-1)^n\det A\det B$, checked at $n=2$ with $A=\begin{pmatrix}1&2i\\0.5&3\end{pmatrix}$, $B=\begin{pmatrix}2&0.1\\0.3&i\end{pmatrix}$, giving $1.91000+6.03000i=\det A\det B$. The determinant therefore factorizes over the chiralities only in the massless case; the mass term, being the right-multiplication operator that relates the ideals, is exactly what spoils the factorization. This is the same non-centrality that broke the sector factorization of the effective action.

**Hermiticity and phase.** If $\mathcal{F}$ is Hermitian its determinant is real and its sign is physical (the fermion sign problem). If $\mathcal{F}$ is not Hermitian — which is generic for a chiral or a $\theta$-dependent operator — its determinant is complex, and
$$
\det\mathcal{F} = \big|\det\mathcal{F}\big|\,\exp(\,i\theta_{\mathrm{pha},\mathcal{F}}),
$$
with the phase $\theta_{\mathrm{pha},\mathcal{F}}$ the object of interest. For a family of operators $\mathcal{F}(r'_t)$ interpolating between two Hermitian endpoints the phase is the **eta invariant** of the family,
$$
\theta_{\mathrm{pha},\mathcal{F}(r'_t)} = \frac{\pi}{2}\,\digamma_{\mathrm{fac}}\big(\mathcal{F}(r'_t)\big) + \text{const},
$$
a spectral asymmetry counted by the heat-kernel regularized sum of signs of eigenvalues, $\digamma_{\mathrm{fac}}=\zeta_{\mathcal{F}}(0)$ with $\zeta_{\mathcal{F}}(s)=\sum_n\mathrm{sign}(\eta_n)\lvert\eta_n\rvert^{-s}$. The factor $\pi/2$ with the plus sign is the convention in which $\det\mathcal{F}=\lvert\det\mathcal{F}\rvert\exp(i\frac{\pi}{2}\eta)$; the opposite convention writes $-i\frac{\pi}{2}\eta$, and the additive constant absorbs the scheme-dependent part. This is standard (Atiyah–Patodi–Singer), and it is the analytic home of the framework's $\theta_{\mathrm{vac}}$ dependence: the $\theta_{\mathrm{vac}}$ vacuum of *The Theta Vacuum in Biquaternionic Form* arises when the fermion determinant's phase depends on a background field through the eta invariant, so that $\exp(-S)$ acquires a topological phase. The biquaternion content is that the chiral structure whose asymmetry is counted is the two-minimal-left-ideal structure of the algebra, and that the mass term is the right-multiplication operator between them.

**Index and anomaly.** The magnitude's failure to be conformally invariant, and the phase's failure to be trivial, are two faces of the same configuration-space topology. The magnitude's conformal variation is the conformal anomaly of *The Conformal Anomaly in Biquaternionic Form*; the phase's topology is the $\theta_{\mathrm{vac}}$ vacuum of *The Theta Vacuum in Biquaternionic Form*. Both are properties of a determinant of a module operator, and both are standard field theory written in the framework's notation.

## The Conformal Variation of the Determinant

The determinant responds to a Weyl rescaling of the background, and its response is the conformal anomaly; this is worth stating here because it is where the determinant and the energy-momentum trace meet.

Under a local rescaling of the metric, $g_{\imath\jmath}\to \exp(2\sigma)g_{\imath\jmath}$, the quadratic operator and hence the determinant change. For a classically conformally invariant theory the classical action is invariant, but the regularized determinant is not:
$$
\delta_\sigma\log\det S^{(2)} \ne 0 ,
\qquad
\big\langle \sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}\big\rangle = -\frac{1}{\sqrt{g}}\sum_{\imath,\jmath}g_{\imath\jmath}\frac{\delta\,\Gamma_1}{\delta g_{\imath\jmath}} ,
$$
the trace of the energy-momentum tensor being the conformal variation of the one-loop effective action. That this is non-vanishing for a conformally invariant classical theory is the **conformal anomaly**, and it is the statement that the regularization of the determinant breaks the classical symmetry. Its coefficient is the Seeley–DeWitt coefficient $a_{d/2}$ — in $d=4$ the specific combination of the $C^{2}$ (squared trace-free curvature), Euler $E$ and $\Box R$ terms that the standard anomaly fixes — and in the biquaternion framework that coefficient carries the fibre's dimension and the sector structure. The computation and the interpretation of the anomaly are in *The Conformal Anomaly in Biquaternionic Form*; this article records the determinant-side origin.

## What Is Established and What Is Interpretation

**Established (algebra).**
- The fundamental determinant, the biquaternion norm, is read on the $2\times2$ image, $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q\tilde Q^{\natural})$; verified and proved.
- Left and right multiplication by $\tilde Q$ on the algebra have equal determinant $\langle\tilde Q\rangle_{\natural}^2$; verified and proved.
- A central operator's determinant on one minimal left ideal is the square of its single-complex-dimension value, $\det(\kappa e_t)|_{\text{ideal}}=\kappa^2$, and on the field's fibre, the algebra, the fourth power, $\kappa^4$; a non-central operator's determinant does not factor.

**Standard, and transcribed.**
- Zeta-function regularization and $-\left.\frac{d\zeta}{ds}\right|_{s=0}=\log\det$; the heat-kernel and Seeley–DeWitt evaluation; the Grassmann determinant; the eta invariant and its relation to the phase; the conformal variation of $\Gamma_1$ and the conformal anomaly.

**Interpretation.**
- Reading the biquaternion norm as the determinant, so that zero divisors are exactly the singular elements, is the algebra's own statement. Reading the fermion determinant's phase as the analytic home of the $\theta_{\mathrm{vac}}$ vacuum is the standard Atiyah–Patodi–Singer picture applied to the framework's module.

**Open.**
- The framework has no independent normalization of the determinant; statements are scheme-independent only as ratios on a fixed fibre, where the fibre's dimension cancels.
- Whether the fibre's dimension and the sector structure produce anomaly coefficients differing from those of a complex scalar is a normalization question that the spin-0 and spin-1/2 articles must fix; this article does not.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the operator's eigenbasis, and the projection read is the mode's weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The functional determinant of a biquaternion operator is a determinant on the field's fibre, the algebra, and the algebra contributes two structural facts to it. The determinant of a single algebra element is the **biquaternion norm**,
$$
\det\mathsf{M}_2(\tilde Q) = \langle\tilde Q\rangle_{\natural} = \mathrm{Sc}\big(\tilde Q\tilde Q^{\natural}\big),
$$
so the singular elements are the zero divisors, whose material-sector section is the light cone; and left and right multiplication on the algebra both have determinant
$$
\det L_{\tilde Q} = \det R_{\tilde Q} = \langle\tilde Q\rangle_{\natural}^2 .
$$
Both were verified: for $\tilde Q=(0.7+0.2i,\,0.3-0.5i,\,-0.2+0.4i,\,0.1+0.6i)$, $\det\mathsf{M}_2(\tilde Q)=-0.180000-0.060000i$ and $\det L_{\tilde Q}=\det R_{\tilde Q}=0.0288000+0.0216000i=(\det\mathsf{M}_2(\tilde Q))^2$, with $\mathsf{M}_2(\tilde Q)$'s eigenvalues multiplying correctly.

For a central fluctuation operator the determinant on one minimal left ideal is the square of the single-complex-dimension value, $\det(\kappa e_t)|_{\text{ideal}}=\kappa^{2}$, and on the field's fibre it is the fourth power, $\det(\kappa e_t)|_{\mathbb{B}}=\kappa^{4}$; the free one-loop effective action is $\Gamma_1=\tfrac12\mathrm{tr}\log S^{(2)}=\tfrac12\log\kappa^{8}=4\log\kappa$ per mode, eight times that of a real scalar because the fibre has eight real dimensions; for a non-central operator — the value-mixing Dirac mass — the determinant does not factor and acquires a **phase**, the eta invariant of the operator family. Regularization is zeta-function or heat-kernel, with $\log\det=-\left.\frac{d\zeta}{ds}\right|_{s=0}$ and the Seeley–DeWitt coefficient $a_{d/2}$ controlling the divergence; the conformal variation of the determinant is the conformal anomaly (*The Conformal Anomaly in Biquaternionic Form*) and the phase's topology is the $\theta_{\mathrm{vac}}$ vacuum (*The Theta Vacuum in Biquaternionic Form*). None of the regularization is the algebra's; the operator on which it acts is.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ | Isomorphism onto $M_2(\mathbb{C})$ |
| $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ | Biquaternion norm (central); equals the fundamental determinant |
| $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q\tilde Q^{\natural})$ | Determinant of an algebra element |
| $L_{\tilde Q},R_{\tilde Q}$ | Left and right multiplication on the algebra |
| $\det L_{\tilde Q}=\det R_{\tilde Q}=\langle\tilde Q\rangle_{\natural}^2$ | Regular-representation determinant |
| $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ | Fluctuation operator on the field's fibre, the algebra |
| $\delta\tilde{Ξ}$ | Fluctuation about the classical field, $\tilde{Ξ}_{\mathrm{cl}}+\delta\tilde{Ξ}$ |
| $\det S^{(2)}$, $\mathrm{tr}\log S^{(2)}$ | Functional determinant; one-loop action |
| $\det(\kappa e_t)\lvert_{\text{ideal}}=\kappa^{2}$, $\det(\kappa e_t)\lvert_{\mathbb{B}}=\kappa^{4}$ | Central operator's determinant on one ideal and on the field's fibre; the Gaussian power is $\kappa^{-4}$ |
| $(\det W_{\mathrm{kinetic}})^{-1/2}$ | Gaussian normalization |
| $\zeta_{S^{(2)}}(s)=\mathrm{tr}(S^{(2)})^{-s}$, $\log\det S^{(2)}=-\left.\frac{d\zeta}{ds}\right\lvert_{s=0}$ | Zeta-function regularization |
| $G_{\mathrm{prop}}(r'_t)=\mathrm{tr}\,\exp(-r'_t S^{(2)})$, $K\sim(4\pi r'_t)^{-d/2}\sum a_n {r'_{t}}^n$ | Heat kernel; Seeley–DeWitt coefficients |
| $a_{d/2}$ | Coefficient controlling the divergence / conformal anomaly |
| $\mathcal{F}=\begin{pmatrix}-2\pi\nu_m&\mathcal{F}_R\\ \mathcal{F}_L&-2\pi\nu_m\end{pmatrix}$ | Fermionic fluctuation operator in the chirality basis; $\mathcal{F}_R,\mathcal{F}_L$ are the derivative blocks $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ between the two minimal left ideals, and $-2\pi\nu_m$ the mass inside each block |
| $\det\mathcal{F}=\lvert\det\mathcal{F}\rvert\exp(i\theta_{\mathrm{pha},\mathcal{F}})$ | Complex (chiral) fermion determinant |
| $\digamma_{\mathrm{fac}}(\mathcal{F})$ | Eta invariant; spectral asymmetry of the phase |

## Further Reading

- J. S. Schwinger, "On gauge invariance and vacuum polarization," *Physical Review* **82** (1951) 664–679, for the proper-time representation of the one-loop determinant.
- S. W. Hawking, "Zeta function regularization of path integrals in curved spacetime," *Communications in Mathematical Physics* **55** (1977) 133–148, for zeta-function regularization and $-\left.\frac{d\zeta}{ds}\right|_{s=0}$.
- J. S. Dowker and R. Critchley, "Effective Lagrangian and energy-momentum tensor in de Sitter space," *Physical Review D* **13** (1976) 3224–3232, for the zeta-function and point-splitting evaluation of the determinant.
- B. S. DeWitt, *Dynamical Theory of Groups and Fields* (Gordon and Breach, 1965), for the heat kernel and the Seeley–DeWitt coefficients.
- P. B. Gilkey, *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem* (Publish or Perish, 1984), for the heat-kernel coefficients and the index theorem.
- M. F. Atiyah, V. K. Patodi, and I. M. Singer, "Spectral asymmetry and Riemannian geometry. I," *Mathematical Proceedings of the Cambridge Philosophical Society* **77** (1975) 43–69, for the eta invariant and the phase of the fermion determinant.
- L. Alvarez-Gaumé and E. Witten, "Gravitational anomalies," *Nuclear Physics B* **234** (1984) 269–330, for anomaly coefficients and their relation to determinants.
- A. S. Schwarz, "The partition function of degenerate quadratic functional and Ray–Singer invariants," *Letters in Mathematical Physics* **2** (1978) 247–252, for the phase of the determinant and the Ray–Singer torsion.
- N. D. Birrell and P. C. W. Davies, *Quantum Fields in Curved Space* (Cambridge, 1982), for the conformal variation of the one-loop determinant.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the determinant and the biquaternion norm of the algebra and the module structure.
- Companion articles: [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for the Gaussian determinant and the module; [The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the one-loop action $\Gamma_1$ and the proper-time form; [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the conformal variation computed; [The Theta Vacuum in Biquaternionic Form](the-theta-vacuum-in-biquaternionic-form.html), for the phase and the topological term; [Four-Vectors and the Interval](four-vectors-and-the-interval.html), for the biquaternion norm and the zero-divisor cone; [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html), for the regularization dependence and the scheme.
