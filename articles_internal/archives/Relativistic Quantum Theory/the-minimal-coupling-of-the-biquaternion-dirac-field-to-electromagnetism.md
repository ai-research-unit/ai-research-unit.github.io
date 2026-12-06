# __The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism__

----> <a href="the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**Minimal coupling** is the prescription by which a charged field is coupled to the electromagnetic field: the ordinary derivative is replaced by the **covariant derivative**. In the biquaternion framework both objects are already fixed by the minimal coupling. The connection is the potential biquaternion $\tilde{A}_{\Phi}$ of *Maxwell's Equations in the Biquaternionic Formulation*, its local transformation is

$$
\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma,
$$

and the covariant derivative is

$$
\tilde\nabla_{\mathrm{gco},\Phi} = \tilde\nabla_\Phi +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi} .
$$

The minimal coupling article derived $\tilde\nabla_{\mathrm{gco},\Phi}$ from the localization of the algebra's central phase and verified that the covariant derivative of a field transforms homogeneously. It applied the result to a general element, not specifically to the Dirac field. *The Dirac Equation in Biquaternionic Form* names the minimal coupling of the Dirac field as the subject of the companion treatment (its open question 7), and the coupled equation is not fixed by the free equation alone. This article supplies that statement, and reports what the recomputation gives.

Three results are established here.

1. **The coupled equation.** Replacing the gradient in the free biquaternion Dirac equation by the covariant derivative gives the pair $\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$. The second operator is the $\natural$-image of the first, so it carries the quaternion-conjugate gradient and the conjugate connection.
2. **Exact covariance, massive as well as massless.** The pair holds in every representative when it holds in one, because the parent's mass term is linear in the field and the local phase is one central scalar multiplying the field from the left, so the mass term acquires the same factor as the derivative term. The mass breaks the *relative* phase of the two parts, not the common one.
3. **A negative result on the current.** The bilinear $i\tilde{Ξ}\tilde{Ξ}^*$ is a material-sector object and is invariant, but it is **not conserved** on solutions of the massless equation: the exact solution written in the section on the current gives $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi,\mathrm{sp}}) = -2\,e^{-2Q_t}$. The electromagnetic current of the coupled system is therefore not a product of the field with its conjugate inside the algebra. Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

The division between what is established and what is interpretation is stated at the outset and kept explicit.

- **Established, and recomputed below.** The minimal-coupling prescription acting on the biquaternion Dirac field by left multiplication; the coupled equation and its component form; the exact covariance of the coupled equation, in the massive case as well as the massless one; the local invariance and material-sector membership of $i\tilde{Ξ}\tilde{Ξ}^*$; the non-conservation of that bilinear, exhibited on an exact solution rather than asserted; the reason the prescription attaches to the pair and not to the two-sided form of the parent.
- **Interpretation.** Interpreting the coupled equation as "the Dirac field in a background electromagnetic connection" is a geometric interpretation of an algebraic construction. The algebra supplies the transformation law and the covariance; the connection/curvature picture is a consistent interpretation, as in the minimal coupling article.
- **Gaps, left visible.** No product of the field with its conjugate that the algebra offers is conserved, and which object the conserved interaction current is remains open. Whether the physical field is the one the connection multiplies from the left or its $\natural$-image is a choice the parent left open. The relative phase broken by the mass, and whether it can be removed by a choice of representative, is not treated here. These are stated as gaps in the sections where they arise and collected in the open questions.

The article is organized as follows. The next section recalls the Dirac field, its two components, and the phase symmetry that is to be localized. The section after that states the minimal-coupling prescription, and a subsection of it separates the two forms of the Dirac equation that the corpus carries on the algebra — the one-sided pair and the two-sided form with the conjugation in the mass term — and states why the prescription attaches to the first. The following section proves the covariance in the massless case and fixes the sign conventions. The next section treats the massive case, where the linear mass term preserves the covariance and the relative phase is what the mass breaks. A section examines the interaction current and the Maxwell source, reports the negative result on an explicit solution, and records one external identity of the same shape, due to Arbab, which is verified here and cited without being adopted as framework content. A section separates what the algebra supplies from what it only transcribes. The article then collects the open questions, and a closing section fixes the frame in which the basis operators are compared with the standard matrices, and that section is the only place in which those matrices appear.

## The Dirac Field and Its Phase Symmetry

The **biquaternion Dirac field** is an element $\tilde{Ξ}(\tilde{Q}) \in \mathbb{B}$ satisfying the free equation

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\,\tilde{Ξ}_{L}, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\,\tilde{Ξ}_{R} .
$$

The two members are the **chiral pair**. The first acts on the $R$ part of the field by the gradient, the second on the $L$ part by the quaternion conjugate of the gradient. When $m = 0$ they decouple,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 0, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 0 .
$$

The first member is then identical in form to the source-free biquaternion Maxwell equation obeyed by the field-strength biquaternion $\tilde{F}$; the difference is the carrier, the Maxwell field being an element of the vector part and the Dirac field a general element.

**The two components of the pair.** The field is an element, and it is written as the sum of its two parts,

$$
\tilde{Ξ} = \tilde{Ξ}_{L} + \tilde{Ξ}_{R} .
$$

The subscript names one of two components and no more. It belongs to the element and not to the equation: a general element, a product, an invertible element and a field all carry it. The two components are exactly two, and only the zero element carries both values. The value is read from the chirality basis operator of the declared frame (*Special Element Conventions*, §*The Chirality Convention*); the article writes the value and never computes it.

Three facts about the letters are used below. The first two are the convention's own statement, and the third follows from the first.

- **Left multiplication keeps the letter.** For a central scalar $\digamma_{\mathrm{cph}}$, the parts of $\digamma_{\mathrm{cph}}\tilde{Ξ}$ are $\digamma_{\mathrm{cph}}\tilde{Ξ}_{L}$ and $\digamma_{\mathrm{cph}}\tilde{Ξ}_{R}$.
- **A product takes the letter of its right factor.** In particular the products of the next sections carry the letter of the factor on the right.
- **The gradient keeps the letter.** The gradient acts by left multiplication by the four units and by differentiating the coefficients, and neither operation moves an element out of its part. Hence the gradient of a field whose $L$ part vanishes has only an $R$ part, and conversely.

**The real structure.** The algebra's anti-Hermitian conjugation

$$
\tilde{Ξ}^{\flat} = -\tilde{Ξ}^* = -\overline{\tilde{Ξ}^{\natural}}
$$

is an antilinear involution whose fixed space is the material sector $\mathbb{B}_{\Phi}$. It is the algebra's real structure, and it is not the mass.

**The phase symmetry to be localized.** The symmetry that minimal coupling localizes is the algebra's central $\mathrm{U}(1)$, established in the minimal coupling article. A **constant** central phase

$$
\tilde{Ξ} \;\longmapsto\; \exp(i\theta_{\mathrm{cen}})\tilde{Ξ}, \qquad \theta_{\mathrm{cen}} \ \text{constant},
$$

is a symmetry of the equation, massive or massless, because a central constant commutes with the units and with the derivatives and therefore passes through both members of the pair:

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

$$
\tilde\nabla_\Phi\!\left(\digamma_{\mathrm{cph}}\tilde{Ξ}_{R}\right) = \digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ}_{R}, \qquad
(\tilde\nabla_\Phi)^{\natural}\!\left(\digamma_{\mathrm{cph}}\tilde{Ξ}_{L}\right) = \digamma_{\mathrm{cph}}\,(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} .
$$

