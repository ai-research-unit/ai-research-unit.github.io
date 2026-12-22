# __The Density and the Action of the Free Layer: The Four Lines and the Quadratic Action__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-density-and-the-action-of-the-free-layer_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Fields article states the roster and the term list; the Field Equation article varies the
action. What is the density that lies between them, how is it assembled from the surviving rows, and what
does integrating it add? The question has a short answer and a long one. The short answer is that the density is four
quadratic lines and the action is its four-volume integral. The long answer is the reason the four lines are the
whole content and the reason the integral adds nothing to the count.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{free}}
=-\tfrac14\sum_{a=1}^{8}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}
+\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2
-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
+M_W^2W_{+,\imath} W_{-,\imath}+\tfrac12M_Z^2Z_{\imath} Z_{\imath} .\;}
$$

Every term is quadratic; every coefficient is a mass or a normalisation; no coupling appears. The four lines are the
gauge line, the fermion line, the scalar line and the mass line, and the action is the integral of their sum.

**Where the result sits.**
This is the third rung. [The Origin article](origin-of-the-model-the-de-gauging.html) states the surgery and the
ray; [the Fields article](the-fields-and-admissible-terms-of-the-free-layer.html) states the roster and the
terms; this article assembles the density and the action; [the Field Equation
article](the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html) varies the action. The
density is the object the remaining thirteen rungs act on.

**What the article does not do.** It does not derive the free equations; the next rung does. It does not add a
boundary term or a gravity coupling; the frame is flat and the measure is the flat measure. It writes the density,
integrates it, computes its stress and states what the integral does not change.

## The Four Lines

**The gauge line.** The gauge line is the sum of the four curvature squares and the two vector masses:

$$
\mathcal L_1=-\tfrac14\sum_{a=1}^{8}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}+\tfrac12M_Z^2Z_{\imath} Z_{\imath} .
$$

The curvatures are built from the ordinary derivative, because the connection has been set to zero. The gluon
curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath}G_{c,\jmath}$, and the
structure-constant term multiplies $g_s$; at $g_s=0$ the curvature is Abelian. The same is true of the $W$ curvature.
The $Z$ and photon curvatures are Abelian from the start.

The coefficients $\tfrac14$ and $\tfrac12$ are the normalisations of the generators and the complex-field
normalisation. The mass terms carry $M_W^2$ and $\tfrac12M_Z^2$, and the relative $\tfrac12$ is the same complex-field
normalisation: $W_{\pm}$ is complex, $Z$ is real.

**The fermion line.** The fermion line is the sum of the twelve Dirac kinetic terms and masses:

$$
\mathcal L_{1/2}=-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)} - \sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f .
$$

The derivative is ordinary, because the gauge field has been removed from the covariant derivative. The mass term is
the only place the Yukawa block survives: the $h\bar ff$ coupling is deleted, and the mass is kept.

**The scalar line.** The scalar line is the kinetic term and the mass:

$$
\mathcal L_0=\tfrac12\partial_{\imath} h\,\partial_{\imath} h-\tfrac12m_h^2h^2 .
$$

The potential is absent. In the display the potential is
$\lambda(H^\dagger H-v^2/2)^2$, and its expansion produces $h^3$, $h^4$, $hVV$ and $hhVV$; all four are deleted, and
the surviving quadratic part is the mass term.

**The mass line.** The mass line is not a separate sum; it is the collection of the mass parameters that the three
lines carry: the nine fermion masses, \(m_h\), \(M_W\) and \(M_Z\). The line is printed separately in the ledger
because the parameter count is the case's check, and the count is ten.

## The Action

The action is the integral of the density over the four-volume:

$$
S_{\mathrm{free}}=\int\mathrm d^4r\,\mathcal L_{\mathrm{free}},
\qquad
\mathcal L_{\mathrm{free}}=\mathcal L_1+\mathcal L_{1/2}+\mathcal L_0 .
$$

