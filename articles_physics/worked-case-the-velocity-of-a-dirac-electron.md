# __Worked Case: The Velocity of a Dirac Electron__

## Introduction

This worked case takes the one phenomenon in which the four-component column behaves in a way no classical picture allows, the trembling motion of a free electron known as *Zitterbewegung*, and computes it four times: with the velocity operator of the column, with the corpus's current bilinear of the element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ in the idempotent basis, in the oriented orthonormal basis $e_t,i\vec e_z,i\vec e_x,i\vec e_y$, and in the coefficient basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates.

**The physical situation.** An electron of mass $m=\frac85$ moves with momentum $p=\frac65$ along $\vec e_z$, so its energy is $E=2$ and its mean speed is $p/E=0.6$ — the same numbers as in *A Boosted Spin-Half State*, where they were produced by a boost, so the two worked cases describe the same electron. But the electron here is not in an energy eigenstate. It is prepared in a superposition of the two spin-up states of the same momentum, one of positive and one of negative energy, with mixing angle $\alpha$. What is followed in time is not the wave function, which merely acquires phases, but a *bilinear* — the velocity — and a bilinear of two states of different energy beats at the difference frequency $2E$. An energy eigenstate does not tremble; a superposition does; and what trembles is the *centroid of the charge*, not the position of a point. The article computes that oscillation four times: with the velocity operator, with the corpus's current bilinear in the idempotent basis, with that bilinear in the oriented orthonormal basis, where it is diagonal, and with it in the coefficient basis, where it is diagonal for the other reason — the commutation signs of $\vec e_z$. The four must agree because they are the same bilinear of the same field.

The phenomenon is a mismatch between two numbers. The velocity operator $\alpha_3$ has eigenvalues $\pm1$, so an electron at rest may be said to move at the speed of light in either direction. A plane wave of momentum $p$ nevertheless has the mean velocity $p/E$, which is less than one. The two statements are reconciled by an oscillation: the instantaneous velocity is $\pm1$, it oscillates at frequency $2E$, and its average is $p/E$. For a state that is not an energy eigenstate the oscillation does not average to zero in any finite time, and the position trembles with an amplitude of half a Compton wavelength.

The numbers used throughout are

$$
m=\frac85=1.6,\qquad p=\frac65=1.2,\qquad E=\sqrt{m^2+p^2}=2 ,
$$

chosen so that $E^2-m^2=4-2.56=1.44=p^2$ exactly, with $\sqrt{E-p}=0.894427$ and $\sqrt{E+p}=1.788854$. Two states are used, the two branches at momentum $p$, and their superposition with angle $\alpha$:

$$
\psi(0)=\cos\alpha\,u+\sin\alpha\,v,
$$

with $\alpha=0$ (a pure positive-frequency state), $\alpha=0.3$ and $\alpha=\frac{\pi}{4}$ (an equal mixture, the extremal case).

**The conventions.** The metric is $\eta=\mathrm{diag}(+1,-1,-1,-1)$, the gammas obey $\{\gamma_{\mu},\gamma_{\nu}\}=2(\eta^{-1})_{\mu\nu}I_4$, the chiral basis is used, and the one-dimensional Hamiltonian is

$$
H=\alpha_3p+\beta m,\qquad \alpha_3=\gamma_{0}\gamma_{3}=\mathrm{diag}(-\sigma_3,\sigma_3),\qquad \beta=\gamma_{0} .
$$

The algebra and its units are those of *Algebra and Element Conventions*, the arrays those of *Matrix Representations Conventions*, the operators and their commutators those of *Operator and Calculus Conventions*, and the bilinears those of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*. The speed of light is one, so the eigenvalues $\pm1$ of $\alpha_3$ are the speed of light.

## The Problem

**The two branches.** At momentum $p$ along $\vec e_z$ the Hamiltonian has four eigenvalues $\pm E$ twice. In the spin-up sector, which is the one used here because $[\Sigma_3,H]=0$, the two eigenvectors are

$$
u=\frac{1}{\sqrt{2E}}\begin{pmatrix}\sqrt{E-p}\\0\\\sqrt{E+p}\\0\end{pmatrix},
\qquad
v=\frac{1}{\sqrt{2E}}\begin{pmatrix}\sqrt{E+p}\\0\\-\sqrt{E-p}\\0\end{pmatrix},
\qquad
Hu=Eu,\quad Hv=-Ev,
$$

the second written so that $u$ and $v$ are orthonormal, $u^\dagger u=v^\dagger v=1$, $u^\dagger v=0$. The first is the electron, the second is the charge-conjugate partner: it is an eigenvector of $H$ with eigenvalue $-E$, and the sign of the momentum carried by its spinor is the opposite of the sign for $u$, which is why the pair spans the spin-up space at this energy with one state of each charge rather than two electrons. Both are exact eigenstates of $H$ and neither trembles; the trembling needs both.

**The velocity operator.** In the Heisenberg picture the velocity is

$$
\dot z=i[H,z]=\alpha_3 ,
$$

an operator with the two eigenvalues $\pm1$ and the two eigenvectors $\frac{1}{\sqrt2}(1,\pm1)$ in each block. Its expectation in $u$ alone is

$$
\langle u|\alpha_3|u\rangle=\frac{p}{E}=0.6 ,
$$

