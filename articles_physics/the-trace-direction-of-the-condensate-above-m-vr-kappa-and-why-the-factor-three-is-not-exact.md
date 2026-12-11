# __The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$: $\kappa$, and Why the Factor Three Is Not Exact__

----> <a href="../articles_physics_simplified/the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The condensate is written $vD$ with $D=\operatorname{diag}(-3,1,1,1)$. Is that one direction, or one point of a plane? And if it is a plane, does the potential sit at the point the corpus assumes?

**The answer.** It is a plane, and the potential does **not** sit at the assumed point.

$$
\boxed{\;\Xi=\operatorname{diag}(\ell,q,q,q)=t\,\mathbb 1+vD,\qquad
\kappa\equiv\frac{\ell}{q},\qquad
\tau\equiv\frac{t}{v}=\frac{3+\kappa}{1-\kappa}\;}
$$

Two real parameters, not one. The traceless point is $\kappa=-3$. On the colour-preserving plane

$$
\frac{\partial V}{\partial t}\Big|_{t=0}=-96\,(\lambda_{1}+\lambda_{5})\,v^{3},
$$

so $t=0$ is stationary **only** for $\lambda_{5}=-\lambda_{1}$, and [the census](five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html) declares $\lambda_{5}=0$. With the corpus's own zero the vacuum sits at

$$
\tau=\frac{12\,\lambda_{1}v^{2}}{4\mu_{s}-\mu_{\Xi}},
\qquad
\kappa=-3+\frac{48\,\lambda_{1}v^{2}}{4\mu_{s}-\mu_{\Xi}},
\qquad
v^{2}=\frac{\mu_{\Xi}}{14\lambda_{1}+24\lambda_{2}},
$$

which for $\lambda_{1}<0$ is **more negative** than $-3$, not less.

Four consequences, stated first and proved below.

- The corpus's $-3$ is a **limit**, not a value: it holds as $\mu_{s}/\mu_{\Xi}\to\infty$, or as $\lambda_{1}\to0$, or under the tuning $\lambda_{5}=-\lambda_{1}$.
- The condition $\mu_{s}>\mu_{\Xi}/4$ is the **stability** of the traceless point, not the stationarity of the vacuum. The corpus states the first and uses it as the second.
- The measured $m_{\ell}/m_{q}\approx0.11$–$0.24$ needs $\tau>2.2$ exactly ($\tau\in[2.23,2.61]\cup[3.49,4.24]$, one window per sign of the lepton entry). The vacuum has $\tau<0$: a second, trace-dominated branch of minima does reach $\kappa=-0.109$ at $\mu_{s}\approx0.007\,\mu_{\Xi}$, but it lies $2.1\,\mu_{\Xi}^{2}$ above the vacuum and is metastable. So the ratio is predicted with the **wrong sign**, and $\lvert m_{\ell}/m_{q}\rvert\ge2.1$ for every admissible coupling.
- What survives untouched: the stabiliser $\mathrm{U}(3)$, the nine massless connections, the six at $2(\ell-q)^{2}$, the spectrum of $\operatorname{ad}(iD)$, and $B-L=D/3$. Only the size of the gap moves, and it moves with $\kappa$.

**What this article is not.** It is not a repair of the ratio and not an argument that a repair exists inside $\mathbf{15}\oplus\mathbf1$. Its result is the opposite: the ratio is a function of one number that the corpus fixes by declaring a coefficient zero, and the value it gets is the wrong sign.

## The Plane a Colour-Preserving Condensate Lives On

**The commutant.** A vacuum that leaves $\mathrm{SU}(3)_{c}$ exact must be invariant under the $\mathrm{SU}(3)$ acting on $B_V=\operatorname{span}\{\vec e_{x},\vec e_{y},\vec e_{z}\}$. The matrices commuting with that $\mathfrak{su}(3)$ in $\mathbb{C}^{4}$ are

$$
\operatorname{Comm}(\mathfrak{su}(3))=\mathbb{C}\,\mathbb 1\ \oplus\ \mathbb{C}\,E_{tt},
$$

two complex dimensions, real dimension two after Hermiticity. So every colour-preserving Hermitian vacuum is

$$
\Xi=\operatorname{diag}(\ell,q,q,q)=t\,\mathbb 1+v\,D .
$$

With $D=\operatorname{diag}(-3,1,1,1)$ the two parametrisations are related by

$$
\ell=t-3v,\qquad q=t+v,\qquad
v=\frac{q-\ell}{4},\qquad t=\frac{\ell+3q}{4}=\frac{3+\kappa}{4}\,q .
$$

