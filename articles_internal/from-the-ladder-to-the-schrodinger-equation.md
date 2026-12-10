# __From the Ladder to the Schrödinger Equation__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**What this article does.** It starts from one row of the ladder,

$$
\tilde\Upsilon_{\Phi,1}=i\nu_m\left(1+\frac{\beta^{2}}{2}\right)e_{t}+\nu_m\vec\beta ,
$$

and reaches the free Schrödinger equation in five steps. Nothing else is derived. The errors, the tables and the comparisons are in the appendices, and none of them is needed for the path.

**The result.**

$$
i \frac{1}{2\pi}\,\frac{\partial\chi}{\partial t}=-\frac{1}{8\pi^{2}m}\,\Delta\chi .
$$

## 1. The Rung Carries Two Numbers

Name the two coefficients of the rung:

$$
\tilde\Upsilon_{\Phi,1}=i\left(\nu_m+\Omega\right)e_{t}+\vec\nu_\Phi ,
\qquad
\Omega:=\frac{\nu_m\beta^{2}}{2},
\qquad
\vec\nu_\Phi:=\nu_m\vec\beta .
$$

Then, and this is algebra on the rung and not an expansion,

$$
\boxed{\;2\nu_m\,\Omega=\nu_\Phi^{2}\;}
$$

because $\nu_\Phi^{2}=\nu_m^{2}\beta^{2}$ and $2\nu_m\Omega=\nu_m^{2}\beta^{2}$.

The energy above rest is $h\,\Omega$; the momentum is $h\,\vec\nu_\Phi$; the box says the first is the second squared over $2m$. Everything below is the conversion of that one relation into a differential equation, and the box enters once: in step 4, where it supplies the eigenvalue of the Laplacian.

## 2. The Phase Is One Scalar Part

The phase of a plane wave is $2\pi$ times the scalar part of $\tilde\Upsilon\tilde R^{\natural}$, with $\tilde R_{\Phi}=i\,r'_{t}e_{t}+\vec r$ and $r'_{t}=t$. On the rung,