which is not an eigenvalue and not the speed of light. The question is how one operator can have eigenvalues $\pm1$ and an expectation $0.6$, and the answer is the interference of the two branches.

**What is asked.** For $\psi(0)=\cos\alpha\,u+\sin\alpha\,v$: the mean of $\langle\alpha_3\rangle$ over time, its amplitude of oscillation, its period, the resulting amplitude of the position, and the value of the conserved density. The answers are

$$
\overline{\langle\alpha_3\rangle}=\frac{p}{E}\cos2\alpha=0.4952\ \ (\alpha=0.3),
\qquad
\text{amplitude}=\frac{m}{E}\left|\sin2\alpha\right|=0.4517,
\qquad
\text{period}=\frac{\pi}{E}=1.5708,
$$

and the position amplitude $\frac{m}{2E^2}|\sin2\alpha|=0.2$ at $\alpha=\frac{\pi}{4}$.

**What a measurement would see.** The observable is a current, not a position: a detector measures the charge that crosses a surface per unit time, that is the ratio $j_3/j_0$, and that ratio is what oscillates. To see the oscillation the state must be a superposition of the two branches — an energy eigenstate gives the constant $p/E$ — and the two branches must stay coherent, because the effect is their interference and not a property of either alone. A single branch, however relativistic, does not tremble; only the beat between the two signs of the energy does, and that is why the phenomenon is a mark of the mass and not of the momentum.

## The Mainstream Solution

### The Commutator and the Operator Solution

**The identity behind everything.** With $\vec p$ along $\vec e_z$ and $k=3$, the standard identity $\alpha_kH+H\alpha_k=2p_k$ holds, because the spin term that spoils it in general,

$$
H\alpha_3+\alpha_3H=2p_3+2i\,\epsilon_{j3\ell}\,p_j\alpha_\ell ,
$$

has no contribution when $p_1=p_2=0$. Hence

$$
[H,\alpha_3]=2H\alpha_3-2p_3 ,
$$

and the Heisenberg equation $\dot\alpha_3=i[H,\alpha_3]$ reads

$$
\dot\alpha_3=2iH\alpha_3-2ip_3 .
$$

**The solution.** Write $X=\alpha_3-\frac{p_3}{H}$, using that $H$ commutes with itself and that $p_3$ is a number. The commutator is $[H,X]=2HX$, so $\dot X=2iHX$ and

$$
\boxed{\;X(t)=e^{2iHt}X(0)\;},
\qquad
\alpha_3(t)=\frac{p_3}{H}+e^{2iHt}\left(\alpha_3-\frac{p_3}{H}\right).
$$

The exponent is $2iHt$ and not $iHt$: the velocity oscillates at twice the frequency of the wave function, which is what makes it a *bilinear* effect. Differentiating twice gives $\ddot\alpha_3=4H(p_3-H\alpha_3)$, the harmonic form of the same statement, with frequency $2H$.

**The two-frequency reading.** In the basis $(u,v)$ the Hamiltonian is $\mathrm{diag}(E,-E)$ and the operator $e^{2iHt}$ is $\mathrm{diag}(e^{2iEt},e^{-2iEt})$. Everything that follows is that one matrix.

### The Velocity Operator on the Two Branches

**The diagonal.** Take the restriction of $\alpha_3$ to the two-dimensional space spanned by $u$ and $v$, and write it as a $2\times2$ matrix in that basis. The commutator identity gives the diagonal at once: in the basis where $H=\mathrm{diag}(E,-E)$,

$$
[\alpha_3,H]=\begin{pmatrix}0&2Eb\\2Eb^*&0\end{pmatrix}
=2H\alpha_3-2p_3
=\begin{pmatrix}2Ea-2p_3&2Eb\\2Eb^*&-2Ec-2p_3\end{pmatrix},
$$

so $a=\frac{p}{E}$ and $c=-\frac{p}{E}$: the mean velocity of the positive branch is $p/E$ and of the negative branch $-p/E$, and the two are the two signs of the charge.

**The off-diagonal.** The modulus is fixed by $\alpha_3^2=1$, which in the same matrix form is $a^2+|b|^2=1$, so

$$
|b|=\sqrt{1-\frac{p^2}{E^2}}=\frac{m}{E}=0.8 .
$$

The phase of $b$ is a convention on the sign of the branch $v$; with the $u$ and $v$ written above, $b=-\frac{m}{E}$, so

$$
\alpha_3=\begin{pmatrix}p/E&-m/E\\ -m/E&-p/E\end{pmatrix}
=\frac{p}{E}\,\tau_3-\frac{m}{E}\,\tau_1 ,
$$

where $\tau_{1,2,3}$ are the Pauli matrices in the *branch* space, not in spin space. The velocity operator is a unit vector on the Bloch sphere of the branch space, tilted from the third axis by the angle whose cosine is $p/E$.

**The expectation, in one line.** For $\psi=\cos\alpha\,u+\sin\alpha\,v$,

$$
\langle\alpha_3\rangle(t)
=\frac{p}{E}\left(\cos^2\alpha-\sin^2\alpha\right)
-\frac{2m}{E}\cos\alpha\sin\alpha\,\cos(2Et)
=\frac{p}{E}\cos2\alpha-\frac{m}{E}\sin2\alpha\,\cos(2Et),
$$