**One parameter, not two.** An overall scale is fixed by the potential, so the invariant statement about the direction is the single ratio

$$
\kappa=\frac{\ell}{q}=\frac{t-3v}{t+v},
\qquad
\tau=\frac{t}{v}=\frac{3+\kappa}{1-\kappa},
\qquad
\kappa=\frac{\tau-3}{\tau+1}.
$$

The map $\tau\mapsto\kappa$ is a Möbius map: $\tau=0\mapsto\kappa=-3$, $\tau\to\pm\infty\mapsto\kappa=1$, and the pole at $\tau=-1$ is the degenerate direction $q=0$, where the three spatial lines vanish. The whole predictive content of the scalar sector for the fermion mass ratio is the single number $\kappa$, and the whole job of the potential is to fix it.

**Why this matters and is not pedantry.** The corpus's texts write $D$ as though the trace condition chose it. It does not: the trace condition is one equation on two parameters, so it fixes a **line** in this plane, and the plane is what the group allows. The line is $\kappa=-3$. The question is whether the potential's minimum lies on the line or off it, and that is a computation, not a convention.

## The Traces on the Plane

Every invariant of $\Xi$ at degree four or below is a monomial in the traces. On $\Xi=t\mathbb 1+vD$ they are elementary.

| invariant | value on $t\mathbb 1+vD$ |
| --- | --- |
| $\operatorname{tr}\Xi$ | $4t$ |
| $\operatorname{tr}\Xi^{2}$ | $4t^{2}+12v^{2}$ |
| $\operatorname{tr}\Xi^{3}$ | $4t^{3}+36tv^{2}-24v^{3}$ |
| $\operatorname{tr}\Xi^{4}$ | $4t^{4}+72t^{2}v^{2}-96tv^{3}+84v^{4}$ |
| $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ | $16t^{4}+144t^{2}v^{2}-96tv^{3}$ |
| $(\operatorname{tr}\Xi^{2})^{2}$ | $16t^{4}+96t^{2}v^{2}+144v^{4}$ |
| $\operatorname{tr}\Xi^{2}(\operatorname{tr}\Xi)^{2}$ | $64t^{4}+192t^{2}v^{2}$ |
| $(\operatorname{tr}\Xi)^{4}$ | $256t^{4}$ |

The checks are immediate: $\operatorname{tr}D=0$, $\operatorname{tr}D^{2}=12$, $\operatorname{tr}D^{3}=-24$, $\operatorname{tr}D^{4}=84$, and each row is the binomial expansion of $(t-3v)^{k}+3(t+v)^{k}$.

Two rows carry the whole of this article. $\operatorname{tr}\Xi^{4}$ contains $-96tv^{3}$ and $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ contains the same $-96tv^{3}$. A term linear in $t$ at nonzero $v$ is a **tadpole for the trace direction**: the potential pulls the vacuum off the hyperplane $\operatorname{tr}\Xi=0$ as soon as $v\neq0$.

## The Fifth Quartic Is Not Removed by Evenness

The corpus declares $\lambda_{5}=0$ — the coefficient of $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ — and gives evenness as one of the reasons. The conclusion is right and the reason is not, and the difference is the whole of the discrepancy above.

$$
\Xi\to-\Xi:\qquad
\operatorname{tr}\Xi^{3}\to-\operatorname{tr}\Xi^{3},
\qquad
\operatorname{tr}\Xi\to-\operatorname{tr}\Xi,
\qquad
\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi\to(+\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi).
$$

$\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ has degree four, an odd factor and an odd factor, and is **even**. All five quartics are even, so $\mathbb Z_{2}$ removes no quartic whatever; it removes the three cubics, which are separately odd because $\operatorname{tr}\Xi^{2}$ is even and the other factor is $\operatorname{tr}\Xi$ or one $\operatorname{tr}\Xi$ per part. The ledger under the declared symmetry is

| degree | monomials | even under $\Xi\to-\Xi$ | free coefficients |
| --- | --- | --- | --- |
| $1$ | $\operatorname{tr}\Xi$ | no | $0$ |
| $2$ | $\operatorname{tr}\Xi^{2}$, $(\operatorname{tr}\Xi)^{2}$ | yes, yes | $2$ |
| $3$ | $\operatorname{tr}\Xi^{3}$, $\operatorname{tr}\Xi^{2}\operatorname{tr}\Xi$, $(\operatorname{tr}\Xi)^{3}$ | no, no, no | $0$ |
| $4$ | all five, $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ included | yes | $5$ |

