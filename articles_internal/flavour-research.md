# __Flavour Research: The Ladder Arithmetic__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

*Status of this note.* Every claim below carries one of seven tags. The tags are not decoration. A claim tagged [ANSATZ] or [SPECULATION] is work I have done and do not believe yet, and the note says so where the claim is made rather than in a paragraph at the end. Of the six tags, only the first two carry weight outside this note.

| tag | meaning | weight |
|---|---|---|
| [MEASURED] | a number from experiment, independent of the corpus | usable |
| [PUBLISHED] | a claim already in the literature, attributed | usable |
| [ALGEBRA] | exact consequence of a definition, no physics assumed | usable, but often trivial |
| [ANSATZ] | an assumption made here, not derived | conditional |
| [SPECULATION] | a guess with no support beyond plausibility | none |
| [FAILED] | tried, computed, and it does not work | negative |
| [WITHDRAWN] | asserted in an earlier version, now retracted | negative |

The honest summary is that about one sixth of this note is established, one third is algebra, and the remainder is assumption. The previous version did not say which was which, and that was the defect.

## 1. The One Established Relation

**[PUBLISHED]** Koide's relation, stated in 1981 for the charged leptons and not derived since, is a statement about two mass ratios. Printed in masses it is a sum of masses over the square of a sum of their roots; dividing every radicand by $m_1$ turns every mass into a ratio to $m_1$ and every root of a mass into the root of a ratio, so what remains is a function of the two ratios. **[MEASURED]** Writing $\rho_i=m_i/m_1$ with $m_1=m_e$, the PDG masses give

| quantity | value |
|---|---|
| $\rho_2=m_\mu/m_e$ | $206.768\,28$ |
| $\sqrt{\rho_2}$ | $14.379\,44$ |
| $\rho_3=m_\tau/m_e$ | $3477.228\,28$ |
| $\sqrt{\rho_3}$ | $58.968\,03$ |
| $1+\rho_2+\rho_3$ | $3684.996\,56$ |
| $\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}$ | $5527.545\,88$ |
| $Q$ | $0.666\,660\,51$ |
| $2/3$ | $0.666\,666\,67$ |
| deviation | $6.2\times10^{-6}$ |
| ratio to $2/3$ | $0.999\,990\,8$ |

so that in the ratio form the relation is

$$
Q=\frac{1+\rho_2+\rho_3}{\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}}=\frac{2}{3}.
$$

Every number in the display is dimensionless, and no mass unit appears: a change of mass unit, or of mass standard, cancels between top and bottom. This is the form used for the rest of the note.

**The relation holds to six parts in a million for the one triple it was written for.** That is the whole empirical content of the charged-lepton ladder, and it is worth more than everything else in this note.

**[MEASURED]** It does not hold for the other two triples:

| sector | $Q$ | verdict |
|---|---|---|
| $e,\mu,\tau$ | $0.6666605$ | holds to $6\times10^{-6}$ |
| $u,c,t$ | $0.8489808$ | fails by $0.18$ |
| $d,s,b$ | $0.7314277$ | fails by $0.065$ |

**So the relation is a one-off, or it is a rule that quarks violate for a reason nobody has supplied.** Both readings are open and this note keeps both.

## 2. Exact Algebra

Four statements below are exact. None needs a medium, a spectrum or a dynamics. They are the entire content of the closure language, and stating them plainly is what removes the appearance of derivation.

**2.1 The bound.** **[ALGEBRA]** For positive masses and $\rho_i=m_i/m_1$,

$$
Q=\frac{\sum \rho_i}{\left(\sum \sqrt{\rho_i}\right)^{2}}\le 1,
$$

by Cauchy–Schwarz, with equality if and only if exactly one $\sqrt{\rho_i}$ is nonzero. The normalisation by $m_1$ is free, since $Q$ is invariant under $\sqrt{\rho_i}\to\lambda \sqrt{\rho_i}$; it is made once here so that $\sqrt{\rho_1}=1$ and nothing below carries a unit.

**2.2 The rung count.** **[ALGEBRA]** Setting $Q=2/N$ in 2.1 gives $N\ge2$. The case $N=2$ requires $Q=1$, hence one massless rung by the equality condition, which is excluded by data. So

$$
N\ge3 .
$$

**This is the only place the closure touches the number of generations, and it is weak: it excludes two and permits any count above two.** It is not a derivation of three, and this note does not present it as one.

**2.3 The variance form.** **[ALGEBRA]** With $\mu=\frac1N\sum \sqrt{\rho_i}$ and $\operatorname{var}=\frac1N\sum(\sqrt{\rho_i}-\mu)^{2}$,

$$
Q=\frac{2}{N}\iff\operatorname{var}=\mu^{2},
$$

so the root vector $\vec r=\left(1,\sqrt{\rho_2},\sqrt{\rho_3}\right)$ sits at $45^{\circ}$ to the uniform direction $\vec u=(1,1,1)$. Measured for the leptons, $\operatorname{var}/\mu^{2}=0.999\,982$ against $1$, which is 2.1 restated with the same $6\times10^{-6}$.

**2.4 The circle.** **[ALGEBRA]** For any $\mu>0$ and any $\theta$,

$$
\sqrt{\rho_i}=\mu\left(1+\sqrt2\cos\!\left(\theta+\frac{2\pi i}{3}\right)\right)
\;\Longrightarrow\;
Q=\frac{2}{3}\quad\text{identically},
$$

because $\sum\cos=0$ and $\sum\cos^{2}=3/2$ for three equally spaced phases. This is exact for every $\theta$ and every $\mu$, and $\mu$ is the mean of the three $\sqrt{\rho_i}$. For the charged leptons $\mu=24.782\,49$ in the normalisation $\sqrt{\rho_1}=1$.

**2.4 is the reason this programme is hard to assess, and the note should say it once and plainly: the circle contains no information beyond Koide.** Two parameters, three masses, and one degree of freedom left over; the fit consumes that degree of freedom by construction. **A test that the leptons lie on the circle is a test of $Q=2/3$ and of nothing else.** Any claim that the circle explains or reproduces the closure is a circular claim, and this version of the note does not make it.

## 3. The Circle as an Ansatz

### 3.1 The hypothesis, stated once

**[ANSATZ]** The research hypothesis of this note is that the charged-lepton masses satisfy

$$
\frac{1+\rho_2+\rho_3}{\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}}=\frac{2}{3}
\qquad\text{exactly,}
$$

with $\rho_i=m_i/m_1$. The value $2/3$ is assumed. Nothing here derives it, and no display below derives it.

**The assumption has one test, and the test is a measurement.** The PDG masses give $0.666\,660\,51$, which is $2/3$ to $6.2\times10^{-6}$. That number is the evidence for the hypothesis, and it is all of it.

**The hypothesis has one form per coordinate, and the forms are not separate claims.** Read as a variance it is $\sigma=\mu$ (2.3). Read as an angle it is $\theta_{\mathrm{flv}}=45^{\circ}$ (14.4). Read as a Fourier coefficient it is $k=1$ (16.1). Each is the same assumption written in another coordinate, so no one of them supports another: a reader who checks all three has checked the hypothesis once.

**The hypothesis is not the same thing as the circle.** The circle is algebra and holds for every triple at every $\theta$ (2.4). What is assumed is the value, and the value is what the circle cannot supply.

### 3.2 The circle as the carrier

**[ANSATZ]** The physical picture is not the circle, which is algebra, but the equal spacing of the phases, $2\pi/N$ in $\theta$. Nothing in the corpus derives that spacing. It is an assumption about a medium, and it enters at exactly one place.

| item | status | count |
|---|---|---|
| the value $Q=2/3$ | assumed, 3.1 | given |
| the phase spacing $2\pi/N$ | assumed, 3.2 | given |
| parameters $\mu$, $\theta$ | fitted to data | $2$ |
| data | three masses | $3$ |
| degrees of freedom left | $3-2$ | $1$, and it is $Q$ |
| predictions beyond $Q$ | none | $0$ |

**The table is the whole assessment.** A two-parameter family through three points with one identity built in has one degree of freedom and no predictive power. What the ansatz buys is a picture: three rungs on a circle, one near a node. What it costs is that the picture explains nothing, because it cannot fail except by $Q$ failing.

## 4. Parity: True Inside the Ansatz, False as an Exclusion

**[ALGEBRA, inside the ansatz]** For even $N$ the phases are antipodal in pairs, and $\cos(\theta+\pi)=-\cos\theta$, so

$$
\sqrt{\rho_i}+\sqrt{\rho_{i+N/2}}=2\mu
\qquad\text{exactly, for every }\theta .
$$

An even count therefore produces masses in degenerate pairs, symmetric about $\mu$ in the root, and so symmetric about $\mu^{2}$ in mass.

| $N=4$ at the best fit | value |
|---|---|
| $\sqrt{\rho_i}/\mu$ | $-0.398$, $0.786$, $2.398$, $1.214$ |
| $\sqrt{\rho_0}+\sqrt{\rho_2}$, in units of $\mu$ | $2.000$ |
| $\sqrt{\rho_1}+\sqrt{\rho_3}$, in units of $\mu$ | $2.000$ |
| masses (kg) | $8.1396343\times10^{-29}$, $3.1734948\times10^{-28}$, $7.5848699\times10^{-28}$, $2.9569192\times10^{-27}$ |

**[WITHDRAWN]** The previous version said this excludes every even count by parity and not by $\chi^{2}$, and called it independent of any fit. Both halves are wrong. The pairing is a property of the ansatz at fixed $(\mu,\theta)$, so it depends on the ansatz entirely. And the table above shows the fitted $N=4$ masses are not paired, because the fit moves $\theta$ off the paired configuration to chase the data.

**What survives is weaker and still useful:** inside the circle ansatz, an even count cannot give a lone light rung above an empty region. The electron is such a rung. So even counts are disfavoured by the shape of the spectrum, and the $N=4$ fit failure of §5 is the same fact in numbers.

## 5. The Fits

**[ALGEBRA applied to data]** Each count was fitted by scanning $\theta$ and solving $\mu$ in closed form against the three measured masses, then reading every mass as a ratio to $m_1$ before the root, so that the scale column is dimensionless.

| $N$ | $\mu$ with $\sqrt{\rho_1}=1$ | $\theta$ | worst relative misfit | extra rungs demanded |
|---|---|---|---|---|
| $3$ | $24.78$ | $132.733^{\circ}$ | $6.1\times10^{-4}$ | none |
| $4$ | $23.76$ | $171.278^{\circ}$ | $8.8\times10^{1}$ | $1.4933\times10^{-21}$, $1.3904\times10^{-20}$ |
| $5$ | $21.82$ | $206.484^{\circ}$ | $3.3\times10^{1}$ | $5.6203\times10^{-22}$, $2.1743\times10^{-20}$, $6.5352\times10^{-25}$ |
| $6$ | $19.98$ | $230.076^{\circ}$ | $3.3$ | $2.4268\times10^{-20}$, $1.7645\times10^{-21}$, $1.0293\times10^{-21}$ |
| $7$ | $18.56$ | $247.303^{\circ}$ | $7.0\times10^{1}$ | $2.4363\times10^{-20}$, $4.9275\times10^{-21}$, $1.307\times10^{-22}$, $7.4828\times10^{-22}$ |
| $8$ | $17.41$ | $260.269^{\circ}$ | $1.7\times10^{2}$ | $2.3494\times10^{-20}$, $7.7704\times10^{-21}$, $1.6992\times10^{-22}$, $7.8422\times10^{-22}$, $1.209\times10^{-22}$ |

Three rungs fit to $6\times10^{-4}$; every other count misses by a factor of three or more. The $N=3$ reconstruction is $\mu=24.782\,49$, $\theta=132.732^{\circ}$, giving $9.1094\times10^{-31}$, $1.88344\times10^{-28}$, $5.8062\times10^{-20}$ against the measured $9.1094\times10^{-31}$, $1.88352\times10^{-28}$, $5.8061\times10^{-20}$.

**[WITHDRAWN]** The rung count of the charged-lepton tower is three, and it is three by measurement. Measurement gives three charged leptons. The count of rungs is a reading of the ansatz, and the ansatz is what chose three. The sentence asserted the conclusion as the evidence.

## 6. The Node, Which Is Koide Again

**[ALGEBRA]** The root vanishes where $1+\sqrt2\cos\theta=0$, and with the coefficient $\sqrt2$ fixed by 2.4 that is $\theta_0=135^{\circ}$ exactly. The fit returns $132.732^{\circ}$, so the first rung sits $2.268^{\circ}$ from the node.

| deviation from the node | $\rho_1=m_1/m_e$ | $m_1$ |
|---|---|---|
| $0^{\circ}$ | $0$ | $0$ |
| $-1^{\circ}$ | $0.1898$ | $3.1693\times10^{-24}$ |
| $-2.268^{\circ}$ (measured) | $1.0000$ | $1.6697\times10^{-23}$ |
| $+2.268^{\circ}$ | $0.9237$ | $1.5423\times10^{-23}$ |
| $-5^{\circ}$ | $5.0822$ | $8.4866\times10^{-23}$ |
| $-10^{\circ}$ | $21.9022$ | $3.6568\times10^{-22}$ |
| $-20^{\circ}$ | $99.4151$ | $1.66\times10^{-21}$ |

**[WITHDRAWN]** The electron is light because the ladder starts almost exactly on the zero of the cosine, offered as a separate finding, and this is the cleanest physical reading the arithmetic offers.

The $2.268^{\circ}$ is not independent information. It is $Q=2/3$ written as an angle, because $\theta_0=135^{\circ}$ is forced by the same $\sqrt2$. A reader who computes $Q$ and a reader who plots the node learn the same one number. The table is kept because it is a good picture, and the picture is all it is: **the rung nearest the node is the lightest, which restates the definition of the root and is not a mechanism.**

## 7. The Open Ladder

**[ANSATZ]** Drop the circle and let the tower be an unbounded power ladder, $a_n\propto n^{p}$. **[ALGEBRA, inside that ansatz]** Then $Q_N$ has the finite limit

$$
Q_N\longrightarrow\frac{2p+1}{(p+1)^{2}},
$$

and imposing $Q=1/2$ gives $p^{2}-2p-1=0$, so

$$
p=1\pm\sqrt2 .
$$

| branch | $p$ | root $a_n$ | mass exponent | character |
|---|---|---|---|---|
| growing | $+2.414214$ | $n^{2.414}$ | $+4.828427$ | sparse, extends upward |
| decaying | $-0.414214$ | $n^{0.586}$ | $-0.828427$ | piles up at zero, unphysical |

**[FAILED]** Normalised at $m_1$ the growing branch gives $1$, $28.41$, $201.25$ against the measured $1$, $206.77$, $3477.2$. **It fits nothing at three rungs.** It is a statement about a hypothetical dense tower, and the note says so rather than advertising the exactness of $\sqrt2$.

## 8. The Continuum Pass: Four Assumptions, One Number

This section produces the number $g\propto\omega^{-0.79}$ and the dispersion $\omega\propto k^{4.83d}$. It is the most speculative part of the note, and the assumption chain is longer than the result is useful.

**[SPECULATION]** The chain, stated as a chain:

1. the closure holds in the continuum, $\left(\int\sqrt\omega\,g\,d\omega\right)^{2}=\frac12\int\omega g\,d\omega\int g\,d\omega$;
2. the density of states is a single power law, $g\propto\omega^{\gamma}$, on a finite interval;
3. the interval may be taken as $[0,\Lambda]$ with no low-energy cutoff;
4. a single dispersion $\omega\propto k^{z}$ holds over the whole range, in $d$ dimensions.

Given 1 to 4,

| quantity | value |
|---|---|
| $\gamma$ | $(-3+\sqrt2)/2=-0.792893$ |
| mirror branch | $(-3-\sqrt2)/2=-2.207107$ |
| $z/d$ | $2(1+\sqrt2)=4.828427$ |

| $d$ | $z$ |
|---|---|
| $1$ | $4.828$ |
| $2$ | $9.657$ |
| $3$ | $14.485$ |

**[WITHDRAWN]** This is the saturation rule as a number rather than a slogan: heavy rungs are rarer is not an assumption of the picture, it is what the closure forces.

It is an assumption of the picture. Assumption 2 is the statement that the density falls as a power, and the algebra then fixes the exponent. Nothing is forced about nature, and the chain has four links, of which the last would need a field theory the corpus does not have.

**The useful residue is a target, not a result:** if a dispersion is ever written down for the tower, it has to give $z\approx4.83$ in one dimension. That is a falsifiable shape, and the note keeps only that.

## 9. The Fourth Rung: Three Routes, Three Failures

**[ALGEBRA applied to data]** The question is whether a fourth charged-lepton mass is predictable. Three routes were tried; all three fail, and the failure is the result.

| route | construction | outcome | verdict |
|---|---|---|---|
| A | keep the leptons' $(\mu,\theta)$, set $N=4$ | $9.1094\times10^{-31}$, $8.41416\times10^{-31}$, $2.14846\times10^{-27}$, $4.2626\times10^{-20}$ | muon and tau vanish, replaced by two pairs |
| B | refit $N=4$ to the leptons | $8.13963\times10^{-29}$, $3.17349\times10^{-28}$, $7.58487\times10^{-28}$, $5.42\times10^{-20}$, misfit $88$ | excluded |
| C | open ladder normalised at $m_e$ | $9.1094\times10^{-31}$, $2.58486\times10^{-29}$, $1.83258\times10^{-28}$, $1.3476\times10^{-20}$, misses $\mu$ by $7$ | excluded |

**So a fourth mass cannot be predicted from the leptons' own numbers.** Three data, two parameters, one constraint: the circle is already saturated. A fourth number needs a fourth input, and the only candidates are a second tower's data, a dynamical rule (which is §8), or a symmetry (which the corpus does not have for flavour).

**A fourth route is recorded in §15**, the shifted Koide $(m_2,m_3,m_4)$. It fails like the other three, and it fails in a way worth keeping, because the arithmetic is explicit and the failure is a number rather than a judgement.

## 10. What I Think

Opinion, separated from the rest and marked as opinion. Each line carries my confidence.

1. **Koide is the only real fact here.** Confidence high. Everything else is a reparametrisation of it, an algebra exercise, or an assumption.
2. **The circle is a coordinate change, not a mechanism.** Confidence certain. §2.4 settles it: the circle is Koide, so it cannot be evidence for anything, including itself.
3. **The $N\ge3$ argument is true and nearly content-free.** Confidence certain. It excludes two and permits ten.
4. **The $45^{\circ}$ form is the one idea worth keeping.** Confidence moderate. It converts why $2/3$ into why this vector sits at $45^{\circ}$ to the uniform direction, which is a geometric question with a possible answer, unlike the number itself.
5. **The continuum pass is numerology until a dispersion exists.** Confidence high. Four stacked assumptions to produce one exponent is not a derivation, and presenting it publicly would damage the corpus.
6. **If the programme is ever completed, the missing piece is a boundary condition, not a mass formula.** Guess. Fixed phase spacing smells like a quantisation condition on a finite tower, and no amount of fitting produces one.
7. **If nothing derives the phase spacing, this should be recorded as a coincidence with a good parametrisation.** Opinion. Six parts in a million is striking, and it is also what one triple out of three gives when you look for a two-parameter pattern.