One and the same $\digamma_{\mathrm{cph}}$ multiplies both members. The pair therefore scales uniformly, and the mass term, which is linear in the field, is invariant.

**What the mass breaks is the relative phase.** With $\varsigma$ a nonzero central constant, the massless pair is invariant under

$$
\tilde{Ξ}_{R} \;\longmapsto\; \varsigma\,\tilde{Ξ}_{R}, \qquad \tilde{Ξ}_{L} \;\longmapsto\; \varsigma^{-1}\,\tilde{Ξ}_{L} ,
$$

because each member acquires the product $\varsigma\varsigma^{-1} = 1$. The massive pair is not: its two sides acquire $\varsigma$ and $\varsigma^{-1}$, so it is form-invariant only for $\varsigma^2 = 1$, and for a central constant that is $\varsigma = \pm 1$. A local $\varsigma$ fails already in the massless case, because the derivative acts on $\varsigma$ and the two members acquire derivative terms that do not cancel. The mass therefore keeps the common phase and breaks the relative one. Whether the relative one can be removed by a choice of representative is open question 1.

A mass term that *paired the field with its conjugate* would be a different object: $\flat$ is antilinear, $(\digamma_{\mathrm{cph}}\tilde{Ξ})^\flat = \digamma_{\mathrm{cph}}^{*}\tilde{Ξ}^{\flat}$ for a central phase, so such a term would acquire the factor $\exp(2i\theta_{\mathrm{cph}})$ under a local phase and would be form-invariant only for $\digamma_{\mathrm{cph}} = \pm 1$. That obstruction belongs to the real structure and is treated in the companion articles on the neutrino and on the two kinds of mass; it is not a property of the parent's mass term, which pairs $\tilde{Ξ}_{L}$ with $\tilde{Ξ}_{R}$.

The **charge** $ϙ$ is the coupling constant of the field, introduced by the minimal coupling. It is a parameter: the algebra does not fix its value, its sign, or its quantization. For the electron $ϙ = -e$; the value and the sign are inserted, as *The Electron in Biquaternionic Form* records.

## The Minimal Coupling Prescription

The prescription replaces the gradient in the free equation by the covariant derivative. Written out as an action on the field,

$$
\tilde{Ξ} \;\longmapsto\; \tilde\nabla_\Phi\tilde{Ξ} +\frac{2\pi i\,ϙ}{h}\,\tilde{A}_{\Phi}\,\tilde{Ξ},
$$

that is, $\tilde\nabla_{\mathrm{gco},\Phi} = \tilde\nabla_\Phi +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}$ acting by **left multiplication**. Applied to the free Dirac equation in its linear form, the prescription gives the **minimally coupled biquaternion Dirac equation**

$$
\boxed{\ \tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\,\tilde{Ξ}_{L}, \qquad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\,\tilde{Ξ}_{R}\ }
$$

with $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural} := (\tilde\nabla_\Phi)^{\natural}+\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}^{\natural}$ — the quaternion conjugate of the operator, not the operator of the opposite charge — that is,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} +\frac{i\,ϙ}{h}\,\tilde{A}_{\Phi}\,\tilde{Ξ}_{R} = 2\pi\nu_m\,\tilde{Ξ}_{L}, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} +\frac{i\,ϙ}{h}\,\tilde{A}_{\Phi}^{\natural}\,\tilde{Ξ}_{L} = 2\pi\nu_m\,\tilde{Ξ}_{R},
$$

and in the massless case the two members decouple separately,

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 0, \qquad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 0 .
$$

The term $\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}$ is the **interaction term**. It is exactly the term that the localization of the phase forces, and the connection it forces is the potential biquaternion of the Maxwell article.

**The conjugate entry is not the negative of the entry.** On the units $\natural$ fixes $e_t$ and negates $\vec e_{\imath}$, so with real coefficients

$$
\tilde{A}_{\Phi}^{\natural}=A_t e_t-\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath} ,
$$

and three cases follow that are easily read as one. For a **purely electric** potential, $\tilde{A}_{\Phi}^{\natural}=+\tilde{A}_{\Phi}$, and the two members of the pair carry opposite entries. For a **purely magnetic** one, $\tilde{A}_{\Phi}^{\natural}=-\tilde{A}_{\Phi}$, and they carry the same entry. For a general potential it is neither, and the second member is the conjugate of the first, not its negative.

**Why that asymmetry is not a decomposition.** It is tempting to read the electric part and the magnetic part as two couplings that happen to share the coefficient, since each is self-conjugate up to a sign. The local transformation rules this out: the entry absorbs $-\tilde\nabla_\Phi\Gamma$, and $\tilde\nabla_\Phi\Gamma$ has a time part and a space part, so **a purely electric potential does not stay purely electric under a general phase function**. Purity is a property of a representative and not of the entry, and the equal-or-opposite alternative above is correspondingly representative-dependent. Only the whole covector is covariant, which is why the second member of the pair is not the first with $ϙ\to-ϙ$.

**Component form.** Write the potential as $\tilde{A}_{\Phi} = \sum_{\imath} A_{\imath} e_{\imath}$ with complex scalar coefficients $A_{\imath}$ — the abelian case, in which the connection coefficients are central scalars and commute with one another and with the units. Since each $A_{\imath}$ is central, the covariant derivative separates into components:

$$
\tilde\nabla_{\mathrm{gco},\Phi} = \sum_{\imath\in\{t,x,y,z\}}  e_{\imath}\,\tilde\nabla_{\mathrm{gco},\Phi,\imath},
\qquad
\tilde\nabla_{\mathrm{gco},\Phi,\imath} = \partial/\partial R_{\imath} +\frac{2\pi i\,ϙ}{h}A_{\imath},
$$

with $\partial/\partial R_t = -i\,\partial/\partial r'_t$ and $\partial/\partial R_{\imath} = \partial/\partial x_{\imath}$. This is the identical component form derived in the minimal coupling article, now read as an operator on the Dirac field. With the action in units of $\frac{h}{2\pi}$ this gives $\tilde\nabla_{\mathrm{gco},\Phi,\imath} = \partial/\partial R_{\imath} + iϙA_{\imath}$, the convention used for the minimal substitution in the companion article on the solutions and the non-relativistic limit.

**The connection is a material-sector object.** The minimal coupling article shows that a **real** phase function $\Gamma$ keeps $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ in $\mathbb{B}_{\Phi}$. The coupling is therefore the coupling of the Dirac field to a material-sector connection, and the ingredient $\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}$ in $\tilde\nabla_{\mathrm{gco},\Phi}$ is Hermitian:

$$
\left(i\tilde{A}_{\Phi}\right)^{*} = -i\,\tilde{A}_{\Phi}^{*} = i\tilde{A}_{\Phi},
$$

since $\tilde{A}_{\Phi}^{*} = -\tilde{A}_{\Phi}$ on $\mathbb{B}_{\Phi}$. The factor $i$ is what converts the anti-Hermitian connection into a Hermitian coupling. This is inherited, not rederived.

**Sign convention.** The minimal coupling article fixes the pair of signs $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ and $\tilde\nabla_{\mathrm{gco},\Phi} = \tilde\nabla_\Phi +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}$ with the phase $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$, and its companion records that the two must be kept together. The open question in the parent Dirac article writes the standard physics convention $\partial/\partial R_{\imath} \to \partial/\partial R_{\imath} -\frac{2\pi iϙA_{\imath}}{h}$, with the opposite sign. That is the same coupling with the opposite sign of $ϙ$ (or of $\tilde{A}_{\Phi}$); this article inherits the minimal coupling's sign and does not silently flip it. The covariance checks below use the inherited pair.