The mean is $\frac{p}{E}\cos2\alpha$ and the amplitude is $\frac{m}{E}|\sin2\alpha|$. Both limits are correct: $\alpha=0$ gives a constant $p/E$ (an energy eigenstate does not tremble), and $\alpha=\frac{\pi}{4}$ gives a vanishing mean with the amplitude $m/E=0.8$.

**The numbers.**

| $\alpha$ | mean, computed | $\frac{p}{E}\cos2\alpha$ | amplitude | $\frac{m}{E}\lvert\sin2\alpha\rvert$ | range |
|---|---|---|---|---|---|
| $0$ | $0.600000$ | $0.600000$ | $0$ | $0$ | $\{0.6\}$ |
| $0.3$ | $0.495088$ | $0.495201$ | $0.451714$ | $0.451714$ | $[0.0435,\,0.9469]$ |
| $\pi/4$ | $-0.000200$ | $0$ | $0.800000$ | $0.800000$ | $[-0.8,\,0.8]$ |

The computed means are means over $4001$ samples of one period, which is why they differ from the closed forms in the fourth decimal. The amplitude, the range and the period are exact: the velocity stays inside $[-1,1]$ always, as an operator with eigenvalues $\pm1$ must.

### The Trembling of the Position

**Integrating once.** With $\alpha=\frac{\pi}{4}$ the mean velocity is zero and the position is pure oscillation:

$$
z(t)=z(0)+\int_0^t\langle\alpha_3\rangle dt'
=z(0)-\frac{m}{2E^2}\sin(2Et),
\qquad
\text{amplitude}=\frac{m}{2E^2}=\frac{1.6}{8}=0.2 .
$$

The fit of the numerically integrated position over one period returns a slope of $0$, a constant of $0$ and a sine amplitude of $0.19999999999$, which is the number above. At rest, $E=m$ and the amplitude is $\frac{1}{2m}=0.3125$: half the reduced Compton wavelength, which is the standard statement. For a general $\alpha$ the position is $\frac{p}{E}\cos2\alpha\,t+\frac{m}{2E^2}\sin2\alpha\sin(2Et)$, a drift plus the same trembling.

**The three numbers that describe it.** The velocity amplitude $\frac{m}{E}|\sin2\alpha|$, the angular frequency $2E$, and their product,

$$
\text{amplitude}\times\text{frequency}=2m\left|\sin2\alpha\right| ,
$$

which is independent of $E$: the trembling lives on the scale of the mass, and it is the only place in the free theory where the mass appears as a frequency rather than as a mass shell.

**What trembles is the charge, not the position of a point.** The velocity $\alpha_3$ is the operator whose expectation is the ratio of the current to the density, $j_{3}/j_{0}$; the position obtained by integrating it is the centroid of the charge distribution and not the position of anything. That is the honest reading of $z(t)$, and it is also the reason the next section can compute the same number without any operator at all.

**Why it is hard to see.** The two numbers that describe the motion are a frequency of order the rest energy and an amplitude of order the Compton wavelength. For any charged particle both lie far outside what a position measurement can resolve — the frequency is too high and the amplitude too small — which is why the effect is known from the operator algebra and from the fine-structure corrections it underlies, rather than from a direct observation of a trembling coordinate. The value of the calculation is not that one could watch it, but that it shows the $\pm1$ spectrum of the velocity operator and the mean $p/E$ to be two faces of one interference.

## The Equation in the Algebra

**What the corpus has.** The corpus has no $\alpha_3$. It has the field $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ and the two bilinears

$$
j_0=2\,\mathrm{Sc}\!\left(\tilde\Xi^*\tilde\Xi\right),
\qquad
j_3=2\,\mathrm{Sc}\!\left(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z\right),
$$

which are the density and the current of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, §*The bilinears*. The "velocity" is the ratio

$$
\frac{j_3}{j_0},
$$

a number computed from the element at each instant, with no operator whose eigenvalues could be surprising. That is not a deficiency: it is the statement that the measured velocity is a ratio of two field bilinears, and the ratio is what the two-component algebra computes in §*The Velocity Operator on the Two Branches*.

## The Solution in the Oriented Orthonormal Basis

**The basis and the branches.** At this axis and pair the basis is $\bigl(e_t,i\vec e_z,i\vec e_x,i\vec e_y\bigr)$, $\mathrm{Gram}=\mathrm{diag}(1,1,1,1)$, the column of the four numbers is $(a_P,c_P,b_P,d_P)=(a+b,\ c+id,\ c-id,\ a-b)$, and the two branch elements of §*The Two Branches as Two Elements* are, in this basis,

| branch | $a$ | $b$ | $c$ | $d$ | $\sum_k\lvert a_k\rvert^2$ |
|---|---|---|---|---|---|
| $\tilde w$, positive | $0.223607$ | $0.223607$ | $0.447214$ | $0.447214\,i$ | $\tfrac12$ |
| $\tilde v$, negative | $0.447214$ | $0.447214$ | $-0.223607$ | $-0.223607\,i$ | $\tfrac12$ |

