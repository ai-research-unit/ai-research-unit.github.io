# __Frame and Metric Conventions (simplified)__

----> <a href="../articles_physics/frame-and-metric-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A *frame* in the series is a choice of coordinates on the biquaternion space — there are two, the $\mathbb{B}$ frame and the $\mathbb{B}_{\Phi}$ frame, and every display is written in one of them — while the *metric* is one object, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, the same in both frames, so that the minus a reader sees in a Minkowski interval is never a metric sign but the square of the $i$ in $Q_t=iq'_t$ ($q'_t$ the material time), made once on the time slot.

A reader who mixes the two frames changes a sign or a factor of $i$ and has no way to see it in the result. The article is read after the algebra-and-element conventions and before the matrix-representation conventions, and uses no left or right multiplication and no explicit array.

## The Load-Bearing Ideas

### 1. A frame is a coordinate, not part of the object

A frame is a rule that turns an element into four labelled components, together with a stated law for passing to another such rule; the object is what the rule leaves fixed. The coordinate is part of the frame, not a separate choice: each frame carries its interval, and the two intervals differ by the one $i$ inside a coefficient, while the metric is $\delta_{\imath\jmath}$ in both. The test of a frame statement is that it names the frame and its coordinate; the test of an invariant statement is that it does not. A coordinate taken from one frame and read in the other is an object of neither, and no algebraic check detects it.

$Q_{\imath}$ stays the name of the complex coordinate and $x_{\imath}$ the name of the real one; the frame name and the coordinate name are separate. No $r$ attaches to $Q$: the material reading is $Q_t=iq'_t$ with $q'_t=r'_t$ (written $x_0$ in the real chart) and $Q_{\imath}=q_{\imath}=r_{\imath}$ (written $x_{\imath}$). The frame is named on the coordinate and never on the array — the four values of the Clifford map are one set of arrays, the same in both frames.

### 2. The $\mathbb{B}$ frame: complex coefficients, Euclidean form

The $\mathbb{B}$ frame reads the four coefficients with no reality condition,

$$
\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_{\imath}\in\mathbb{C},
$$

and its interval is the quaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, with every coefficient $+1$ and the value complex in general. The tuple is a coefficient tuple, not a real sign pattern; signs appear only when a sector is imposed. On real coefficients this is the ordinary Euclidean metric — positive definite, no direction singled out — and in general it is the complexified Euclidean form. A Lorentzian sign pattern is not a property of this frame.

The two real sectors are conditions on these coefficients, not other frames. On $\mathbb{B}_{\Phi}$, with $Q_t=iq'_t$ (that is $q'_t=r'_t$) and $Q_{\imath}=q_{\imath}$, the norm reads $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$; on $\mathbb{B}_{\Psi}$, with $Q_t=q_t=h_t$ and $Q_{\imath}=iq'_{\imath}=ih'_{x_k}$, it reads $h_t^{2}-{h'_{x}}^{2}-{h'_{y}}^{2}-{h'_{z}}^{2}$. The metric is $\delta_{\imath\jmath}=(1,1,1,1)$ throughout, and on $\mathbb{B}_{\Phi}$ the interval is still the plain sum $\sum_{\imath}Q_{\imath}^{2}$, read on the complex coefficient $Q_t=iq'_t$.

### 3. The $\mathbb{B}_{\Phi}$ frame: the same frame in a real coordinate

The material real coordinate is

$$
x_0=r'_t,\qquad x_1=r_x,\qquad x_2=r_y,\qquad x_3=r_z,
$$

with $r'_t,r_{\imath}$ real and all four of one dimension, a length. It is the $\mathbb{B}$ frame restricted to $\mathbb{B}_{\Phi}$ — not a second universe and not a second algebra — and its one change is the time coordinate: $Q_t=iq'_t$ becomes the real $x_0=r'_t$, so a display writes $r'_t$ with no $i$ attached. The $i$ does not disappear; its square becomes the sign of the time term, so the interval reads $-x_0^{2}+x_1^{2}+x_2^{2}+x_3^{2}$, with one minus on time and none on space. The sign is now explicit in the coordinate, and no metric is written. The purpose of the frame is display — familiar equations in their familiar shape — and nothing is added to the content.