## 11. What I Would Do Next

Ranked by what would settle something, not by what is easiest to write.

| task | why it matters | cost | success looks like |
|---|---|---|---|
| re-evaluate $Q$ on the four-tuple at a common scale, charm in each scheme | the triple is renormalisation-group invariant; the four-tuple is not, and the charm scheme is the whole question | low | $Q(e,\mu,\tau,c)$ stays within $10^{-5}$ of $2/5$ in more than one charm scheme (§11.1) |
| test the $45^{\circ}$ form on any other closing triple | one success outside the leptons would change the status of the whole note | low | a sector with $Q=2/3$ at $10^{-4}$ |
| look for a boundary condition that quantises $\theta$ | the only route to a mechanism | high | a spacing $2\pi/N$ falling out of a finite tower |
| drop §8 until a dispersion exists | it is the section most likely to mislead a reader | none | the section stays dropped |
| keep the public article free of rungs | the public page can carry Koide and the failures, not the ansatz as a result | none | the public page stays as it is |

### 11.1 The Scale Test, and What It Retires

**[ALGEBRA]** The first row of the table cannot fire, and the reason is exact. The one-loop QED mass anomalous dimension is $\gamma_m=\tfrac{3}{2\pi}Q^{2}\alpha$, and every charged lepton has $Q^{2}=1$. The three lepton masses therefore run by one common factor $f(\mu)$, which cancels from $Q$:

$$
Q(fm_e,fm_\mu,fm_\tau)=Q(m_e,m_\mu,m_\tau)\qquad\text{for every }f>0 .
$$

The leading non-universal term is the Yukawa one, $\gamma_m\supset y_f^{2}/(16\pi^{2})$, and it is flavour-dependent: $y_\tau^{2}/(16\pi^{2})\approx3\times10^{-7}$, so $Q$ drifts by of order $10^{-6}$ over the decades between the lepton thresholds and $M_Z$ — three orders below the $10^{-3}$ the row proposed as its discriminator. **The test is retired rather than failed: a quantity that cannot move cannot be watched for movement.**

**[ALGEBRA applied to data]** The quantity that *is* scheme-dependent is the four-tuple, because one member is a quark and has no pole mass. At a common scale the lepton ratios are fixed and only $m_c/m_e$ moves, so the question is the charm mass in units of the lepton scale:

| charm mass | scheme | $Q(e,\mu,\tau,c)-2/5$ |
|---|---|---|
| $5.4568\times10^{-20}$ | pole, PDG | $+5007$ ppm |
| $4.1499\times10^{-20}$ | $\overline{\mathrm{MS}}$ at $m_c(m_c)$ | $+3$ ppm |
| $3.5615\times10^{-20}$ | $\overline{\mathrm{MS}}$ at $6.5352\times10^{-20}$ | $+1174$ ppm |
| $3.2352\times10^{-20}$ | $\overline{\mathrm{MS}}$ at $9.8028\times10^{-20}$ | $+3291$ ppm |

**[MEASURED]** The agreement with $2/5$ is $3$ ppm in one scheme and of order $10^{3}$ ppm in the others. The flatness defence — *it survives a charm mass uncertain by $6.5988\times10^{-22}$* — is a statement about a $\pm6.5346\times10^{-22}$ uncertainty, and the scheme spread is of order $9.8028\times10^{-21}$. **Flatness does not cover the scheme.** The three-rung relation $Q=2/3$ is untouched, being invariant to $10^{-6}$; the four-rung benchmark is a $\overline{\mathrm{MS}}$-at-$m_c$ coincidence and the note should record it as one.

## 12. Claims Withdrawn From the Previous Version

Kept as a record, because a retraction is more useful than a silent edit.

| previous claim | why it was wrong | replacement |
|---|---|---|
| the circle produces the closure for free as evidence | the circle *is* the closure, by 2.4 | the circle has zero predictive content |
| the closure tests whether the leptons lie on a circle | a test of the circle is a test of $Q=2/3$ | one number, one test |
| parity excludes every even count independently of any fit | pairing holds only at fixed $(M,\theta)$ inside the ansatz | even counts are disfavoured, not forbidden |
| the rung count is three, and three by measurement | measurement counts particles, not rungs | three is what the ansatz gives when fitted |
| the node distance as a separate finding | $135^{\circ}$ follows from the same $\sqrt2$ as $Q=2/3$ | Koide restated as an angle |
| the closure forces heavy rungs to be rarer | forced only inside the power-law density assumption | it is assumption 2, not a consequence |
| a dispersion this stiff is the theory's main dynamical demand | there is no theory yet to demand anything | a target for a future dispersion |

## 13. Checks

Every number below was recomputed before it was written.

| claim | check | result |
|---|---|---|
| Koide for the leptons | $1883.029/2824.5701$ | $0.66666051$ |
| deviation from $2/3$ | $0.66666667-0.66666051$ | $6.2\times10^{-6}$ |
| the up-type sector | $(2.16+1270+172690)/\left(\sum\sqrt m\right)^{2}$ | $0.8489808$ |
| the down-type sector | $(4.67+93.4+4180)/\left(\sum\sqrt m\right)^{2}$ | $0.7314277$ |
| the bound | Cauchy–Schwarz | $Q\le1$ |
| $N=2$ | $Q=1$ forces one $\sqrt{\rho_i}=0$ | $m=0$ |
| the variance form | $\operatorname{var}/\mu^{2}$ for the leptons | $0.999982$ |
| the circle identity | $\sum\cos=0$, $\sum\cos^{2}=3/2$ | exact for every $\theta$ |
| the node | $1+\sqrt2\cos135^{\circ}$ | $0$ |
| the open-ladder limit | $(2p+1)/(p+1)^{2}$ at $p=1+\sqrt2$ | $0.5$ |
| the open ladder at three rungs | $1$, $28.41$, $201.25$ against $1$, $206.77$, $3477.2$ | fails |
| the density exponent | $2(\gamma+1)(\gamma+2)=(\gamma+\tfrac32)^{2}$ at $\gamma=(-3+\sqrt2)/2$ | $0.5=0.5$ |
| the dispersion exponent | $2d/(\sqrt2-1)$ | $4.828427\,d$ |
| the $N=4$ pair sums | $\sqrt{\rho_0}+\sqrt{\rho_2}$, $\sqrt{\rho_1}+\sqrt{\rho_3}$ | $2.000$, $2.000$ |
| the $N=3$ reconstruction | $\mu=24.782\,49$, $\theta=132.732^{\circ}$ | $9.1094\times10^{-31}$, $1.88344\times10^{-28}$, $5.8062\times10^{-20}$ |

## 14. Two Coordinates of One Vector: Foot's Angle $45^{\circ}$ and the Phase $2/9$

*Scope.* This section was added after the note was closed. It answers one question the note left in the air, whether Foot's $45^{\circ}$ and the phase $2/9$ are two facts or one. They are one vector read in polar and azimuthal form. The section changes nothing above it: where it disagrees with §3 or §6, the disagreement is recorded in 14.13 and the earlier text is left standing, so the two readings can be compared.

The object is Koide's ratio, written in the two mass ratios $\rho_i=m_i/m_1$,

$$
Q=\frac{1+\rho_2+\rho_3}{\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}},
$$

with a square root on each term of the denominator. The section shows that the numerator is a squared length, the denominator is the square of one dot product, and the ratio between them is a function of a single angle. Every step is written out, because the content of the geometric reading is the cancellation at 14.4.

### 14.1 The two vectors

**[PUBLISHED]** R. Foot (hep-ph/9402242, 1994) makes the reading. Put the three square roots at the coordinates of a vector, and put the symmetric direction beside it:

$$
\vec r=\left(1,\sqrt{\rho_2},\sqrt{\rho_3}\right),
\qquad
\vec u=(1,1,1),
$$

with $\rho_i=m_i/m_1$ the mass ratios of §1, so that $\sqrt{\rho_1}=1$. Taking each mass as the ratio $m_i/m_1$ before the root changes no ratio of lengths and no angle, so the normalisation costs nothing and removes every unit.

Call $\vec r$ the root vector and $\vec u$ the democratic vector. The name is Foot's: a democratic vector gives the same weight to every rung. Their squared lengths follow from their definitions, and nothing else in the section needs an assumption.

| vector | components | squared length | value for the leptons |
|---|---|---|---|
| $\vec r$ | $\left(1,\sqrt{\rho_2},\sqrt{\rho_3}\right)$ | $1+\rho_2+\rho_3$ | $3684.997$ |
| $\vec u$ | $(1,1,1)$ | $3$ | $3$ |

Three choices are made in those two lines, and each matters.

1. The coordinates are square roots, not masses. Only then is the numerator of $Q$ the squared norm of the vector.
2. The second vector is $(1,1,1)$, not $(1,1,-1)$ and not a weighted vector. Only an unweighted sum reproduces $1+\sqrt{\rho_2}+\sqrt{\rho_3}$.
3. The same vector serves all three rungs. That is why the formula is symmetric in the three masses, and why it cannot tell which rung is which.

### 14.2 Step 1: the numerator is the squared length

**[ALGEBRA]** The squared length of $\vec r$ is the sum of the squares of its coordinates, and each coordinate is a square root:

$$
\lVert\vec r\rVert^{2}=1^{2}+\left(\sqrt{\rho_2}\right)^{2}+\left(\sqrt{\rho_3}\right)^{2}=1+\rho_2+\rho_3 .
$$

So the numerator of $Q$ is $\lVert\vec r\rVert^{2}$ and nothing else. Three consequences follow at once.

- The numerator is a norm, so it is positive for any triple of positive masses. $Q$ is positive.
- The numerator is quadratic in the roots. A common rescaling of the three masses rescales it by the same factor as the denominator, which is why 14.4 cancels.
- Numerically, $\lVert\vec r\rVert^{2}=1+206.768\,28+3477.228\,28=3684.997$, and $\lVert\vec r\rVert=60.704\,17$.

### 14.3 Step 2: the denominator is the square of one dot product

**[ALGEBRA]** The dot product of the two vectors is one scalar,

$$
\vec u\cdot\vec r=1\cdot 1+1\cdot\sqrt{\rho_2}+1\cdot\sqrt{\rho_3}=1+\sqrt{\rho_2}+\sqrt{\rho_3},
$$

because every component of $\vec u$ equals one. Its square is the denominator of $Q$:

$$
\left(\vec u\cdot\vec r\right)^{2}=\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}.
$$

Two remarks, both needed for the next step.

- The dot product is not the length of $\vec r$. It is the length of $\vec r$ times the cosine of the angle to $\vec u$, times $\lVert\vec u\rVert$. The deficit is the cosine, and that is the only place the angle can enter.
- The denominator is the square of a scalar, so it is not $\lVert\vec r\rVert^{2}\lVert\vec u\rVert^{2}$. The two differ by $\cos^{2}\theta_{\mathrm{flv}}$, and that difference is the whole content of the geometric reading.

For the leptons, $\vec u\cdot\vec r=74.347\,47$ and $\left(\vec u\cdot\vec r\right)^{2}=5527.546$.

### 14.4 Step 3: the angle enters, and the length cancels

**[ALGEBRA]** Let $\theta_{\mathrm{flv}}$ be the angle between $\vec r$ and $\vec u$. The definition of the dot product in terms of that angle is

$$
\vec u\cdot\vec r=\lVert\vec u\rVert\,\lVert\vec r\rVert\cos\theta_{\mathrm{flv}} .
$$

Square it:

$$
\left(\vec u\cdot\vec r\right)^{2}=\lVert\vec u\rVert^{2}\,\lVert\vec r\rVert^{2}\cos^{2}\theta_{\mathrm{flv}} .
$$

Insert $\lVert\vec u\rVert^{2}=3$:

$$
\left(\vec u\cdot\vec r\right)^{2}=3\,\lVert\vec r\rVert^{2}\cos^{2}\theta_{\mathrm{flv}} .
$$

Divide $\lVert\vec r\rVert^{2}$ by that expression. The length appears in the numerator and in the denominator, so it cancels:

$$
Q=\frac{\lVert\vec r\rVert^{2}}{\left(\vec u\cdot\vec r\right)^{2}}
=\frac{\lVert\vec r\rVert^{2}}{3\,\lVert\vec r\rVert^{2}\cos^{2}\theta_{\mathrm{flv}}}
=\frac{1}{3\cos^{2}\theta_{\mathrm{flv}}}.
$$

**The cancellation is the entire geometric content.** $Q$ does not depend on how long $\vec r$ is. It depends on the direction of $\vec r$ and on nothing else. Two triples with proportional root vectors have the same $Q$ whatever their masses, and a check on the leptons confirms it: scaling all three masses by $100$ leaves $Q$ at $0.6666605$.

The inverse form is used everywhere below:

$$
\cos\theta_{\mathrm{flv}}=\frac{1}{\sqrt{3Q}},
\qquad
\cos^{2}\theta_{\mathrm{flv}}=\frac{1}{3Q}.
$$

Since $0<\cos^{2}\theta_{\mathrm{flv}}\le1$, the identity also bounds $Q$ from below. With $\cos^{2}\theta_{\mathrm{flv}}=1$ the three roots are equal and $Q=1/3$; with $\cos\theta_{\mathrm{flv}}=1/\sqrt3$, the Cauchy–Schwarz edge of §2.1, one root vanishes and $Q=1$. So

$$
\frac13\le Q\le1 .
$$

§2.1 states the upper bound only. The lower bound $Q\ge1/3$ is the same identity read at the other end, and it says that no triple has roots flatter than the degenerate one.

**Read the display as a definition, not as a derivation.** The quotient of the two scalar products is exact for every triple of positive roots, so it cannot support the value $2/3$; it only says what direction that value fixes. In this note the hypothesis comes first (3.1) and the angle follows: the value $2/3$ is assumed, and $\theta_{\mathrm{flv}}=45^{\circ}$ is the name that assumption takes in this coordinate.

### 14.5 Step 4: the numbers for the lepton triple

**[MEASURED]** Each intermediate quantity, in the order it is used:

| step | quantity | expression | value |
|---|---|---|---|
| 1 | the masses, PDG | $m_e,m_\mu,m_\tau$ | $9.109\,38\times10^{-31}$, $1.883\,532\times10^{-28}$, $3.167\,9.8982\times10^{-19}$ |
| 2 | the coordinates | $\sqrt{\rho_i}$ | $1$, $14.379440$, $58.968028$ |
| 3 | numerator | $\lVert\vec r\rVert^{2}=1+\rho_2+\rho_3$ | $3684.997$ |
| 4 | length | $\lVert\vec r\rVert$ | $60.70417$ |
| 5 | length of $\vec u$ | $\sqrt3$ | $1.732051$ |
| 6 | dot product | $\vec u\cdot\vec r=1+\sqrt{\rho_2}+\sqrt{\rho_3}$ | $74.34747$ |
| 7 | denominator | $\left(\vec u\cdot\vec r\right)^{2}$ | $5527.546$ |
| 8 | ratio | $Q$ | $0.66666051$ |
| 9 | cosine | $\vec u\cdot\vec r/(\lVert\vec u\rVert\,\lVert\vec r\rVert)$ | $0.7071100$ |
| 10 | squared cosine | $\cos^{2}\theta_{\mathrm{flv}}$ | $0.5000046$ |
| 11 | the identity | $1/(3\cos^{2}\theta_{\mathrm{flv}})$ | $0.6666605$ |
| 12 | the angle | $\arccos(0.7071100)$ | $44.99974^{\circ}$ |

Step 11 is a check and not a new number: $1/(3\times0.5000046)=0.6666605$ reproduces step 8 from the cosine alone.

A third route passes through the orthogonal split, which 14.7 uses and which is worth writing here because it shows what the angle measures. Separate $\vec r$ into a part along the diagonal and a part orthogonal to it:

$$
\vec r=r_{\parallel}\vec u+\vec v,
\qquad
r_{\parallel}=\vec u\cdot\vec r=\frac{1+\sqrt{\rho_2}+\sqrt{\rho_3}}{\sqrt3}=42.92453,
\qquad
\vec v\cdot\vec u=0 ,
$$

with $\vec u=\vec u/\sqrt3$. Then $\lVert\vec v\rVert^{2}=\lVert\vec r\rVert^{2}-r_{\parallel}^{2}=1842.481$ against $r_{\parallel}^{2}=1842.515$, so $\lVert\vec v\rVert=42.92413$ and

$$
\tan\theta_{\mathrm{flv}}=\frac{\lVert\vec v\rVert}{r_{\parallel}}=0.9999908,
\qquad
Q=\frac{r_{\parallel}^{2}+\lVert\vec v\rVert^{2}}{3r_{\parallel}^{2}}=\frac{1+\tan^{2}\theta_{\mathrm{flv}}}{3}=0.6666605 .
$$

So the angle is the ratio of the off-diagonal part of the root vector to its diagonal part. Koide is the statement that the two parts have the same length.

| route | expression | value |
|---|---|---|
| A, from the masses | $\sum m/\left(\sum\sqrt m\right)^{2}$ | $0.66666051$ |
| B, from the cosine | $1/(3\cos^{2}\theta_{\mathrm{flv}})$ | $0.66666051$ |
| C, from the split | $\left(r_{\parallel}^{2}+\lVert\vec v\rVert^{2}\right)/3r_{\parallel}^{2}$ | $0.66666051$ |

**Three routes, one number.** The routes compute the same quantity, so their agreement tests the arithmetic and not the physics. It does test that no step was misstated, which is what the table is for.

### 14.6 Step 5: the inverse, and what $45^{\circ}$ says

**[ALGEBRA]** Solving 14.4 for the angle gives $\cos^{2}\theta_{\mathrm{flv}}=1/(3Q)$, hence $\cos\theta_{\mathrm{flv}}=1/\sqrt{3Q}$ and $\theta_{\mathrm{flv}}=\arccos\left(1/\sqrt{3Q}\right)$. For the leptons, $1/(3Q)=0.5000046$, $\cos\theta_{\mathrm{flv}}=0.7071100$, and $1/\sqrt2=0.7071068$; the difference is $3.2\times10^{-6}$, which is the $Q$ residual carried through a square root. So

$$
Q=\frac23\iff\cos^{2}\theta_{\mathrm{flv}}=\frac12\iff\theta_{\mathrm{flv}}=45^{\circ}.
$$

The statement has four equivalent forms. They are one equation, and each names a different object:

| form | statement | lepton value |
|---|---|---|
| the ratio | $Q=2/3$ | $0.66666051$ |
| the angle | $\cos^{2}\theta_{\mathrm{flv}}=1/2$ | $0.5000046$ |
| the vectors | $\lVert\vec r\rVert^{2}=\tfrac23\left(\vec u\cdot\vec r\right)^{2}$ | $1883.029$ against $1883.047$ |
| the parts | $\lVert\vec v\rVert=r_{\parallel}$ | $30.68397$ against $30.68425$ |

The last two carry content. The first is a number; the second is one numeral in one unit; the third fixes the projection on the diagonal relative to the length; the fourth says the off-diagonal part has the length of the diagonal part. **The invariant statement of Koide's $45^{\circ}$ is $\lVert\vec v\rVert=r_{\parallel}$, equivalently $\sigma=\mu$.** In degrees, $45$ is an integer only because of the unit we inherited, and a reading of the relation that rests on the roundness of $45$ rests on the unit.

Two consequences follow, and the note keeps both.

- $Q$ measures a shape and not a scale, by 14.4. A mechanism that fixes $Q$ must fix a direction in the space of the roots.
- $Q=2/3$ is the same condition in three dimensions as $Q=2/N$ is in $N$ dimensions: the root vector at $45^{\circ}$ to the diagonal. §2.2's $N\ge3$ argument and Foot's angle are then one statement, and neither counts rungs.

### 14.7 The angle is the variance

**[ALGEBRA]** The angle of 14.5 has a statistical name. For the three coordinates of $\vec v$,

$$
\vec r-\mu\,\vec u=\vec v,
\qquad
\sigma^{2}=\frac13\sum_i\left(\sqrt{\rho_i}-\mu\right)^{2}=\frac{\lVert\vec v\rVert^{2}}{3},
$$

because the mean of the three components of $\vec v$ is zero by construction. Dividing by $r_{\parallel}=\sqrt3\,\mu$,

$$
\tan\theta_{\mathrm{flv}}=\frac{\lVert\vec v\rVert}{r_{\parallel}}=\frac{\sqrt3\,\sigma}{\sqrt3\,\mu}=\frac{\sigma}{\mu},
\qquad
Q=\frac{1+\tan^{2}\theta_{\mathrm{flv}}}{3}.
$$

Measured, $\sigma/\mu=0.9999908$ and $\theta_{\mathrm{flv}}=44.9997^{\circ}$. This is the warrant that §2.3 asserted without a proof: §2.3 wrote $\operatorname{var}/\mu^{2}=0.999982$ and said the vector sits at $45^{\circ}$; the identity here is the reason, and the two numbers differ only because one is squared.

The form is worth keeping because it is scale-free. $\sigma/\mu$ is invariant under $\sqrt{\rho_i}\to\lambda \sqrt{\rho_i}$, so Koide says the three roots are as spread as their own mean. That is the only shape statement the closure makes.

### 14.8 The map is one to one, so the angle carries the coefficient

**[ALGEBRA]** $Q\mapsto\theta_{\mathrm{flv}}$ is monotone on $[1/3,1]$, as Foot notes, and it is invertible: $\theta_{\mathrm{flv}}=\arccos(1/\sqrt{3Q})$. Nothing is added by writing the angle, and nothing is lost.

| $Q$ | $1/3$ | $1/2$ | $2/3$ | $3/4$ | $1$ |
|---|---|---|---|---|---|
| $\theta_{\mathrm{flv}}$ | $0^{\circ}$ | $35.264^{\circ}$ | $45^{\circ}$ | $48.190^{\circ}$ | $54.736^{\circ}$ |

Foot makes the same point with other coefficients: $3/4$ corresponds to $48.189^{\circ}$ and $1/2$ to $35.264^{\circ}$. A theory that produces $45^{\circ}$ and a theory that produces $2/3$ have produced the same number, and neither has produced a mechanism.

| triple | $Q$ | $\theta_{\mathrm{flv}}$ |
|---|---|---|
| equal masses | $0.333333$ | $0^{\circ}$ |
| $e,\mu,\tau$ | $0.6666605$ | $44.9997^{\circ}$ |
| $d,s,b$ | $0.7314277$ | $47.5398^{\circ}$ |
| $u,c,t$ | $0.8489808$ | $51.2003^{\circ}$ |
| one mass only | $1.000000$ | $54.7356^{\circ}$ |

The quark sectors sit $2.54^{\circ}$ and $6.20^{\circ}$ outside the closing angle, so they do not close. That is §1's failure written as an angular distance.

### 14.9 The phase is the azimuth

**[ALGEBRA]** The angle $\theta_{\mathrm{flv}}$ fixes the direction of $\vec r$ relative to $\vec u$ but not its position around $\vec u$. A second angle is needed, and one representation supplies it. Every triple of roots has exactly one representation

$$
\sqrt{\rho_i}=\mu+R\cos\left(\delta+\frac{2\pi i}{3}\right),
\qquad i=1,2,3,
$$

with $\mu$ the mean of the roots and $R\ge0$. Three parameters, three roots, no assumption: this is a change of coordinates, and it reproduces any triple exactly. Checked on $[1,2,4]$ and on $[1,1,10]$, both to machine precision, and on the leptons with $\mu=24.78249$, $R=35.04741$, $\delta=0.2222296$.

Two sums carry the whole of the closure in this language, and each is checked at $\delta=0$, where the cosines are $1$, $-1/2$, $-1/2$:

| sum | value | at $\delta=0$ |
|---|---|---|
| $\sum_i\cos\left(\delta+2\pi i/3\right)$ | $0$ | $1-\tfrac12-\tfrac12=0$ |
| $\sum_i\cos^{2}\left(\delta+2\pi i/3\right)$ | $3/2$ | $1+\tfrac14+\tfrac14=1.5$ |

With those two, the numerator and the denominator of $Q$ follow in one line each:

$$
\sum_i \rho_i=3\mu^{2}+\tfrac32 R^{2},
\qquad
\left(\sum_i \sqrt{\rho_i}\right)^{2}=9\mu^{2},
$$

so

$$
Q=\frac{3\mu^{2}+\tfrac32R^{2}}{9\mu^{2}}=\frac13\left(1+\frac{R^{2}}{2\mu^{2}}\right).
$$

**$\delta$ does not appear.** $Q$ is blind to the phase, and the closure is a statement about the radius:

$$
Q=\frac23\iff R=\sqrt2\,\mu .
$$

The ratio $R/(\sqrt2\mu)$ is $\tan\theta_{\mathrm{flv}}$ of 14.5, so the radius and the polar angle are one number. The circle of §2.4 is the locus $R=\sqrt2\mu$; the phase is the position on it. That is the exact form of §2.4's sentence "the circle contains no information beyond Koide".

### 14.10 The $120^{\circ}$ spacing is a projection, not an assumption

**[ALGEBRA]** §3 calls the equal spacing an assumption. At $N=3$ it is not one, and the proof is three lines. Let $\vec e_i$ be the three coordinate axes of $\mathbb R^{3}$ and project each onto the plane orthogonal to $\vec u$:

$$
\vec p_i=\vec e_i-\left(\vec e_i\cdot\vec u\right)\vec u
=\vec e_i-\tfrac13(1,1,1).
$$

Then, because $\vec e_i\cdot\vec e_j=\delta_{ij}$ and $|\vec u|^{2}=1$,

$$
\vec p_i\cdot\vec p_j=\delta_{ij}-\tfrac13,
\qquad
\lVert\vec p_i\rVert^{2}=\tfrac23 .
$$

For $i\neq j$ the cosine between the projections is $\left(-\tfrac13\right)/\left(\tfrac23\right)=-\tfrac12$, which is $120^{\circ}$. So the three roots are the components of one vector along three directions forced to be equally spaced. **Nothing else could happen:** the spacing is the dimension of the space, not a choice about it.

The same construction in $N$ dimensions gives $\cos\theta_{ij}=-1/(N-1)$, hence

| $N$ | projected angle |
|---|---|
| $2$ | $180^{\circ}$ |
| $3$ | $120^{\circ}$ |
| $4$ | $109.47^{\circ}$ |
| $5$ | $104.48^{\circ}$ |
| $\to\infty$ | $90^{\circ}$ |

So the $2\pi/N$ spacing used in §5 is not this projection for any $N\neq3$. At $N=4$ the projected spacing is $109.47^{\circ}$, not $90^{\circ}$. The fits of §5 test a chosen extension of the ansatz, and their failure is a fact about the choice. What the circle ansatz assumes is the radius condition $R=\sqrt2\mu$, which is $Q=2/3$ itself, together with the value of $\delta$; the spacing it does not assume.

### 14.11 The phase, measured

**[MEASURED, PUBLISHED]** Solving the three masses for $\delta$ in the convention of 14.9:

| quantity | value |
|---|---|
| $\mu$ | $24.78249$ |
| $R$ | $35.04741$ |
| $R/(\sqrt2\mu)=\tan\theta_{\mathrm{flv}}$ | $0.9999908$ |
| $\delta$ | $0.2222296$ rad $=12.73282^{\circ}$ |
| $2/9$ | $0.2222222$ rad $=12.73240^{\circ}$ |
| difference | $7.4\times10^{-6}$ rad, $0.00042^{\circ}$ |
| first-rung argument $\delta+120^{\circ}$ | $132.7328^{\circ}$ |

The closed form is worth writing, because it shows that the phase is a ratio of differences of roots and not a fitted number:

$$
\tan\delta=\frac{\sqrt3\left(\sqrt{\rho_2}-\sqrt{\rho_1}\right)}{2\sqrt{\rho_3}-\sqrt{\rho_2}-\sqrt{\rho_1}}
=\frac{\sqrt3\left(14.379440-1\right)}{2(58.968028)-14.379440-1}
=\frac{23.1739}{102.5566}=0.225962 .
$$

With $\arctan$ that is $\delta=0.2222296$, and the two lines behind it are $\cos(\delta+240^{\circ})-\cos(\delta+120^{\circ})=\sqrt3\sin\delta$ and $2\cos\delta-\cos(\delta+240^{\circ})-\cos(\delta+120^{\circ})=3\cos\delta$.

The convention is part of the number and is stated once. $\delta$ is defined by $i=1,2,3$ attached to $e,\mu,\tau$ and by the plus sign in $\cos(\delta+2\pi i/3)$, so the $e$ rung carries the argument $\delta+120^{\circ}$ and the $\tau$ rung carries $\delta$. Relabelling the rungs shifts $\delta$ by $120^{\circ}$, and using a minus sign replaces $\delta$ by $-\delta$. The number $2/9$ means nothing without the convention.

With $Q=2/3$ imposed, the reconstruction is most sensitive to $\delta$ in the light rung:

| $\delta$ | $m_e$ | $m_\mu$ | $m_\tau$ |
|---|---|---|---|
| fitted $0.2222296$ | $0.51077$ | $105.6570$ | $1776.879$ |
| $2/9$ | $0.51097$ | $105.6533$ | $1776.882$ |
| measured | $0.51100$ | $105.6584$ | $1776.860$ |

Imposing $\delta=2/9$ with $m_e$ and $m_\mu$ as input predicts $m_\tau=3.167\,730\,9.165\times10^{-20}$, against $3.167\,730\,3\times10^{-27}$ in the literature (arXiv:1210.4125) and $3.167\,54\times10^{-27}$ measured. That prediction is as good as the closure's own, and the two are not simultaneous: $Q=2/3$ and $\delta=2/9$ cannot both be exact for the measured masses.

Three pairwise estimates agree to $1.4\times10^{-5}$:

| pair used | $\delta$ |
|---|---|
| $e,\mu$ | $0.2222220$ |
| $e,\tau$ | $0.2222208$ |
| $\mu,\tau$ | $0.2222345$ |

**The agreement is not independent evidence.** The spread is the $Q$ residual, because all three estimates are the same three masses read differently.

### 14.12 What the two lenses do not do

1. **They do not explain $2/3$.** The angle is $2/3$; the phase parametrisation is a coordinate change. Both are exact and neither is a mechanism.
2. **They are not two independent facts.** $\theta_{\mathrm{flv}}$ and $\delta$ are the polar and azimuthal angles of one vector. A fit to one is a fit to the same three masses as the other.
3. **$2/9$ is not derived.** No argument here produces it. The corpus's candidates live outside this section: a Green's-function constant $2\pi^{2}/9$ on a $Z_3$-sampled circle, with a free normalisation, and a hypercharge rule $\delta=(1+|Y|)/9$ that fits the leptons and the up quarks and fails its own sum rule. Both are quoted in `articles_external/Koide/` and neither is adopted.
4. **$45^{\circ}$ is not fundamental because it is round.** The invariant is $\lVert\vec v\rVert=r_{\parallel}$, equivalently $\sigma=\mu$.
5. **The phase is not evidence of order replacing chaos.** Three numbers to three parameters is a reparametrisation. The only content is that $\delta$ is small and close to a short fraction, and small numbers of that kind are common in fitted triples.
6. **Neither coordinate fixes the other.** $Q$ is blind to $\delta$ by 14.9, and 14.13 shows that $Q$ does not fix the distance from the node.

### 14.13 Where this disagrees with §3 and §6

Both disagreements are exact, and both are stated without editing the earlier sections.

**§3 calls the phase spacing an assumption. At $N=3$ it is geometry.** By 14.10 the three samples at $120^{\circ}$ are the projections of the three axes, so the spacing is forced by the dimension. What is assumed in the circle ansatz is the radius condition $R=\sqrt2\mu$, which is $Q=2/3$ itself, together with the value of $\delta$. §3's table is right that the closure is assumed and not derived; its sentence about the spacing is not.

**§6 makes the electron's distance from the node equal to $Q$. It is the phase.** The node, where a root vanishes, is at $\delta=15^{\circ}$; its position is fixed by the coefficient $\sqrt2$ and so by $Q$. The electron's distance from it is $15^{\circ}-\delta=2.267^{\circ}$, and that number is $\delta$, which $Q$ does not fix. The counterexample is exact and uses the note's own formula, normalised with $R=\sqrt2\mu$ so that every row has $Q=2/3$:

| $\delta$ | roots $\sqrt{\rho_i}/\mu$ | masses, with $\mu^{2}m_e=1.0255\times10^{-20}$ | $Q$ |
|---|---|---|---|
| $15^{\circ}$ (node) | $0.0000$, $0.6340$, $2.3660$ | $0$, $4.1204\times10^{-21}$, $5.741\times10^{-20}$ | $2/3$ |
| $12.7328^{\circ}$ (measured) | $0.0403$, $0.5802$, $2.3795$ | $1.6698\times10^{-23}$, $3.4526\times10^{-21}$, $5.8062\times10^{-20}$ | $2/3$ |
| $0^{\circ}$ | $0.2929$, $0.2929$, $2.4142$ | $8.79\times10^{-22}$, $8.79\times10^{-22}$, $5.977\times10^{-20}$ | $2/3$ |

Every row has $Q=2/3$ exactly, and the light rung ranges from zero to $8.79\times10^{-22}$. So the node's location is $Q$ and the distance from it is not. The sentence in §12 that retracts "the node distance as a separate finding" therefore retracts too much: the distance is a second coordinate, and it is the phase the note fits in §5 without naming it.

The positivity window is the same statement from the other side. Requiring $\sqrt{\rho_i}\ge0$ for all three rungs confines $\delta$ to $(-15^{\circ},15^{\circ})$ modulo $120^{\circ}$, whose edges are the nodes. The measured $\delta$ sits $2.267^{\circ}$ inside that boundary.

### 14.14 What the section leaves open

The root vector has three coordinates: a scale $\mu$, a polar angle $\theta_{\mathrm{flv}}$, and an azimuth $\delta$. Koide fixes $\theta_{\mathrm{flv}}=45^{\circ}$. Nothing in the note fixes $\delta$, and $\delta$ is where the remaining content sits, because $\theta_{\mathrm{flv}}$ is $Q$ under another name.

That reframes the target of §11. A mechanism for flavour must produce two numbers and not one: a shape ratio $\sigma/\mu$ equal to $1$, and a phase $\delta$ equal to a short fraction of a radian. The first is a ratio and can come from a projection or an alignment. The second is an angle and needs a boundary condition on a finite tower, which the corpus does not have. The gap named at the end of §10 is therefore unchanged in kind and narrower in statement.

One falsifiable shape is worth recording. If any other triple closes, it must appear at $45^{\circ}$ in the table of 14.8, and its phase must be computed in the convention of 14.11. The quark sectors sit at $47.54^{\circ}$ and $51.20^{\circ}$, so they do not close, and their phases are not quoted here because their masses need a stated scale before the number means anything.

### 14.15 Checks made inside this section

| claim | check | result |
|---|---|---|
| the numerator | $1+\rho_2+\rho_3$ for the leptons | $3684.997$ |
| the denominator | $\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{2}$ | $5527.546$ |
| the identity | $1/(3\cos^{2}\theta_{\mathrm{flv}})$ | $0.66666051$ |
| the cancellation | $Q$ with all masses scaled by $100$ | $0.6666605$, unchanged |
| the lower bound | $Q$ for equal masses | $1/3$ |
| the cone | $\arccos(1/\sqrt3)$ | $54.73561^{\circ}$ |
| the inverse | $\arccos\left(1/\sqrt{3Q}\right)$ | $44.99974^{\circ}$ |
| the split | $r_{\parallel}$ and $\lVert\vec v\rVert$ | $30.68425$, $30.68397$ |
| the three routes | A, B, C | $0.66666051$ each |
| the cosine sums | $1-\tfrac12-\tfrac12$ and $1+\tfrac14+\tfrac14$ | $0$, $1.5$ |
| the radius form | $R^{2}/(2\mu^{2})$ against $3Q-1$ | $0.99998153$ both |
| the decomposition | $[1,2,4]$ and $[1,1,10]$ | reproduced, error $<10^{-15}$ |
| the projection | $\vec p_i\cdot\vec p_j=-1/3$, $\lVert\vec p_i\rVert^{2}=2/3$ | $\cos=-1/2$, $120^{\circ}$ |
| the $N=4$ projection | $-1/(N-1)$ | $109.471^{\circ}$ |
| the closed form for the phase | $\sqrt3(\sqrt{\rho_2}-\sqrt{\rho_1})/(2\sqrt{\rho_3}-\sqrt{\rho_2}-\sqrt{\rho_1})$ | $0.22596$, $\delta=0.2222296$ |
| the $\tau$ prediction | $\delta=2/9$ with $m_e$, $m_\mu$ | $3.16773\times10^{-27}$ |
| the counterexample | $\delta=0$, the measured $\mu$ | $4.79536\times10^{-29}$, $4.79536\times10^{-29}$, $5.9771\times10^{-20}$, $Q=2/3$ |
| the window | $1+\sqrt2\cos(\delta+120^{\circ})$ at $\delta=\pm15^{\circ}$ | $0$ |