**Seven** free coefficients under $\mathbb Z_{2}$, not six, and the seventh is exactly the one that shifts the vacuum. The corpus's sentence "a potential even under $\Xi\to-\Xi$ excludes all three cubics and the fifth quartic at once" is true of the three cubics and false of the quartic; its own following paragraph contradicts it, saying that evenness "does not remove $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$" and then concluding that it does.

So $\lambda_{5}=0$ is a declaration with no symmetry behind it, and it is a declaration with a consequence: on $\Xi=t\mathbb 1+vD$ the term contributes $-96tv^{3}$ — the same coefficient $\operatorname{tr}\Xi^{4}$ contributes — so it is the term that decides whether the vacuum stays on the traceless hyperplane. The count of eleven monomials and the partition argument $1,2,3,5$ are untouched; only the reason for the zero and the count of what survives are corrected. [The Census](five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html) carries the same correction at that sentence.

## $t=0$ Is Not Stationary

With the potential of [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html), written below $M_{\mathrm{VR}}$,

$$
V=-\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{5}\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi ,
$$

the derivative along the trace direction on the plane is

$$
\frac{\partial V}{\partial t}
=8\,(4\mu_{s}-\mu_{\Xi})\,t
+\lambda_{1}\bigl(16t^{3}+144tv^{2}-96v^{3}\bigr)
+\lambda_{2}\bigl(64t^{3}+192tv^{2}\bigr)
+\lambda_{5}\bigl(64t^{3}+288tv^{2}-96v^{3}\bigr).
$$

At $t=0$ every term vanishes except the last one in each bracket:

$$
\boxed{\;\frac{\partial V}{\partial t}\Big|_{t=0}=-96\,(\lambda_{1}+\lambda_{5})\,v^{3}.\;}
$$

So the traceless point is stationary **if and only if**

$$
\lambda_{5}=-\lambda_{1},
$$

and not otherwise. The corpus declares $\lambda_{5}=0$, which is the one value that makes the corpus's own conclusion false. Nothing about $\mu_{s}$ enters: $\mu_{s}$ appears only in the $t$-independent coefficient $8(4\mu_{s}-\mu_{\Xi})$, which is a stiffness and not a force.

That is the precise form of the error in [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). Its sentence — "the restriction to the hyperplane $\operatorname{tr}\Xi=0$ is a consequence of $\mu_{s}>0$ and not a declaration" — states a stability condition and reads it as a stationarity condition. With $\mu_{s}>\mu_{\Xi}/4$ the point $t=0$ is a **local minimum in $t$ at fixed $v$**; it is not the minimum of $V$ in $t$, because the cubic-in-$t$ term $-96(\lambda_{1}+\lambda_{5})v^{3}$ tilts the well.

## The Shift, and Its Size

**The stationary point.** Solving $\partial V/\partial t=0$ to leading order in the quartics,

$$
t^{*}=\frac{12\,(\lambda_{1}+\lambda_{5})\,v^{3}}{4\mu_{s}-\mu_{\Xi}},
$$

and the $v$ equation at $t=0$ gives the magnitude,

$$
v^{2}=\frac{\mu_{\Xi}}{14\lambda_{1}+24\lambda_{2}} .
$$

So the direction is

$$
\tau=\frac{t^{*}}{v}=\frac{12\,(\lambda_{1}+\lambda_{5})\,v^{2}}{4\mu_{s}-\mu_{\Xi}}
=\frac{12\,\mu_{\Xi}\,(\lambda_{1}+\lambda_{5})}{(4\mu_{s}-\mu_{\Xi})(14\lambda_{1}+24\lambda_{2})},
$$

and the ratio follows from the Möbius map,

$$
\kappa=\frac{\tau-3}{\tau+1}=-3+\frac{48\,\mu_{\Xi}\,(\lambda_{1}+\lambda_{5})}{(4\mu_{s}-\mu_{\Xi})(14\lambda_{1}+24\lambda_{2})}
\quad(\lvert\tau\rvert\ll1).
$$

**Three ways to recover $-3$.** $\lambda_{1}+\lambda_{5}=0$; or $\mu_{s}/\mu_{\Xi}\to\infty$; or $\lambda_{1}\to0$. The first is exact at any coupling, the other two are limits. The corpus's $\lambda_{5}=0$ is none of the three.

**A worked point.** With $\mu_{\Xi}=1$, $\mu_{s}=\tfrac12$, $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\lambda_{5}=0$, the exact minimisation of $V(t,v)$ gives $v=0.7898$, $t=-0.1514$, hence $\tau=-0.1918$ and

$$
\kappa=-3.95 ,
$$