Here $\theta_{\mathrm{cph}}:=ϙ\,\frac{2\pi \Gamma}{h}$ is the connection angle: the charge $ϙ$ and the phase function $\Gamma$ are real, so the exponent is $i$ times a real number and the link is a phase of modulus one. Where the point $\tilde{Q}$ stands beside the angle, it is a real coordinate and the phase keeps modulus one.

**Left action, and the mirror read through $\natural$.** Every coupling used in this article acts on the left. The mirror construction — derivative and connection both inserted on the right — is not a second prescription: it is the same one applied to the conjugate field. The renaming theorem of *Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*, gives $(\tilde{Ξ}\tilde\nabla_{\mathrm{gco},\Phi})^{\natural} = (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}^{\natural}$; the right-action equation on $\tilde{Ξ}$ is the left-action equation on $\tilde{Ξ}^{\natural}$, with the operator $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ that the second member of the pair already carries. Nothing needs a right arrow: the side is given by position, and $\natural$ is what changes it.

Both constructions are covariant, and they must be, being the same construction seen through $\natural$. What is **not** covariant is the mixed combination — the left gradient with the connection inserted on the right — because there the two $\tilde\nabla_\Phi\Gamma$ terms do not cancel: the chain rule brings $\tilde\nabla_\Phi\Gamma$ in from the left and the phase shift removes it from the right, and the two differ by a commutator. Applying the mixed operator to $\digamma_{\mathrm{cph}}\tilde{Ξ}$ and subtracting $\digamma_{\mathrm{cph}}$ times the mixed operator applied to $\tilde{Ξ}$ leaves

$$\frac{2\pi i\,ϙ}{h}\,\digamma_{\mathrm{cph}}\left[\tilde\nabla_\Phi\Gamma,\ \tilde{Ξ}\right],
$$

which vanishes for every field only when $\tilde\nabla_\Phi\Gamma$ is central, that is, only when the phase function is constant. The two consistent constructions correspond to the two sides on which the algebra can act, and the choice between them is a choice of matter representation: from which side the connection multiplies the field. The minimal coupling article records this as an open question, and this article does not resolve it; it states the left-action form, which is the one the minimal coupling produces, and records the right-action mirror as the alternative.

### Which Equation the Prescription Attaches To

Two forms are in circulation on the algebra, and the prescription of this article attaches to the first.

**The pair.** The field is an element and $\digamma_{\mathrm{cph}}$ is one central element multiplying it from the left. Then the pair

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}
$$

is covariant for the reason computed in the next section: $\digamma_{\mathrm{cph}}$ is central, so it passes through both gradients and through the mass.

**The two-sided form.** The parent also carries Kravchenko's equation, a single equation on a general element $F$ in which the derivative acts on the left and the mass term on the right (*The Dirac Equation in Biquaternionic Form*, §*The One-Sided and the Two-Sided Equation*), with $\vec u$ the declared unit of the frame:

$$
\mathcal{N}F = -(\tilde\nabla_\Phi)^{\natural}F - 2\pi\nu_m\,i\,\overline{F}\,\vec u = 0 ,
$$

the bar being the complex conjugation of the coefficients and not the real structure $\flat$. The mass term combines a conjugation, the central $i$ and a right multiplication by $\vec u$, and it is not a scalar multiple of the field.

**Why the prescription attaches to the pair.** Under a constant central phase $F\mapsto\digamma_{\mathrm{cph}} F$ the two terms of the two-sided form scale differently,

$$
-(\tilde\nabla_\Phi)^{\natural}\left(\digamma_{\mathrm{cph}} F\right) = \digamma_{\mathrm{cph}}\left(-(\tilde\nabla_\Phi)^{\natural}F\right),
\qquad
-2\pi\nu_m\,i\,\overline{\digamma_{\mathrm{cph}} F}\,\vec u = \bar\digamma_{\mathrm{cph}}\left(-2\pi\nu_m\,i\,\overline{F}\,\vec u\right),
$$

and $\bar\digamma_{\mathrm{cph}}\ne\digamma_{\mathrm{cph}}$ for a non-real $\digamma_{\mathrm{cph}}$. The two-sided form therefore has **no continuous central phase symmetry**: its symmetry group is the real rescalings $F\mapsto rF$, $r\in\mathbb{R}^{\times}$. There is no phase to localize, so the minimal-coupling prescription cannot be transferred to it by replacing the gradient with the covariant derivative; coupling that form would be a different construction, which this article does not attempt.

The two forms carry the same operator content and are not the same statement: the mass term of the second is a conjugation and a right multiplication, and it is the place where the difference shows. That is why the biquaternion form of the coupling is not fixed by the free equation alone. The third object of the older literature, on which the central phase reaches the field one way on one part and the other way on the other, is named in the closing section and is not used as a tool anywhere in this article.

## Covariance of the Coupled Equation

The local transformation is

$$
\tilde{Ξ}_{2} = \digamma_{\mathrm{cph}}\,\tilde{Ξ}, \qquad \digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}}\tilde{Q}), \qquad \Gamma \ \text{real},
$$

together with $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$. The covariance is the same computation as in the minimal coupling article, repeated here because it is the justification of the prescription. The pair needs one Leibniz rule per member and one chain rule per member. The chain rules are

$$
\tilde\nabla_\Phi\digamma_{\mathrm{cph}} =\frac{2\pi i\,ϙ}{h}\left(\tilde\nabla_\Phi\Gamma\right)\digamma_{\mathrm{cph}} ,
\qquad
(\tilde\nabla_\Phi)^{\natural}\digamma_{\mathrm{cph}} =\frac{2\pi i\,ϙ}{h}\left((\tilde\nabla_\Phi)^{\natural}\Gamma\right)\digamma_{\mathrm{cph}} ,
$$

because $\digamma_{\mathrm{cph}}$ is a central scalar function and each derivative acts on it coefficient by coefficient. The first member then gives

$$
\begin{aligned}
\tilde\nabla_{\mathrm{gco},\Phi,2}(\digamma_{\mathrm{cph}}\tilde{Ξ}_{R})
&= \tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ}_{R}) +\frac{2\pi i\,ϙ}{h}\left(\tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma\right)(\digamma_{\mathrm{cph}}\tilde{Ξ}_{R}) \\
&= \digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ}_{R} +\frac{2\pi i\,ϙ}{h}\left(\tilde\nabla_\Phi\Gamma\right)\digamma_{\mathrm{cph}}\tilde{Ξ}_{R} +\frac{2\pi i\,ϙ}{h}\digamma_{\mathrm{cph}}\,\tilde{A}_{\Phi}\,\tilde{Ξ}_{R} -\frac{2\pi i\,ϙ}{h}\left(\tilde\nabla_\Phi\Gamma\right)\digamma_{\mathrm{cph}}\tilde{Ξ}_{R} \\
&= \digamma_{\mathrm{cph}}\left[\tilde\nabla_\Phi\tilde{Ξ}_{R} +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}_{R}\right] = \digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} .
\end{aligned}
$$

The two $\tilde\nabla_\Phi\Gamma$ terms cancel, and the central $\digamma_{\mathrm{cph}}$ moves to the left, past $\tilde{A}_{\Phi}$ and past the field. The second member repeats the computation with $\natural$ throughout, using $\tilde{A}_{\Phi,2}^{\natural} = \tilde{A}_{\Phi}^{\natural} - (\tilde\nabla_\Phi)^{\natural}\Gamma$:

$$
\begin{aligned}
\tilde\nabla_{\mathrm{gco},\Phi,2}^{\natural}(\digamma_{\mathrm{cph}}\tilde{Ξ}_{L})
&= (\tilde\nabla_\Phi)^{\natural}(\digamma_{\mathrm{cph}}\tilde{Ξ}_{L}) +\frac{2\pi i\,ϙ}{h}\left(\tilde{A}_{\Phi}^{\natural} - (\tilde\nabla_\Phi)^{\natural}\Gamma\right)(\digamma_{\mathrm{cph}}\tilde{Ξ}_{L}) \\
&= \digamma_{\mathrm{cph}}\,(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} +\frac{2\pi i\,ϙ}{h}\left((\tilde\nabla_\Phi)^{\natural}\Gamma\right)\digamma_{\mathrm{cph}}\tilde{Ξ}_{L} +\frac{2\pi i\,ϙ}{h}\digamma_{\mathrm{cph}}\,\tilde{A}_{\Phi}^{\natural}\,\tilde{Ξ}_{L} -\frac{2\pi i\,ϙ}{h}\left((\tilde\nabla_\Phi)^{\natural}\Gamma\right)\digamma_{\mathrm{cph}}\tilde{Ξ}_{L} \\
&= \digamma_{\mathrm{cph}}\,(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} .
\end{aligned}
$$

Both members are homogeneous, with the **same** factor $\digamma_{\mathrm{cph}}$:

$$
\boxed{\;\tilde\nabla_{\mathrm{gco},\Phi,2}\tilde{Ξ}_{R,2} = \digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R}, \qquad \tilde\nabla_{\mathrm{gco},\Phi,2}^{\natural}\tilde{Ξ}_{L,2} = \digamma_{\mathrm{cph}}\,(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L}\;}
$$

Consequently the **massless minimally coupled biquaternion Dirac equation is exactly covariant**:

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 0 \quad \Longleftrightarrow \quad \tilde\nabla_{\mathrm{gco},\Phi,2}\tilde{Ξ}_{R,2} = 0, \qquad
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 0 \quad \Longleftrightarrow \quad \tilde\nabla_{\mathrm{gco},\Phi,2}^{\natural}\tilde{Ξ}_{L,2} = 0 .
$$

It holds in every representative when it holds in one, and the phase of the field is not observable on its own. The common factor $\digamma_{\mathrm{cph}}$ is the point to keep, and it follows from $\digamma_{\mathrm{cph}}$ being a central *scalar*: $\natural$ negates the three spatial units and fixes the coefficients, so it leaves the scalar $\digamma_{\mathrm{cph}}$ alone.

**The second-order consequence.** The covariant derivative of the companion article satisfies the operator identity

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi} = \sum_{\imath\in\{t,x,y,z\}}  \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2} +\frac{2\pi i\,ϙ}{h}\tilde{F}
$$

(*The Covariant Derivative and Connection in Biquaternionic Form*), the scalar part being the covariant d'Alembertian and the vector part the curvature. Applying $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ to the first member of the massive pair and using the second gives

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\,(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 4\pi^{2}\nu_m^{2}\tilde{Ξ}_{R},
$$

that is,

$$
\left(\sum_{\imath\in\{t,x,y,z\}}  \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2} +\frac{i\,ϙ}{h}\tilde{F} - 4\pi^{2}\nu_m^{2}\right)\tilde{Ξ}_{R} = 0 ,
$$

a covariant wave equation with a curvature term. The corresponding statement for $\tilde{Ξ}_{L}$ carries $\tilde\nabla_{\mathrm{gco},\Phi}(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ in place of $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}$. The curvature term is the algebra element $\frac{2\pi i\,ϙ}{h}\tilde{F}$ multiplying the field; no further object is introduced, and the comparison of this second-order operator with the one of the older literature is a matter of display and is not made in this article.

**The constant-potential case, evaluated.** For constant $\tilde{A}_{\Phi}$ the curvature term vanishes, $\tilde{F}=0$, and the second-order operator is the free one with every component shifted at once,

$$
\nu_{\Phi,\imath}\ \longmapsto\ \nu_{\Phi,\imath}+\frac{ϙ}{h}A_{\imath} ,
$$

so the mass shell is **translated and not resized**. A uniform $A_t$ moves every level by $qA_t$ and leaves every spacing unchanged, and no constant $\tilde{A}_{\Phi}$ opens a gap: **the translation is the potential's, the gap is $\nu_m$'s**, and this is the shortest place to see that the two numbers in the equation do different jobs. Checked on a plane wave with $k=(1.3,\,0.9,\,-0.6,\,0.5)$ and $\frac{2\pi ϙ}{h}A=(0.35,\,0.14,\,-0.21,\,0.28)$: free part $3.11$, cross term $1.694$, quadratic part $0.2646$, total $5.0686$, equal to $\sum_{\imath}\left(\nu_{\Phi,\imath}+\frac{ϙ}{h}A_{\imath}\right)^2$ to machine precision, and the vector part of $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}$ vanishes below $10^{-16}$. A gap needs the off-diagonal $\nu_m$, which is why the mass is not an addition to the gradient at all.

## The Massive Case: Covariance and the Broken Relative Phase

The massive equation is where the mass term's role is decided, and with the linear pair it is benign. Suppose the minimally coupled massive equation holds in one representative:

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R} .
$$

Because $\tilde\nabla_{\mathrm{gco},\Phi}$ is covariant, the left-hand side of the transformed first equation is

$$
\tilde\nabla_{\mathrm{gco},\Phi,2}\tilde{Ξ}_{R,2} = \digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} ,
$$

and the right-hand side is the transformed mass term, which for a **linear** mass term carries the same factor:

$$
\nu_m\tilde{Ξ}_{L,2} = \nu_m\digamma_{\mathrm{cph}}\,\tilde{Ξ}_{L} .
$$

The two sides transform identically, because the central phase is a scalar and the mass is one. The same holds for the second equation, and with the **same** $\digamma_{\mathrm{cph}}$ rather than its conjugate: the factor is $\digamma_{\mathrm{cph}}$ for either member. The massive coupled equation is therefore **form-invariant** under the local phase, and it holds in every representative when it holds in one — exactly as in the massless case.

This is the biquaternion form of the standard fact that a mass term linear in the field is compatible with a local continuous $\mathrm{U}(1)$. The two parts of the field acquire the same phase; what the mass forbids is the opposite assignment of the two, as the section on the field records.

**What it is not.** The article does not declare the standard minimal coupling deficient, and with the linear mass term it does not need to: the massive sector is covariant on the same footing as the massless one. What the biquaternion form adds is the location of the coupling in the algebra — the covariant derivative acting by left multiplication, with the central phase passing through the linear mass and the relative phase broken instead. The residual question of the left-versus-right matter representation is the parent's, and is collected in the open questions below.

**The interpretation that is taken.** The parent's linear mass term is read here as the expression of an ordinary Dirac mass: a term that pairs the two parts of one element, and therefore carries the charge. The alternative reading — a mass term built on the real structure $\flat$, with no continuously charged massive field — remains available, but only for a different equation, one genuinely built on $\flat$; it is a statement about the algebra's real structure rather than about the parent, and it is where the companion articles on the neutrino and on the two kinds of mass continue the discussion.

## The Interaction Current and the Maxwell Source