### 14.16 Is the Value $2/3$ an Accident? A Counted Answer

§10 item 7 records the relation as "a coincidence with a good parametrisation". That verdict is too weak, and this subsection replaces it with a number. The question has an answer, the answer is about one in a thousand, and the standing difficulty is not improbability at all.

#### 14.16.1 What has to be counted

Three triples are in the data: the charged leptons and the two quark sectors. One of them closes to six parts in a million and the other two miss by $0.18$ and $0.065$. The claim "accident" says that the closing triple is an unremarkable draw from the space of possible triples. That claim is testable, because the space of triples has a measure.

**[ALGEBRA]** Fix the direction of the root vector and let it be uniform in the positive octant, which is the natural measure for three positive masses with no scale. Since $Q$ depends on direction only (14.4), a direction has one coordinate, $c=\cos\theta_{\mathrm{flv}}\in[1/\sqrt3,1]$, uniform in $c$. With $Q=1/(3c^{2})$,

$$
f_Q(q)=\frac{q^{-3/2}}{2\sqrt3\left(1-1/\sqrt3\right)}=0.6830\,q^{-3/2},
\qquad
\int_{1/3}^{1}f_Q\,dq=1 .
$$

The density falls from $3.55$ at $Q=1/3$ to $0.683$ at $Q=1$, so the democratic end is the crowded end. At $Q=2/3$ the density is $1.2548$.

The window is fixed by the data, not chosen: $Q$ is measured to $\pm6.2\times10^{-6}$ of $2/3$. The probability that one structureless triple lands in that window is

$$
P=2\,(6.2\times10^{-6})\,(1.2548)=1.56\times10^{-5},
$$

which is one in $64{,}000$. The answer moves by less than a factor of two under a different prior on $Q$: uniform in $Q$ gives one in $54{,}000$, and a Monte Carlo over a uniform simplex of roots gives one in $100{,}000$. **The scale of the answer is $10^{-5}$, and it does not depend on the choice of measure.**

#### 14.16.2 The correction that has to be made, and the answer it gives

The figure of 14.16.1 is not yet the right one, because a hit on any short fraction would have been noticed and written up. The window has to be multiplied by the number of short fractions that sit in the range.

**[ALGEBRA]** The fractions with denominator at most nine inside $[1/3,1]$ number twenty:

$$
\tfrac13,\ \tfrac38,\ \tfrac25,\ \tfrac37,\ \tfrac49,\ \tfrac12,\ \tfrac59,\ \tfrac47,\ \tfrac35,\ \tfrac58,\ \tfrac23,\ \tfrac57,\ \tfrac34,\ \tfrac79,\ \tfrac45,\ \tfrac56,\ \tfrac67,\ \tfrac78,\ \tfrac89,\ 1 .
$$

Twenty candidates, three triples, and the same window of $1.86\times10^{-5}$ in $Q$ each time:

$$
P_{\text{corrected}}=3\times20\times1.86\times10^{-5}=1.1\times10^{-3}.
$$

**The honest figure is one in nine hundred, which is about three sigma.** It is not one in $64{,}000$. A reader who quotes the smaller number has counted one candidate value after seeing which value won.

Three sigma is a real hit and not a proof. It is the level at which a result is worth pursuing and not the level at which a result is believed.

#### 14.16.3 The part that needs no probability

One property of $2/3$ is exact and does not enter the count above, because it is the same number restated. It is still worth separating, since it converts the number into a statement about the rung count.

**[ALGEBRA]** For $N$ rungs the ratio $Q$ is confined to $[1/N,1]$: the floor is the democratic triple and the ceiling is the single-mass triple. The closure value is $2/N$. The midpoint of the interval is $(1/N+1)/2=(N+1)/(2N)$. Then

$$
\frac{N+1}{2N}=\frac{2}{N}\iff N+1=4\iff N=3 .
$$

| $N$ | closure value $2/N$ | midpoint of $[1/N,1]$ | equal | position in its interval |
|---|---|---|---|---|
| $2$ | $1.000$ | $0.750$ | no | $1.000$ |
| $3$ | $0.667$ | $0.667$ | **yes** | $0.500$ |
| $4$ | $0.500$ | $0.625$ | no | $0.333$ |
| $5$ | $0.400$ | $0.600$ | no | $0.250$ |
| $6$ | $0.333$ | $0.583$ | no | $0.200$ |

**Three is the only count for which the closure value is the middle of its own allowed range.** So the sentence "$Q=2/3$" and the sentence "three rungs" are the same sentence, once the bound is known. This is a sharpening of what the number means; it is not extra evidence, and the section does not count it twice.

A second exact tie comes from 14.10. The closure value sits at the fraction $1/(N-1)$ of its interval, and the projected spacing of the rung directions has cosine $-1/(N-1)$. The same magnitude appears on both sides, and at $N=3$ both are $1/2$: the coefficient is half way up its range, and the directions are $120^{\circ}$ apart. Table of the first column and table of 14.10 are the same row index.

#### 14.16.4 What the corpus supplies at $2/3$, and what it does not

The corpus produces $2/3$ exactly, several times. The list has to be read with care, because the appearances are not all independent, and two of them move with a choice of basis.

| where | the statement | origin | status |
|---|---|---|---|
| $u_R$ hypercharge | $Y=+2/3$ | $Q=T_3+\tfrac12(B-L)$ with $B-L=+\tfrac13$ on a quark | exact, ratio-fixed |
| the quartet trace | $3\left(+\tfrac13\right)+(-1)=0$ | three colours against one lepton | exact, ratio-fixed |
| the charge spectrum of one ideal | $0,\ \tfrac13,\ \tfrac23,\ 1$ | the minimal left ideal of the colour algebra | exact |
| the photon direction | $\sqrt{2/3}$ on the fifteenth Cartan | $\tfrac12\sqrt{8/3}$ with $\operatorname{tr}(T^{15})^{2}=\tfrac12$ | moves with the generator basis |
| the one-loop coefficient | $b_0=11-\tfrac23 N_f$ | the Weyl-fermion Dynkin index | convention on the index |
| the cubic anomaly | terms in $(2/3)^{3}$ | the hypercharge values above | exact, ratio-fixed |

Sources: [Charge Quantisation from the Fourth Colour: One Trace, One Third](../articles_physics/charge-quantisation-from-the-fourth-line-one-trace-one-third.html), [The Standard Model Content](../articles_physics/the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html), [The Photon as the Unbroken Mixture](../articles_physics/the-photon-as-the-unbroken-mixture.html), and [The Gluon: An Octet Outside the Biquaternion Algebra](../articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.html).

**Two honest deductions.** First, the appearances are not six independent sightings. The first, second, third and sixth rows are one fact: the trace $3\cdot\tfrac13-1=0$, which fixes a ratio of $1$ to $3$. The fourth and fifth rows are normalisations and move with a convention, and the photon article says so itself. So the model produces $2/3$ **once**, at the level of a trace ratio, and everything else descends from it or from a basis choice.

Second, the origin of the trace ratio is a count. Three colours share the quark eigenvalue, so a third is forced, and $2/3$ follows from $2\cdot\tfrac13$. The charge article states the count explicitly: "the denominator is a count ... three is the number of dimensions the algebra supplies for them".

#### 14.16.5 The two values of $2/3$, and the one thing they do not share

Both values descend from three, and the resemblance is real. It is not yet a derivation.

| | the model's $2/3$ | Koide's $2/3$ |
|---|---|---|
| the three | the number of colours, $\mathbf{4}=\mathbf{3}\oplus\mathbf{1}$ | the number of rungs of one tower |
| the object | a ratio of $B-L$ eigenvalues | a ratio of sums of masses |
| what fixes it | the trace $\sum_i\lambda_i\sqrt{\rho_i}=0$ on four states | the direction of $\vec r$ at the midpoint of its interval |
| status | structural, exact, scale-free | measured, exact to $6\times10^{-6}$ |
| the missing step | none | why $\sigma=\mu$ |

**What the two values share is the numeral and the number three. What they do not share is the object it is a ratio of.** A colour trace is a statement about the dimension of a representation. Koide's ratio is a statement about the shape of a mass spectrum. Nothing in the corpus maps one onto the other, and this section does not claim to.

That is the precise form of the objection that has to be answered. It is not "the coincidence is improbable". It is "the coincidence is probable enough at three sigma, and the numeral is produced by two different counting games".

#### 14.16.6 The verdict, and what would overturn it

1. **The value is not an accident.** One in nine hundred after the correction for short fractions, and the closing triple is the only one of three. Confidence: moderate to high.
2. **The stronger claim, that the model predicts it, is not established.** The model's $2/3$ is a trace ratio of $1$ to $3$; Koide's is a mass ratio. Confidence: certain that the step is missing.
3. **§10 item 7 is too weak and should be read with this subsection.** "A coincidence with a good parametrisation" was written before the probability was counted. The correct statement is: a three-sigma hit on a value the algebra also produces, whose mechanism is unidentified.
4. **The number is worth pursuing, and the target is unchanged.** It is 14.14's: a mechanism must give $\sigma=\mu$ and a phase $\delta$. A trace ratio cannot do that by itself, because it carries no mass scale and no spectrum.

Three outcomes would end the reading, and each is a measurement rather than an argument:

| outcome | effect |
|---|---|
| $Q$ drifts by more than $10^{-3}$ between the pole and a common scale (§11, first row) | the value is a low-energy accident after all |
| a fourth charged lepton appears and does not close | the closure is a property of the triple, not of a tower |
| the neutrino or quark sector closes at $Q=2/N$ with $N\neq3$ | the rung count is not three, and 14.16.3 loses its unique solution |

#### 14.16.7 Checks made inside this subsection

| claim | check | result |
|---|---|---|
| the density of $Q$ | $\int_{1/3}^{1}0.6830\,q^{-3/2}dq$ | $1.000$ |
| the density at $2/3$ | $0.6830\times(2/3)^{-3/2}$ | $1.255$ |
| the naive probability | $2(6.2\times10^{-6})(1.255)$ | $1.56\times10^{-5}$, one in $64{,}000$ |
| the prior dependence | uniform in $Q$, simplex of roots | one in $54{,}000$, one in $100{,}000$ |
| the short fractions | denominators $\le9$ in $[1/3,1]$ | $20$ |
| the corrected probability | $3\times20\times1.86\times10^{-5}$ | $1.1\times10^{-3}$, one in $900$ |
| the midpoint identity | $(1/N+1)/2=2/N$ | $N=3$ only |
| the position in the interval | $\left(2/N-1/N\right)/\left(1-1/N\right)$ | $1/(N-1)$ |
| the tie with 14.10 | $\lvert\cos\theta_{ij}\rvert$ against the position | both $1/(N-1)$; both $1/2$ at $N=3$ |
| the trace | $3\left(+\tfrac13\right)+(-1)$ | $0$ |
| the $u_R$ charge | $\tfrac12+\tfrac12\left(+\tfrac13\right)$ | $+\tfrac23$ |

## 15. Increment: The Shifted Koide $(m_2,m_3,m_4)$, and Why Recovering the Electron Is Not Evidence

**This section is an increment, not a result.** It records one substitution, the algebra it forces, and the two questions the substitution raises. The first question is whether the relation still says anything once shifted; the answer is that it says the same thing twice and nothing more. The second is whether the shifted relation predicts a fourth mass; it does, and the prediction is dead on arrival. The arithmetic is kept because it took an afternoon and it settles both questions.

### 15.1 The substitution, and the quadratic it forces

**[ALGEBRA]** The relation of §1 is written for the triple $(m_1,m_2,m_3)$. Shift the indices by one rung:

$$
Q=\frac{1+\rho_3+\rho_4}{\left(1+\sqrt{\rho_3}+\sqrt{\rho_4}\right)^{2}}=\frac{2}{3},
\qquad
\rho_i=\frac{m_i}{m_e},
\qquad (m_2,m_3,m_4)=(m_\mu,m_\tau,m_4),
$$

where every ratio keeps the electron as the unit of §1, so that the shifted triple is the first triple with one index moved along and the numbers below are directly comparable with §1.

**[ALGEBRA]** In the electron units of §1, with $S=\sqrt{\rho_2}+\sqrt{\rho_3}$ and $T=\rho_2+\rho_3$, clearing the denominator gives a quadratic in the one unknown $\sqrt{\rho_4}$:

$$
\rho_4-4S\,\sqrt{\rho_4}+3T-2S^{2}=0 .
$$

**[ALGEBRA]** Its discriminant is $24S^{2}-12T=12\left(\rho_2+4\sqrt{\rho_2}\sqrt{\rho_3}+\rho_3\right)$, which is positive for any two positive masses. **So the shifted relation never fails to offer a solution. It always has two real roots, one above the pair and one below it.** That fact is the first sign that the substitution buys nothing: an equation that always has a solution cannot fail, and an equation that cannot fail is not a test.

**[ALGEBRA]** The root in closed form:

$$
\rho_4=\left[\,2\left(\sqrt{\rho_2}+\sqrt{\rho_3}\right)\;\pm\;\sqrt{3\left(\rho_2+4\sqrt{\rho_2}\sqrt{\rho_3}+\rho_3\right)}\,\right]^{2}.
$$

### 15.2 The two roots

**[ALGEBRA applied to data]** With the PDG masses, $\sqrt{\rho_2}=14.379440$ and $\sqrt{\rho_3}=58.968028$:

| root | $\sqrt{\rho_4}$ | $\rho_4$ | what it is |
|---|---|---|---|
| $+$ | $292.390$ | $85\,492$ | the equation's output, $1.4275\times10^{-18}$: not a prediction |
| $-$ | $0.999650$ | $0.999300$ | the electron, to $0.07\%$ |

| comparison | value |
|---|---|
| predicted $\sqrt{\rho_1}$ | $0.999650$ |
| measured $\sqrt{\rho_1}$ | $1$ |
| difference in the root | $-0.0350\%$ |
| difference in mass | $-0.0700\%$ |
| $Q$ at the predicted root | $0.666666666667$, exact by construction |

**The minus root is the electron.** That is the observation to be explained, and it is explained below: it is guaranteed, and it carries no information.

### 15.3 Is it circular? Three separate questions

The word circular hides three different questions, and they have three different answers.

**Question 1: was the value $2/3$ fitted to the leptons?** **[PUBLISHED]** No. Koide stated the rational $2/3$ in 1981, before any fit, and §14.16 counts what that costs. So the original agreement of $6.2\times10^{-6}$ is evidence, and this section does not touch it.

**Question 2: is the recovery of the electron new evidence?** **[ALGEBRA]** No, and this is provable in one line. Write the quadratic of 15.1 for an arbitrary third root $z$:

$$
z^{2}-4S z+3T-2S^{2}=0
\quad\Longleftrightarrow\quad
\frac{\rho_2+\rho_3+z^{2}}{\left(\sqrt{\rho_2}+\sqrt{\rho_3}+z\right)^{2}}=\frac{2}{3}.
$$

The left side is the statement "the pair $(\sqrt{\rho_2},\sqrt{\rho_3})$ completes to $z$ with $Q=2/3$"; the right side is "the triple satisfies $Q=2/3$". **They are the same statement.** So the recovery is not evidence *additional* to the original — but "not additional" is not "empty", and §15.8 corrects a draft of this paragraph that said otherwise. The shared statement is one genuine constraint on three masses, and it is worth what §1 says it is worth. A numerical check confirms the implication runs both ways: over $20\,000$ random triples, the completion never returns the third mass unless $Q=2/3$ holds, and over $2\,000$ constructed triples with $Q=2/3$ it returns it every time.

**Question 3: is it circular in the vicious sense?** **[ALGEBRA]** Not quite, and the distinction matters. A vicious circle is a test whose input contains its own output. Here the input is two measured masses and the output is a third measured mass that was not used. That is a legitimate consistency check, and it passes. What it is not is an independent one. **A relation with three slots and one identity can be read from any two slots, and every reading is the same reading.**

**The counting, stated correctly.** The flavour block has three charged-lepton masses and one relation on them. Two of the three are free at the level of *raw data*, and one is fixed by the relation. **That is a real reduction of one parameter, and this section must say so plainly: it is the grade-two claim of the corpus, not a null result.** What the shifted reading does not supply is a *second* constraint. Substitute $(m_2,m_3,m_4)$ and the relation is still one equation on one unknown, because it is the same equation. One constraint can remove one parameter. It cannot remove two, and it cannot be spent twice.

**[ALGEBRA]** If the reader wants the general statement: for $Q=2/N$ and a tower of $N$ rungs, the relation is one equation on $N$ masses, so the tower has $N-1$ free shapes and the relation fixes one. Reading the relation from any pair returns the remaining root, always. That is §2.3 in another coordinate, and it is why §3's table has "predictions beyond $Q$: none".

**But "one constraint" is not "no constraint".** The distinction is the whole of this section, and an earlier draft of it got the distinction wrong by writing that the shifted reading "predicts nothing". It predicts the third mass, it predicts it correctly, and it is worth the same as the original statement. §15.8 corrects the draft.

### 15.4 Why the electron comes back, and why it comes back low

**[ALGEBRA]** The electron's measured value sits inside the relation's error, so the recovery is accurate to that error. The size of the error depends on which mass carries it, because $Q$ is not equally sensitive to the three.

| mass varied | $\partial Q/\partial\ln m$ | shift in that mass needed to absorb the whole $6.2\times10^{-6}$ |
|---|---|---|
| $m_e$ | $-0.00879$ | $+0.070\%$ |
| $m_\mu$ | $-0.09153$ | $+0.0068\%$ |
| $m_\tau$ | $+0.10032$ | $-0.0062\%$ |

**$Q$ is eleven times more sensitive to $m_\tau$ than to $m_e$.** So the same $6.2\times10^{-6}$ shows up as $0.070\%$ when it is charged to the electron and as $0.006\%$ when it is charged to the tau. That is exactly the pair of numbers observed: predicting $m_\tau$ from $(m_e,m_\mu)$ gives $3.16774\times10^{-27}$ against a measured $3.16754\times10^{-27}$, a miss of $0.006\%$; predicting $m_e$ from $(m_\mu,m_\tau)$ gives $9.103\times10^{-31}$ against $9.10938\times10^{-31}$, a miss of $0.070\%$.

| direction | prediction | measured | miss |
|---|---|---|---|
| $(e,\mu)\to\tau$ | $3.16774\times10^{-27}$ | $3.16754\times10^{-27}$ | $+0.006\%$ |
| $(\mu,\tau)\to e$ | $9.103\times10^{-31}$ | $9.10938\times10^{-31}$ | $-0.070\%$ |

**The two rows are one equation at two magnifications.** Neither is a discovery, and neither is the original fact damaged: the fact is $Q=2/3$, and both rows are it.