with the closed forms
$$
\tilde w=\frac{1}{2\sqrt{2E}}\Bigl[\sqrt{E-p}\,(e_t+i\vec e_z)+\sqrt{E+p}\,(i\vec e_x-\vec e_y)\Bigr],\qquad
\tilde v=\frac{1}{2\sqrt{2E}}\Bigl[\sqrt{E+p}\,(e_t+i\vec e_z)-\sqrt{E-p}\,(i\vec e_x-\vec e_y)\Bigr].
$$ Both rows satisfy $b=a$ and $d=ic$ — the spin condition $\vec u_{\mathrm r}\tilde\Xi=-i\tilde\Xi$ read in this basis; the two branches differ in the relative sign of the second pair, which is the sign of $p$.

**The two bilinears, diagonal.** In this basis, whose four elements have $|B_k|^2=2$,

$$
j_0=\sum_k|B_k|^2|a_k|^2=2\sum_k|a_k|^2,\qquad
j_3=2\bigl(-|a|^2-|b|^2+|c|^2+|d|^2\bigr),
$$

both diagonal, so the velocity is the difference of the two pair-norms over their sum,

$$
\frac{j_3}{j_0}=\frac{|c|^2+|d|^2-|a|^2-|b|^2}{|a|^2+|b|^2+|c|^2+|d|^2},
$$

and no eigenvalue of a velocity operator has to be reconciled with it. On $\tilde w$ this ratio is $+p/E=0.6$ and on $\tilde v$ it is $-p/E$.

**The superposition, and the trembling.** With $\tilde\Xi(t)=\cos\alpha\,\tilde w\,e^{-iEt}+\sin\alpha\,\tilde v\,e^{+iEt}$ at $\alpha=\tfrac\pi4$:

| $t$ | $0$ | $0.1$ | $0.2$ | $0.3$ | $\pi/(4E)$ |
|---|---|---|---|---|---|
| $j_3/j_0$ | $-0.800000$ | $-0.736849$ | $-0.557365$ | $-0.289886$ | $0$ |
| $j_0$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $j_0^2-j_3^2$ | $0.36$ | $0.457$ | $0.689$ | $0.916$ | $1$ |

identical to §*The Numbers* in every entry. The density is constant because each branch row has $\sum_k|a_k|^2=\tfrac12$ and the two branches are orthogonal, so the interference term of the sum of squares cancels; the current is the balance of the two pair-norms and swings between $-m/E$ and $+m/E$.

**Why the oscillation is a balance and not a rotation.** In this basis the interference of the two branches is an interference of the *second pair*: $c$ and $d$ of $\tilde w$ and of $\tilde v$ carry opposite signs, so the cross term appears in $|c|^2+|d|^2$ with the phase $e^{2iEt}$ and in $|a|^2+|b|^2$ not at all. The trembling is therefore the oscillation of one pair-norm against the other, and its amplitude is the mismatch $m/E$ of the two branches — the same number that the column reads as the interference of the two chiral blocks.

**The massless limit, in this basis.** At $m=0$ each branch has one pair zero: $\tilde w$ has $|a|^2+|b|^2=0$ and $\tilde v$ has $|c|^2+|d|^2=0$, so $j_3/j_0=\pm1$ exactly and the oscillation amplitude vanishes. The two branches become states with disjoint support in the coordinates, which is why they cannot interfere: the cross term needs both pairs nonzero.

### The Solution in the Coefficient Basis

**Why this basis is the test.** The coefficient basis is $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates: no element of it is Hermitian, $\mathrm{Sc}(AB)$ is indefinite on it, its real coordinates span $\mathbb{H}$, and the axis sits in the fourth slot. If the trembling comes out of it with the same period, amplitude and invariant, then the phenomenon is carried by the algebra and not by a basis, which is the claim (*The Dirac Equation in an Oriented Orthonormal Basis*, §*Any Oriented Orthonormal Basis, and Why the Coordinates Are Complex*).

**The branches.** The change from the column defined above is the one of *A Boosted Spin-Half State* — the matrix of $\det=-\tfrac14$ that sends $(a_P,c_P,b_P,d_P)$ to $(a,b,c,d)$ — and it gives

$$
\tilde w=\frac{\sqrt{E-p}\,e_t+i\sqrt{E+p}\,\vec e_x-\sqrt{E+p}\,\vec e_y+i\sqrt{E-p}\,\vec e_z}{2\sqrt{2E}},
\qquad
\tilde v=\frac{\sqrt{E+p}\,e_t-i\sqrt{E-p}\,\vec e_x+\sqrt{E-p}\,\vec e_y+i\sqrt{E+p}\,\vec e_z}{2\sqrt{2E}},
$$

| branch | $a$ | $b$ | $c$ | $d$ | pair $(a,d)$, the $t$–$z$ plane | pair $(b,c)$, the $x$–$y$ plane |
|---|---|---|---|---|---|---|
| $\tilde w$, positive | $0.223607$ | $0.447214\,i$ | $-0.447214$ | $0.223607\,i$ | $0.1$ | $0.4$ |
| $\tilde v$, negative | $0.447214$ | $-0.223607\,i$ | $0.223607$ | $0.447214\,i$ | $0.4$ | $0.1$ |

Both satisfy the spin condition in this basis, $d=ia$ and $c=ib$, so each is described by two moduli; and the two branches are the same two numbers in the two pairs, $0.1$ and $0.4$, exchanged, with the total $0.5$ fixed and the second pair carrying a sign flip — exactly the structure the oriented basis shows, with the pairs $(a,d)$ and $(b,c)$ in place of its $(a,b)$ and $(c,d)$.