| | $\mathbb{B}$ frame | $\mathbb{B}_{\Phi}$ frame |
|---|---|---|
| coordinate | $Q_{\imath}\in\mathbb{C}$; on $\mathbb{B}_{\Phi}$, $Q_t=iq'_t$ | the same $Q_{\imath}$; on $\mathbb{B}_{\Phi}$, $x_0=r'_t$ and $Q_t=iq'_t$ |
| interval | coefficients $(1,1,1,1)$, complex in general | $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ on $\mathbb{B}_{\Phi}$ |
| metric | $\delta_{\imath\jmath}=(1,1,1,1)$ | $\delta_{\imath\jmath}=(1,1,1,1)$ |
| plain weight $\varepsilon$ | $(1,-1,-1,-1)$ | $(1,-1,-1,-1)$ |
| squares of the four units | $\mathrm{Sc}(e_t^{2})=+1$, $\mathrm{Sc}(\vec e_{\imath}^{2})=-1$ | the same |

### 4. One metric, one weight, and they are two different objects

The metric is $\delta_{\imath\jmath}=(1,1,1,1)$ in both frames; it is the coefficient tuple of $\sum_{\imath}Q_{\imath}^{2}$, and it has real coefficients everywhere. The $i$ is never put into the metric: what changes is which coordinate carries the $i$ — on the material case it is $Q_t$, in the $\mathbb{B}_{\Phi}$ frame it is none. A metric with an $i$ in it is not a metric of this series.

The plain weight is a different object, and it is an invariant: $\mathrm{Sc}(e_t^{2})=+1$ and $\mathrm{Sc}(\vec e_{\imath}^{2})=-1$, that is $\varepsilon=(1,-1,-1,-1)$, hold in both frames, so the weight belongs to the product and not to a frame. A reader who carries the weight from one frame to the other as if it were the interval gets a sign that no algebra check will catch. And neither real sector adds a metric: $\mathbb{B}_{\Phi}$ makes $Q_t$ imaginary, so its one minus is the square of one $i$; $\mathbb{B}_{\Psi}$ makes the three space coefficients imaginary, so its three minuses are the squares of three $i$'s. The sign a reader sees belongs to the coordinate the square was taken in, not to the metric.

The substitution is the material one. $Q_t=iq'_t$ is made on $\mathbb{B}_{\Phi}$ and the informational sector is not obtained by the same substitution; an article that writes both sectors states which coordinate belongs to which.

### 5. The Clifford map is a dictionary, not a structure of the algebra

Its source is the four directions of one chosen frame and its target is $M_4(\mathbb{C})$; nothing in the multiplication of $\mathbb{B}$ produces it. It is kept for one reason — the physics papers are written in gamma matrices, and a reader who comes from them needs the translation — and it is cited, not assumed: a display that uses it declares it. What the framework does instead is change the frame; the map translates that change into matrices, it does not produce it.