### 15.5 Route D: the output, and its death

**[ALGEBRA]** The large root is the only thing in this section that was not already known, because it predicts a mass that does not appear in the input and does not exist in the data.

$$
m_4=1.4275\times10^{-18}.
$$

**[MEASURED]** That mass is excluded. A sequential charged lepton at $1.4279\times10^{-18}$ would have been pair-produced copiously at LEP II, whose searches for pair-produced charged leptons with standard couplings closed the region below about $3.666\times10^{-18}$. A sequential lepton in that range with a neutrino lighter than $m_Z/2$ would also have widened the $Z$ lineshape, which counts three light neutrinos. Either argument alone is enough.

**So the shifted relation is falsified, and the falsification is clean.** It is not a matter of taste, a tolerance, or a scheme. The relation offers a number, the number is in a closed region, and the region was closed thirty years ago.

**[ALGEBRA]** Add route D to the table of §9:

| route | construction | outcome | verdict |
|---|---|---|---|
| D | shift Koide to $(m_\mu,m_\tau,m_4)$ and solve for $m_4$ | large root $7.78779\times10^{-26}$; small root $=m_e$ | large root excluded; small root is §15.3 |

**§9's conclusion survives its fourth test, and the reason is the counting of 15.3.** The relation is already saturated by the triple it was written for. Every further use of it, in either direction, returns a number that is either already in the input or excluded by experiment.

### 15.6 What the substitution does buy: the partner map and its exact fixed point

**[ALGEBRA]** One thing survives, and it is algebra rather than physics. Treat the large root as a map on a pair of roots:

$$
P(x,y)=2(x+y)+\sqrt{3\left(x^{2}+4xy+y^{2}\right)} .
$$

**[ALGEBRA]** Iterating from $(\sqrt{\rho_2},\sqrt{\rho_3})$ gives a tower, in Planck energies:

| rung | $e$ | $\mu$ | $\tau$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---|---|---|---|---|---|---|---|
| mass | $1.6697\times10^{-23}$ | $3.4539\times10^{-21}$ | $5.8062\times10^{-20}$ | $1.4275\times10^{-18}$ | $3.231\times10^{-17}$ | $7.4393\times10^{-16}$ | $1.7067\times10^{-14}$ | $3.9179\times10^{-13}$ |

**[ALGEBRA]** The root ratios converge fast: $4.9585$, $4.7575$, $4.7984$, $4.7898$, $4.7916$. The limit is exact, and it is not the value one gets by taking $x/y\to0$.

$$
r=2\left(1+\frac1r\right)+\sqrt{3\left(1+\frac4r+\frac1{r^{2}}\right)}
\;\Longrightarrow\;
r^{4}-4r^{3}-3r^{2}-4r+1=0 ,
$$

which is palindromic, so $t=r+1/r$ obeys $t^{2}-4t-5=0$, giving $t=5$ and

$$
r_{*}=\frac{5+\sqrt{21}}{2}=4.791287847 ,
\qquad
r_{*}^{2}=\frac{23+5\sqrt{21}}{2}=22.956439 .
$$

**Two warnings about this number, because both are easy to get wrong.**

**[ALGEBRA]** The naive asymptotic $2+\sqrt3=3.732051$ is not the fixed point. It is what the map gives when the lower root is negligible, and at the fixed point the lower root is $1/4.79$ of the upper, not negligible. The correct equation keeps both terms and gives $4.79$.

**[ALGEBRA]** The fixed point is a property of the map, not of the leptons. Nothing in the data forces the tower to sit on it, and the tower does not:

| step | measured ratio | $r_{*}^{2}$ |
|---|---|---|
| $m_\mu/m_e$ | $206.77$ | $22.96$ |
| $m_\tau/m_\mu$ | $16.82$ | $22.96$ |
| $m_4/m_\tau$ | $24.59$ | $22.96$ |

**The tower converges to its fixed point above the tau, not below it.** That is a statement about the iteration, and it kills one tempting reading: a Koide-completed tower is not geometrically spaced, and it is not arithmetically spaced either. It has no constant spacing at all until it is far above the data. So §3's equal-phase ansatz and this map are not two descriptions of one object, and neither of them is the measured spectrum.

### 15.7 Verdict, and what it changes

| question | answer | tag |
|---|---|---|
| does the shifted relation predict a fourth mass? | yes, $1.4275\times10^{-18}$ | [ALGEBRA] |
| does that mass exist? | no, the region is closed | [MEASURED] |
| are the three leptons related? | **yes, one symmetric constraint, any two give the third** | [ALGEBRA]+[MEASURED] |
| is the electron recovery independent of $Q=2/3$? | no, but it is not empty either; §15.8 | [ALGEBRA] |
| is the original $Q=2/3$ damaged? | no, untouched | [ALGEBRA] |
| is the substitution circular? | no; it is a check read from another side | [ALGEBRA] |
| does anything new survive? | one algebra: $r_{*}=(5+\sqrt{21})/2$ | [ALGEBRA] |
| does §10 change? | no | — |

**The lesson is narrower than the draft of §15.3 made it.** A symmetric relation on three numbers can be read from any side, and every reading is the same reading. That is not a defect; it is what relatedness is. The defect would be to think the third reading is a new test. It is the same test, and the same test is worth one in nine hundred.

**What would have changed the note.** A large root inside a live window would have been the first genuine prediction of the programme, and §10 item 7 would have had to be rewritten. The root is at $7.79023\times10^{-26}$, which is not a live window, so §10 item 7 stands as written.

### 15.8 "Recoverable" Is What "Related" Means: correcting the draft of 15.3

**[ALGEBRA]** An earlier draft of 15.3 said that recovering the electron "adds exactly zero". That sentence was wrong, and it is worth putting the correction in the record rather than editing it away.

**The claim that was wrong.** In physics, three quantities are called related when any one of them is fixed by the other two. That is not a metaphor and not a weakening; it is the definition. If $m_e$ follows from $(m_\mu,m_\tau)$, then the three masses are related. The previous draft used a parameter count to argue the recovery was empty, and the count says the opposite of what I claimed: **one relation on three masses removes one parameter. The removal is the content.**

**The stronger form of the point, which the draft missed entirely.** The relation is symmetric in its three arguments, so the triple can be read from any of its three sides, and all three readings return the same three numbers. With $\sqrt{\rho_4}$ chosen to close the $(\mu,\tau)$ pair:

| read from | large root | small root | returns |
|---|---|---|---|
| $(\mu,\tau)$ | $292.3902$ | $0.999650$ | $\sqrt{\rho_4}$, and the electron |
| $(\tau,m_4)$ | $1391.0534$ | $14.379440$ | $\sqrt{\rho_4}$, and the muon |
| $(m_4,\mu)$ | $1168.1104$ | $58.968028$ | $\sqrt{\rho_4}$, and the tau |

The small roots are $\sqrt{\rho_1}=1$, $\sqrt{\rho_2}=14.379440$ and $\sqrt{\rho_3}=58.968028$ to six figures, in the order they were not supplied. **So "reading the relation backwards" is not a second, weaker test. It is the same test seen from another side, which is precisely what a symmetric constraint looks like.** My earlier framing treated the symmetry as a defect. It is the definition of the relation being three-way rather than a formula for one variable.

**[ALGEBRA applied to data]** What the recovery is worth, therefore, is exactly what $Q=2/3$ is worth, no more and no less:

| estimate | value |
|---|---|
| naive, uniform $Q$ over $[1/3,1]$ | one in $54{,}000$ |
| corrected for short fractions and the search, §14.16 | one in $900$ |
| my earlier draft | "zero" — withdrawn |

**What the recovery still does not establish, and this is a narrower claim than the draft made.** It does not separate "related" from "lawfully related". Three things hold it back, and none of them is a parameter count.

1. **Two roots, one accepted.** The pair admits two completions, $9.103\times10^{-31}$ and $7.78779\times10^{-26}$. A rule returns one answer; this returns two, and we accept the branch that matches a particle we already know. **A constraint that offers a choice and is credited for the convenient branch is weaker than a constraint that offers none.**
2. **No fourth rung.** The relation closes the triple and cannot be extended from inside it. Forcing a fourth gives $7.78779\times10^{-26}$, which LEP II excluded (§15.5). A law of the tower would have produced a particle; the relation produced a number in a closed region.
3. **The other triples fail.** The same relation applied where it was not fitted gives $Q(u,c,t)=0.848790$ and $Q(d,s,b)=0.731288$, against $2/3$. **A relation that holds for one triple out of three, and was found on that triple, is related-or-coincidental and not yet lawful.**

**The corrected position, in one sentence.** The charged leptons are related by one symmetric constraint to six parts in a million; that constraint removes one parameter from the flavour block; and whether it is a law of nature or a numerical fact about these three is undecided, with the three tests above as the reason it is undecided.

**What would move it from related to lawful.** Two of the three are already in §11.

| test | what it would show | status |
|---|---|---|
| $Q$ survives running the masses to a common scale | the relation is not a low-energy accident | settled for the triple — invariant to $10^{-6}$; live only for the four-tuple, §11.1 |
| a second triple closes at $Q=2/N$ | the constraint is not private to the leptons | open, §11 row 2; quarks currently fail |
| a derivation of $2/3$ and of the phase | the constraint is structural | open, no candidate |

**So the answer to the question that produced this section is: no, it is not circular, and yes, the three are related.** The draft of 15.3 denied the second half. That denial was the error, and this subsection is the correction.

## 16. The $Z_3$ Cosine: Three Roots as One Circle

*Scope.* This section develops the parametrisation

$$
\sqrt{\rho_i}=\mu\left(1+\sqrt2\cos\left(\delta+\frac{2\pi i}{3}\right)\right),
\qquad i=1,2,3,
$$

which §14 used in 14.9 to 14.11 without deriving. Three things change when it is written out. The form is a change of basis and not an assumption. Its two shape parameters are the second and third moments of the roots, which is why Koide fixes one and is blind to the other. And the standard version, with the $\sqrt2$ written inside, is not a general parametrisation at all: it is the Koide surface, with $k=1$ already imposed.

### 16.1 The general form, and the one the literature quotes

**[PUBLISHED]** The parametrisation and its normalisation are Koide's, and the version with a free coefficient is the one used in the papers. Ženczykowski prints it in square roots of masses. The square of his display is written here, because a root of a mass is a half power of the kilogram and a half power is not a unit:

$$
m_j=M_f\left(1+\sqrt2\,k_f\cos\left(\frac{2\pi j}{3}+\delta_f\right)\right)^{2},
\qquad j=1,2,3,
$$

with three parameters: the scale $M_f$ (a mass), the coefficient $k_f$, and the phase $\delta_f$. Read in this note's variable the same statement is $\sqrt{\rho_j}=\mu\left(1+\sqrt2\,k_f\cos\left(2\pi j/3+\delta_f\right)\right)$ with $\rho_j=m_j/m_1$, and the scale $M_f$ is what drops out of every ratio; the two forms carry one statement and differ only in where the scale is written and in whether the root is taken. He states the two properties that matter. Any triple needs three parameters, so the form is general. And Koide's relation becomes $\frac13\left(1+k_f^{2}\right)$, so it fixes $k_f$ and is independent of $\delta_f$. The measured values are $k_L=1$ for the leptons, $k_D\approx1.08$ and $k_U\approx1.25$ for the down and up quarks at $6.5352\times10^{-20}$, and $k_\nu\le0.81$ for neutrinos.

| quantity | this section | §14 | relation |
|---|---|---|---|
| the scale | $\mu$ | $\mu$ | same |
| the modulus of the first mode | $R$ | $R$ | $R=\sqrt2\,k\,\mu$ |
| the coefficient | $k$ | — | $k=R/(\sqrt2\mu)=\sqrt{3Q-1}=\tan\theta_{\mathrm{flv}}$ |
| the phase | $\delta$ | $\delta$ | same |
| Koide | $k=1$ | $\theta_{\mathrm{flv}}=45^{\circ}$ | $k=\tan\theta_{\mathrm{flv}}$ |

So **$k_f$ is exactly $\tan\theta_{\mathrm{flv}}$ of 14.4 and exactly $\sigma/\mu$ of 14.7.** The literature's coefficient and this note's angle are one number, and neither paper says so, because neither computes the variance. The form quoted at the head of this section has $k=1$ absorbed into the $\sqrt2$; that is legitimate only because the leptons satisfy it to $10^{-5}$. For the quarks the coefficient is not one and cannot be absorbed.

### 16.2 It is a change of basis, and it is complete

**[ALGEBRA]** Three parameters for three roots. The map is invertible and the inverse is explicit:

$$
\mu=\frac13\sum_i\sqrt{\rho_i},\qquad R=\sqrt{\tfrac23\sum_i\left(\sqrt{\rho_i}-\mu\right)^{2}}=\sqrt2\,\sigma,\qquad
\tan\delta=\frac{\sqrt3\left(\sqrt{\rho_2}-\sqrt{\rho_1}\right)}{2\sqrt{\rho_3}-\sqrt{\rho_2}-\sqrt{\rho_1}},
$$

with the rungs ordered $\sqrt{\rho_1}<\sqrt{\rho_2}<\sqrt{\rho_3}$ as in 14.11. Checked on $[1,2,4]$ and on $[1,1,10]$ the reconstruction is exact to machine precision, and on the leptons the error is $1.6\times10^{-14}$.

The reason the form is natural is that it is a discrete Fourier transform. For a function on $Z_3$ the real Fourier basis has exactly three functions, $1$, $\cos$, $\sin$; there is no third distinct mode. So writing three real roots as one constant plus one sinusoid is the only decomposition available, and it is forced rather than chosen. Sampling the three roots at $j=0,1,2$ and taking $C_k=\frac13\sum_{j=0}^{2}\sqrt{\rho_j}\,e^{-2\pi ijk/3}$,

$$
C_0=\mu,\qquad \left|C_1\right|=\frac{R}{2},\qquad \\arg C_1=\delta+\frac{2\pi}{3},
$$

verified to ten digits: $\mu=24.782\,489$, $R/2=17.523\,705$, and $\\arg C_1=2.316\,6247=\delta+2\pi/3$. The offset $2\pi/3$ is the labelling convention of 14.11 and carries no content.

**So $\mu$ is the mean and $(\frac{R}{2},\delta)$ are the modulus and argument of the first Fourier coefficient of the root vector.** The $2/9$ is the argument of a Fourier mode. This is a sharper statement of 14.9's "$\delta$ is the azimuth", and it is the cleanest form of the claim that $\delta$ is a coordinate.

### 16.3 The two shape parameters are the second and third moments

**[ALGEBRA]** Shift to the mean and compute the moments of the three roots:

$$
\sum_i\left(\sqrt{\rho_i}-\mu\right)^{2}=\tfrac32R^{2},
\qquad
\sum_i\left(\sqrt{\rho_i}-\mu\right)^{3}=\tfrac34R^{3}\cos3\delta .
$$

Both are verified on the leptons: $1842.481$ against $\frac32R^{2}=1842.481$, and $25373.6$ against $\frac34R^{3}\cos3\delta=25373.6$. Dividing by three,

$$
\sigma^{2}=\frac{R^{2}}{2},
\qquad
\cos3\delta=\frac{4}{3R^{3}}\sum_i\left(\sqrt{\rho_i}-\mu\right)^{3}.
$$

This is the sentence the whole section turns on. **The coefficient $k$ is the variance of the roots in units of their mean; the phase $\cos3\delta$ is their third moment.** Koide is a statement about the second moment; $\delta$ is the skewness direction, and it is the third moment because a symmetric triple has none.

| moment | value in this language | what fixes it | measured (leptons) |
|---|---|---|---|
| first | $\sum_i(\sqrt{\rho_i}-\mu)=0$ | the definition of $\mu$ | $0$ by construction |
| second | $\sum_i(\sqrt{\rho_i}-\mu)^{2}=\frac32R^{2}$ | $k$, hence $Q$ | $1842.481$ |
| third | $\sum_i(\sqrt{\rho_i}-\mu)^{3}=\frac34R^{3}\cos3\delta$ | $\cos3\delta$ | $25373.6$ |

A triple has two shape degrees of freedom, so two moments exhaust it. Nothing else is free, and no fourth relation can be independent of the first three.

### 16.4 Koide is $k=1$

**[ALGEBRA]** From $Q=\sum_i \rho_i/(\sum_i \sqrt{\rho_i})^{2}$ and the two sums of 14.9,

$$
\sum_i \rho_i=3\mu^{2}+\tfrac32R^{2},\qquad \left(\sum_i \sqrt{\rho_i}\right)^{2}=9\mu^{2},
$$

so with $R=\sqrt2\,k\,\mu$,

$$
Q=\frac{3\mu^{2}+3k^{2}\mu^{2}}{9\mu^{2}}=\frac{1+k^{2}}{3},
\qquad
k=\sqrt{3Q-1}.
$$

Verified: $k=0.99999077$ and $\sqrt{3Q-1}=0.99999077$ for the leptons. Three equivalent readings of Koide, all exact:

| reading | statement |
|---|---|
| the number | $Q=2/3$ |
| the angle | $\theta_{\mathrm{flv}}=45^{\circ}$, 14.6 |
| the coefficient | $k=1$ |
| the radius | $R=\sqrt2\mu$, 14.9 |

And the bound: $Q\le1$ is $k\le\sqrt2$, which is the "mathematically allowed region $0\le k_f\le\sqrt2$" that Ženczykowski quotes. So the ceiling on $Q$ is a ceiling on the coefficient, and 14.4's cone is the surface $k=1$ in the $(\mu,R)$ plane.

### 16.5 The cubic whose roots are the three $\sqrt{\rho_i}$

**[ALGEBRA]** The three roots $\sqrt{\rho_i}$ are the roots of one cubic, and writing it out shows exactly how much the phase can do. Using the three symmetric sums,

$$
\prod_i \sqrt{\rho_i}=\mu^{3}-\tfrac34\mu R^{2}+\tfrac14R^{3}\cos3\delta,
$$

the polynomial is

$$
t^{3}-3\mu\,t^{2}+\left(3\mu^{2}-\tfrac34R^{2}\right)t-\left(\mu^{3}-\tfrac34\mu R^{2}+\tfrac14R^{3}\cos3\delta\right)=0 .
$$

For the leptons, in the normalisation $\sqrt{\rho_1}=1$, it is $t^{3}-74.347467\,t^{2}+921.274652\,t-847.927185$, and each root evaluates it to order $10^{-11}$.

**$\delta$ enters only through $\cos3\delta$.** So the unordered triple $\{\sqrt{\rho_1},\sqrt{\rho_2},\sqrt{\rho_3}\}$ is a function of $(\mu,R,\cos3\delta)$ and of nothing else. The phase has a sixfold ambiguity, and it is the symmetry group of three objects:

$$
\delta\sim\pm\delta+\frac{2\pi n}{3},\qquad n=0,1,2,
$$

six images, verified numerically: $\delta=0.22223$, $-\delta$, $\delta+120^{\circ}$, $-\delta+120^{\circ}$ and $\delta+240^{\circ}$ all give the same three roots in some order, and all give $\cos3\delta=0.7858735$.

The two generators have a meaning worth stating. Adding $120^{\circ}$ **relabels the rungs cyclically** and changes nothing physical. Sending $\delta\to-\delta$ **mirrors the triple**, which is why the sign of $\delta$ is not a measurable quantity. That is the origin of 14.11's warning that $2/9$ means nothing without a convention: the convention is a choice of one point in a sixfold orbit.

### 16.6 Positivity, the window, and the cone

**[ALGEBRA]** Each root is $\mu\left(1+\sqrt2k\cos\left(\delta+2\pi i/3\right)\right)$, so all three are positive exactly when

$$
\cos\left(\delta+\frac{2\pi i}{3}\right)>-\frac{1}{\sqrt2\,k}
\qquad\text{for } i=1,2,3 .
$$

At $k=1$ the threshold is $-1/\sqrt2$ and the window is $\delta\in(-15^{\circ},15^{\circ})$ modulo $120^{\circ}$, as 14.13 states, with the node at $15^{\circ}$. At $k=0$ the window is everything and the triple is degenerate. So **increasing $k$ widens the hierarchy and narrows the allowed phase**, and $k=1$ sits between the two limits.

Two consequences.

- $k\le\sqrt2$ is the point at which the window closes at $\delta=0$; beyond it no triple of positive roots exists. That is 14.4's $Q\le1$ again.
- Roots may be allowed to go negative, as 1111.7232 does for the strange–charm–bottom tuple. In this language that is $\delta$ outside the window, and the triple then sits on the far side of the cone of 14.8. The parametrisation does not care; only positivity does.

One measurement of the distance to the boundary is worth recording, since it is exact and slightly surprising. With the up-quark masses at $6.5352\times10^{-20}$ the coefficient is $k=1.2430$, the phase is $\delta=0.0743$ rad, and the boundary sits at $0.0816$ rad. **The up sector lies $0.4^{\circ}$ from the value of $\delta$ at which $m_u$ vanishes.** That is not a new coincidence: it is another way of saying $m_u/m_t\approx1.3\times10^{-5}$, seen from the node. It does explain why the up-sector phase is the most sensitive number in the table of 16.7: it is read off a root that is nearly zero.

### 16.7 The measured values, sector by sector

**[MEASURED]** The two shape parameters, extracted from the masses and compared with the short fractions the literature proposes:

| sector | masses | $k$ | $\delta$ (rad) | $Q$ | target | gap |
|---|---|---|---|---|---|---|
| charged leptons | $1.6697\times10^{-23}$, $3.4534\times10^{-21}$, $5.8069\times10^{-20}$ | $0.99999$ | $0.222230$ | $0.6666605$ | $2/9=0.222222$ | $7.4\times10^{-6}$ |
| up | $7.0571\times10^{-23}$, $4.1426\times10^{-20}$, $5.6438\times10^{-18}$ | $1.2438$ | $0.074395$ | $0.848981$ | $2/27=0.074074$ | $3.2\times10^{-4}$ |
| down | $1.5269\times10^{-22}$, $3.0611\times10^{-21}$, $1.3693\times10^{-19}$ | $1.0931$ | $0.110033$ | $0.731658$ | $4/27=0.148148$ | $3.8\times10^{-2}$ |

The lepton row is the relation of §1 restated. The up row is a genuine near-hit at the $0.4\%$ level: $\delta_U$ is $2/27$ to three parts in a thousand, which is what suggests $\delta_L/3$. The down row fails by $26\%$, and it is also the row whose inputs are the least well determined: with the alternative set $d=8.82\times10^{-30}$, $s=3.8493\times10^{-21}$ the phase moves to $0.1257$, still far from $4/27$. **So the phase pattern is two for three, and the failure is in the sector with the worst mass measurements.** That is the honest reading, and it is weaker than the relation $Q=2/3$, which is one for one at six parts in a million.

### 16.8 The one systematic attempt: $\delta$ from hypercharge

**[PUBLISHED]** Ženczykowski proposes that the phase is fixed by two quantum numbers,

$$
\delta\left(I_3=-\tfrac12,Y\right)=\frac{1}{9}\left(1+\left|Y\right|\right),
\qquad
\delta\left(I_3=+\tfrac12,Y\right)=\frac{1}{9}\left(1-\left|Y\right|\right),
$$

with the sum rule $\delta_L+\delta_\nu=\delta_U+\delta_D$. The convention on $Y$ is part of the claim, and it is the doubled one, $Y=2\left(Q-T_3\right)$; in that convention

| fermion | $I_3$ | $\lvert Y\rvert$ | rule | value |
|---|---|---|---|---|
| charged lepton | $-\tfrac12$ | $1$ | $\frac19(1+1)$ | $2/9$ ✓ |
| neutrino | $+\tfrac12$ | $1$ | $\frac19(1-1)$ | $0$ |
| up quark | $+\tfrac12$ | $\tfrac13$ | $\frac19\left(1-\tfrac13\right)$ | $2/27$ ✓ |
| down quark | $-\tfrac12$ | $\tfrac13$ | $\frac19\left(1+\tfrac13\right)$ | $4/27$ |

and the sum rule holds exactly: $2/9+0=2/9$ and $2/27+4/27=6/27=2/9$. **So the rule is internally consistent, and it is three for four against the data** — the miss being $\delta_D$, at the $26\%$ of 16.7.

Two remarks. The rule converts $2/9$ from a fitted fraction into a function of two quantum numbers, which is the strongest attempt in the folder to explain the phase rather than measure it. And it does so without any dynamics: it is a numerology of the Standard Model's own labels, exact for three sectors and wrong for the fourth, and it predicts $\delta_\nu=0$, which the form then forces onto a degenerate neutrino pair.

### 16.9 The second relation $\kappa=1/486$: a coincidence in the family $1/q$

**[SPECULATION]** Koide's review states a second relation beside the first, $\kappa=1/(2\cdot3^{5})=1/486$, and offers $486=2\cdot3^{5}$ as a combinatorial value. Nothing in the review derives the $486$, and nothing in this note does. The tag heads the section rather than closing it, because the tag is the finding.

**[ALGEBRA]** The quantity is the product of the three roots over the cube of their sum,

$$
\kappa=\frac{\sqrt{\rho_2\rho_3}}{\left(1+\sqrt{\rho_2}+\sqrt{\rho_3}\right)^{3}},
$$

a ratio of like powers, so a pure number with no unit. In the shape parameters of §16.1 it has the closed form

$$
\kappa=\frac{1}{27}\left(1-\tfrac32k^{2}+\tfrac{\sqrt2}{2}k^{3}\cos3\delta\right),
$$

verified exactly: the formula gives $0.00206329$ against the direct $0.00206329$. The $1/27$ in front is $3^{-3}$, so with $k=1$ the claim $\kappa=1/486$ reduces to one equation in one unknown,

$$
-\tfrac12+\frac{\sqrt2}{2}\cos3\delta=\frac{1}{18},
\qquad
\cos3\delta=\frac{5\sqrt2}{9}=0.785\,674\,2 .
$$

**The number to be explained is irrational, so the claim is not a statement about short fractions at all.** It is the statement that one cosine takes the value $5\sqrt2/9$.

**[MEASURED]** The numbers, with $\sqrt{\rho_1}=1$:

| quantity | value |
|---|---|
| $\kappa$ from the PDG masses | $0.002\,063\,289$ |
| $1/\kappa$ | $484.663$ |
| $486\kappa$ | $1.002\,758$ |
| gap to $1/486$, absolute | $5.68\times10^{-6}$ |
| gap, relative | $0.28\%$ |

**The gap is $59$ times the uncertainty of $\kappa$.** The dominant input is the tau mass, $(5.8065\pm0.0004)\times10^{-20}$, which moves $\kappa$ by $4.7\times10^{-5}$ relative per unit $\sigma$; the muon and electron masses move it by less than $10^{-11}$. So this is not a relation awaiting better masses. The data exclude it at about $59\sigma$.

**The strongest form of the claim, and why it fails.** $486$ is the only member of its neighbourhood with small prime factors: $486=2\cdot3^{5}$, against $485=5\cdot97$ and $484=2^{2}\cdot11^{2}$. A reader who argues that a combinatorial value must be a product of small primes has a point, and this is the best the claim can do. It does not survive the arithmetic, because the neighbourhood is dense and a denominator can always be found.

**[ALGEBRA, a count]** Unit fractions near $q=486$ are spaced by

$$
\frac{1}{485}-\frac{1}{486}=\frac{1}{485\cdot486}=4.24\times10^{-6},
$$

and the observed gap is $5.68\times10^{-6}$, which is $1.3$ spacings. **So a miss of $0.28\%$ is what this family produces by construction, not what a dynamics produces.** Three fractions sit inside the window, and the proposed one is the worst of the three:

| fraction | value | gap to $\kappa$ | relative |
|---|---|---|---|
| $1/485$ | $0.002\,061\,856$ | $1.43\times10^{-6}$ | $0.069\%$ |
| $1/484$ | $0.002\,066\,116$ | $2.83\times10^{-6}$ | $0.137\%$ |
| $1/486$ | $0.002\,057\,613$ | $5.68\times10^{-6}$ | $0.275\%$ |

The count is the one 14.16 made. At $k=1$ with positive roots, $\kappa$ ranges over $\left(0,7.67\times10^{-3}\right]$, and $532$ distinct fractions with denominator at most $486$ lie in that range. A window of $\pm0.28\%$ around a given value is expected to catch of order one of them, and this window catches three. **A hit of this size is not evidence; it is the resolution of the family.**

**[ALGEBRA]** What the $486$ re-encodes. Setting $k=1$ and $\kappa=1/486$ gives $\delta=0.222\,337$, against the measured $0.222\,230$ and $2/9=0.222\,222$. Conversely $k=1$ with $\delta=2/9$ gives $\kappa=1/484.69$. So the proposal and the phase of 16.7 are one statement apart by $1.07\times10^{-4}$ in $\delta$, which is the $0.28\%$ of $\kappa$ read in the other coordinate. The relation $Q=2/3$ is one for one at six parts in a million; $\kappa=1/486$ is the same evidence at two hundred times the tolerance.

**[ALGEBRA]** The one thing that is exact: $\kappa$ cannot be independent. A triple has two shape parameters, so $\kappa$ is a function of $(k,\delta)$ and nothing else. $Q=2/3$ fixes $k$, $\kappa$ fixes $\cos3\delta$, and the two together fix the triple up to scale; a third relation would be a consequence of them. That is the count 14.16 asked for, and it is the only content the second relation carries: **two coordinates, not two miracles.** Calling both "amazing" double-counts the same evidence, and calling $2/9$ a third coincidence over-counts it again.

**What would turn the coincidence into a relation.** Two things, and neither alone is enough.

| requirement | what it would take | present status |
|---|---|---|
| the value | a gap below $10^{-4}$, that is $\delta$ within $4\times10^{-6}$ of $0.222\,337$ | the gap is $2.8\times10^{-3}$ |
| the origin | a computation of $486$ from the algebra, in the sense of 14.16.4's trace ratio | none exists |

**Verdict.** The relation holds to $0.28\%$, the data exclude it at $59\sigma$, its denominator is not the best fit in its own family, and it adds no degree of freedom beyond the one $Q$ already uses. It is filed here as a numerical accident with a memorable denominator.

### 16.10 What the form does not do

1. **It does not produce $2/9$.** The parametrisation is exact for every triple, so nothing in it selects one phase. Everything in 16.7 and 16.8 is a fit or a rule, and the rule misses a sector.
2. **The $\sqrt2$ in the quoted form is Koide, not dynamics.** Written as $\mu\left(1+\sqrt2\cos(\cdots)\right)$ the formula contains the relation it is used to test; the general form needs $k$, and $k$ is the thing to be explained.
3. **It is not evidence for a tower.** The $2\pi/3$ spacing is the dimension of the space, by 14.10, so the presence of $2\pi/3$ in the formula says nothing about three generations being generated dynamically.
4. **It does not remove the ordering puzzle.** By 16.5 the unordered triple depends on $\cos3\delta$ only, so which rung carries which $i$ is pure convention; the physical content of the phase is one number in $[0,\pi/3]$.
5. **The one route that computes $2/9$ is outside this language.** Shulga's Green's function on a $Z_3$-sampled circle gives $\sum_{n\ge1}\left(1-\cos2\pi n/3\right)/n^{2}=2\pi^{2}/9$, an exact lattice constant, and then $\theta_\ell=-2\lambda_B/9$ with $\lambda_B$ free. That is the only derivation in the folder, and it is a derivation up to one coefficient.

### 16.11 Checks made inside this section

| claim | check | result |
|---|---|---|
| the reconstruction | leptons from $(\mu,R,\delta)$ | error $1.6\times10^{-14}$ |
| the reconstruction | $[1,2,4]$, $[1,1,10]$ | exact to machine precision |
| the Fourier modulus | $2\lvert\sqrt{\rho_1}/\mu\rvert$ against $R$ | $35.047409$ both |
| the Fourier argument | $\arg\sqrt{\rho_1}/\mu$ against $\delta+2\pi/3$ | $2.3166247$ both |
| the second moment | $\sum(a-\mu)^{2}$ against $\frac32R^{2}$ | $1842.481$ both |
| the third moment | $\sum(a-\mu)^{3}$ against $\frac34R^{3}\cos3\delta$ | $25373.6$ both |
| the variance | $\sigma$ against $R/\sqrt2$ | $24.782260$ both |
| the coefficient | $k$ against $\sqrt{3Q-1}$ | $0.99999077$ both |
| the Koide form | $(1+k^{2})/3$ against $Q$ | $0.66666051$ both |
| the cubic | polynomial at each root | $\le1.3\times10^{-11}$ |
| the orbit | five images of $\delta$ | same triple, $\cos3\delta=0.7858735$ |
| the ceiling | $k$ at $\delta=0$ against $\sqrt2$ | $1.414214$ both |
| the window | $1+\sqrt2\cos\left(\pm15^{\circ}+240^{\circ}\right)$ | $0$ |
| the up-sector edge | $\delta$ against the boundary | $0.0743$ against $0.0816$ |
| the $\kappa$ formula | closed form against direct | $0.00206329$ both |
| the $\kappa$ phase | $\delta$ from $\kappa=1/486$ | $0.222337$ |
| the hypercharge sum rule | $2/9+0$ against $2/27+4/27$ | $6/27$ both |

## 17. The General Form: $N$ Rungs, and Why the Phase Is a Circle Only at $N=3$

*Scope.* §16 wrote the parametrisation for three roots and said, in passing, that the $Z_3$ cosine is a Fourier transform. This section does the same job for any number of rungs. The general form is not an extrapolation of the $Z_3$ formula: it is the same Fourier decomposition written once, with $N$ in place of $3$, and the $Z_3$ cosine is the special case $N=3$. Two results come out that §16 could not state. The first is that Koide's condition is dimension-free: $\sigma=\mu$ in every $N$, and $2/N$ follows. The second is a reason why $2/9$ exists at all, and why it cannot be generalised.

### 17.1 The general form

**[ALGEBRA]** Write the $N$ roots as $\sqrt{\rho_i}$, $i=0,\dots,N-1$. The real Fourier basis on $Z_N$ has exactly $N$ functions, so the decomposition

$$
\sqrt{\rho_i}=\mu+\sum_{r=1}^{\lfloor (N-1)/2\rfloor}R_r\cos\left(\theta_{\mathrm{phs},r}+\frac{2\pi r i}{N}\right)
\;+\;
\begin{cases}
\beta\,(-1)^{i}, & N \text{ even},\\[2pt]
0, & N \text{ odd},
\end{cases}
$$

is exact for every spectrum, with $1+2\lfloor (N-1)/2\rfloor+\left[N\text{ even}\right]=N$ real parameters. Here $\mu$ is the mean of the roots, $R_r\ge0$, and $\beta\in\mathbb{R}$ is signed. I verified the round trip on random spectra for $N=1,\dots,7$: the largest error is $1.1\times10^{-14}$.

Three remarks on the shape of this.

1. **The last term is real, so the even case has no phase in its top mode, only a sign.** Fixing the sign convention is what makes $N=2$ a one-parameter family, below.
2. **The modes are orthogonal over $Z_N$:** $\sum_i\cos\left(\theta_{\mathrm{phs},r}+2\pi r i/N\right)\cos\left(\theta_{\mathrm{phs},s}+2\pi s i/N\right)=\frac{N}{2}\delta_{rs}$ for $r,s<N/2$, and the Nyquist mode has norm $N$. That is what makes 17.2 a two-line proof.
3. **$N=3$ is the only case with one mode.** Then $\lfloor (N-1)/2\rfloor=1$, there is no relative root to choose, and the shape is $\mu$, one $R_1$, one $\theta_{\mathrm{phs},1}$. Dividing out the scale leaves a point on a circle. **That is where $\delta$ comes from, and it is where it stops.**

Normalising the shape out of the radial parameters gives the form that carries the physics:

$$
\boxed{\;\sqrt{\rho_i}=\mu\left(1+k\,n_i\right),\qquad \sum_i n_i=0,\quad \sum_i n_i^{2}=N,\quad k=\frac{\sigma}{\mu}\;}
$$

with $\sigma$ the standard deviation of the roots. For $N=3$ this is $\mu\left(1+\sqrt2k\cos\left(\delta+2\pi i/3\right)\right)$ times nothing else, which is 16.1 with the relation between $k$ and $R$ made explicit.

### 17.2 The proof of $Q_N$, in two lines, for every $N$

**[ALGEBRA]** By the parallel-axis identity, which needs only $\sum_i\left(\sqrt{\rho_i}-\mu\right)=0$,

$$
\sum_i \rho_i=N\mu^{2}+\sum_i\left(\sqrt{\rho_i}-\mu\right)^{2}=N\mu^{2}\left(1+\frac{\sigma^{2}}{\mu^{2}}\right),
\qquad
\left(\sum_i \sqrt{\rho_i}\right)^{2}=N^{2}\mu^{2}.
$$

Therefore

$$
Q_N\equiv\frac{\sum_i \rho_i}{\left(\sum_i \sqrt{\rho_i}\right)^{2}}=\frac{1}{N}\left(1+k^{2}\right),
\qquad k=\frac{\sigma}{\mu}=\sqrt{NQ_N-1}.
$$

Verified on $500$ random spectra for each $N$ from $1$ to $7$: the largest relative error is $5\times10^{-16}$.