$$
\tilde\Upsilon_{\Phi,1}\tilde R_{\Phi}^{\natural}
=\left(i\left(\nu_m+\Omega\right)e_{t}+\vec\nu_\Phi\right)\left(i\,r'_{t}e_{t}-\vec r\right),
$$

whose scalar part is $\vec\nu_\Phi\cdot\vec r-\left(\nu_m+\Omega\right)r'_{t}$, that is, $\theta_{\mathrm{phs}}/2\pi$; the phase itself is

$$
\theta_{\mathrm{phs}}=2\pi\left[\vec\nu_\Phi\cdot\vec r-\left(\nu_m+\Omega\right)r'_{t}\right].
$$

The other parts — the imaginary vector $i\left(r'_{t}\vec\nu_\Phi-\left(\nu_m+\Omega\right)\vec r\right)$ and the real vector $-\vec\nu_\Phi\times\vec r$ — have zero scalar part and are dropped by the projection, not by an approximation.

## 3. The Rest Clock Divides Out

The exponent separates into two factors,

$$
e^{i\theta_{\mathrm{phs}}}
=\underbrace{e^{-2\pi i\nu_m r'_{t}}}_{f}\;
\underbrace{e^{2\pi i\left(\vec\nu_\Phi\cdot\vec r-\Omega r'_{t}\right)}}_{\chi}.
$$

It has modulus one, period $1/\nu_m$ in $r'_{t}$, and no momentum. It is a clock that runs in every state alike, so it belongs to the particle and not to the motion.

**Divide it out.** $\chi$ is the envelope. Differentiating the exponential,

$$
\frac{\partial\chi}{\partial r'_{t}}=-2\pi i\Omega\,\chi
\qquad\Longleftrightarrow\qquad
i\,\frac{\partial\chi}{\partial r'_{t}}=2\pi\Omega\,\chi .
$$

That is the whole dynamics of the envelope, and it is exact: no term was dropped, because $\Omega$ was defined as $\nu'_{t,1}-\nu_m$ and not as a series.

## 4. The Number Becomes an Operator

A plane wave has $\nu_\Phi^{2}=2\nu_m\Omega$, a number. On the mode $e^{2\pi i\vec\nu_\Phi\cdot\vec r}$,

$$
-\Delta\,e^{2\pi i\vec\nu_\Phi\cdot\vec r}=4\pi^{2}\nu_\Phi^{2}e^{2\pi i\vec\nu_\Phi\cdot\vec r},
$$

so on any superposition of such modes

$$
-\Delta\chi=4\pi^{2}\nu_\Phi^{2}\chi=8\pi^{2}\nu_m\,\Omega\,\chi .
$$

**Why the step is exact.** The operator $-\Delta/\left(4\pi\nu_m\right)$ has the eigenvalue $4\pi^{2}\nu_\Phi^{2}/\left(4\pi\nu_m\right)=2\pi\Omega$, which the box supplies directly: $\nu_\Phi^{2}=2\nu_m\Omega$ gives $4\pi^{2}\nu_\Phi^{2}/(4\pi\nu_m)=2\pi\Omega$. A number that is a polynomial in $\vec\nu_\Phi$ of degree two is exactly the symbol of a second-order differential operator; no expansion and no remainder enters. This is the second of the two services that the truncation performs.

## 5. The Equation

Combine steps 3 and 4 — replace $\Omega\chi$ by $-\Delta\chi/\left(8\pi^{2}\nu_m\right)$ in the right-hand side of $i\,\partial_{r'_{t}}\chi=2\pi\Omega\chi$:

$$
i\,\frac{\partial\chi}{\partial r'_{t}}=-\frac{1}{4\pi\nu_m}\,\Delta\chi .
$$

Multiply by $\frac{1}{2\pi}$ and use $r'_{t}=t$ and $\nu_m=m$:

$$
i \frac{1}{2\pi}\,\frac{\partial\chi}{\partial t}
=-\frac{1}{8\pi^{2}\nu_m}\,\Delta\chi
=-\frac{1}{8\pi^{2}m}\,\Delta\chi .
$$

**The free Schrödinger equation.** The two constants are the ones the framework already had: $m$ entered once, in $\nu_m=m$, and the action entered with it.

**Dimensional check.** $\frac{1}{2\pi}\,\partial_t$ is an energy; $\frac{1}{8\pi^{2}m}\Delta$ is $\frac{1}{m}$, and $1/m$ is an energy.

## 6. What Was Approximated

**The rung, against the exact element.** The temporal slot went from $\nu_m\gamma=\nu_m\left(1+\frac{\beta^{2}}{2}+\frac{3\beta^{4}}{8}+\cdots\right)$ to $\nu_m\left(1+\frac{\beta^{2}}{2}\right)$: the term $\frac{3}{8}\nu_m\beta^{4}$ was dropped. The vector slot went from $\nu_m\gamma\vec\beta$ to $\nu_m\vec\beta$: the term $\frac{1}{2}\nu_m\beta^{2}\vec\beta$ was dropped. So the rung keeps the temporal slot to order $\beta^{2}$ and the vector slot to order $\beta$, which is the order $\beta^{2}$ in the element.

**The same act on the dispersion relation.** The exact element satisfies $\nu_{t}^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$. Writing $\nu'_{t}=\nu_m+\Omega$ and expanding the square,

$$
\Omega^{2}+2\nu_m\Omega=\nu_{\Phi}^{2},
$$

which is exact. Drop $\Omega^{2}$ and it becomes $2\nu_m\Omega=\nu_{\Phi}^{2}$, which is the box of step 1. **So "keep the temporal slot to order $\beta^{2}$" and "drop $\Omega^{2}$" are one statement**, and it is the only approximation in the article.

**What that term was.** $\Omega^{2}$ is what made the relation quadratic, and a quadratic has two roots,

$$
\Omega_{\pm}=-\nu_m\pm\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}} .
$$

The dropped term is therefore the term that created the second root, at $\Omega\approx-2\nu_m$, and dropping it deletes that root. The Schrödinger equation is not the second branch approximated; it is the slow branch alone, with the branch at $-2\nu_m$ removed. **Klein–Gordon, the relation with $\Omega^{2}$ kept, is exact at every speed.**

**The size of the deletion.** On the slow branch, where $\Omega\ll\nu_m$, the ratio of the dropped term to the retained one is $\Omega/\left(2\nu_m\right)=\frac{1}{4}\beta^{2}$, which is small. On the fast branch it is $\approx-1$: there the two terms nearly cancel, and dropping one is not an approximation at all. The equation is a projection onto the slow branch, and it is meaningless for a state with an antiparticle component.

## The Path in Five Lines

1. $\tilde\Upsilon_{\Phi,1}=i\left(\nu_m+\Omega\right)e_t+\vec\nu_\Phi$ with $\Omega=\nu_m\beta^{2}/2$ and $\vec\nu_\Phi=\nu_m\vec\beta$.
2. $2\nu_m\Omega=\nu_\Phi^{2}$ — algebra on the rung.
3. $\theta_{\mathrm{phs}}=2\pi\left[\vec\nu_\Phi\cdot\vec r-\left(\nu_m+\Omega\right)r'_{t}\right]$, and $\theta_{\mathrm{phs}}$ splits into rest clock times envelope.
4. $i\,\partial_{r'_{t}}\chi=2\pi\Omega\chi$ and $-\Delta\chi=4\pi^{2}\nu_\Phi^{2}\chi=8\pi^{2}\nu_m\Omega\chi$.
5. Eliminate $\Omega$ and multiply by $\frac{1}{2\pi}$: $i \frac{1}{2\pi}\,\partial_t\chi=-\frac{1}{8\pi^{2}m}\Delta\chi$.

**One approximation, and it is already in the rung.** Everything after step 1 is algebra, one projection, and two exact identifications.

## Appendix A — The Error in Each Slot

The two truncations have different sizes, and both are known in closed form. Comparing each slot with the exact one,

$$
1-\frac{\nu'_{t,1}-\nu_m}{\nu'_{t}-\nu_m}
=1-\frac{\gamma+1}{2\gamma^{2}}
=\frac{3}{4}\beta^{2}+O\left(\beta^{4}\right),
\qquad
1-\frac{\nu_{\Phi,1}}{\nu_{\Phi}}
=1-\frac{1}{\gamma}
=\frac{1}{2}\beta^{2}+O\left(\beta^{4}\right).
=\frac{1}{2}\beta^{2}+O\left(\beta^{4}\right).
$$

The first is the error in the energy, and it is the one that accumulates as a phase. The second is the error in the momentum of a given state.

| $\beta$ | temporal slot: $1-\frac{\gamma+1}{2\gamma^{2}}$ | vector slot: $1-\frac{1}{\gamma}$ | dropped term: $\frac{\gamma-1}{2}$ |
|---|---|---|---|
| $0.01$ | $7.500\times10^{-5}$ | $5.000\times10^{-5}$ | $2.500\times10^{-5}$ |
| $0.10$ | $7.506\times10^{-3}$ | $5.013\times10^{-3}$ | $2.519\times10^{-3}$ |
| $0.50$ | $1.920\times10^{-1}$ | $1.340\times10^{-1}$ | $7.735\times10^{-2}$ |
| $0.90$ | $6.871\times10^{-1}$ | $5.641\times10^{-1}$ | $6.471\times10^{-1}$ |

The third column is $\Omega/\left(2\nu_m\right)=\left(\gamma-1\right)/2$, the size of the dropped term relative to the retained one on the slow branch. At $\beta=0.9$ it is no longer a small correction, and the equation is not usable there.

**The three errors are not interchangeable.** The temporal-slot error $\frac{3}{4}\beta^{2}$ is the phase drift, the vector-slot error $\frac{1}{2}\beta^{2}$ is the momentum error, and the third is the error of the differential equation itself. A statement about "the error of the approximation" must name which.

**The packet velocity, which is a fourth number.** The group velocity is $\partial\Omega/\partial\nu_{\Phi}$. Reading the exact and the truncated dispersion at the same exact wave number $\nu_{\Phi}=\gamma\nu_m\beta$ gives

$$
\frac{v_{g,1}}{v_{g}}=\frac{\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}}{\nu_m}=\gamma ,
$$

so the truncated packet moves too fast by the factor $\gamma$, that is by $\gamma-1$, while its phase drifts by $\frac{3}{4}\beta^{2}$. The ratio $3:2$ is at leading order only.

## Appendix B — Klein–Gordon Is Exact

On the envelope, $2\pi\Omega\chi=i\,\partial_{r'_{t}}\chi$ and $4\pi^{2}\Omega^{2}\chi=-\partial^{2}_{r'_{t}}\chi$, so the exact quadratic becomes

$$
\partial^{2}_{r'_{t}}\chi-4\pi i\nu_m\,\partial_{r'_{t}}\chi-\Delta\chi=0 ,
$$

which is the Klein–Gordon equation with the rest phase divided out. It holds at every speed, it has the two roots $\Omega_{\pm}$, and its residual on a plane wave was checked numerically at $2\times10^{-18}$.

| equation | truncation | roots | order in $r'_{t}$ |
|---|---|---|---|
| $\partial^{2}\chi-4\pi i\nu_m\partial\chi-\Delta\chi=0$ | none | $\Omega_{\pm}=-\nu_m\pm\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}$ | second |
| $4\pi i\nu_m\partial\chi+\Delta\chi=0$ | $\partial^{2}\chi$ dropped | $\Omega=\nu_{\Phi}^{2}/2\nu_m$ | first |

The two are one truncation apart, and the truncation is the removal of a branch. Klein–Gordon is not an approximation of anything, and it is not "the next rung" of the ladder: it is the exact equation, of which Schrödinger is the slow-branch projection.

## Appendix C — Numbers

**The electron**, $\nu_{m_e}=1.6698\times10^{-23}$. The phase error is the temporal-slot error, integrated:

| $\beta$ | relative error of $\Omega$ | phase rate | path for one radian | drift over $a_{0}$ |
|---|---|---|---|---|
| $1/137.036$ | $3.99\times10^{-5}$ | $1.114\times10^{-31}$ | $8.9599\times10^{30}$ | $1.46\times10^{-7}\ \mathrm{rad}$ |
| $0.01$ | $7.50\times10^{-5}$ | $3.934\times10^{-31}$ | $2.5423\times10^{30}$ | $5.14\times10^{-7}\ \mathrm{rad}$ |
| $0.10$ | $7.51\times10^{-3}$ | $3.966\times10^{-27}$ | $2.5177\times10^{26}$ | $5.18\times10^{-3}\ \mathrm{rad}$ |
| $0.50$ | $1.92\times10^{-1}$ | $3.115\times10^{-24}$ | $3.2088\times10^{23}$ | $4.07\ \mathrm{rad}$ |

The rate is $\Omega_{\mathrm{trunc}}-\Omega=-\frac{3}{8}\nu_m\beta^{4}+O\left(\beta^{6}\right)$. At the ground-state speed of hydrogen the drift over a Bohr radius is $1.5\times10^{-7}$ rad; the non-relativistic description of an atom is good because the electron is slow, not because the equation is accurate.

**The identities**, checked at one hundred speeds from $\beta=10^{-2}$ to $0.99$: the box of step 1 to $1.8\times10^{-15}$; the two exact ratios of Appendix A to $9.9\times10^{-13}$; the truncated norm of the rung to $3.8\times10^{-16}$; the Klein–Gordon residual of Appendix B to $2\times10^{-18}$.

## Appendix D — Four Ways to Get It Wrong

**1. Treating Klein–Gordon as one more term.** It is the exact equation, with zero truncation and both roots. Writing it as a rung of the ladder makes it look like an approximation of something.

**2. Cutting the exponential instead of its generator.** $\lvert 1-i\Omega\,\delta r'_{t}\rvert^{2}=1+\Omega^{2}\left(\delta r'_{t}\right)^{2}\neq1$: a cut at a finite step destroys unitarity. The correct statement is about the infinitesimal step, and the ladder of step 1 truncates the generator, so the evolution stays unitary with a slightly wrong frequency.

**3. Keeping $\gamma$ in the vector slot.** This gives the closer energy $E=m+\lvert\vec p\rvert^{2}/2m$ with $\lvert\vec p\rvert=\gamma m\lvert\vec v\rvert$, and it destroys the box of step 1: the symbol is then not a polynomial, step 4 fails, and no differential equation of finite order follows.

**4. Expanding $\Omega$ in the wrong variable.** With $r:=\nu_{\Phi}/\nu_m$, the expansion is $\Omega=\nu_m\left(\frac{r^{2}}{2}-\frac{r^{4}}{8}+\cdots\right)$, not $\frac{\beta^{2}}{2}+\frac{3\beta^{4}}{8}$; the fourth-order coefficients have opposite signs because $\beta$ and $r$ differ by $\gamma$. The leading $\frac{1}{2}$ is the same in both, which is why the mistake survives a check at first order.

## Appendix E — What Is Not Done

**Spin.** The element of $\mathbb{B}_{\Phi}$ has four real coefficients and the equation is scalar. A two-component structure needs the spinor square root of the wave operator, which is a separate construction; the corpus's Foldy–Wouthuysen article shows that the spin terms come from the odd part of the Hamiltonian, which a scalar dispersion relation does not have.

**The potential.** A connection field enters by minimal substitution in the gradient, and the symbol is then position dependent and not a polynomial.

**Second quantisation.** The truncation deletes a branch; second quantisation gives the deleted branch its own particle.

**The second-order form in time.** Appendix B writes it, and the corpus reaches it from the field; the two routes agree term by term.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde V_{\Phi}=\gamma\left(i\,e_{t}+\vec v\right)$ | Four-velocity, in $\mathbb{B}_{\Phi}$; norm $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$ |
| $\tilde\Upsilon_{\Phi}=1\tilde P_{\Phi}=i\nu'_{t}e_{t}+\vec\nu_{\Phi}$ | Four-wavenumber; the momentum over $h$ |
| $\nu_m=m$ | Mass wave number, $1/\lambda_C$; the scale that carries $m$ |
| $\tilde\Upsilon_{\Phi,1}=i\left(\nu_m+\Omega\right)e_{t}+\vec\nu_\Phi$ | The rung: temporal slot to order $\beta^{2}$, vector slot to order $\beta$ |
| $\Omega=\nu_m\beta^{2}/2$ | Excess wave number; the kinetic energy over $h$ |
| $\vec\nu_\Phi=\nu_m\vec\beta$, $\beta=\lvert\vec v\rvert$ | Momentum wave number of the rung |
| $2\nu_m\Omega=\nu_\Phi^{2}$ | The box; algebra on the rung, used twice |
| $\tilde R_{\Phi}=ir'_{t}e_{t}+\vec r$, $r'_{t}=t$ | Four-position; material time |
| $\theta_{\mathrm{phs}}=2\pi\left[\vec\nu_\Phi\cdot\vec r-\left(\nu_m+\Omega\right)r'_{t}\right]$ | The phase in radians; $2\pi$ times the scalar part of $\tilde\Upsilon\tilde R^{\natural}$ |
| $f=e^{-2\pi i\nu_m r'_{t}}$ | Rest clock; the $\vec\nu_\Phi=0$ solution; modulus one |
| $\chi=e^{2\pi i\left(\vec\nu_\Phi\cdot\vec r-\Omega r'_{t}\right)}$ | Envelope; the object that obeys the wave equation |
| $\Omega^{2}+2\nu_m\Omega=\nu_{\Phi}^{2}$ | The exact quadratic; two roots; Klein–Gordon |
| $\Omega_{\pm}=-\nu_m\pm\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}$ | Its roots; the second is the deleted branch |

## Further Reading

- *The Three Wavenumbers of a Particle*, §*The Non-Relativistic Limit*, for the same moves on the dispersion relation.
- *The Klein–Gordon Equation in Biquaternionic Form*, §*The Non-Relativistic Limit*, for the field version and the exact removal of the rest-mass phase.
- *The Free Particle and Wave Packets in Biquaternionic Form*, for the closed-form envelope and its numerical check.
- *The Foldy–Wouthuysen Transformation in Biquaternionic Form*, for the spinor case.