**The velocity, as the balance of two pairs.** In this basis

$$
j_0=2\sum_k|a_k|^2=2(0.1+0.4)=1,\qquad
j_3=2\bigl(-|a|^2+|b|^2+|c|^2-|d|^2\bigr)=2(0.4-0.1)=0.6,
\qquad
\frac{j_3}{j_0}=\frac{N_{xy}-N_{tz}}{N_{xy}+N_{tz}},
$$

with $N_{tz}=|a|^2+|d|^2$ and $N_{xy}=|b|^2+|c|^2$. The ratio is $+p/E=0.6$ on $\tilde w$ and $-p/E$ on $\tilde v$, and the reading is the plainest of the four: the velocity is how much of the state lies in the two *spatial* directions $\vec e_x,\vec e_y$ against how much lies in the *time and axis* directions $e_t,\vec e_z$. Note that this bipartition is not an artefact of the basis: the oriented basis splits the same way, $(e_t,i\vec e_z)$ against $(i\vec e_x,i\vec e_y)$, and the two bases differ only in where the factors of $i$ sit.

**The superposition, and the trembling as a swap of the pair weights.** With $\tilde\Xi(t)=\cos\alpha\,\tilde w\,e^{-iEt}+\sin\alpha\,\tilde v\,e^{+iEt}$ and $\alpha=\tfrac\pi4$, the two pair weights are

$$
N_{xy}=\tfrac14\Bigl(1-\tfrac{m}{E}\cos2Et\Bigr),\qquad
N_{tz}=\tfrac14\Bigl(1+\tfrac{m}{E}\cos2Et\Bigr),
$$

so the sum is the constant $\tfrac12$ — the density $j_0=1$ — and the difference is $-\tfrac{m}{2E}\cos2Et$, which is the whole oscillation:

| $t$ | $0$ | $0.1$ | $0.2$ | $0.3$ | $\pi/(4E)$ |
|---|---|---|---|---|---|
| $N_{xy}$ | $0.050000$ | $0.065788$ | $0.110659$ | $0.177528$ | $0.250000$ |
| $N_{tz}$ | $0.450000$ | $0.434212$ | $0.389341$ | $0.322472$ | $0.250000$ |
| $j_3/j_0$ | $-0.800000$ | $-0.736849$ | $-0.557365$ | $-0.289886$ | $0$ |
| $j_0$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $j_0^2-j_3^2$ | $0.36$ | $0.457$ | $0.689$ | $0.916$ | $1$ |

the rows of §*The Numbers* again, with the mechanism visible in the first two rows: the weight moves out of the $t$–$z$ pair into the $x$–$y$ pair and back, at the beat frequency $2E$, and each weight swings by $\pm\tfrac{m}{4E}=\pm0.2$ about the mean $\tfrac14$. The velocity never exceeds one because $|N_{xy}-N_{tz}|\le N_{xy}+N_{tz}$ for positive weights: the bound that the column states as the eigenvalues $\pm1$ of an operator is here the positivity of two sums of squares.

**The massless limit, in this basis.** At $m=0$ the formulas give $N_{xy}=N_{tz}=\tfrac14$ for a superposition — but the branches themselves have $\tilde w=(0,\tfrac i2,-\tfrac12,0)$ and $\tilde v=(\tfrac12,0,0,\tfrac i2)$, one empty pair each, so no superposition of the two can interfere: the cross terms need a pair that both branches populate, and there is none. The velocity is $\pm1$ sharply and the oscillation amplitude $\frac{m}{E}|\sin2\alpha|$ vanishes linearly in $m$.

**What this reading adds.** The velocity is a ratio of two pair-norms, and the pairs are the coordinate pairs of the basis; the trembling is the exchange of weight between them; and the bound $-1\le j_3/j_0\le1$ is the positivity of the weights and nothing else. What the basis costs is the direct reading of the chirality: here the values are the relations $c=\mp ib$ (value $L$, value $R$) rather than two vanishing coordinates, so a chirality is a sign and not a pair — and what it buys in exchange is that the velocity becomes the simplest statement of the four, a spatial pair against a time-axis pair.

## The Solution in the Peirce Bispinor Basis

*The residual names printed below — the corner coordinates, the idempotent glyphs, the minimal left ideals and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

### The Branches and the Corner Coordinates

*The two branches as two elements.** With the dictionary of §*The Dictionary* below, the two eigenvectors become two elements of the algebra,

$$
\tilde w=\frac{1}{\sqrt{2E}}\left(\sqrt{E-p}\,\tilde\Pi_{\mathrm{id},++}+\sqrt{E+p}\,\vec\Pi_{\mathrm{nil},+-}\right),
\qquad
\tilde v=\frac{1}{\sqrt{2E}}\left(\sqrt{E+p}\,\tilde\Pi_{\mathrm{id},++}-\sqrt{E-p}\,\vec\Pi_{\mathrm{nil},+-}\right),
$$

where $\tilde w$ is the positive branch and $\tilde v$ the negative one. The two values are the two values and the two branches are *not* the two values: each branch has both values, with the weights $\sqrt{E\mp p}$ and $\sqrt{E\pm p}$. That is the first thing the corpus makes explicit and the column hides behind a four-entry list.