$$
\mathsf{K}(e_{\imath})=\gamma_{\imath},\qquad \{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad \varepsilon=(1,-1,-1,-1).
$$

The squares are $\gamma_0^{2}=+I_4$ and $\gamma_{\imath}^{2}=-I_4$ in both frames — the weight written in the arrays. One map serves both frames, linear over $\mathbb{C}$ in either. The image is four-dimensional and not closed: four elements span four dimensions, $M_4(\mathbb{C})$ has sixteen, a product of two distinct images is a bivector that leaves the image, and the basis is the sixteen graded products $1+4+6+4+1$ — so calling the four "the basis" hides both the count and the place each product lands. The map carries one weight, $4\varepsilon_{\imath}\delta_{\imath\jmath}=\operatorname{tr}\bigl(\mathsf{K}(e_{\imath})\mathsf{K}(e_{\jmath})\bigr)$ in the defining representation, and that weight is the same in both frames; the metric is not a second object of the frame. The fifth element is a product, not a direction: $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$ with $\gamma_5^{2}=I_4$, fixed by the four images and carrying no frame label, and it differs from the volume element of the frame, which is the same product without the phase $i$.

### 6. The rules, and the word the series does not use

1. Declare the frame before the first display; a formula that does not name its frame is read in the article's declared default, and an article declares one default only.
2. One product, one coordinate; the coordinate fixes the interval; the matrices carry no frame and are never relabelled.
3. The index is low and labels a direction — it is not a tensor slot and nothing is raised, because the weight does that work, $\gamma_{\imath}\gamma_{\imath}=\varepsilon_{\imath}I_4$; the fifth is a product, so it is $\gamma_5$ without a label.
4. Name the frame with its coordinate; an interval is never moved from one frame to another.
5. The $i$ is in the coordinate or in the signs, never in the metric.
6. $Q_t=iq'_t$ is material, and is not carried to $\mathbb{B}_{\Psi}$ without saying so.
7. A change of frame is a written substitution with a law, $Q_t=iq'_t$; it does not touch the matrices, and a display is read only in the frame that produced it.
8. The interval is a norm, not a metric: the interval of an element is squared by multiplying it by its conjugate, $\langle\tilde X\rangle_{\natural}=\tilde X\tilde X^{\natural}$. The weight is not the negative of a metric — it records the square of each unit and is the same in both frames. The letter $\delta$ is the metric and nothing else.
9. The word *signature* is not used, and the metric has no signature to carry: an object with four equal coefficients has nothing to sign. The signs a reader meets belong to the coordinate ($i^{2}=-1$ in $Q_t=iq'_t$) and to the plain weight. What is counted is named directly — the inertia of a form is the triple $(n,m,r)$ of its positive, negative and null directions, and $\sigma=n-m$ is the excess — so a metric, an interval and a norm take no such word at all.

## Five-Sentence Summary

1. A frame is a choice of coordinate and each frame carries its interval, so a frame statement must name both, while an invariant statement names neither.
2. The $\mathbb{B}$ frame reads complex coefficients with interval coefficients $(1,1,1,1)$ — the complexified Euclidean form — and the two real sectors are conditions on those coefficients, not other frames.
3. The $\mathbb{B}_{\Phi}$ frame is that frame on the material sector in the real coordinate $x_0=r'_t$, where the interval reads $-x_0^{2}+x_1^{2}+x_2^{2}+x_3^{2}$ and the one minus is $i^{2}=-1$ on the time slot.
4. There is one metric $\delta_{\imath\jmath}=(1,1,1,1)$ with real coefficients in both frames, and one plain weight $\varepsilon=(1,-1,-1,-1)$ belonging to the product and unchanged by any frame.
5. The Clifford map is a declared dictionary to $M_4(\mathbb{C})$ whose four images are not a basis and whose weight is not the metric, and the series never speaks of a signature, naming inertia $(n,m,r)$ and excess $\sigma=n-m$ instead.

## One-Sentence Version

Two coordinate frames on one algebra with one identity metric and one product weight — the material frame differing only by the single substitution $Q_t=iq'_t$, whose squared $i$ is the interval's one minus — and a Clifford map that translates the frame into gamma matrices without being a structure of the algebra.

## What This Simplification Omits

- The Clifford map's five arrays as displayed, the earlier naming of the gamma frame, and the calculus and operator conventions that follow.
- The Summary of Notation, the Further Reading, and the intermediate remarks on real charts and sector conditions.

Kept: the frame-versus-invariant test, the coordinate and interval of both frames, the side-by-side comparison with metric and weight rows, the $i$-never-in-the-metric rule, the sector-minus accounting ($1$ and $3$ squares of $i$), the Clifford map's anticommutator, weight, non-closure and $16=1+4+6+4+1$ grading, and the nine rules including the refusal of *signature* with inertia $(n,m,r)$ and excess $n-m$.