against $-3$ for the traceless reading. The leading-order formula returns $-4.41$ at this coupling and improves as $\lambda_{1}\to0$: at $\lambda_{1}=-0.005$ the exact value is $-3.052$ and the formula $-3.103$; at $\lambda_{1}=-0.0005$, $-3.005$ and $-3.010$. The sign is the point, and the sign is stable: for $\lambda_{1}<0$ and $4\mu_{s}>\mu_{\Xi}$ every term in the correction is negative.

**With the tuning.** Setting $\lambda_{5}=-\lambda_{1}$ returns $t=0$ to machine precision ($t\sim10^{-12}$ in the same scan) and $\kappa=-3.000000$. The corpus's conclusion is recoverable, but only by naming the coefficient relation that produces it — which is a symmetry statement about the quartic sector, not a consequence of the trace mass.

## The Ratio Against the Data

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The predicted ratio is $\kappa$ itself, one number for all four lines and therefore one number for every generation:

| pair | measured at $6.54\times10^{-20}$ | model |
| --- | --- | --- |
| $m_{e}/m_{d}$ | $0.109$ | $\kappa$ |
| $m_{e}/m_{u}$ | $0.237$ | $\kappa$ |
| $m_{\mu}/m_{s}$ | $1.13$ | $\kappa$ |
| $m_{\tau}/m_{b}$ | $0.425$ | $\kappa$ |

Two statements follow, and the second is the new one.

**The pattern.** The four measured ratios differ by a factor of ten, and the model gives one number. That alone excludes the sector at the level of structure, whatever the value of $\kappa$, unless a second matrix is supplied below $M_{\mathrm{VR}}$.

**The sign, and the exact form of $\kappa(\tau)$.** The two ratios are related exactly, not to first order. With $\ell=t-3v$ and $q=t+v$,

$$
\kappa=\frac{\tau-3}{\tau+1},
\qquad
\tau=\frac{3+\kappa}{1-\kappa},
$$

so $\kappa=-3$ at $\tau=0$ and $\kappa\to1$ as $\tau\to\infty$. The linear form $\kappa=-3+4\tau$ used earlier in this article is the expansion at $\tau=0$ and is good only near the traceless point; the measured ratio is not near it, and every number below is computed from the exact relation.

**What the data require of $\tau$.** Each measured ratio has two preimages, one per sign of the lepton entry: $\kappa=-0.109$ gives $\tau=2.61$ and $\kappa=+0.109$ gives $\tau=3.49$, and the two window edges $0.109$, $0.237$ give $\tau\in[2.23,2.61]\cup[3.49,4.24]$. So the data need $\tau>2.2$ — a trace more than twice the traceless part and of the same sign as it — where the corpus's $t=0$ sits at $\tau=0$. A negative lepton entry is a phase and is removable by a chiral rotation, so $\kappa=-0.109$ is the physically relevant preimage; it is also the one the potential comes closest to.

**What the potential gives.** Solving the two stationarity equations of $V_{\mathrm{tree}}$ on this slice and testing each solution with the full $16\times16$ Hessian, at $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\mu_{\Xi}=1$, $\lambda_{5}=0$, the minima come in two families, each doubled by $(\Xi\to-\Xi)$:

| branch | $t$ | $v$ | $\tau$ | $\kappa$ | $V_{\min}$ | status |
| --- | --- | --- | --- | --- | --- | --- |
| trace-suppressed | $-0.74$ | $0.79$ | $-0.94$ | $-56.8$ | $-4.81$ | **the vacuum** |
| trace-dominated | $+0.80$ | $0.50$ | $+1.60$ | $-0.54$ | $-2.70$ | metastable |

with $\mu_{s}=0.02\mu_{\Xi}$. The trace-dominated branch is the one that moves toward the measured ratio: at $\mu_{s}=0.0065\mu_{\Xi}$ it reaches $\kappa=-0.109$, which is the measured magnitude with the opposite sign, and $|m_{\ell}/m_{q}|$ then matches $m_{e}/m_{d}$. But its energy is $2.1\,\mu_{\Xi}^{2}$ **above** the trace-suppressed minimum, and it disappears above $\mu_{s}\approx0.03\mu_{\Xi}$. It is not the vacuum.

**The bound, therefore, and it is a sign.** The global minimum has $\tau<0$ throughout, hence $\kappa<-3$ at $\lambda_{5}=0$ — the earlier reading in this article, before the stability section was written, was right about the sign and its argument was incomplete. What fixes it is not the $\mu_{s}$ threshold but the competition between the two branches: the vacuum sits on the trace-suppressed one. Allowing $\lambda_{5}\ne0$ moves $\kappa$ up, but the motion stops at the boundedness edge. Boundedness of the quartic form on the plane requires