**One thing the notation hides, and it is worth stating.** $\tilde w$ is a solution of the corpus equation, $\mathcal D\tilde w=m\tilde w$ at momentum $p$, with residual $2.2\times10^{-16}$. The element $\tilde v$ is *not* a solution of $\mathcal D\tilde v=-m\tilde v$. The two operators are different objects — $\mathcal D$ is the plane-wave symbol of the field equation and $H$ is the generator of the time translation of the column — and at $m\ne0$ their eigenvectors differ. The element that solves $\mathcal D\tilde v=-m\tilde v$ is the other combination, $(\sqrt{E-p},0,-\sqrt{E+p},0)$ in corner coordinates, and the negative branch used here is a mixture of the two solutions $\mathcal D=m$ and $\mathcal D=-m$: with the numbers of this article, in the basis of the two solutions, $\tilde v=\lambda_+\tilde w_{+}+\lambda_-\tilde w_{-}$ with $\lambda_+=0.75$ and $\lambda_-=1.25$. The decomposition degenerates as $m\to0$: there the two solutions become parallel in the spin-up sector, the coefficients diverge, and the element itself keeps a limit. The article uses the $H$ pair because the trembling is a one-particle phenomenon: it is the interference of the two signs of the one-particle energy, and the operator whose two signs they are is $H$.

**The superposition is a sum of elements.** The time-dependent state is

$$
\tilde\Xi(t)=\cos\alpha\,\tilde w\,e^{-i\theta}+\sin\alpha\,\tilde v\,e^{+i\theta},
\qquad
\theta=Et ,
$$

one element, obtained by adding two elements; there is no spin index to contract and no tensor product to keep track of. The relative phase $e^{2i\theta}$ between the two terms is the entire content of the $\mathrm{diag}(e^{2iEt},e^{-2iEt})$ of §*The Commutator and the Operator Solution*.

### The Dictionary

**The dictionary.** The four corner coordinates of an element are the four entries of the chiral column,

$$
(a,c,b,d)=(\xi_1,\xi_2,\chi_1,\chi_2),
\qquad
\tilde\Xi_L=a\tilde\Pi_{\mathrm{id},++}+c\vec\Pi_{\mathrm{nil},-+},\quad
\tilde\Xi_R=b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--},
$$

to $1.4\times10^{-15}$ on a generic element at a generic momentum. So the element computed here, the column computed there, the oriented coordinates of §*The Solution in the Oriented Orthonormal Basis* and the coefficient coordinates of §*The Solution in the Coefficient Basis* are the same four numbers in four notations, and the check below confirms that the ratio $j_3/j_0$ equals $\langle\alpha_3\rangle$ at every instant of a full period, to $3.3\times10^{-16}$.

### The Numbers

**The current of the superposition.** At $\alpha=\frac{\pi}{4}$ the two branches have equal weight, and

| $t$ | $\langle\alpha_3\rangle$ | $j_0$ | $j_3$ | $j_0^2-j_3^2$ |
|---|---|---|---|---|
| $0$ | $-0.800000$ | $1$ | $-0.800000$ | $0.36$ |
| $0.1$ | $-0.736849$ | $1$ | $-0.736849$ | $0.457$ |
| $0.2$ | $-0.557365$ | $1$ | $-0.557365$ | $0.689$ |
| $0.3$ | $-0.289886$ | $1$ | $-0.289886$ | $0.916$ |
| $\pi/(4E)$ | $0$ | $1$ | $0$ | $1$ |

Three things are visible in the table and all three are exact.

*The density is constant.* $j_0=1$ at every instant, because the two branch elements are orthogonal and their interference contributes nothing to the density. In the column the same fact is $u^\dagger v=0$.

*The current oscillates.* $j_3$ runs between $-0.8$ and $+0.8$ with the period $\pi/E$, which is the trembling.

*The invariant length of the current oscillates with it.* $j_0^2-j_3^2$ runs between $0.36$ and $1$, and on a pure branch ($\alpha=0$) it would be $1-\frac{p^2}{E^2}=\frac{m^2}{E^2}=0.64$. The number that oscillates is a Lorentz scalar built from the current, so the oscillation is not an artefact of the frame: it is the statement that the current of a superposition of two masses-shell states is not itself a simple null or timelike vector with a fixed length. That is the corpus's way of saying that the velocity is not sharp.

**The massless case, in the same bilinear.** At $m=0$ the four eigenstates of $H$ have $j_3/j_0=\pm1$ exactly, checked for all four. The current is null, the velocity is exactly the speed of light in the direction of motion (or against it), and there is no trembling: the two branches that interfered have become states of different chirality, and a state of one value cannot interfere with a state of the other because at $m=0$ the two values decouple. The oscillation amplitude $\frac{m}{E}|\sin2\alpha|$ vanishes linearly in $m$, which is the quantitative form of the same statement.

**What the corpus adds, stated once.** It computes the same curve without introducing an operator whose eigenvalues are $\pm1$ and then having to explain why its expectation is not one of them. The explanation in the column is the interference term $\frac{m}{E}\tau_1$ between the two branches; in the corpus the same term is the second term of $\tilde\Xi(t)$, and the ratio $j_3/j_0$ is the observable. Neither is deeper than the other; the corpus simply does not have to reconcile an eigenvalue with an expectation, because it never introduces the operator.