**This is the general form of Koide's relation, and it is dimension-free.** Everything §14 derived for $N=3$ is the case $N=3$ of one statement.

| statement | $N=3$ (§14, §16) | general $N$ |
|---|---|---|
| Koide | $Q=2/3$ | $Q_N=2/N$ |
| coefficient | $k=1$ | $k=1$ |
| variance | $\sigma=\mu$ | $\sigma=\mu$ |
| angle to the diagonal | $\theta_{\mathrm{flv}}=45^{\circ}$ | $\theta_{\mathrm{flv}}=45^{\circ}$ |
| the value $Q$ | $(1+k^{2})/3$ | $(1+k^{2})/N$ |

So **Koide's relation is exactly "the spread of the roots equals their mean", and the value $2/N$ is a consequence of the $1/N$ in the normalisation, not a separate fact.** The $2$ in $2/N$ is $k^{2}=1$.

### 17.3 The bounds, and why $N=2$ cannot close

**[ALGEBRA]** Two limits bracket the coefficient.

- $k=0$ is the degenerate spectrum, $Q_N=1/N$.
- $k$ is largest when one root carries everything, $\rho_1\to\infty$ with the other $N-1$ equal. Then $\sigma/\mu\to\sqrt{N-1}$, and $Q_N\to1$.

$$
0\le k\le\sqrt{N-1},
\qquad
\frac{1}{N}\le Q_N\le 1 .
$$

Verified: with $a=(A,1,\dots,1)$ and $A=10^{6}$, $k$ equals $\sqrt{N-1}$ to six digits for $N=2,\dots,7$ — $0.999998$, $1.414209$, $1.732044$, $1.999990$, $2.236055$, $2.449473$. The upper bound on $k$ is the bound $Q\le1$ of 14.4, now for every $N$.

At $N=2$ the parametrisation is explicit and the closure is empty:

$$
\sqrt{\rho_1}=\mu(1+k),\qquad \sqrt{\rho_2}=\mu(1-k),\qquad k=\frac{\left|\sqrt{\rho_1}-\sqrt{\rho_2}\right|}{\sqrt{\rho_1}+\sqrt{\rho_2}},
\qquad Q_2=\frac{1+k^{2}}{2}.
$$

So $Q_2=2/2=1$ requires $k=1$ exactly, and $k=1$ means $\sqrt{\rho_2}=0$. Verified: at $k=1$ the roots are $(2\mu,0)$.

**Hence $Q=2/N$ with all masses strictly positive requires $N\ge3$, and this is a cleaner proof than 2.2's.** The reason is not the arithmetic of $2/N$ but the fact that a two-point set cannot have a spread equal to its mean without losing a member. For $N\ge3$ it can: at the most uniform direction, $k=1$ leaves a smallest root of $0.2929\mu$ at $N=3$ and $0.5528\mu$ at $N=6$.

### 17.4 The closure is $45^{\circ}$ in every dimension

**[ALGEBRA]** With $\vec u=(1,\dots,1)$ and $\vec r$ in $N$ dimensions, $\vec u\cdot\vec r=\sqrt{N}\left|\vec r\right|\cos\theta_{\mathrm{flv}}$, so

$$
Q_N=\frac{\left|\vec r\right|^{2}}{\left(\vec u\cdot\vec r\right)^{2}}=\frac{1}{N\cos^{2}\theta_{\mathrm{flv}}}.
$$

So Foot's angle is not a three-dimensional accident:

$$
Q_N=\frac{2}{N}\iff\cos^{2}\theta_{\mathrm{flv}}=\frac12\iff\theta_{\mathrm{flv}}=45^{\circ},
$$

in every dimension. Verified at the closure point for $N=2,\dots,6$: $Q_N=2/N$ to $10^{-8}$ and $\theta_{\mathrm{flv}}=45.0000^{\circ}$ each time.

What changes with $N$ is the *range* of $\theta_{\mathrm{flv}}$. It runs from $0$ on the diagonal to $\arccos\left(1/\sqrt N\right)$ in the fully hierarchical limit, which is $45.0000^{\circ}$ at $N=2$, $54.7356^{\circ}$ at $N=3$, $60.0000^{\circ}$ at $N=4$ and tends to $90^{\circ}$. **So $45^{\circ}$ is interior for $N\ge3$ and is the endpoint at $N=2$**, which is a third way to reach 17.3: the closure sits exactly where the two-point spectrum loses a member. The cone 14.4 drew is the locus $\theta_{\mathrm{flv}}=45^{\circ}$, and it exists in every dimension; the leptons sit on it at $N=3$.

### 17.5 The first four cases, written out

**[ALGEBRA]** The same construction, one line each. Here the roots are $\sqrt{\rho_i}$ and $\mu$ is their mean.

| $N$ | general form | free parameters | shape | $Q_N$ | $Q_N=2/N$ |
|---|---|---|---|---|---|
| $1$ | $\sqrt{\rho_1}=\mu$ | $1$ | none | $1$ | needs $Q=2$, impossible |
| $2$ | $\sqrt{\rho_i}=\mu\left(1\pm k\right)$ | $2$ | one number, one sign | $(1+k^{2})/2$ | $k=1$, one mass zero |
| $3$ | $\sqrt{\rho_i}=\mu\left(1+\sqrt2\,k\cos\left(\delta+\tfrac{2\pi i}{3}\right)\right)$ | $3$ | a circle | $(1+k^{2})/3$ | $k=1$, all three positive |
| $4$ | $\sqrt{\rho_i}=\mu+R_1\cos\left(\theta_{\mathrm{phs},1}+\tfrac{\pi i}{2}\right)+\beta(-1)^{i}$ | $4$ | a two-sphere | $(1+k^{2})/4$ | $k=1$, all four positive |

The $N=3$ row is 16.1 exactly. The $N=4$ row is the first case with two independent shape numbers beyond $k$, and it shows why nothing like $2/9$ can be expected there: there is a second angle to be fixed, and no single number plays its role.

Two exact checks of the table, on constructed spectra. At $N=2$ with $k=0.5$ the roots are $(1.5,0.5)\mu$ and $Q=0.625=(1+0.25)/2$. At $N=4$ with $\mu=5$, $R_1=1$, $\theta_{\mathrm{phs},1}=0.3$, $\beta=0.4$ the roots are $(6.3553,4.3045,4.4447,4.8955)$ and $Q=0.2566000000$ against $(1+k^{2})/4=0.2566000000$ with $k=0.162481$.

### 17.6 The phase lives on $S^{N-2}$

**[ALGEBRA]** The direction vector $\vec n$ in 17.1 has a zero sum, which puts it in an $(N-1)$-dimensional hyperplane, and a fixed norm, which cuts a sphere there. So it ranges over $S^{N-2}$:

| $N$ | hyperplane | direction on | angles | what the phase is |
|---|---|---|---|---|
| $1$ | $0$-dimensional | a point | $0$ | nothing to fix |
| $2$ | $1$-dimensional | $S^{0}$ | $0$ | a sign, not an angle |
| $3$ | $2$-dimensional | $S^{1}$ | $1$ | $\delta$, a circle |
| $4$ | $3$-dimensional | $S^{2}$ | $2$ | two angles, a sphere |
| $5$ | $4$-dimensional | $S^{3}$ | $3$ | three angles |

**$\delta$ is a phase because $N-2=1$, and $N-2=1$ happens only at $N=3$.** This is the sharp form of the point §16 made about the Fourier basis, and it answers a question the literature leaves implicit: why is there a single phase angle to be explained at all?

1. At $N=2$ there is no continuous shape parameter besides $k$, so a "phase" would have to be a sign.
2. At $N=3$ there is exactly one angle, and the relation $Q=2/3$ fixes $k$ without touching it. So the phase is *free*, *one-dimensional*, and *measurable* — the three conditions for something like $2/9$ to be a puzzle.
3. At $N\ge4$ the shape is a point on a sphere of dimension at least two, so even if some analogue of the closure held, its "phase" would be a pair of numbers, and a claim like $\delta=2/9$ would be incomplete rather than wrong.

**So $2/9$ is a quantity that exists only because there are three generations.** That is a different statement from §14's, which is that the $120^{\circ}$ spacing is a projection. Both are true: the spacing comes from the dimension of the space, and the phase is one coordinate of a circle that exists only in that dimension.

### 17.7 What the general form settles

**[ALGEBRA]** Four items from earlier sections now have one-line proofs.

1. **$N\ge3$ (2.2, 17.3).** $Q=2/N$ with positive masses needs $k=1$, and $k=1$ at $N=2$ kills a root. Arithmetic, not dynamics.
2. **The midpoint (14.16.3).** $Q_N\in\left[1/N,1\right]$, so the midpoint is $\left(1+1/N\right)/2$, and $2/N$ equals it only when $\frac{2}{N}=\frac{1}{2}\left(1+\frac{1}{N}\right)$, i.e. $N=3$. The uniqueness claim of 14.16.3 is now a one-line check rather than a numerical observation. As an aside, $N=4$ has its own distinction — there $2/N=1/\sqrt N$, the geometric mean of the endpoints — which shows the pattern of 14.16 is not that $2/N$ is privileged, but that $N=3$ is.
3. **The count in 14.16.7 and 16.9.** A spectrum with $N$ members has $N-1$ shape parameters. At $N=3$ that is two, and $Q$ plus $\kappa$ use both. The count was done at $N=3$; it is now a special case of "$N-1$ shape parameters, of which $Q$ uses one".
4. **Foot's angle (14.4, 17.4).** $\theta_{\mathrm{flv}}=45^{\circ}$ is the closure in every dimension, so the cone is not a feature of three-dimensional space.

### 17.8 What it does not settle

1. **It does not produce $2/9$ at $N=3$.** The general form is exact for every spectrum in every dimension, so it selects no phase. The phase count changes, the derivation does not appear.
2. **The number of rungs is put in by hand.** $N$ is an input, so the statement "$2/9$ exists only because $N=3$" says nothing about *why* $N=3$. The relation between the two facts is one of consistency, not of explanation.
3. **It says nothing about which sector closes.** $Q=2/N$ at $N=3$ is satisfied by the leptons and not by either quark triplet, and the general form has no way to prefer one sector: all three are $N=3$ spectra.
4. **The $N\to\infty$ limit is not a continuum limit here.** Sending $N$ large with $k$ fixed gives $Q_N\to0$, so the closure value degenerates rather than tending to anything; §8's continuum pass is a different construction.

### 17.9 Checks made inside this section

| claim | check | result |
|---|---|---|
| the general form is complete | Fourier round trip, $N=1\dots7$ | error $\le1.1\times10^{-14}$ |
| $Q_N=(1+k^{2})/N$ | $500$ random spectra per $N$ | rel. error $\le5\times10^{-16}$ |
| $k_{\max}=\sqrt{N-1}$ | $a=(10^{6},1,\dots,1)$ | six digits, $N=2\dots7$ |
| $Q_N\to1$ at $k_{\max}$ | same spectra | $0.99999$ |
| $N=2$ closure kills a mass | $k=1$ | roots $(2\mu,0)$ |
| $N=3$ closure keeps three positive | $k=1$, most uniform direction | smallest $0.2929\mu$ |
| $N=6$ closure keeps six positive | $k=1$, most uniform direction | smallest $0.5528\mu$ |
| $Q_N=1/(N\cos^{2}\theta_{\mathrm{flv}})$ | closure point, $N=2\dots6$ | $45.0000^{\circ}$ each |
| $Q_N=2/N$ is the midpoint only at $N=3$ | $\frac{2}{N}=\frac{1}{2}\left(1+\frac{1}{N}\right)$ | $N=3$ only |
| parameter count | $1+2\lfloor (N-1)/2\rfloor+\left[N\text{ even}\right]$ | equals $N$, $N=1\dots7$ |

## 18. The Mechanism: Why the Lepton Has No Flavour to Change

*Scope.* Sections 14 to 17 compute the shape of a closed tower of roots. They take the rungs as given and ask how their masses are spaced. None of them asks a different question, which this section does: **what turns one rung into another?** For the leptons the answer is nothing, and the reason is not dynamical. It is that the only rotation in the connection sector is a rotation of the spatial triple, and the lepton is the axis of that rotation and not a member of it.

This is the mechanism behind the statement in *Lepton Flavour in the Primordial Model* that there is no flavour change. It is short, it is exact given one declaration, and its exactness is the point: a claim of "no violation" should rest on a computed stabiliser, not on a null measurement.

### 18.1 The split, and the one declaration it needs

**[ALGEBRA]** The carrier is four-dimensional over $\mathbb C$, spanned by the biquaternion units in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$. The algebra supplies exactly one canonical splitting into a line and a hyperplane:

$$
\mathbf 4=\mathbb C e_t\oplus B_V,\qquad B_V=\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}.
$$

It is canonical because $e_t=1$ is the identity: it commutes with everything, so the line it spans is invariant under every inner derivation the algebra has, and its orthogonal complement is invariant with it. No other unit has that property — the three $\vec e_a$ square to $-e_t$ and permute among themselves, so no line they span survives the action.

**[ANSATZ]** The declaration is (A) of the corpus: the line is the lepton and the hyperplane is the three quark colours. Nothing in the algebra prefers this labelling; it is the adoption the model rests on, and it is tagged here for the same reason it is tagged in *The Primordial Model*.

**[ALGEBRA]** The two halves are not the same kind of object, and their asymmetry is the asymmetry between the scalar unit and the vector units. $e_t$ is real, central, and squares to $+1$. The $\vec e_a$ are imaginary, anticommuting, and square to $-e_t$. So the lepton direction is temporal and the three colour directions are spatial, and everything below is a consequence of that one difference.

### 18.2 Colour is the stabiliser of the line

**[ALGEBRA]** Count the generators that annihilate $e_t$. Written on the quartet, the fifteen generators of $\mathfrak{su}(4)$ split by what they do to the line:

$$
\operatorname{Stab}_{\mathfrak{su}(4)}(\mathbb C e_t)=\mathfrak{su}(3),\qquad \dim=8 .
$$

These eight act on $B_V$ and give zero on the line. They are *the* colour group, and the identification is not a choice: the subgroup of $\mathrm{SU}(4)$ that fixes a line *is* $\mathrm{SU}(3)$, which is why the frame is $\mathrm{SU}(4)$ and not $\mathrm{SU}(3)\times\mathrm U(1)$.

The reading matters. The statement "the three colours turn into each other" is exactly the statement that eight generators rotate $B_V$ and leave $\mathbb C e_t$ alone. A rotation of the triple is a rotation about the line, and an axis of rotation does not move. The leptons are the axis.

### 18.3 The other seven: one phase and six mixings

**[ALGEBRA]** The remaining seven generators do not fix the line, and they do not all do the same thing to it.

Of the other seven generators, one is the phase $iD$ with eigenvalues $(-3,1,1,1)$ — abelian, so it multiplies and never mixes — and six are the leptoquark directions, which take $e_t$ into $B_V$. So

$$
15=9+6 .
$$

The two blocks, with the nine shown in the partition the frame gives it, and what each part does to the lepton line:

| block | $\dim$ | what it does to $\mathbb C e_t$ | name |
|---|---|---|---|
| $\mathfrak{su}(3)$ | $8$ | annihilates it, acts on $B_V$ | colour |
| $iD$, $D=\operatorname{diag}(-3,1,1,1)$ | $1$ | multiplies it by a scalar | the phase; $B-L=D/3$ |
| $\mathfrak m$ | $6$ | sends it into $B_V$ | the leptoquark sextet |

The phase deserves its own line. $D$ is traceless, and normalised by $1/3$ it gives the eigenvalues $(-1,\tfrac13,\tfrac13,\tfrac13)$ on $(e_t,\vec e_x,\vec e_y,\vec e_z)$: the lepton-number eigenvalue $-1$ and the baryon-number eigenvalue $\tfrac13$ three times. A generator whose eigenvalues are all different does not mix two directions — it multiplies each by a different number. That is what makes it abelian on this quartet and what makes $B-L$ a charge rather than a rotation.

The six are the complement of the nine, $\mathfrak{su}(4)\ominus\mathfrak u(3)$, and they are the leptoquarks: $\dim\mathfrak{su}(4)=15$, and $15-9=6$, which is also the dimension of the antisymmetric pair of the triple, $\binom{3}{2}\cdot2=6$, and also the count $3+3$ of the $X$ and $\bar X$ of *Particle Classification*. Three independent counts, one number.

### 18.4 The computation: no generator turns a lepton into a lepton

**[ALGEBRA]** The three blocks are exhaustive, so the statement follows without further work. I checked it directly anyway, because a claim of this kind is cheap to check and expensive to get wrong. Take the quartet in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$, write the fifteen generators as antihermitian traceless matrices, and apply each to $e_t=(1,0,0,0)$:

| family | count | image of $e_t$ |
|---|---|---|
| the eight of $\mathfrak{su}(3)$ | $8$ | $0$ |
| the diagonal $iD$, and only it | $1$ | a pure multiple of $e_t$, namely $-3ie_t$ |
| the off-diagonal $e_t$–$\vec e_a$ generators | $6$ | a vector with zero $e_t$ component |
| total | $15$ | — |

No generator returns a direction on the line other than a real multiple of $e_t$, and none returns another point of the line in the sense of "another lepton". There is only one line. **So the group cannot rotate one lepton into another, because there is no second lepton direction to rotate into.**

### 18.5 Why that kills "flavour" as a rotation

**[ALGEBRA]** A rotation needs at least two members. $\mathrm{SU}(3)$ rotates the three colours because there are three of them of the same kind; that is what a fundamental representation of dimension three means. The lepton is one line, so its representation of the stabiliser is the trivial one, and the trivial representation has no rotation in it.

This is the mechanism, stated as a single sentence: **the lepton does not turn because it is what the others turn about.** Colour is a rotation group acting on a triplet; the lepton is a singlet of that group, and a singlet is a rotation-invariant object by definition.

It also explains why the word "flavour" may be the wrong word for leptons. Flavour, in the quark sector, names a position inside a multiplet that a group rotates. The lepton has no such position. What it has is a generation index, which the algebra does not touch at all, and a mass, which it does not explain either.

### 18.6 What the generation index still does

**[ALGEBRA]** The connection sector acts as the identity on the generation factor. So for each $a\in\{1,2,3\}$ there is a separate copy of the quartet, and the vector bosons couple to all three copies the same way. Nothing in $\mathfrak{su}(4)$ connects copy 1 to copy 2.

**[ANSATZ, from §7 and §14–17]** The ladder supplies the masses of the copies: the rungs are generations, and their spacing is the arithmetic of the preceding sections. That arithmetic never moves a lepton from one rung to another; it only assigns a height to each rung.

**[SPECULATION]** So a lepton changes generation only if the Yukawa sector supplies a matrix acting on the generation factor, and the frame does not write it. Both outcomes are available: one bidoublet gives one Yukawa matrix and the identity, a second fermion-mass contribution splits the two matrices and gives something else. The corpus should not claim either.

