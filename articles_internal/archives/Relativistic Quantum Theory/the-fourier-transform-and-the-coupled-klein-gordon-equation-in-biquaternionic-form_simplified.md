# __The Fourier Transform and the Coupled Klein–Gordon Equation in Biquaternionic Form (simplified)__

----> <a href="the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Where the connection is constant both coupled Klein–Gordon equations have a symbol, and the two symbols are central scalars differing by the real, first-order term $2c_t(c_t-2\pi\nu_t^{\prime})$ — $2.0522$ at the values used — while the corpus's own writing, not any measurement of reality, is what makes a symbol real: a symbol is real in a slot exactly when the connection's coefficient has the reality of that slot's gradient symbol, so the material writing ($c_t$ real, $c_{\imath}$ imaginary) is the one that is real everywhere.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\nabla_\Phi\mapsto2\pi i\tilde\Upsilon_\Phi$, $\Box_\Phi\mapsto-\langle\tilde\Upsilon_\Phi\rangle_\natural$, with $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the four-wave-number, $2\pi\nu_t^{\prime}=\omega$, and $\langle\tilde\Upsilon_\Phi\rangle_\natural=-2\pi\nu_t^{\prime\,2}+4\pi^{2}\nu_\Phi^{2}$; $\nu_m=m$ the mass wave number; $\sigma_\imath$ the free slot symbol, $\sigma_t=-2\pi\nu_t^{\prime}$ real and $\sigma_\imath=i\kappa_\imath$ imaginary; $c_\imath$ the connection's coefficient in slot $\imath$, with $c_t$ its temporal value; $ϙ$ the coupling; $\tilde F=i[D_\imath,D_\jmath]$ the field strength; $\operatorname{Sc}$ the scalar part, ${}^{\natural}$ the quaternion conjugation, $\bar c_{\imath}$ the complex conjugate; $E$ the energy.

## The Load-Bearing Ideas

### 1. The two symbols, and the one term that separates them

Because the connection's coefficients are central and the carrier is not involved, the symbol of either second-order operator is one complex number per wave number: (E2) reads $(2\pi\nu_t^{\prime}-c_t)^{2}-\lvert\vec\kappa\rvert^{2}-4\pi^{2}\nu_m^{2}$ and (E1) reads $(2\pi\nu_t^{\prime})^{2}-c_t^{2}-\lvert\vec\kappa\rvert^{2}-4\pi^{2}\nu_m^{2}$. The first is $\sum_\imath(\sigma_\imath+c_\imath)^{2}$, the square of the covariant derivative summed slot by slot; the second is $\sum_\imath(\sigma_\imath-\bar c_\imath)(\sigma_\imath+c_\imath)$. Their difference is $(2\pi\nu_t^{\prime}-c_t)^{2}-2\pi\nu_t^{\prime\,2}+c_t^{2}=2c_t(c_t-2\pi\nu_t^{\prime})$, which is real for every real $c_t$ — a real number, first order in the potential, equal to $2.0522$ at the values used below. In a spatial slot $c_\imath$ is imaginary, so $\bar c_\imath=-c_\imath$ and $(\sigma_\imath-\bar c_\imath)(\sigma_\imath+c_\imath)=(\sigma_\imath+c_\imath)^{2}$: the two readings coincide there, and everything below concerns the temporal slot.

### 2. The parity lemma

With $c_\imath$ constant, $(\sigma_\imath+c_\imath)^{2}\in\mathbb R$ exactly when $\operatorname{parity}(c_\imath)=\operatorname{parity}(\sigma_\imath)$, where parity means real or purely imaginary; the proof is the expansion, whose imaginary part is $2\operatorname{Re}(\sigma_{\imath})\operatorname{Im}(c_{\imath})+2\operatorname{Im}(\sigma_{\imath})\operatorname{Re}(c_{\imath})$. The temporal symbol is real and the three spatial symbols imaginary, so the condition is "$c_t$ real and $c_\imath$ imaginary" — the material writing — and the lemma needs no model and no transform, being an observation about the square of a complex number. On a grid of $256$ points with $2\pi\nu_t^{\prime}=\lvert\vec\kappa\rvert=3$ and coefficients of magnitude $0.31$:

| slot | coefficient | squared symbol | paired symbol |
| --- | --- | --- | --- |
| temporal | real, $-0.31$ | $10.956100+0.000000i$ | $8.903900+0.000000i$ |
| temporal | imaginary, $0.31i$ | $8.903900-1.860000i$ | $8.903900-1.860000i$ |
| spatial | imaginary, $0.31i$ | $-10.956100+0.000000i$ | $-10.956100+0.000000i$ |
| spatial | real, $-0.31$ | $-8.903900-1.860000i$ | $-9.096100+0.000000i$ |

The first row is the material writing and both symbols are real; the fourth row is the wrong parity in a spatial slot and the squared symbol is complex.

### 3. The fork is a class distinction, and its census

Over $500$ random draws per class, with the temporal and one spatial slot combined, the largest imaginary part of each symbol is: $8.1\times10^{-13}$ (both) for the material class; $34.78$ (squared) against $8.3\times10^{-13}$ (paired) for $c_t$ real with $c_\imath$ arbitrary complex; $19.69$ (both) for $c_t$ imaginary with $c_\imath$ imaginary; and $30.09$ against $17.04$ for both slots arbitrary complex. Two independently computed symbols, one of them a composition of two operators, agree on being real to eight parts in $10^{13}$ over five hundred draws. So the honest version of "one symbol is real always and the other only conditionally" is that the paired symbol survives an arbitrary spatial coefficient and the squared symbol does not. Since both are real in the corpus's writing, no measurement of reality and no criterion of self-adjointness can separate them; what separates them is a class distinction, and the action — not the census — says which operator the corpus's own functional produces.