The measure is the flat measure of the frame, $\mathrm d^4r=\mathrm d r_t\,\mathrm d r_x\,\mathrm d r_y\,\mathrm d r_z$,
and each coordinate is a length. The density has dimension four (energy per volume), and the measure has
dimension four (length to the fourth), so the action has dimension one in the units where $\frac{1}{2\pi}=1$; with $\frac{1}{2\pi}$
kept, the action has the dimension of $\frac{1}{2\pi}$.

The integral is linear. Every count of the density survives it: the terms, the vertices, the spin blocks, the folded
rows and the parameters are counts of the integrand, and not one of them is a count of the integration. The integral
adds the boundary data and the variational principle; it does not add a term.

The integral is also the reason the action is the object the later rungs use. The variation is a functional
derivative of the action; the propagator is the inverse of the quadratic form the action defines; the phase is the
exponential of the action. None of these exists for the density alone.

## The Stress

The stress is the response of the action to a translation of the frame. Because the density does not depend on the
coordinates explicitly, the stress is conserved:

$$
\partial_{\imath} T_{\imath\jmath}=0 .
$$

The stress is the sum of the three lines' stresses. The gauge line's stress is

$$
T^{(\mathrm g)}_{\imath\jmath}
=-G_{a,\imath\alpha}G_{a,\jmath\alpha}-\tfrac14\delta_{\imath\jmath}G^2
-W_{+,\imath\alpha}W_{-,\jmath\alpha}-\tfrac12\delta_{\imath\jmath}W_{+}W_{-}
+\cdots,
$$

with the mass terms contributing $\delta_{\imath\jmath}$ times the mass Lagrangian. The fermion line's stress is

$$
T^{(\mathrm f)}_{\imath\jmath}
=\tfrac{i}{2}\left(i\bar{\tilde{Ξ}}\,\vec e_{\imath}(\partial_{\jmath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}
-\partial_{\jmath}\left(i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}\right)\right)-\delta_{\imath\jmath}\mathcal L_{1/2},
$$

and the scalar line's stress is

$$
T^{(\mathrm s)}_{\imath\jmath}
=\partial_{\imath} h\,\partial_{\jmath} h-\delta_{\imath\jmath}\mathcal L_0 .
$$

There is no exchange term between the lines, because there is no vertex through which they could exchange energy or
momentum. The conservation is therefore line by line, not only in total. This is the stress's version of the
no-vertex statement: in the display the lines exchange energy through the gauge vertices, and the divergence of each
line's stress is a source term; in the free layer the source term is zero.

The trace of the stress is the sum of the lines' traces. The gauge line's trace vanishes for the massless vectors and
is proportional to the mass squared for the massive ones; the fermion line's trace is proportional to the mass; the
scalar line's trace is proportional to the mass squared. The trace is not zero because the masses are kept. In the
display the trace is the conformal anomaly's classical part; in the free layer it is the mass terms' contribution, and
it is the case's one conformal statement.

## The Variation

The variation of the action is the functional derivative with respect to each field. The four variations are
independent because the lines are independent.

**The vector.** Varying $A_{\imath}$ in the gauge line gives

$$
\frac{\delta S}{\delta A_{\jmath}}
=\partial_{\imath} F_{\imath\jmath}+m^2A_{\jmath}=0,
$$

which is the Proca equation for the massive vectors and Maxwell's equation for the massless ones. The relative sign of
the two terms is the one that makes the dispersion $k^2=m^2$ and the energy positive.

**The fermion.** Varying $\bar{\tilde{Ξ}}_f$ gives the Dirac equation:

$$
\frac{\delta S}{\delta\bar{\tilde{Ξ}}_f}
=\left(-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}-m_f\right)\tilde{Ξ}_f=0 .
$$

The variation with respect to $\tilde{Ξ}_f$ gives the conjugate equation.

**The scalar.** Varying $h$ gives the Klein–Gordon equation:

$$
\frac{\delta S}{\delta h}
=-\Box h-m_h^2h=0 .
$$

