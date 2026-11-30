# __The Dirac–Maxwell Correspondence in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-dirac-maxwell-correspondence-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the biquaternion algebra the massless Dirac equation in the member written $R$ and the source-free Maxwell equation are one equation, $\tilde\nabla_\Phi\tilde\Xi_R=0$ and $\tilde\nabla_\Phi\tilde F=0$, differing only in the object they act on — and everything the correspondence carries, including the mass term, the static medium dictionary, the time-harmonic condition and Lanczos's reading, follows from that identity of form without ever identifying the two fields.

**Symbols:** $\mathbb B$ the biquaternion algebra, $\tilde\nabla_\Phi$ the corpus gradient with $(\tilde\nabla_\Phi)^{\natural}$ its conjugate; $\tilde\Xi_R,\tilde\Xi_L$ the two chirality parts of the Dirac field, $\tilde F$ the field-strength biquaternion living in the algebra's vector part; $\nu_m=\frac{mc}{h}$ the mass wave number with $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\flat$ the algebra's real structure; $\vec E,\vec H$ the electric and magnetic fields, $\epsilon,\mu$ the permittivity and permeability, $G,G_2$ their logarithms, $g$ the Dirac potential, $D$ the Moisil–Theodorescu operator; $\alpha$ the time-harmonic parameter, $E$ the energy, $\omega$ the angular frequency, $\nu_\Phi$ the Maxwell wave number, $f_{\mathrm{frq}}$ the frequency; $p$ the momentum; $\tilde Q_1,\tilde Q_2$ Lanczos's two quaternions, $D$ his Dirac spinor, $\tilde\Pi_{\mathrm{id}}$ the projector along the unit vector $\vec u_{\mathrm{sp}}$.

## The Load-Bearing Ideas

### 1. The identity of form, and its exact scope

The massless Dirac equation of the $R$ member and the homogeneous biquaternion Maxwell equation are the same equation written for two objects: the operator is the same element, it multiplies on the same side, and the difference between the two equations is not in the equation. The difference is what the object is — in the Maxwell case the field is the field-strength biquaternion $\tilde F$, which lives in the vector part of the algebra; in the Dirac case it is the fermion field $\tilde\Xi_R$, a general element carrying the plus letter of the pair — and the $L$ member has the conjugate form $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=0$. The structural identity is the algebraic content of the statement that both fields are read in the same algebra, and it claims only what the multiplication table gives: two objects, one operator, one side. The article does not claim that the Dirac and electromagnetic fields are identified: they are different objects of one algebra, a general element against a vector, and no line equates them; what they share is the operator and, in the dictionary, the coefficients.

### 2. The mass term has no Maxwell counterpart

The mass term is the one term of the Dirac equation with no Maxwell analogue, and in the biquaternion formulation it is the linear pairing of the pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$: a central left coefficient together with a two-sided conjugation with a right direction. The framework does not derive the Higgs mechanism; it provides a compact notation for the mass term once the mechanism is assumed. The conjugation $\flat$ is a separate object — the algebra's real structure — and is not the mass term.

### 3. Three comparisons, one identity and two conditions

| comparison | what it produces | status |
| --- | --- | --- |
| identity of form | one operator, two objects, one side | no condition |
| static medium | $\epsilon=\exp(2G(r_x))$, $G(r_x)=\int g(r_x)\mathrm dr_x$ | a statement about coefficients, not fields |
| time-harmonic field | $4\pi^{2}\nu_\Phi^{2}=\alpha^{2}$ | a condition, giving $E^{2}=\frac{h^{2}}{4\pi^{2}}\omega^{2}+m^{2}c^{4}$ |