Minimal coupling has a second half: the coupled field must **source** the electromagnetic field. In the biquaternion framework the sourced Maxwell equation is $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$, and the four-current $\tilde J_{\Phi}$ satisfies the integrability condition $Z\,\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}) = 0$, the biquaternionic form of charge conservation.

The natural candidate for the current of the Dirac field is the bilinear

$$
\tilde J_{\Phi,\mathrm{sp}} = i\,\tilde{Ξ}\,\tilde{Ξ}^* .
$$

Three of its properties are immediate and exact. It is **invariant**, because for a unimodular central phase

$$
\left(\digamma_{\mathrm{cph}}\tilde{Ξ}\right)\left(\digamma_{\mathrm{cph}}\tilde{Ξ}\right)^{*} = \digamma_{\mathrm{cph}}\,\tilde{Ξ}\tilde{Ξ}^*\,\digamma_{\mathrm{cph}}^{*} = |\digamma_{\mathrm{cph}}|^2\,\tilde{Ξ}\tilde{Ξ}^* = \tilde{Ξ}\tilde{Ξ}^* ,
$$

and it is **anti-Hermitian**, $\tilde J_{\Phi,\mathrm{sp}}^{*} = -\tilde J_{\Phi,\mathrm{sp}}$, hence an element of the material sector $\mathbb{B}_{\Phi}$ — the same sector as the four-current $ic\rho\,e_t + \vec J$ of the Maxwell article. The third property makes it a density candidate: the bilinear before the $i$ has the real scalar part

$$
\mathrm{Sc}\!\left(\tilde{Ξ}\tilde{Ξ}^*\right) = \|\tilde{Ξ}\|^2 \ \ge 0 ,
$$

the square of the topological norm, so the scalar part of $\tilde J_{\Phi,\mathrm{sp}}$ itself is $i\,\|\tilde{Ξ}\|^2$ — a positive imaginary number, of the $ic\rho$ form of a positive density with $c\rho = \|\tilde{Ξ}\|^2$. By these three tests it is a plausible current.

**It is not conserved.** The divergence of $\tilde J_{\Phi,\mathrm{sp}}$ in the $i r'_t$ convention is the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}}$,

$$
\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}}\right) = \frac{\partial}{\partial R_t}\mathrm{Sc}\left(\tilde J_{\Phi,\mathrm{sp}}\right) + \mathrm{div}\,\vec J,
$$

where $\vec J$ is the vector part of $\tilde J_{\Phi,\mathrm{sp}}$ — the quantity that would have to vanish on solutions. It does not, and one exact solution is enough to show it. Take

$$
\xi = \exp\left(iQ_x - Q_t\right), \qquad
\tilde{Ξ}_{R} = \tfrac12\,\xi\left(-e_t - i\vec e_x + \vec e_y + i\vec e_z\right).
$$

The element in brackets is constant, so the gradient acts on $\xi$ alone, and

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = \tfrac12\left(-e_t + i\vec e_x\right)\xi\left(-e_t - i\vec e_x + \vec e_y + i\vec e_z\right) = 0 ,
$$

the left factor $(-e_t+i\vec e_x)$ annihilating the right one term by term. The field is therefore a solution of the first member of the massless pair; its $L$ part is zero, so the second member holds as well, and it is a solution of the massless biquaternion Dirac equation. It is the $R$ part of $(\tilde\nabla_\Phi)^{\natural}\xi$ for this $\xi$. On it,

$$
\tilde J_{\Phi,\mathrm{sp}} = i\,\tilde{Ξ}_{R}\tilde{Ξ}_{R}^* = i\,e^{-2Q_t}\left(e_t + i\vec e_x\right),
\qquad
\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}}\right) = -2\,e^{-2Q_t},
$$

the scalar part of $\tilde J_{\Phi,\mathrm{sp}}$ being $i\,e^{-2Q_t}$, of the required $ic\rho$ form. The divergence is non-zero everywhere and equals $-2$ at the origin. The naive biquaternion product is therefore **not** the conserved electromagnetic current of the Dirac field. The sign of the bilinear does not help: $\tilde J_{\Phi,\mathrm{sp}}^{*} = -\tilde J_{\Phi,\mathrm{sp}}$, so passing to the conjugate flips the divergence to $+2\,e^{-2Q_t}$.

**What the algebra does not supply.** The field, its conjugate and the two products of the algebra are the only ingredients the algebra offers for a bilinear of this kind, and the one product of this form that is invariant and of the density sign fails the conservation test on an exact solution. The failure is therefore not an accident of the sign or of the normalization. Whether some other construction inside the algebra — a restriction to a subspace, a further factor of the field, a second field — gives a conserved object is not settled here; the question is open question 3. What can be said without a further construction is that the conserved current of the older literature is not a product of the field with its conjugate inside the algebra, and needs an ingredient outside it; that statement is made in the closing section, where the frame is written.

## An External Identity for the Source: The Mixed Invariant

The source term is the one element of the coupled system that the algebra has not supplied, and an outside treatment of a coupled biquaternionic Dirac field records an identity of exactly that kind. It is recorded here for its structure; it is an external result, not a development of the framework.

The source is A. I. Arbab, *Coupling of a biquaternionic Dirac field to a bosonic field*, arXiv:1708.06230v2. It works with a matter field and a background boson field, writing for them a Maxwell-like system in ordinary units, with matter electric and magnetic fields $\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}$ and $\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}$, matter charge and current densities $\rho_{\tilde\nabla_{\mathrm{gco}},\Phi}$ and $\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi}$, and boson potentials $\xi_g$ and $\vec A_g$. Taking the divergence of its Faraday-like equation and eliminating the matter fields with the other equations of its system, it obtains

$$
\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi} - \frac{1}{c^2}\,\vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}
= \mu_0\left(\vec A_g\cdot\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi} - \xi_g\,\rho_{\tilde\nabla_{\mathrm{gco}},\Phi}\right),
$$

where $\vec E_g = -\vec\nabla_\Phi\xi_g - \partial/\partial r'_t\,\vec A_g$ and $\vec B_g = \vec\nabla_\Phi\times\vec A_g$ are the boson's own electric and magnetic fields. The source cites its eqs. (5) and (8) for the elimination, and the residual form given below shows what the identity rests on, namely the whole four-equation system, the Ampère-like equation included. The identity is recorded as the source states it and is not re-derived here.

**What the identity says.** The left-hand side is a mixed invariant: the cross-contraction $\tfrac12\sum_{\imath,\jmath}F_{g,\imath\jmath}F_{\tilde{\nabla_{\mathrm{gco}}},\imath\jmath}$ of the two field strengths. Written on the fields it is $\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi} - \vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}/c^2$, which is $-I_{\mathrm{cross},1}/c^2$ with $I_{\mathrm{cross},1} = \vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi} - c^2\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}$ — the two-field analogue of the corpus's $I_1 = \vec E^2 - c^2\vec B^2$, which contracts one field strength with itself.

The right-hand side is the pairing of the boson potential with the matter source. The identity therefore says that once two fields are coupled, their mixed invariant is not free: it is fixed by the source, and fixed by a source built linearly from the potential and the four-current. It is a constraint on the source, not an independent field equation, and it is the shape of answer that Open Question 4 asks for.

The source notes the two-field coincidence, where the identity reads $\epsilon_0\vec E^2 - \vec B^2/\mu_0 = \xi\rho - \vec A\cdot\vec J$, that is, $\frac{1}{2\mu_0}\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath} = -\sum_{\jmath} A_{\jmath} J_{\jmath}$ in the $({+}{-}{-}{-})$ sign convention, the minus being that convention's; the mixed form above is the general one.