$$
\lambda_{5}\ \ge\ 0,
\qquad
\lambda_{5}\ \le\ \lambda_{5}^{\max},
$$

the upper limit being where $Q(x)=\lambda_{1}(4x^{4}+72x^{2}-96x+84)+\lambda_{2}(4x^{2}+12)^{2}+\lambda_{5}(16x^{4}+144x^{2}-96x)$ first touches zero; at $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$ it is $\lambda_{5}^{\max}=0.775$. Scanning the whole admissible window and all $\mu_{s}$, the largest $\kappa$ any stable minimum attains is

$$
\kappa_{\max}\approx-2.1\quad(\lambda_{5}\approx0.4\text{–}0.6),
$$

so $|m_{\ell}/m_{q}|=|\kappa|\ge2.1$ **for every admissible coupling**, and $\ge3$ at the corpus's own $\lambda_{5}=0$. The measured ratios, $0.109$ and $0.237$, need $\tau>2.2$, and the potential supplies no such $\tau$ in the vacuum.

**What this is and is not.** It is a falsification of the ratio, and the factor is at least $27$ at $\lambda_{5}=0$ and at least $19$ at the best $\lambda_{5}$. It is not a statement that the model is unfalsifiable, and it is not the statement that the ratio is a free input: the ratio is predicted, and the prediction is of the wrong sign. That is the stronger and the correct reading, and it supersedes both the "$\kappa\le-3$" claim of the first draft and the "the ratio is an input" reading of the second — the second came from linearising $\kappa(\tau)$, which the data do not permit.

## The Stability Condition on the Plane

The earlier section left one question open, and it is the question that decides the ratio: which $(\lambda_{1},\lambda_{2},\mu_{s})$ make $vD$ a minimum? The answer follows from the Hessian computed in [The One-Loop Effective Potential](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html), whose spectrum at $vD$ is

$$
m^{2}\in\frac{1}{v^{2}}\Bigl\{\,-16\lambda_{1}\,(\times2),\quad 0\,(\times6),\quad -32\lambda_{1}\,(\times6),\quad
4\bigl[(8\lambda_{1}+12\lambda_{2})v^{2}+\mu_{s}\mp\sqrt{A}\bigr]\Bigr\},
$$

$$
A=144\bigl(\lambda_{1}^{2}+\lambda_{1}\lambda_{2}+\lambda_{2}^{2}\bigr)v^{4}-12\bigl(\lambda_{1}+2\lambda_{2}\bigr)\mu_{s}v^{2}+\mu_{s}^{2},
$$

and the six zeros are the Goldstones. Three conditions, and only the third is not immediate.

**One: the eight.** $-16\lambda_{1}\ge0$ and $-32\lambda_{1}\ge0$ together are $\lambda_{1}\le0$. This is the sign $D$ already needed, and it is the **opposite** sign to the identity background's.

**Two: the trace of the pair.** The two remaining masses are $4(b\mp\sqrt{A})/v^{2}$ with $b\equiv(8\lambda_{1}+12\lambda_{2})v^{2}+\mu_{s}$, so their sum is $8b/v^{2}$ and their product $(b^{2}-A)/v^{4}$. A pair with non-negative sum and non-negative product has both members non-negative, so stability is two inequalities and no root extraction:

$$
b\ge0,
\qquad
b^{2}\ge A .
$$

**Three: the discriminant becomes a line.** The second inequality factors exactly. With $u\equiv\mu_{s}/v^{2}$,

$$
b^{2}-A=4v^{4}\bigl[-20\lambda_{1}^{2}+12\lambda_{1}\lambda_{2}+(7\lambda_{1}+12\lambda_{2})u\bigr],
$$

so $b^{2}\ge A$ is **linear** in $\mu_{s}$, not cubic and not quartic. Writing $a\equiv\lvert\lambda_{1}\rvert>0$ and solving for $u$,

$$
u\ \ge\ \frac{20a^{2}+12a\lambda_{2}}{12\lambda_{2}-7a},
\qquad\text{and with } v^{2}=\frac{\mu_{\Xi}}{24\lambda_{2}-14a},
$$

$$
\boxed{\;\mu_{s}\ \ge\ \mu_{\Xi}\,T,\qquad
T\equiv\frac{20a^{2}+12a\lambda_{2}}{(12\lambda_{2}-7a)(24\lambda_{2}-14a)},\qquad
a=\lvert\lambda_{1}\rvert .\;}
$$