The static sourceless Maxwell system of an isotropic inhomogeneous medium, $\operatorname{rot}\vec H=0$, $\operatorname{rot}\vec E=0$, $\operatorname{div}(\epsilon\vec E)=0$, $\operatorname{div}(\mu\vec H)=0$, carries its position dependence only through the two divergence equations, and on the normalised fields $\vec E_{\mathrm n}:=e^{G}\vec E$ and $\vec H_{\mathrm n}:=e^{G_2}\vec H$ it becomes the carrier identity $D\vec E_{\mathrm n}+\vec E_{\mathrm n}\vec G=0$ and $D\vec H_{\mathrm n}+\vec H_{\mathrm n}\vec G_2=0$ with $\vec G=\operatorname{grad}G$ and $\vec G_2=\operatorname{grad}G_2$, read in the static case where no time coordinate is present. The identification is about coefficients and not about fields: the potential is half the logarithmic derivative of the permittivity, so $\epsilon=\exp(2G)$ with $g$ the Dirac potential; and the source's own forms of the two reduced operators are partly illegible in the scan, only the legible part being recorded. For the time-harmonic comparison the massive quaternionic equation is read with $\alpha=-(\frac{iE}{hc}\vec e_x+\vec e_y2\pi\nu_m)$, the massless case being vacuum Maxwell; the decomposition $\vec\nabla_\Phi f+f\alpha=\frac12(\vec\nabla_\Phi f+fk_\Phi)(e_t+\alpha/\nu_\Phi)+\frac12(\vec\nabla_\Phi f-fk_\Phi)(e_t-\alpha/\nu_\Phi)$ holds in both directions, with the two terms genuine projections of the two Maxwell pairs, if and only if $4\pi^{2}\nu_\Phi^{2}=\alpha^{2}$. Since $\alpha^{2}=\frac{(2\pi)^{2}E^{2}}{h^{2}c^{2}}-4\pi^{2}\nu_m^{2}$, the condition is $\frac{\omega^{2}}{c^{2}}=\frac{(2\pi)^{2}E^{2}}{h^{2}c^{2}}-4\pi^{2}\nu_m^{2}$, i.e. $E^{2}=\frac{h^{2}}{4\pi^{2}}\omega^{2}+m^{2}c^{4}$, which with the de Broglie relation $hf_{\mathrm{frq}}=pc$ is the relativistic dispersion relation $E^{2}=p^{2}c^{2}+m^{2}c^{4}$; and the massless (neutrino) case needs no condition at all.

### 4. The Lanczos route: Maxwell with feedback

Lanczos derived Dirac's equation in his 1929 articles from the coupled biquaternion system $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_22\pi\nu_m$ and $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_12\pi\nu_m$, comparing it with the biquaternion Maxwell equation $\tilde\nabla_\Phi\tilde F=-4\pi\tilde J_\Phi$: the first equation is Maxwell's, and the second is a feedback equation. The corpus's chiral pair is the same equation in chiral variables, and the superposition $D=\tilde Q_1\tilde\Pi_{\mathrm{id}}+\tilde Q_2^{*}\bar{\tilde\Pi_{\mathrm{id}}}$, with $\tilde\Pi_{\mathrm{id}}$ the projection along a unit vector $\vec u_{\mathrm{sp}}$ and $\bar{\tilde\Pi_{\mathrm{id}}}$ its conjugate, gives $\tilde\nabla_\Phi D=D^{*}i\vec u_{\mathrm{sp}}2\pi\nu_m$, strictly equivalent to Dirac's equation. The unit vector on the right is the point: it is the spin quantization axis, and it shows that Dirac's equation singles out an arbitrary direction — which is why the identity of form is not an artifact of the notation but a statement about matter.

### 5. What is left open

Three questions remain: whether there is a deeper sense in which the photon and the electron are the same biquaternion field in different presentations; how the minimal coupling $\partial/\partial R_\imath\to\partial/\partial R_\imath+i(2\pi e/h)A_\imath$ fits the correspondence, which the framework does not supply; and whether the correspondence has the square-root form the modern amplitude programme gives it. These questions are open, and the article's claim is only that one operator $\tilde\nabla_\Phi$ generates both equations.

## Five-Sentence Summary

1. The massless Dirac equation in the $R$ member and the source-free Maxwell equation are the same operator acting on the same side, differing only in the object — a general element against a vector of the algebra.
2. The mass term is the one Dirac term with no Maxwell analogue, written as a central left coefficient plus a two-sided conjugation, and the framework does not derive the Higgs mechanism or confuse $\flat$ with the mass term.
3. The static medium comparison expresses the Dirac potential as half the logarithmic derivative of the permittivity, a statement about coefficients rather than fields.
4. The time-harmonic comparison yields the condition $4\pi^{2}\nu_\Phi^{2}=\alpha^{2}$, which is exactly $E^{2}=p^{2}c^{2}+m^{2}c^{4}$, while the massless case needs no condition.
5. Lanczos's coupled system is Maxwell with a feedback equation, and its projection along an arbitrary spin axis reproduces Dirac's equation, leaving open the deeper identity, minimal coupling and the square-root form.

## One-Sentence Version

The Dirac–Maxwell correspondence is an identity of differential form — one operator, one side, two objects — from which the mass term's isolation, the medium dictionary, the dispersion condition $E^{2}=p^{2}c^{2}+m^{2}c^{4}$ and Lanczos's spin-axis reading all follow, without any identification of the two fields.

## What This Simplification Omits

- The scan-legibility qualifications in full, the derivation of the carrier identity, the printed-power discrepancy remark, the summary-of-notation table and the further-reading list.

Kept: the claim; the symbol list; the identity of form with its scope; the mass term and the Higgs/$\flat$ caveats; the three-comparison table with the medium coefficients and the dispersion condition; Lanczos's system and the spin axis; and the open questions.