**Domain.** The matter fields of the source are built from its own biquaternion Dirac field, in its own conventions, and are read off a Maxwell-like system that costs one of the field's four coefficient components: the source fixes that component by a linear relation to the other three, and its Appendix B gives the modified system that replaces the relation, with an extra real field appearing in all four equations. The identity is therefore stated on the constrained system, and it concerns the source's field strengths, not the corpus's $\tilde{Ξ}$ or its $Z\,\tilde{J}_{\Phi}$.

Written as a residual, with the source's own residual combinations $r_5,\dots,r_8$ of its fields — the vectors $\vec r_6,\vec r_7$ and the scalars $r_5,r_8$ —

$$
\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi}  - \frac{1}{c^2}\vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi}  - \mu_0\left(\vec A_g\cdot\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi}  - \xi_g\rho_{\tilde\nabla_{\mathrm{gco}},\Phi}\right)
=\frac{h}{2\pi c\,ϙ}\,\vec\nabla_\Phi\cdot\vec r_6 + \vec A_g\cdot\vec r_7 - \frac{\xi_g}{c^2}\,r_5 -\frac{h}{2\pi c\,ϙ}\,\frac{\partial r_8}{\partial r'_t} ,
$$

the identity holds exactly on the solution set of the four equations and not for arbitrary fields: the right-hand side collects the four residuals, each with the weight its own equation carries, and vanishes when all four are imposed.

**Not adopted.** The same source carries three further claims, and none of them is used here. It reports an inertial mass and a "magnetic mass" as separately conserved; its own continuity equation has a vanishing right-hand side, and the split into two separately vanishing continuity equations is declared — "the continuity equation dictates that it split" — rather than derived, and the source states that no further definition of the magnetic mass is given. It reads the photon as carrying a magnetic charge, quotes the product of a magnetic and an electric charge as Dirac's quantisation rule, and reads that product as an uncertainty relation between two behaviours of one photon; the quantisation condition fixes the product $eg =2\,\pi\,\frac{h}{2\pi}\,c\,n$ of a magnetic and an electric charge, and says nothing about the state of a single photon. And it presents Wilczek's axion electrodynamics as a special case reached by matching the axion derivatives to the potentials, which is a matching and not a derivation. The corpus records the identity above and cites the source for that identity alone.

## What the Algebra Supplies and What It Only Transcribes

What the algebra forces and what it merely rewrites in its own notation are easily conflated, and the separation is worth making explicit before the open questions.

**What the algebra supplies.**

- *A canonical abelian coupling.* The symmetry group is the $*$-unitary part of the centre, and the centre is the only place a central phase can live. The $\mathrm{U}(1)$ that minimal coupling fixing conditions is attached to the algebra without a choice of representation, as the minimal coupling article establishes.
- *The covariant derivative as the localization of the phase.* The interaction term $\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}$ is not added by hand: it is the term the localized phase forces, and the connection it forces is exactly the potential biquaternion of the Maxwell article.
- *Exact covariance of the coupled equation*, in the massive case as well as the massless one, with the component operators $\tilde\nabla_{\mathrm{gco},\Phi,\imath}$ and the phase law $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ inherited unchanged.
- *The second-order equation with its curvature term.* The operator identity $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi} = \sum_{\imath}  \tilde\nabla_{\mathrm{gco},\Phi,\imath}^2 +\frac{2\pi i\,ϙ}{h}\tilde{F}$ turns the coupled pair into a covariant wave equation carrying $\frac{2\pi i\,ϙ}{h}\tilde{F}$ as a term, the curvature entering as an element and not as an extra structure.
- *A material-sector connection.* For a real phase function the connection stays in $\mathbb{B}_{\Phi}$, so the coupling respects the sector decomposition the framework is built on.
- *One addition, and it is this one.* Read as an entry of the array rather than as a term in an equation, the coupling is a single element in the diagonal slot, $B_{RR}=\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}$ and $B_{LL}=\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}^{\natural}$, with the mass in the off-diagonal pair. Of all the elements that can be placed in those slots, this is the only one a measurement requires: the potential is tested by the two Aharonov–Bohm phases, by the Josephson frequency, by the Landau degeneracy and by the Coulomb spectrum, while every other candidate shape is algebra without a measurement. The count is made here rather than cited: the shapes that fail the test — a real scalar in the diagonal slot, an imaginary spatial bivector, an imaginary pseudoscalar and an axial vector — are exact algebra and unmeasured physics, and they are not additions to the gradient in the sense of this article.

**What it only transcribes.**

- *The minimal-coupling principle itself.* The derivation is the standard global-to-local argument carried into the biquaternion algebra. The algebra supplies a home for it and makes the component structure transparent; it does not supply a reason for the connection to exist.
- *The value of the coupling.* The charge $ϙ$ is a parameter; the algebra does not fix it.
- *The standard results of the Dirac theory.* The conserved current, the non-relativistic limit and the gyromagnetic factor are properties of the equation the framework contains, obtained with a linear mass term; the framework transcribes them, and the companion articles on the electron and on the solutions compute them.

**The commutativity that makes this unambiguous — and the sector where it fails.** The whole prescription rests on a property used above without being named: for an internal symmetry group the substitution of the covariant derivative gives the same equation whether it is applied to the action or to the equation of motion, so it does not matter which of the two is made local. The reason is that the phase is a **central scalar**: it commutes with the gradient and with every element, so the localization and the variation cannot disagree. The property is not universal. When the transformation is not central — when it acts by an element of the algebra multiplying the field, as the Lorentz transformation of the vierbein formulation does — the two orders differ, because the gradient does not pass through a non-central factor, and the difference is the commutator of that factor with the gradient. J. Fredsted (arXiv:1906.12200v3, 2019) proves the mismatch for the gravitationally coupled fermion and constructs a world-index formalism in which it is removed, recorded in *Curved Spacetime and the Biquaternion Framework*. The consequence for this article is a boundary rather than a defect: the minimal-coupling prescription derived here is unambiguous **because** its symmetry group is internal and its phase central, and it must not be transferred to the gravitational sector unchanged, where the same prescription is a different and inequivalent construction.

**What is interpretation.** Reading the coupled equation as a Dirac field propagating in a background connection is a geometric interpretation. The algebraic content is the transformation law, the covariance of the coupled equation in both the massless and the massive case, and the explicit component form; the connection picture is a consistent interpretation of that content, as in the minimal coupling article.

## Open Questions

1. **The relative phase of the two parts.** The mass keeps the common central phase and breaks the relative one. Can the relative phase be made local, and does the framework's central-element structure supply anything analogous to the would-be Goldstone statement for the breaking? A mass term built on the antilinear real structure $\flat$ would be incompatible with a local common phase as well, and the companion on the neutrino takes that case up.

2. **The matter representation.** The minimal coupling produces a left-action covariant derivative; a right-action mirror is equally covariant, and the mixed insertion is not. Which side is the physical Dirac field multiplied from? The second member of the pair is the $\natural$-image of the first, so the algebra relates the two sides without choosing between them, and the choice is made where the field is placed, not by the equation. What fixes it inside the algebra?