The $\Box$ here is the real-time d'Alembertian, $\partial^2/\partial t^2-\nabla^2$. The series' $\Box_\Phi$ is its
negative, so the same equation reads $(\Box_\Phi-m_h^2)h=0$, which is the form the table prints; the two are one
equation and not two. The Proca row is read the same way: with the real-time writing the row's pole is $k^2=M^2$,
which is the propagator the Chain rung prints.

The three variations are the three block types. The fourth block type, the topological term, is absent, so it has no
variation.

The variations are linear in the fields, because the action is quadratic. A linear equation has the free solutions,
and the free solutions are the plane waves the next rung solves. The linearity is the case's exactness: there is no
nonlinear term to iterate and no perturbative expansion to truncate.

## The Equations

The four equations are:

| field | the equation |
|---|---|
| photon, gluons | $\partial_{\imath} F_{\imath\jmath}=0$ |
| $W_{\pm}$, $Z$ | $\partial_{\imath} F_{\imath\jmath}+M^2A_{\jmath}=0$ |
| fermions | $(-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}-m_f)\tilde{Ξ}_f=0$ |
| scalar | $(\Box-m_h^2)h=0$ |

The equations are the content the next rung solves. The density article states them because the variation is the
density's output; the field-equation article solves them and states their dispersions.

## What the Density Does Not Decide

The density does not decide the couplings, because they are set to zero. It does not decide the vertices, because
they are deleted. It does not decide the tower, because the tower is above dimension four. It decides the masses and
the kinetic terms, and nothing else.

The density is therefore the complete content of the free layer. Every other rung reads it; none adds to it. The
statement is the case's closure: the kept rows are the whole density, and the density is the whole action's
integrand.

## The Composition with the Mass Terms

The mass terms are the one place where the composition with the display is visible. In the display the vector masses
are the images of \(g\), \(g_{\mathrm Y}\) and \(v\); in the free layer they are the parameters \(M_W\) and \(M_Z\).
The composition is the statement that the same numbers appear in both, and that the free layer keeps the numbers and
drops the derivation.

The fermion masses are the eigenvalues of the Yukawa matrix; in the free layer they are the parameters of the Dirac
equations. The scalar mass is the curvature of the potential; in the free layer it is the parameter of the
Klein–Gordon equation. The three kinds of mass are the three ways the display's parameters become the case's
parameters.

The composition does not add a term. It changes the status of a term: what was a derived quantity becomes a
parameter. The change of status is the case's content, and it is why the free layer is a case of the density and not a
limit of it.

## Five Checks

**The term check.** Every term of the density is quadratic and dimension four. The kinetic terms, the mass terms and
the normalisations are the whole list.

**The parameter check.** The density carries ten parameters: the nine fermion masses and \(m_h\), with \(M_W\) and
\(M_Z\) as Proca masses. No coupling appears.

**The stress check.** The stress is conserved line by line, because there is no exchange vertex. The trace is
proportional to the masses and is not zero.

**The variation check.** The variation gives the four free equations: Maxwell, Proca, Dirac and Klein–Gordon.

**The integral check.** The action is the four-volume integral of the density. The integral is linear and adds no
term to the counts.

## Summary

The free density is four quadratic lines: the gauge kinetic with the Proca masses, the fermion kinetic and mass, the
scalar kinetic and mass, and the mass parameters. The action is its four-volume integral. The stress is conserved
line by line, the trace is proportional to the masses, and the variation gives the four free equations. The density
decides the masses and the kinetic terms and nothing else.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_1,\mathcal L_{1/2},\mathcal L_0$ | the gauge, fermion and scalar lines |
| $G_{a,\imath\jmath},F_{\imath\jmath},Z_{\imath\jmath},W_{\pm,\imath\jmath}$ | the gauge curvatures |
| $M_W,M_Z,m_f,m_h$ | the masses |
| $S_{\mathrm{free}}$ | the free action |
| $T_{\imath\jmath}$ | the stress |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the quadratic action and the free equations.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge University Press, 1995), for the stress tensor and its conservation.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the variation of a quadratic action and the Proca equation.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the four-line decomposition of the free density.