**What the corpus does not say.** The velocity operator of the column is a *local* object: it is the velocity of the charge at a point, and in a state localised in space its expectation is the local velocity. The bilinears of the corpus give the *flux*, which coincides with the local velocity only for a plane wave. This article checks the coincidence on plane waves and does not claim more. The distinction is the same one that separates $j_{\mu}(x)$ from an operator at a point in any field theory, and it is not resolved by changing the algebra.

## The Four Readings Agree, at Every Instant

**One number, four ways.** The column computes $\langle\alpha_3\rangle=\psi^\dagger\alpha_3\psi/\psi^\dagger\psi$; the element computes $j_3/j_0$ from two bilinears; in the oriented basis of §*The Solution in the Oriented Orthonormal Basis* the same bilinears are diagonal, so the ratio is the balance of two pair-norms; and in the coefficient basis of §*The Solution in the Coefficient Basis* they are diagonal too, by the commutation of $\vec e_z$ with $e_t$ and $\vec e_z$ and its anticommutation with $\vec e_x$ and $\vec e_y$. Under the dictionary these are not four quantities that happen to coincide:

$$
\frac{j_3}{j_0}
=\frac{2\,\mathrm{Sc}\!\left(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z\right)}{2\,\mathrm{Sc}\!\left(\tilde\Xi^*\tilde\Xi\right)}
=\frac{\lvert c\rvert^2+\lvert d\rvert^2-\lvert a\rvert^2-\lvert b\rvert^2}{\lvert a\rvert^2+\lvert b\rvert^2+\lvert c\rvert^2+\lvert d\rvert^2}
=\frac{\lvert b\rvert^2+\lvert c\rvert^2-\lvert a\rvert^2-\lvert d\rvert^2}{\lvert a\rvert^2+\lvert b\rvert^2+\lvert c\rvert^2+\lvert d\rvert^2}
=\frac{\psi^\dagger\gamma_{0}\gamma_{3}\psi}{\psi^\dagger\psi}
=\frac{\psi^\dagger\alpha_3\psi}{\psi^\dagger\psi}
=\langle\alpha_3\rangle ,
$$

because $\gamma_{0}\gamma_{3}=\alpha_3$, the two Sc-parts are the two quadratic forms of the column, and the third and fourth fractions are the same bilinear in the two bases — the third in the oriented coordinates, where the cross terms vanish because the four elements are orthonormal for the Hermitian form, and the fourth in the coefficient coordinates, where they vanish because $\vec e_z$ commutes with $e_t$ and $\vec e_z$ and anticommutes with $\vec e_x$ and $\vec e_y$. The equality is an identity, so it holds at every instant and not only in the mean — which is why the check in §*Checks* can compare the notations at every sample of a period.

| quantity | Dirac column | element $\tilde\Xi$, corner | oriented basis | coefficient basis | physical meaning |
|---|---|---|---|---|---|
| velocity | $\langle\alpha_3\rangle$ | $j_3/j_0$ | $\frac{\lvert c\rvert^2+\lvert d\rvert^2-\lvert a\rvert^2-\lvert b\rvert^2}{\sum_k\lvert a_k\rvert^2}$ | $\frac{\lvert b\rvert^2+\lvert c\rvert^2-\lvert a\rvert^2-\lvert d\rvert^2}{\sum_k\lvert a_k\rvert^2}=\frac{N_{xy}-N_{tz}}{N_{xy}+N_{tz}}$ | ratio of current to density |
| mean over a period | $\frac{p}{E}\cos2\alpha$ | same | same, with the pair norms entering only through their difference | same, the two weight functions averaging to $\tfrac14$ each | the group velocity |
| oscillation amplitude | $\frac{m}{E}\lvert\sin2\alpha\rvert$ | same | same, the mismatch of the two pair norms | same, each weight swinging by $\pm\frac{m}{4E}$ | the trembling, set by the mass |
| period | $\pi/E$ | same | same | same | difference of two phases, half the wave period |
| position amplitude | $\frac{m}{2E^2}\lvert\sin2\alpha\rvert$ | same | same | same | size of the charge centroid's excursion |
| massless limit | $\pm1$, sharp | $\pm1$, sharp | $\pm1$, sharp, one pair vanishes per branch | $\pm1$, sharp, one pair empty per branch | no interference, no trembling |

**Why the four must agree, and what a disagreement would mean.** All four readings evaluate the same bilinear of the same field: the column's $\alpha_3$ is by definition $\gamma_{0}\gamma_{3}$, the corpus's $j_3$ is that same product inserted between $\tilde\Xi^*$ and $\tilde\Xi$, and the oriented and the coefficient coordinates are those same products with the cross terms removed, in the first case by orthonormality and in the second by the commutation signs of $\vec e_z$. The check is the numerical form of the identity above, at every sample of a full period, to $3.3\times10^{-16}$. Had the four differed, the cause would be one of five things — a wrong sign in the dictionary, a wrong ordering of the two Sc-parts, a branch phase that the bilinear does not undo, an exchanged $\vec e_x$ and $\vec e_y$ in the third basis, or a factor $i$ dropped between the two pairs in the fourth — none of which is physics. The four computations are how such an error is caught.

## Checks

All numbers were recomputed in the coefficient basis over $\mathbb C$, with the units represented by $2\times2$ matrices, the exponentiation of $H$ by spectral decomposition, and left and right multiplication built as $4\times4$ matrices. Residuals are Euclidean maxima.