3. **The interaction current.** The invariant bilinear $i\tilde{Ξ}\tilde{Ξ}^*$ is in $\mathbb{B}_{\Phi}$ but is not conserved: the exact solution $\tilde{Ξ}_{R} = \tfrac12\xi\left(-e_t - i\vec e_x + \vec e_y + i\vec e_z\right)$, with $\xi = \exp(iQ_x-Q_t)$, gives $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}}) = -2\,e^{-2Q_t}$. Is there a construction on the algebra, on a restricted subspace or with a further factor of the field, that is conserved? Or is the current irreducibly an object of a larger structure, as the older literature's construction suggests? Not settled here.

4. **The sourced system.** How does the Dirac current feed the biquaternionic Maxwell equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$, and does the coupled system close on the algebra? The integrability condition $Z\,\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}) = 0$ must be recovered from the current. The external identity of the section on the mixed invariant supplies the shape of an answer — the source contraction is fixed by the two field strengths — but it is stated for the source's own field strengths, not for $\tilde{Ξ}$, so it does not by itself close the corpus's system.

5. **The shared generator.** The internal phase $\exp(i\theta_{\mathrm{cph}})$ and the complex time coordinate $i r'_t$ both use the single element $i$ of $\mathbb{B}$. Is this identification content-bearing, or vacuous because the phase is central? (The minimal coupling article's open question.)

6. **The non-abelian extension.** When the connection becomes $\mathbb{B}$-valued it is no longer central, so it no longer commutes with the field, and the left/right question becomes sharp: the order of the factors is then part of the statement. The companions on the covariant derivative, on non-abelian fields and on the Yang–Mills equation place the field, but the choice is made there rather than forced.

7. **Empirical content.** As everywhere in the framework, the unresolved question is whether any of this yields a prediction distinguishing it from standard connection theory. The minimal coupling as presented is a reformulation; the framework-level question of empirical contact remains open.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, and the frame is named on the coordinate.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra, and they are used only in this section, as the frame in which the basis operators can be compared with the standard matrices.

Write $L_a\tilde{Ξ}=a\tilde{Ξ}$ and $R_b\tilde{Ξ}=\tilde{Ξ} b$ for the left and right multiplications, and $c(M)$ for the matrix of a basis operator in the basis of the sixteen products. The four gammas and $\gamma_5$ are single basis operators:

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad \gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad \gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad \gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad \gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad \gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad \gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad \gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad \gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z} .
$$

A single basis operator is a tensor $a\otimes b$ read through $L_aR_b$, so its coefficient matrix has rank one; the basis operators form the seven-dimensional cone $\operatorname{rank}c(M)\le1$, and every element of $M_4(\mathbb{C})$ is a sum of at most four of them.

$\gamma_5$ is the basis operator $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$, a pure right multiplier. Its side is the right slot, which is what makes it a chirality, and its eigenvalues are $\pm1$ with multiplicity two each: that is the statement that the two values are two.

The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The conserved current of the older literature.** The object that the previous sections cannot build is written here, once, in this display. The conserved current is the bilinear built with the generator basis operator of the coordinate $x_{\imath}$ — the basis operator $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$ — and with the adjoint row $\tilde{Ξ}^{\dagger}iR_{\vec e_x}$:

$$
j_{\imath} = \tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\,iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\,\tilde{Ξ} ,
$$

whose time component is $\tilde{Ξ}^{\dagger}\tilde{Ξ}$ and whose spatial components are $\tilde{Ξ}^{\dagger}\alpha_{\imath}\tilde{Ξ}$ with $\alpha_{\imath} = L_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_z}$. The ingredient that the algebra's own bilinears cannot supply is the adjoint row, which is built on the one-sided basis operator $iR_{\vec e_x}$ and lies outside the algebra. That is why $i\tilde{Ξ}\tilde{Ξ}^*$ cannot be the conserved current, and why the current is recorded in this section and nowhere else.

**The other form of the Dirac equation.** The third object of the older literature is the four-column form, on which the central phase multiplies the field one way on one part and the other way on the other, so that the vector phase and the relative phase exchange their roles. It is the carrier the closing sentence of *The Dirac Equation in Biquaternionic Form* names, and no construction of this article uses it: the algebra's own field carries the common phase, as the section on the field shows.

**The identities the corpus cites.** In the $\gamma$ reading, with $\varepsilon=(1,-1,-1,-1)$ the sign vector of the basis operators,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}
-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}
+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The contraction sums follow from the squares. No index is raised: the summed index carries the weight $\varepsilon_{\imath}$, so that $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4$ and $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha$.

## Summary

The minimal coupling of the biquaternion Dirac field to electromagnetism is the replacement of the gradient by the covariant derivative of the minimal coupling,

$$
\tilde\nabla_{\mathrm{gco},\Phi} = \tilde\nabla_\Phi +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}, \qquad \tilde\nabla_{\mathrm{gco},\Phi,\imath} = \frac{\partial}{\partial R_{\imath}} +\frac{2\pi i\,ϙ}{h}A_{\imath},
$$

acting by left multiplication on the field. The coupled equation is

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R},
$$

that is,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} +\frac{i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} +\frac{i\,ϙ}{h}\tilde{A}_{\Phi}^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R},
$$

with the interaction term $\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}$ that the localized central phase forces. In the massless case the two members decouple, $\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 0$ and $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 0$.

The **massless** and the **massive** coupled equations are both exactly covariant: with $\tilde{Ξ}_{2} = \exp(i\theta_{\mathrm{cph}})\tilde{Ξ}$ and $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$,

$$
\tilde\nabla_{\mathrm{gco},\Phi,2}\tilde{Ξ}_{R,2} = \digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R}, \qquad \tilde\nabla_{\mathrm{gco},\Phi,2}^{\natural}\tilde{Ξ}_{L,2} = \digamma_{\mathrm{cph}}\,(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L},
$$

the same factor $\digamma_{\mathrm{cph}}$ for either member, and the parent's linear mass term acquires that same factor, so $\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$ holds in every representative when it holds in one. The continuous $\mathrm{U}(1)$ of the massless theory survives the mass; what the mass breaks is the relative phase that multiplies the two parts oppositely. Squaring the pair gives the covariant wave equation

$$
\left(\sum_{\imath\in\{t,x,y,z\}}  \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2} +\frac{i\,ϙ}{h}\tilde{F} - 4\pi^{2}\nu_m^{2}\right)\tilde{Ξ}_{R} = 0 .
$$

The prescription attaches to the one-sided pair and not to the parent's two-sided form, because the two-sided form's mass term is a conjugation and a right multiplication and carries no continuous central phase to localize.

The interaction current is not a product of the field with its conjugate inside the algebra. The invariant, material-sector bilinear $i\tilde{Ξ}\tilde{Ξ}^*$ is not conserved on solutions of the massless equation: the exact solution $\tilde{Ξ}_{R} = \tfrac12\xi\left(-e_t - i\vec e_x + \vec e_y + i\vec e_z\right)$ with $\xi = \exp(iQ_x-Q_t)$ gives $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{sp}}) = -2\,e^{-2Q_t}$, while the scalar part of $\tilde J_{\Phi,\mathrm{sp}}$ has the required density form $i\,c\rho$. The conserved current of the older literature is not of this kind: it carries an adjoint built on a one-sided basis operator outside the algebra, and its form is recorded in the closing section with the other gamma-display statements. The pure-biquaternion form of the current, and the closure of the sourced system, are left as open questions, together with the choice of the left or right matter representation and the making local of the relative phase of the two parts.