### 4. The parent's three numbers, and the wrong-parity complex symbol

The parent's measurement is exact and its three numbers are one arithmetic identity: $-8.9837+0.31^{2}=-8.8876$, $-8.9837-0.31^{2}=-9.0798$, and $2\times3\times0.31=1.8600$, all holding to the printed digits; the free value carries a common offset of $0.0163$ that its letters do not print. The measured complex symbol $-8.8876+1.86i$ is reproduced exactly by a real coefficient $0.31$ in a spatial slot, since a real $c_{\imath}$ in a slot with $\sigma=i\kappa_{\imath}$ gives $-\kappa_{\imath}^{2}+c_{\imath}^{2}+2i\kappa_{\imath}c_{\imath}$ — the real part moving by $+c_{\imath}^{2}$ and the imaginary part appearing at first order — whereas in the corpus's writing a real spatial coefficient means a non-material connection. A reader who carries $-8.8876+1.86i$ away as "the symbol of a scalar potential" will look for a complex pole in a constant electric background and will not find one.

### 5. The two shells, and the fork as a power of the response

Setting each symbol to zero with $\vec A=0$ gives $(2\pi\nu_t^{\prime}-c_t)^{2}=\lvert\vec\kappa\rvert^{2}+4\pi^{2}\nu_m^{2}$ and $(2\pi\nu_t^{\prime})^{2}=\lvert\vec\kappa\rvert^{2}+4\pi^{2}\nu_m^{2}+c_t^{2}$, the parent's two shells. The first has roots $2\pi\nu_t^{\prime}=\pm\sqrt{\lvert\vec\kappa\rvert^{2}+4\pi^{2}\nu_m^{2}}+c_t$: at $2\pi\nu_m=0.7$, $\lvert\vec\kappa\rvert=3$ and $c_t=-0.310000$ they are $+2.770584$ and $-3.390584$ against the free $\pm3.080584$, the pair translating and its separation staying $6.161169$ — a common real displacement, hence a shift of the energy, $E\mapsto E+\frac{1}{2\pi}c_t$. The second has roots $\pm\sqrt{\lvert\vec\kappa\rvert^{2}+\nu_m^{2}+c_t^{2}}$, here $\pm3.096143$: no displacement, and a separation of $6.192286$ against the free $6.161169$ — a shift of the mass squared, $\nu_m^{2}\mapsto\nu_m^{2}+c_t^{2}$. At small $c_t$ the linear shell moves by $c_t$ and the quadratic shell by $c_t^{2}/2\nu_t^{\prime}$, a factor $2\nu_t^{\prime}/c_t$ that is twenty at the values above. Neither root pair has an imaginary part, so neither reading describes decay or growth: the fork is about the power of the response, linear against quadratic, not about the reality of a number.

### 6. The field strength, and the prohibition in symbol language

With $\tilde F=i[D_\imath,D_\jmath]$ the commutator has no derivative left: it is pointwise multiplication by a field strength, so a constant connection gives a symbol and the plane wave stays a plane wave, while a varying one makes the operator a convolution — no finite order, no ladder of discrete modes. The lemma decides whether a symbol is real; the ladder decides whether a symbol exists, and these are different questions. The parent's prohibition becomes a statement about which elements a scalar symbol can be: the covariant square of a central field splits into the scalar d'Alembertian plus the curvature term, whose symbol is a convolution with the transform of $\tilde F$, and a scalar symbol is one number per wave number — so a central field is forbidden wherever the field strength is nonzero, while for a constant one $\tilde F=0$ and E1 and E2 coincide as operators. Not claimed: no new solution, no new prediction, no new equation; and no symbol where the connection varies, since a symbol exists only at constant coefficients. The spatial slots carry no fork, because there $\bar c_\imath=-c_\imath$ and the two readings coincide identically.

## Five-Sentence Summary

1. Both coupled equations have a central-scalar symbol at constant connection, and the two differ by the real first-order term $2c_t(c_t-2\pi\nu_t^{\prime})$, which is $2.0522$ at the values used.
2. A symbol is real in a slot exactly when the connection's coefficient has that slot's parity, so the material writing is real everywhere and a real spatial coefficient is not.
3. The fork is a class distinction: the paired symbol survives an arbitrary spatial coefficient and the squared symbol does not, with the census showing $8.1\times10^{-13}$ against $19.69$ and $30.09$.
4. The parent's three numbers are one arithmetic identity, and its complex symbol $-8.8876+1.86i$ is a wrong-parity spatial coefficient, not a scalar potential's effect.
5. The two shells differ by a linear energy shift (separation kept at $6.161169$) against a quadratic mass-squared shift (separation $6.192286$), and the varying-connection case has no symbol at all.

## One-Sentence Version

At constant connection the two coupled Klein–Gordon operators have two central-scalar symbols differing by a real first-order term, and the corpus's material writing is exactly the parity choice that makes both real — which is a class statement about the writing, not a measurement and not a verdict about which operator the action produces.

## What This Simplification Omits

- The three-bench discussion of the field strength (constant, affine and varying connection) with its $4096$-point line test; the denial that the transform makes the two sectors dual; the limits-of-validity section; the open questions on which convention to drop and on which shell a physical scalar follows; the notation table and the further-reading list.

Kept: the claim; the symbol list; the two symbols with the $2.0522$ difference; the parity lemma with its four-row table; the $500$-draw census; the parent's three numbers and the $0.0163$ offset; the two shells with all roots and separations; and the prohibition with the not-claimed list.