| statement | residual |
|---|---|
| $Hu=Eu$, $Hv=-Ev$, $u^\dagger v=0$ | $3.5\times10^{-17}$ |
| $\alpha_3^2=I$ on the branch space | $0$ |
| $\alpha_3=\frac{p}{E}\tau_3+\frac{m}{E}\tau_1$, off-diagonal $m/E=0.8$ | $0$ |
| $\langle\alpha_3\rangle$ mean $=\frac{p}{E}\cos2\alpha$, $\alpha=0.3$ | $1.1\times10^{-4}$ (grid mean of $4001$ samples) |
| oscillation amplitude $=\frac{m}{E}\sin2\alpha$, $\alpha=0.3$ | $0$ |
| range $[-0.8,0.8]$, $\alpha=\pi/4$ | $0$ |
| period $\pi/E$ | $0$ |
| position amplitude $=m/(2E^2)$, $\alpha=\pi/4$ | $4\times10^{-10}$ (fit over one period) |
| $j_3/j_0=\langle\alpha_3\rangle$ over a full period | $5.6\times10^{-16}$ |
| $j_0$ constant, $\alpha=\pi/4$ | $0$ |
| massless: $j_3/j_0=\pm1$ for all four eigenstates | $0$ |
| $\mathcal D\tilde w=m\tilde w$ | $2.2\times10^{-16}$ |
| corner coordinates equal the chiral column, generic $\vec p$ | $1.4\times10^{-15}$ |
| coefficient basis: $j_3/j_0=\langle\alpha_3\rangle$ over a full period | $3.3\times10^{-16}$ |
| coefficient basis: $N_{xy}+N_{tz}=\tfrac12$ at every sample, $\alpha=\pi/4$ | $3.3\times10^{-16}$ |
| coefficient basis: $N_{xy}=\tfrac14(1-\tfrac{m}{E}\cos2Et)$ | $3.3\times10^{-16}$ |

## Summary

An electron of mass $m=\frac85$, momentum $p=\frac65$ and energy $E=2$ is prepared in the superposition $\psi(0)=\cos\alpha\,u+\sin\alpha\,v$ of the positive- and negative-energy spin-up states of that momentum, with $\alpha=0$, $0.3$ and $\frac{\pi}{4}$. The velocity $\langle\alpha_3\rangle=j_3/j_0$ is computed four times — the column, the current bilinear of the element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, the oriented orthonormal basis and the coefficient basis — with the same results: the mean is the group velocity $\frac{p}{E}\cos2\alpha$, the oscillation amplitude is $\frac{m}{E}|\sin2\alpha|$, the period is $\frac{\pi}{E}$, and the position amplitude is $\frac{m}{2E^{2}}|\sin2\alpha|$. The trembling is the interference of the two branches at frequency $2E$ and disappears for an energy eigenstate; in the massless limit the velocity is $\pm1$ and the branches no longer interfere.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\alpha_3$ | $\gamma_{0}\gamma_{3}$, the velocity operator; eigenvalues $\pm1$ |
| $\beta$ | $\gamma_{0}$ |
| $u,v$ | the two spin-up branches at momentum $p$, energies $\pm E$ |
| $\alpha$ | the mixing angle of the superposition, $\psi=\cos\alpha\,u+\sin\alpha\,v$ |
| $\tau_{1,2,3}$ | Pauli matrices in the *branch* space, not in spin space |
| $\tilde w,\tilde v$ | the two branches as elements of $\mathbb B$ |
| $j_0,j_3$ | $2\mathrm{Sc}(\tilde\Xi^*\tilde\Xi)$, $2\mathrm{Sc}(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z)$ |
| $\theta$ | $Et$, the phase of a positive-frequency plane wave |

## Further Reading

- [The Dirac Equation in an Oriented Orthonormal Basis](the-dirac-equation-in-an-oriented-orthonormal-basis.html), for the naming of the oriented orthonormal basis, its four Hermitian units, its Gram matrix and the change of coordinates used in §*The Solution in the Oriented Orthonormal Basis*.

*Matrix Representations Conventions* for the chiral basis and $\alpha_k=\gamma_{0}\gamma_{k}$; *Algebra and Element Conventions* for the units; *Operator and Calculus Conventions* for the Heisenberg equation and the commutator identities used in §*The Commutator and the Operator Solution*.

*The Free Dirac Equation in Biquaternionic Form* for the chiral pair and the values $L$ and $R$; *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* for the bilinears $j_0$ and $j_3$ and for the plane-wave amplitudes.

*The Three Wave Numbers of a Particle*, §*The Zitterbewegung Amplitude*, for the amplitude $\frac{1}{4\pi\nu_m}$ and its identification with half the Compton scale; *The Electron in Biquaternionic Form*, §*Zitterbewegung: The Scale of the Mass, Not a Mark of a Sector*, for the statement that the trembling frequency is twice the rest-energy sector-rotation frequency and for the argument that the trembling is not an effect of the two sectors.

*A Boosted Spin-Half State* and *A Fermion at a Potential Step* for the other two one-parameter problems solved with the same two formalisms; *Worked Case: The Two Components, the Two Ideals and the Norm* for the corner coordinates of the two branches.