One external result is recorded on the source side, and it is not a development of the framework: the identity of A. I. Arbab (arXiv:1708.06230v2), by which the mixed invariant of the two coupled field strengths is fixed by the pairing of the potential with the four-current. It is a constraint following from that source's own four equations, and the residual form in that section exhibits that dependence; it is not re-derived here, and its other claims are not adopted. It is recorded because it has the shape that Open Question 4 asks for, and because the corpus has no statement of that shape.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $\mathrm{Sc}(\tilde Q)$ | Scalar part: the coefficient of $e_t$, and half the trace in the frame of the closing section |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre of the algebra; source of the abelian symmetry group |
| $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}$ | Biquaternionic gradient (Dirac operator) |
| $(\tilde\nabla_\Phi)^{\natural} = e_t\partial/\partial R_t - \sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}$ | Quaternion-conjugate gradient |
| $\vec u$ | The declared unit of the frame, in the parent's two-sided form |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ | d'Alembertian |
| $\tilde{Ξ}$ | Biquaternion Dirac field, an element of $\mathbb{B}$ |
| $\tilde{Ξ}_{L}, \tilde{Ξ}_{R}$ | The two parts of the field; the subscript names one of two components and no more |
| $\tilde{Ξ}^{\flat} = -\tilde{Ξ}^*$, $\tilde{Ξ}^* = \overline{\tilde{Ξ}^{\natural}}$ | Anti-Hermitian conjugate of the field (the algebra's real structure; **not** the mass) |
| $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$ | Free biquaternion Dirac equation (massive chiral pair) |
| $\tilde{A}_{\Phi} = i\,a'_t\,e_t + \vec A$ | Connection = potential biquaternion (in $\mathbb{B}_{\Phi}$) |
| $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | Local transformation of the connection |
| $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ | Local central phase; $\Gamma$ real scalar |
| $\varsigma$ | A second central constant, in the relative phase $\tilde{Ξ}_{R}\mapsto\varsigma\tilde{Ξ}_{R}$, $\tilde{Ξ}_{L}\mapsto\varsigma^{-1}\tilde{Ξ}_{L}$ |
| $ϙ$ | Charge (coupling constant), not fixed by the algebra |
| $\tilde\nabla_{\mathrm{gco},\Phi} = \tilde\nabla_\Phi +\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}$ | Covariant derivative (left action) |
| $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural} = (\tilde\nabla_\Phi)^{\natural}+\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}^{\natural}$ | Its $\natural$-image; the operator of the second member of the pair |
| $\tilde\nabla_{\mathrm{gco},\Phi,\imath} = \partial/\partial R_{\imath} +\frac{2\pi i\,ϙ}{h}A_{\imath}$ | Components; $\partial/\partial R_t = -i\,\partial/\partial r'_t$ |
| $\tilde{F}$ | Field-strength biquaternion; $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi} = \sum_{\imath}  \tilde\nabla_{\mathrm{gco},\Phi,\imath}^2 +\frac{2\pi i\,ϙ}{h}\tilde{F}$ |
| $\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$ | Minimally coupled Dirac equation |
| $\frac{2\pi i\,ϙ}{h}\tilde{A}_{\Phi}\tilde{Ξ}$ | Interaction term |
| $\exp(2i\theta_{\mathrm{cph}})$ | Phase that an antilinear mass term would acquire under a local phase; the linear mass term acquires $\digamma_{\mathrm{cph}}$ instead |
| $\|\tilde{Ξ}\|^2 = \mathrm{Sc}(\tilde{Ξ}\tilde{Ξ}^*)$ | Euclidean modulus squared; real and $\ge 0$, the sum of the four squared coefficient moduli |
| $\tilde J_{\Phi,\mathrm{sp}} = i\tilde{Ξ}\tilde{Ξ}^*$ | Naive bilinear; invariant, in $\mathbb{B}_{\Phi}$, **not conserved** |
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | Four-current; the Maxwell source is $Z\,\tilde J_{\Phi}$ |
| $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ | Biquaternionic Maxwell equation |
| $c = 1/\sqrt{\epsilon\mu}$ | Speed of light in the medium |
| $r_5,\dots,r_8$ | The external source's own residual combinations of its fields (scalars $r_5,r_8$, vectors $\vec r_6,\vec r_7$) |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](../../../articles_physics/the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the original equation and the minimal coupling.
- Hermann Weyl, "Elektron und Gravitation," *Zeitschrift für Physik* **56** (1929) 330–352, for the origin of the local phase and the minimal coupling.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the standard treatment of minimal coupling, the conserved current, and the non-relativistic limit.
- M. E. Peskin and \tilde\nabla_{\mathrm{gco},\Phi}. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), and S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the standard abelian and non-abelian connection coupling.
- Claude Itzykson and Jean-Bernard Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the Majorana and Dirac mass terms and the fermion-number symmetry.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the identification of the biquaternion algebra with the even part of $\mathrm{Cl}_{1,3}$ and the relation of the timelike generator to the even subalgebra.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the gauge-theoretic interpretation of the covariant derivative in geometric algebra.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original formulation of the Dirac equation in spacetime algebra.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component calculus and the Dirac adjoint.
- J. Fredsted, "Obtaining consistent Lorentz gauging for a gravitationally coupled fermion," arXiv:1906.12200v3 [physics.gen-ph] (2019), for the external result recorded in *What the Algebra Supplies and What It Only Transcribes*: that for the Lorentz symmetry group of the standard vierbein coupling, localization and the Euler–Lagrange variation do not commute, which is what makes the internal-gauge commutativity this article relies on a restriction and not a truism. Cited as an external claim; the gravitational construction is recorded in *Curved Spacetime and the Biquaternion Framework*.
- A. I. Arbab, "Coupling of a biquaternionic Dirac field to a bosonic field," arXiv:1708.06230v2 (2017), for the external identity recorded in *An External Identity for the Source: The Mixed Invariant*: with a background boson field $g$ and a matter field $\tilde\nabla_{\mathrm{gco},\Phi}$, the mixed invariant of the two field strengths obeys $\vec B_g\cdot\vec B_{\tilde\nabla_{\mathrm{gco}},\Phi} - c^{-2}\vec E_g\cdot\vec E_{\tilde\nabla_{\mathrm{gco}},\Phi} = \mu_0(\vec A_g\cdot\vec J_{\tilde\nabla_{\mathrm{gco}},\Phi} - \xi_g\rho_{\tilde\nabla_{\mathrm{gco}},\Phi})$, a consequence of the source's own four Maxwell-like equations, recorded with the residual form that exhibits that dependence. Cited for that identity alone; the source's magnetic-mass, single-photon-charge and axion-reduction claims are not adopted.
- Companion articles: [The Minimal Coupling in Biquaternionic Form](../../../articles_physics/the-minimal-coupling-in-biquaternionic-form.html); [The Covariant Derivative and Connection in Biquaternionic Form](../../../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html); [Maxwell's Equations in the Biquaternionic Formulation](../../../articles_physics/maxwells-equations-in-the-biquaternionic-formulation.html); [The Dirac Equation in Biquaternionic Form](the-dirac-equation-in-biquaternionic-form.html); [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html); [The Electron in Biquaternionic Form](the-electron-in-biquaternionic-form.html); [The Neutrino and Majorana Fermions in Biquaternionic Form](../../../articles_physics/the-neutrino-and-majorana-fermions-in-biquaternionic-form.html); [Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form](antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html); [Canonical Quantization of the Biquaternion Dirac Field](canonical-quantization-of-the-biquaternion-dirac-field.html); [Canonical Quantization of the Biquaternion Maxwell Field](canonical-quantization-of-the-biquaternion-maxwell-field.html); [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html); [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html).