The condition $b\ge0$ is implied: at $\mu_{s}=\mu_{\Xi}T$ it reads $(8\lambda_{1}+12\lambda_{2})v^{2}+\mu_{s}$, which is positive whenever $\lambda_{2}>7a/12$, the same condition that makes $v^{2}$ positive.

**What the threshold does.** $T$ decreases in $\lambda_{2}$ from $T(a)=0.64$ at $\lambda_{2}=a$ to $0$ as $\lambda_{2}\to\infty$, and the boundedness cone of [Five Quartics and Three Cubics](five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html), $\lambda_{1}+\lambda_{2}\ge0$, is exactly $\lambda_{2}\ge a$. So along the whole admissible cone the threshold is $T\le0.64$, and the question that decides the ratio is whether $T$ is above or below $\tfrac14$:

$T$ crosses $\tfrac14$ at $\lambda_{2}=(2/3+\sqrt{55}/12)a=1.284\,a$, the root of $48\lambda_{2}^{2}-64a\lambda_{2}+3a^{2}=0$; the other root, $0.049\,a$, lies below $\lambda_{2}=7a/12$ and is excluded by $v^{2}>0$.

**What the floor is, and what it is not.** It is the condition for the **traceless point itself** to be a minimum, and it is the right condition to ask when $\lambda_{5}=-\lambda_{1}$ makes that point stationary. It is not a condition that lets the ratio move: at $\lambda_{5}=-\lambda_{1}$ the trace vanishes identically and $\kappa=-3$ whatever $\mu_{s}$ is, so the floor decides stability and says nothing about the ratio. The ratio is decided by where the **actual** minimum sits once $\lambda_{5}\ne-\lambda_{1}$, and that is the two-branch competition computed above — not a band of $\mu_{s}$.

**Verified.** At $\lambda_{1}=-0.05$ the threshold evaluates to $\mu_{s}\ge0.640\,\mu_{\Xi}$ at $\lambda_{2}=0.05$ and $\mu_{s}\ge0.076\,\mu_{\Xi}$ at $\lambda_{2}=0.1$; evaluating the spectrum at $0.99T$ and $1.01T$ returns a negative and a positive smallest eigenvalue respectively, in both cases, with the crossing at $T$ to three digits. At $\lambda_{2}=0.05$, $\mu_{s}=0.5\mu_{\Xi}$ the spectrum contains $-1.43\,v^{2}$, which is the counterexample that prompted the derivation.

**What it costs and what it buys.** The cost is that the boundedness cone is necessary and not sufficient: $\lambda_{1}+\lambda_{2}\ge0$ does not imply $vD$ is a minimum, and the missing condition is the floor above. The gain is that the region where the traceless point is a minimum is now a closed set of three inequalities — boundedness, $\lambda_{1}<0$, and $\mu_{s}\ge\mu_{\Xi}T$ — which is the condition any later treatment of the $Λ$ sector needs when it sets $λ_{5}=-λ_{1}$.

## What Survives Unchanged

The correction is confined to one number, and this is worth stating because it is the reason the article could be written at all.

| object | depends on $\kappa$ | value |
| --- | --- | --- |
| stabiliser of $\Xi$ | no, for every $\kappa\neq1$ | $\mathrm{U}(3)$, rank $3$ |
| $\operatorname{ad}(iD)$ spectrum | pattern no, eigenvalue yes | $0^{9}\oplus\bigl(-i(\ell-q)\bigr)^{3}\oplus\bigl(+i(\ell-q)\bigr)^{3}$, i.e. $\pm4i$ at $\kappa=-3$ |
| massless connections | no | $9$ |
| heavy connections | yes | $6$ at $M_{X}^{2}=2(\ell-q)^{2}=2(\kappa-1)^{2}q^{2}$ |
| $B-L$ per cell | no | $D/3$ |
| the leptoquark charge | no | $\pm\tfrac23$ |

The gap is $\ell-q=(\kappa-1)q$, so the leptoquark mass is $2(\kappa-1)^{2}q^{2}$, which is $32q^{2}$ at $\kappa=-3$ and reproduces the corpus's $32v^{2}$ term for term. The restructure's group theory, its eaten count, and its charges are all independent of the trace direction because $\mathbb 1$ commutes with the fifteen.

**One consequence that would have cut against a repair, and no longer applies.** Were $\kappa$ moved to the measured ratio, $(\kappa-1)^{2}\approx0.79$ would put the leptoquark mass at $1.6\,q^{2}$ against $32\,q^{2}$ — a factor of twenty — destroying what the $K_{L}\to\mu e$ floor rests on. The tension is real but moot: the scan above shows that no admissible coupling puts the vacuum at a positive $\kappa$, so the branch in which the fermion ratio is fixed does not exist and the leptoquark mass is never the thing sacrificed.