### 18.7 The two facts the mechanism does not explain

**[ALGEBRA]** It does not explain why there are three generations. The stabiliser argument is about one quartet; the number three is a separate input, as *The Number of Generations and the Biquaternion Algebra* says.

**[ALGEBRA]** It does not explain why the neutrino mixes. Neutrino oscillation is real and is not a colour rotation: it is a misalignment between two mass matrices on the generation factor, which is the same object the charged-lepton sector leaves unwritten. The mechanism forbids a *representative* rotation among leptons; it says nothing about a *Yukawa* misalignment. Confusing the two is the error this section exists to prevent, and it is the error that produced the corpus's earlier $K$-matrix article.

### 18.8 What would overturn it

**[ALGEBRA]** One observation: any charged-lepton transition mediated by a vector boson. A $\mu\to e\gamma$ or $K_L\to\mu e$ signal from the frame's own leptoquarks would say that the vertex carries a generation index, hence that the one-line-per-generation picture is incomplete, hence that the splitting of 18.1 is not the whole story. The mechanism is falsifiable in that single way, and no other.

Conversely, a null result confirms nothing: with no lepton-to-lepton direction in $\mathfrak{su}(4)$, the rate is zero at every mass, and zero is what a null measurement returns for free. That asymmetry — one signal kills it, no number of nulls establishes it — is the honest status of the claim.

### 18.9 Checks made inside this section

| claim | check | result |
|---|---|---|
| the split is canonical | $e_t=1$ central, $\vec e_a^{2}=-e_t$ | only $\mathbb C e_t$ is invariant |
| $\dim\mathfrak{su}(4)$ | $\binom{4}{2}\cdot2$ | $15$ |
| the stabiliser | generators annihilating $e_t$, explicit matrices | $8$, and it is $\mathfrak{su}(3)$ |
| the phase count | traceless diagonal, rank $3$ | one abelian direction, so $15=9+6$ |
| the sextet count | $\binom{3}{2}\cdot2$, and $15-9$ | $6$ and $6$ |
| $B-L$ eigenvalues | $D/3$ with $D=\operatorname{diag}(-3,1,1,1)$ | $(-1,\tfrac13,\tfrac13,\tfrac13)$ |
| nothing turns a lepton | image of $e_t$ under all fifteen | $0$ (eight), $-3ie_t$ (one), in $B_V$ (six) |
| trace of $D$ | $-3+1+1+1$ | $0$, so $D$ is a valid Cartan direction |

## 19. The Four Forms: What $D=(-3,1,1,1)$ Gives, and What It Does Not

**This section closes a route.** Section 18 produced the element $D=\operatorname{diag}(-3,1,1,1)$ as the $B-L$ direction. The question here is whether the four forms of the biquaternion algebra, read against $D$, restate the closure. They do, twice and exactly, and both times the numeral comes from the element's own angle rather than from the masses. That is the finding, and it is a negative one.

### 19.1 The four forms, and the collapse on real coefficients

**[ALGEBRA]** *Product and Form Conventions* names four forms, each the scalar part of one product:

$$
\langle \tilde q_1,\tilde q_2\rangle=\operatorname{Sc}\left(\tilde q_1\tilde q_2\right)=q_{1t}q_{2t}-\left(\vec q_1,\vec q_2\right),
$$

$$
\langle \tilde q_1,\tilde q_2\rangle_{\natural}=\operatorname{Sc}\left(\tilde q_1^{\natural}\tilde q_2\right)=q_{1t}q_{2t}+\left(\vec q_1,\vec q_2\right),
$$

$$
\langle \tilde q_1,\tilde q_2\rangle_{*}=\operatorname{Sc}\left(\tilde q_1\tilde q_2^{*}\right)=q_{1t}\overline{q_{2t}}+\left(\vec q_1,\overline{\vec q_2}\right),
\qquad
\langle \tilde q_1,\tilde q_2\rangle_{\natural*}=\operatorname{Sc}\left(\tilde q_1^{\natural}\tilde q_2^{*}\right)=q_{1t}\overline{q_{2t}}-\left(\vec q_1,\overline{\vec q_2}\right).
$$

**On real coefficients the four are two.** Both conjugations act as the identity, so $\langle\cdot,\cdot\rangle_{*}$ equals $\langle\cdot,\cdot\rangle_{\natural}$ and $\langle\cdot,\cdot\rangle_{\natural*}$ equals $\langle\cdot,\cdot\rangle$. A real triple therefore separates two forms and no more, and every table below reports two columns with the other two attached.

**The bracket is written and the letters are not.** The corpus letters for the four are $P$, $N$, $H$ and $\mathrm{Kr}$, and the letter $N$ is the rung count in this article. The collision is unavoidable here, so this section writes the brackets and never the letters. The bracket is the form of *Product and Form Conventions* and it replaces nothing: the inner product of two vectors stays $(\vec a,\vec b)$ and is written with a dot.

### 19.2 The element at two equal arguments, and two halves of $2/3$

**[ALGEBRA]** Write $D=-3e_t+\vec D$ with $\vec D=(1,1,1)$, so $\operatorname{Sc}D=-3$, $\left(\vec D,\vec D\right)=3$ and $\lVert D\rVert^{2}=12$. The two real forms at two equal arguments are

$$
\langle D\rangle=9-3=6,\qquad \langle D\rangle_{\natural}=9+3=12 .
$$

Two ratios follow, and both are $2/3$ at three rungs:

$$
\frac{\langle D\rangle}{\left(\operatorname{Sc}D\right)^{2}}=\frac{9-3}{9}=1-\frac{1}{N}=\frac23,
\qquad
\frac{\langle D\rangle_{\natural}-\langle D\rangle}{\left(\operatorname{Sc}D\right)^{2}}=\frac{2\left(\vec D,\vec D\right)}{\left(\operatorname{Sc}D\right)^{2}}=\frac{2}{N}=\frac23 .
$$

The second ratio is $2/N$ at every count, because it is twice the ratio of the two norms. The first is $2/3$ only because $1-1/N=2/N$ has the single solution $N=3$, which is 14.16.3's identity read in the algebra instead of in the interval. **Both come from one number and neither involves a mass:** the angle between $D$ and $e_t$, fixed by $\cos^{2}=\left(\operatorname{Sc}D\right)^{2}/\lVert D\rVert^{2}=9/12=3/4$, so the angle is $150^{\circ}$ and $\tan^{2}=1/N$.

| $N$ | $1-1/N$ | $2/N$ | equal |
|---|---|---|---|
| $2$ | $0.500$ | $1.000$ | no |
| $3$ | $0.667$ | $0.667$ | **yes** |
| $4$ | $0.750$ | $0.500$ | no |
| $5$ | $0.800$ | $0.400$ | no |
| $6$ | $0.833$ | $0.333$ | no |

### 19.3 The forms of $D$ against the masses

**[ALGEBRA]** Take the two pure elements, which carry the arrow by the rule that the arrow marks a pure element,

$$
\vec q_m=0\cdot e_t+\left(1,\rho_2,\rho_3\right),\qquad \vec q_r=0\cdot e_t+\vec r,
$$

with $\vec r=\left(1,\sqrt{\rho_2},\sqrt{\rho_3}\right)$ the root vector of 14.1. Their products with $\vec D$ are the two sums of the note,

$$
\left(\vec D,\vec q_m\right)=1+\rho_2+\rho_3=W,
\qquad
\left(\vec D,\vec q_r\right)=1+\sqrt{\rho_2}+\sqrt{\rho_3}=S .
$$

The two letters are the two quantities of 14.2: $W=\lVert\vec r\rVert^{2}$ and $S=\vec u\cdot\vec r$, with $R$ left to the circle radius of 14.9. The two live forms of $D$ against each element are opposite in sign:

$$
\langle D,\vec q_m\rangle=-W,\quad \langle D,\vec q_m\rangle_{\natural}=+W,\quad
\langle D,\vec q_r\rangle=-S,\quad \langle D,\vec q_r\rangle_{\natural}=+S .
$$

**The $-3$ cancels in all four.** The scalar part of $D$ multiplies the vanishing scalar part of a pure element, so these are the numbers $(0,1,1,1)$ would give. The element's own content is 19.2's, and 19.2 contains no mass.

**[ALGEBRA, the hypothesis triple]** With $\delta=2/9$ and $k=1$, normalized so that $\sqrt{\rho_1}=1$: roots $(1,\ 14.379\,51,\ 58.970\,10)$, ratios $(1,\ 206.770\,32,\ 3477.472\,84)$, hence $W=3685.243\,153$, $S=74.349\,611$, $S^{2}=5527.864\,730$, and

$$
\frac{\langle D,\vec q_m\rangle_{\natural}}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W}{S^{2}}=\frac{3685.243\,153}{5527.864\,730}=\frac23,
\qquad
-\frac{\langle D,\vec q_m\rangle}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac23 .
$$

**One form gives the numerator and another gives the denominator, on two different elements.** That is the structure, and 19.5 draws the consequence.

### 19.4 The scalar slot, and the one condition

**[ALGEBRA]** Give the mass element a scalar part, $\tilde q=\left(s,1,\rho_2,\rho_3\right)$; by the arrow rule it loses the arrow. Then

$$
\langle D,\tilde q\rangle=-3s-W,\qquad \langle D,\tilde q\rangle_{\natural}=-3s+W ,
$$

and the two quotients are

$$
\frac{\langle D,\tilde q\rangle_{\natural}}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W-3s}{S^{2}},
\qquad
-\frac{\langle D,\tilde q\rangle}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W+3s}{S^{2}} .
$$

**Two exact statements follow.**

1. **The hypothesis is equivalent to $W=4T$.** Write $T=\sqrt{\rho_2}+\sqrt{\rho_3}+\sqrt{\rho_2\rho_3}$, so that $S^{2}=W+2T$ by expansion. Then $W/S^{2}=2/3$ is $3W=2W+4T$, that is $W=4T$; and at $W=4T$ the denominator is $S^{2}=6T$, so the ratio is $4T/6T=2/3$ with $T$ cancelling. On the triple above, $4T=3685.243\,153$ and $W-4T=3.6\times10^{-12}$, and $W/S^{2}-2/3=3\times10^{-16}$. The identity is $T$-free, so it is a statement about the shape and not about the scale.
2. **The quotient is $2/3$ exactly when $s=0$.** Since
$$
\frac{W-3s}{S^{2}}=\frac23-3\,\frac{s}{S^{2}},
$$
any nonzero scalar part moves the answer, and the two forms move it in opposite directions. So the four-form reading of $2/3$ holds on the pure element only, where the biquaternion has degenerated to a quaternion and the forms have collapsed back to two.

| $s$ | $\langle D,\tilde q\rangle_{\natural}$ | ratio | $-\langle D,\tilde q\rangle$ | ratio |
|---|---|---|---|---|
| $0$ | $+3685.243\,153$ | $\mathbf{0.666\,666\,667}$ | $-3685.243\,153$ | $\mathbf{0.666\,666\,667}$ |
| $2/9$ | $+3684.576\,486$ | $0.666\,546\,066$ | $-3685.909\,820$ | $0.666\,787\,268$ |
| $1$ | $+3682.243\,153$ | $0.666\,123\,962$ | $-3688.243\,153$ | $0.667\,209\,372$ |
| $\mu=24.782\,489$ | $+3610.895\,686$ | $0.653\,217\,085$ | $-3759.590\,620$ | $0.680\,116\,248$ |
| $W/3$ | $0$ | $0$ | $-7370.486\,306$ | $1.333\,333\,333$ |

### 19.5 What the route gives

**[ALGEBRA]** Three sentences, in order of strength.

1. **The four forms do not contain the closure.** The quotient needs $W$ over $S^{2}$, that is the form of $D$ against one element built from the ratios and the form against another built from their roots. No single element carries both sums, so no choice of form on $\tilde q$ alone produces it.
2. **$D$ does produce $2/3$, twice and exactly, and neither time from a mass.** Both are $2/N$ at $N=3$, which is the count of three restated. The numeral is therefore natural to the element and to the rung count, and says nothing about the lepton spectrum. That is worth recording precisely because it is the kind of agreement that gets mistaken for a derivation.
3. **The one contact with the data is a consistency check.** On the hypothesis triple the route returns $2/3$ to machine precision. On the measured triple it returns the number of 3.1, and the repair needs $s=-0.011\,341$, which is a one-parameter fit; 16.9 counted what fits at this resolution are worth.

**Verdict.** The route is closed and recorded so that it is not reopened. What alone would reopen it: a scalar slot fixed by the algebra rather than fitted, and a reason for the two elements of 19.3 to be one. Neither exists in the corpus.

### 19.6 Checks made inside this section

| claim | check | result |
|---|---|---|
| the four forms on real coefficients | $\langle\cdot,\cdot\rangle_{*}$ against $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{\natural*}$ against $\langle\cdot,\cdot\rangle$ | identical, so two are live |
| the norms of $D$ | $9-3$ and $9+3$ | $6$ and $12$ |
| the first half of $2/3$ | $\langle D\rangle/\left(\operatorname{Sc}D\right)^{2}$ | $0.666\,667$ |
| the second half of $2/3$ | $\left(\langle D\rangle_{\natural}-\langle D\rangle\right)/\left(\operatorname{Sc}D\right)^{2}$ | $0.666\,667$ |
| the uniqueness of the count | $1-1/N=2/N$ | $N=3$ only |
| the angle | $\arccos\left(-3/\sqrt{12}\right)$, $\tan^{2}=3/9$ | $150.0000^{\circ}$, $1/3$ |
| the expansion of the denominator | $S^{2}=W+2T$ | $5527.864\,730$ by both routes |
| the hypothesis in one identity | $W=4T$ on the triple | $3.6\times10^{-12}$ |
| the closure on the triple | $W/S^{2}$ | $0.666\,666\,666\,667$ |
| the $-3$ drops out | forms of $D$ and of $(0,1,1,1)$ against $\vec q_m$ | identical, $\pm W$ |
| the repair of the measured triple | $s=\left(W-\tfrac23S^{2}\right)/3$ | $-0.011\,341$ |

## Notation

| symbol | meaning |
|---|---|
| $Q$ | $(1+\rho_2+\rho_3)/(1+\sqrt{\rho_2}+\sqrt{\rho_3})^{2}$, the closure ratio, assumed exactly $2/3$ in 3.1; measured $0.666\,660\,51$ |
| $\rho_i$ | $m_i/m_1$, the mass ratio; $\rho_1=1$, $\rho_2=206.768\,28$, $\rho_3=3477.228\,28$ |
| $\sqrt{\rho_i}$ | the root of the mass ratio $\rho_i=m_i/m_1$ |
| $\vec r$ | the root vector $(1,\sqrt{\rho_2},\sqrt{\rho_3})$ |
| $\vec u$, $\vec u$ | the democratic vector $(1,1,1)$ and its unit $\vec u/\sqrt3$ |
| $\theta_{\mathrm{flv}}$ | the angle between $\vec r$ and $\vec u$, 14.1 |
| $r_{\parallel}$, $\vec v$ | the parts of $\vec r$ along $\vec u$ and orthogonal to it |
| $R$, $\delta$ | the radius and the phase of the circle, 14.9 |
| $k$ | the coefficient of the $Z_3$ cosine, $k=\sigma/\mu=\sqrt{NQ-1}$, 16.1, 17.2 |
| $\mu$, $\sigma$ | the mean and the standard deviation of the $N$ roots $\sqrt{\rho_i}$ |
| $Q_N$ | the closure ratio for $N$ rungs, $\frac1N(1+k^{2})$, 17.2 |
| $\vec n$ | the unit-modulus shape vector, $\sum n_i=0$, $\sum n_i^{2}=N$, 17.1 |
| $R_r$, $\theta_{\mathrm{phs},r}$ | the modulus and phase of the $r$-th Fourier mode over $Z_N$, 17.1 |
| $M$ | the square of the mean root, $\mu^{2}=614.172$ for the leptons |
| $\theta$ | the phase of the first rung on the circle |
| $N$ | the number of rungs in a closed tower |
| $p$ | the power-law exponent of an open ladder |
| $\gamma$ | the exponent of a power-law density of states |
| $z$ | the exponent of a dispersion $\omega\propto k^{z}$ |
| $d$ | the spatial dimension of the medium |
| $P(x,y)$ | the Koide partner map, 15.6 |
| $r_{*}$ | its fixed root ratio, $(5+\sqrt{21})/2$, 15.6 |
| $e_t,\vec e_a$ | the biquaternion units, $e_t=1$ and $\vec e_a^{2}=-e_t$ |
| $B_V$ | the spatial triple $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$, 18.1 |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the Cartan direction of $B-L$, 18.3 |
| $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\natural*}$ | the four forms, the scalar parts of the four products, 19.1 |
| $\vec q_m$, $\vec q_r$ | the pure mass and root elements, $(0,1,\rho_2,\rho_3)$ and $(0,1,\sqrt{\rho_2},\sqrt{\rho_3})$, 19.3 |
| $W$, $S$, $T$ | $1+\rho_2+\rho_3$, $1+\sqrt{\rho_2}+\sqrt{\rho_3}$, and $\sqrt{\rho_2}+\sqrt{\rho_3}+\sqrt{\rho_2\rho_3}$, 19.3 |
| $s$ | the scalar part of the mass element, 19.4 |
| $\mathfrak m$ | the six leptoquark directions, $\mathfrak{su}(4)\ominus(\mathfrak{su}(3)\oplus\mathfrak u(1))$, 18.3 |

## Further Reading

- [The Excitation Ladder Theory of Flavour](../articles_physics/the-excitation-ladder-theory-of-flavour.html). The public statement of the picture, without this arithmetic.
- [An Introduction to Flavour: Mass, Lifetime, Decay Pattern, the Three Handles](../articles_physics/an-introduction-to-flavour.html). The sixteen rows, the three handles, and the fifth-power law.
- [The Fermions of One Generation](../articles_physics/classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). One generation, and the module the ladder multiplies.
- [The Number of Generations and the Biquaternion Algebra](../articles_physics/the-number-of-generations-and-the-biquaternion-algebra.html). Why the algebra cannot count rungs.
- [The Yukawa Sector of the Primordial Model: One Matrix and Its Diagonalisation](../articles_physics/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html). Where the masses enter as input.
- [Lepton Flavour in the Primordial Model: Nothing Turns the Lepton, and the Matrix That Would Have To](../articles_physics/lepton-flavour-in-the-primordial-model.html). The public statement of §18, and what a lepton-to-lepton transition would look like if the mechanism were wrong.
- [The Primordial Model: Four Lines, Fifteen Generators, Rank Three](../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html). Where declaration (A) is made, and the $15=9+6$ decomposition with its consequences.