## What Would Actually Fix It

Three routes, ordered by what they cost.

**Route one: name the symmetry.** $\lambda_{5}=-\lambda_{1}$ restores $\kappa=-3$ exactly. If that relation is a symmetry of the quartic sector, the corpus's $D$ is a theorem and the ratio is $-3$ with no caveat — still falsified by the data, but honestly derived. The relation is equivalent to the statement that $\mathrm{tr}\Xi^{4}-\mathrm{tr}\Xi^{3}\operatorname{tr}\Xi=\operatorname{tr}\bigl(\Xi^{3}\Xi_{0}\bigr)$ is the only quartic in the $D$ channel, with $\Xi_{0}$ the traceless part. Whether some discrete or structural property of the algebra forces it is open, and it is a question about the algebra and not about the potential.

**Route two: a second colour-preserving direction.** None exists. By the commutant computation above, the space of colour-preserving Hermitian matrices is two-dimensional for any number of scalar copies in $\mathbf{15}\oplus\mathbf1$: $N$ copies give $2N$ parameters spanning the **same** two-dimensional space, so the ratio remains one number $\kappa$ however many $15$-plets are added. This closes the corpus's own remedy, "a second condensate", as a route to the ratio: a second condensate changes the scale and not the direction.

**Route three: a different representation.** A scalar whose colour decomposition is not $(\mathbf1\oplus\mathbf3)$ in the same way — the $\mathbf 6$, the $\mathbf{10}$, or a $\mathbf4$ — supplies a second direction, hence a second Clebsch, and that is the Georgi–Jarlskog mechanism. The corpus has none of these in its census, and [The Scalar's Two Indices](the-scalars-two-indices-and-the-count-sixteen.html) shows why: $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$ contains no singlet, so no $\mathbf 6$ or $\mathbf{10}$ can write the mass operator $\bar\xi\Xi\xi$ at all. A $\mathbf 6$ would enter through $\xi^{\mathsf T}C\,\Xi_{6}\,\xi$, the Majorana channel the corpus declines. So the route exists, it is the same route as the neutrino's, and the corpus's refusal of the Majorana contraction is what closes it.

## The Checks

| check | computation | result |
| --- | --- | --- |
| the commutant | $\operatorname{Comm}(\mathfrak{su}(3))$ in $\mathbb{C}^{4}$ | $\mathbb 1$ and $E_{tt}$, real dimension $2$ |
| the plane | $\operatorname{diag}(\ell,q,q,q)=t\mathbb 1+vD$ | one ratio $\kappa$ |
| $\kappa$ from $\tau$ | $(\tau-3)/(\tau+1)$ | $\tau=0\mapsto-3$ |
| $\operatorname{tr}\Xi^{4}$ on the plane | $(t-3v)^{4}+3(t+v)^{4}$ | $-96tv^{3}$ present |
| evenness of $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ | odd $\times$ odd, degree $4$ | **even**, hence not removed |
| cubics under $\mathbb Z_{2}$ | all three | removed |
| quartics under $\mathbb Z_{2}$ | all five | none removed |
| free coefficients under $\mathbb Z_{2}$ | $2+5$ | $7$, not the corpus's $6$ |
| $\partial V/\partial t$ at $t=0$ | the brackets at $t=0$ | $-96(\lambda_{1}+\lambda_{5})v^{3}$ |
| stationarity of $t=0$ | the above $=0$ | iff $\lambda_{5}=-\lambda_{1}$ |
| stability of $t=0$ | $\partial^{2}V/\partial t^{2}$ | $8(4\mu_{s}-\mu_{\Xi})>0$ |
| the shift | $12(\lambda_{1}+\lambda_{5})v^{2}/(4\mu_{s}-\mu_{\Xi})$ | sign of $\lambda_{1}$ |
| $\kappa$ at $\lambda_{1}=-0.05$, $\mu_{s}=0.5$ | exact minimisation | $-3.95$ |
| the same, $\lambda_{5}=-\lambda_{1}$ | exact minimisation | $-3.000000$ |
| leptoquark mass | $2(\kappa-1)^{2}q^{2}$ | $32q^{2}$ at $\kappa=-3$ |
| measured $\kappa$ range | $m_{e}/m_{d}$, $m_{e}/m_{u}$ | $0.11$ to $0.24$ |
| stability of $vD$ | $-16\lambda_{1},-32\lambda_{1}\ge0$ | $\lambda_{1}\le0$ |
| the pair's sum and product | $8b/v^{2}$ and $(b^{2}-A)/v^{4}$ | both $\ge0$ |
| the discriminant factored | $b^{2}-A$ | $4v^{4}[-20\lambda_{1}^{2}+12\lambda_{1}\lambda_{2}+(7\lambda_{1}+12\lambda_{2})u]$ |
| the floor | solving the above for $u$ | $\mu_{s}\ge\mu_{\Xi}T$ |
| threshold at $\lambda_{1}=-0.05$ | $T(0.05)$, $T(0.1)$ | $0.640$, $0.076$ |
| crossing checked | spectrum at $0.99T$, $1.01T$ | negative, positive |
| $\kappa(\tau)$ exact | $\ell=t-3v$, $q=t+v$ | $\kappa=(\tau-3)/(\tau+1)$ |
| $\tau$ the data need | $\kappa=\mp0.109$, $\mp0.237$ | $[2.23,2.61]\cup[3.49,4.24]$ |
| two branches at $\mu_{s}=0.02\mu_{\Xi}$ | $16\times16$ Hessian on each minimum | $\kappa=-56.8$ and $-0.54$ |
| which branch is the vacuum | $V_{\min}$ compared | trace-suppressed, by $2.1\,\mu_{\Xi}^{2}$ |
| boundedness window in $\lambda_{5}$ | $Q(x)\ge0$ for all $x$ | $0\le\lambda_{5}\le0.775$ |
| best attainable $\kappa$ | scan over $\lambda_{5}$ and $\mu_{s}$ | $-2.1$ |

## Summary

A colour-preserving condensate is a two-parameter plane, $\Xi=\operatorname{diag}(\ell,q,q,q)$, and the invariant content is the single ratio $\kappa=\ell/q$. The traceless direction the corpus declares is the line $\kappa=-3$, and the potential does not lie on it: $\operatorname{tr}\Xi^{4}$ carries a $t$-linear term $-96tv^{3}$, so $t=0$ is stationary only for $\lambda_{5}=-\lambda_{1}$, which the corpus's own census does not choose.

The consequence is a bound on the sign. $\kappa=(\tau-3)/(\tau+1)$ exactly, and the measured ratios need $\tau>2.2$, while the vacuum has $\tau<0$ and $\kappa\le-3$ at $\lambda_{5}=0$; allowing $\lambda_{5}\ne0$ up to the boundedness limit $\lambda_{5}^{\max}=0.775$ raises $\kappa$ no further than $-2.1$. A trace-dominated branch of metastable minima does reach $\kappa=-0.109$ — the measured magnitude with the opposite sign — but it sits $2.1\,\mu_{\Xi}^{2}$ above the vacuum and vanishes above $\mu_{s}\approx0.03\,\mu_{\Xi}$. So the sector's one number is predicted, and it has the wrong sign and the wrong magnitude by at least a factor $19$.

Nothing else moves: the stabiliser, the nine, the six, the charges, and $B-L$ are all $\kappa$-independent, and the leptoquark mass becomes $2(\kappa-1)^{2}q^{2}$ with the corpus's $32q^{2}$ at $\kappa=-3$. The repair is either the coefficient relation $\lambda_{5}=-\lambda_{1}$, which is a symmetry statement still to be made, or a representation outside $\mathbf{15}\oplus\mathbf1$, which the corpus's own argument against the Majorana contraction closes.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\ell$, $q$ | the lepton-line and spatial-line entries of the condensate |
| $t$, $v$ | the coordinates on the plane, $\Xi=t\mathbb 1+vD$ |
| $\kappa$ | $\ell/q$, the ratio the fermion masses see |
| $\tau$ | $t/v=(3+\kappa)/(1-\kappa)$ |
| $\lambda_{5}$ | the coefficient of $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ |
| $\operatorname{Comm}(\mathfrak{su}(3))$ | the matrices commuting with the colour algebra |
| $\Xi_{0}$ | $\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, the traceless part |

## Further Reading

- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The potential and the branch condition; corrected here at the sentence that reads stability as stationarity.
- [Five Quartics and Three Cubics](five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html). The invariant-ring count; corrected here at the evenness of $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$.
- [The Broken Vacuum](the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source.html). The matrix direction $iD$, the negative minimum and the stress.
- [The Symmetric Diagonal Frame](the-symmetric-diagonal-frame-of-the-fifteen.html). Why $D$ is the sum of the three frame directions.
- [The Scalar's Two Indices](the-scalars-two-indices-and-the-count-sixteen.html). Why $\mathbf 6$ and $\mathbf{10}$ cannot write the mass operator.
- [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html). The factor three and its falsification, now conditional on $\lambda_{5}=-\lambda_{1}$.
