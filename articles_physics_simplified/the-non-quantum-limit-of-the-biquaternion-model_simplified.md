# __The Non-Quantum Limit of the Biquaternion Model (simplified)__

----> <a href="../articles_physics/the-non-quantum-limit-of-the-biquaternion-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The non-quantum limit cannot truncate an element of the algebra, because the algebra carries no action constant: it acts on solutions instead, cutting on the state's amplitude through the single dimensionless number $\epsilon=1/(2\pi\nu_\Phi L)$, and what it removes is a partition of the description, not a wave.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with sectors $\mathbb{B}_\Phi$ (material) and $\mathbb{B}_\Psi$ (informational); $\tilde V_\Phi=\gamma(i\,e_t+\vec v)$ the four-velocity; the wave-number biquaternion $\tilde\Upsilon_\Phi=i\nu_t'e_t+\vec\nu_\Phi$, with $\nu_m$ the mass wave number, $\vec\nu_\Phi$ the momentum wave number and $\nu_t'$ the temporal one, on shell $\nu_t'^{2}=\nu_\Phi^{2}+\nu_m^{2}$; $\gamma$ the Lorentz factor, $\beta=\lvert\vec v\rvert$; the polar form $\tilde\Xi=Ae^{i\theta_{\mathrm{pha}}}\xi$ with real amplitude $A$, spinor phase $\theta_{\mathrm{pha}}=2\pi S_{\tilde\Xi}$ and slow spinor $\xi$; $\epsilon=1/(2\pi\nu_\Phi L)$; $\digamma_{\mathrm{qnt}}$ the quantum potential; $L$ the amplitude's variation length, $\sigma$ a Gaussian width; $\rho=\lvert \digamma_{\mathrm{qnt}}\rvert/(E-V)$.

## The Load-Bearing Ideas

### 1. The algebra does not carry the constant

A dimension enters only where an element is identified with a quantity, so the action constant is not a symbol the algebra can act on; and a limit on it fails because its three appearances disagree: in the mass term, $\nu_m=m$ with $-\langle\tilde\Upsilon_\Phi\rangle_{\natural}=4\pi^{2}\nu_m^{2}$, a limit sends $\nu_m\to\infty$ and the mass term diverges; in the phase, $\theta_{\mathrm{pha}}=2\pi\,\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})$ is a pure number with nothing left to move; in the bracket, $[x,p]=i/(2\pi)$ vanishes and gives the Poisson bracket. The third is the classical result one wants and the first is its opposite, since $\Box_\Phi-4\pi^{2}\nu_m^{2}$ stiffens until propagation is suppressed: one knob cannot deliver both. At fixed wavelength it does not even leave the family: on shell $\nu_t'^{2}=\nu_\Phi^{2}+\nu_m^{2}$, so $2\pi\nu_\Phi/(2\pi\nu_m)=\sinh\theta_{\mathrm{rap}}$ and $2\pi\nu_t'/(2\pi\nu_m)=\gamma$, and sending $\varepsilon_{\mathrm{cls}}\to0$ at fixed $\nu_\Phi$ makes $\nu_m$ grow so that $\gamma\to1$, $\beta\to0$ — values at the electron mass of $\nu_m=1.049\times10^{-22}$, $\gamma=1.00005$, $\beta=1.000\times10^{-2}$, against $\nu_m=1.049\times10^{-20}$, $\gamma=1.000000005$, $\beta=1.000\times10^{-4}$ at one hundred electron masses — the rest frame, a member of the $\beta$ family and not a second limit.

### 2. The criterion: one internal and one external parameter

A limit needs a dimensionless parameter and the model has none of its own, since its scales are wave numbers and the only dimensionless combination is a product with a length the algebra does not contain; the three wave numbers form a right triangle whose single shape parameter is $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$ (with $\gamma=\cosh\theta_{\mathrm{rap}}$, $\beta=\tanh\theta_{\mathrm{rap}}$), and $\Omega/(2\pi\nu_m)=\gamma-1=\beta^{2}/2$ is not independent. For the electron at $\beta=0.01$ with $L=2.468\times10^{25}$ the candidates are $\beta=10^{-2}$ (the other limit), $\epsilon=1/(2\pi\nu_\Phi L)=3.86\times10^{-2}$ (the non-quantum limit), $1/(\nu_mL)=3.86\times10^{-4}$ (a change of theory, not a limit: it says the region is large against the mass length, a precondition of quantum mechanics, not its removal) and $\gamma-1=5.00\times10^{-5}$ (the other limit again). The mass is not the quantum either: setting $\nu_m=0$ gives $\nu_t'=\nu_\Phi$, the photon, with linear dispersion, exact interference, no particle scale and more wave-like behaviour than the massive case.

### 3. Limit and approximation are different operations

The limit is a passage, not a truncation: it acts on a family of solutions sharing one phase and one amplitude, and it is formal, because the algebra puts no topology on its solution space; the approximation is that passage stopped at a stated order, keeping terms to that order, dropping the rest, and stating the order kept and the region where the remainder stays small. The limit has no error, only a discarded term; the approximation has an error, and the error is a function of position. The limit is also not a truncation of everything at order zero: the continuity equation survives untouched because it never contained the action constant, and a reader who truncates both equations deletes the density and keeps the phase. The approximation needs a domain and the limit does not: the Gaussian ratio $\rho=\epsilon^{2}\lvert x^{2}/4\sigma^{2}-\frac12\rvert$ reaches one at $x\simeq2\sigma/\epsilon$ for every $\epsilon$, so the truncated equation holds on a region and never on the whole solution. And the two are not interchangeable in a sentence: "in the non-quantum limit the phase obeys Hamilton–Jacobi" is a statement about equations, "to second order the phase obeys Hamilton–Jacobi with the quantum potential" a statement about a solution.

### 4. The orders, and the rule read off the phase

Three terms and the criterion sizes them: $\vec\nabla_\Phi S_{\tilde\Xi}$ of size $1$, kept by the limit and every order above it; $(1/2\pi)\vec\nabla_\Phi\ln A$ of size $\epsilon$, the first correction to the momentum; and $(1/4\pi^{2})\Delta_\Phi A/A$ of size $\epsilon^{2}$, kept by the exact rewriting and dropped by the limit. Order zero is the eikonal and order two is the return of the quantum; the pair of the exact rewriting and the limit is Madelung's, and the first order between them corrects the momentum. The rule: writing $\tilde p\tilde\Xi=(\vec\nabla_\Phi S_{\tilde\Xi}-i\frac{1}{2\pi}\vec\nabla_\Phi\ln A)\tilde\Xi$, the two ratios are $\lvert\vec\nabla_\Phi\ln A\rvert/(2\pi\nu_\Phi)\sim\epsilon$ and $\lvert\Delta_\Phi A/A\rvert/(4\pi^{2}\nu_\Phi^{2})\sim\epsilon^{2}$, the second being the quantum potential over the kinetic energy. The route is the phase, and that is a choice: Ehrenfest's theorem stops being Newton's equations unless the packet is narrow, and the path integral needs a measure and a space of paths. The $\beta$ limit and this one differ at every point — the object limited ($\tilde V_\Phi$ against $\tilde\Xi$), the parts compared, the parameter (internal to the element against external to the algebra), the dropped pieces ($\frac38\beta^{4}$ temporal and $\frac12\beta^{2}$ vector against order $\epsilon^{2}$ in the amplitude) and the error (a number in closed form against an operator with changing sign).

### 5. The mass sits below the derivative

A first-order equation needs one step before the eikonal is read: for $i\sum_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}-\nu_m$ the principal symbol is $i\sum_{\imath}\pi_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and the mass is a lower-order term, so $\det(i\sum_{\imath}\pi_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-\nu_m)=(\pi^{2}-\nu_m^{2})^{2}$ against $\det(i\sum_{\imath}\pi_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})=(\pi^{2})^{2}$. The rule: read the eikonal from the principal symbol of the operator whose mass is not below the derivative — for a first-order equation that operator is the square, and squaring is what the chiral pair does; second-order equations need no such step. The rule is applied in the corpus before it is stated, in the Dirac limit taken on the square.

### 6. The classical equations, and the flow they deliver

From $i\frac{1}{2\pi}\partial_tΞ_{\mathrm{wfn}}=-\frac{1}{8\pi^{2}m}\Delta_\PhiΞ_{\mathrm{wfn}}+VΞ_{\mathrm{wfn}}$, the amplitude-phase split gives two exact real equations, $\partial_tS_{\tilde\Xi}+\frac{\lvert\vec\nabla_\Phi S_{\tilde\Xi}\rvert^{2}}{2m}+V-\frac{1}{8\pi^{2}m}\frac{\Delta_\Phi A}{A}=0$ and $\partial_tA^{2}+\vec\nabla_\Phi\cdot(A^{2}\vec\nabla_\Phi S_{\tilde\Xi}/m)=0$. Dropping the quantum potential term gives Hamilton–Jacobi with the continuity equation untouched, and with $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ and $\vec v=\vec p/m$ the gradient gives $\partial_t\vec p+(\vec v\cdot\vec\nabla_\Phi)\vec p=-\vec\nabla_\Phi V$, hence $d\vec r/dt=\vec p/m$, $d\vec p/dt=-\vec\nabla_\Phi V$ and $m\,d^{2}\vec r/dt^{2}=-\vec\nabla_\Phi V$. The force is the gradient of the same $V$, and the energy is not a parameter of the limit but $E=-\partial_tS_{\tilde\Xi}$ read off the phase. Two qualifications: the continuity equation was never approximated, so the limit delivers a flow and its density rather than one trajectory, a trajectory being one characteristic of that flow; and the derivation is for the scalar problem, while the criterion does not depend on that choice.

### 7. The error is an operator, and the limit is not uniform

For a Gaussian waist $A=\exp(-x^{2}/4\sigma^{2})$ with $\epsilon=1/(2\pi\nu_\Phi\sigma)$, $\rho(x)=\epsilon^{2}\lvert x^{2}/4\sigma^{2}-\frac12\rvert$ takes the values $\rho/\epsilon^{2}=0.500,0.250,0,\allowbreak0.500,1.750$ at $\lvert x\rvert/\sigma=0,1,\sqrt2,2,3$ — vanishing at $\sqrt2\sigma$ and growing as $x^{2}$ beyond, so for any $\epsilon$ it reaches one at $x\simeq2\sigma/\epsilon$ and no value of the parameter makes the expansion uniform. The limit also does not commute with superposition: two plane waves of wave numbers $\nu_\Phi$ and $\nu_\Phi+\delta k$ are each semiclassical exactly, but their sum has envelope wave number $\delta k$, so $\lim(\tilde\Xi_1+\tilde\Xi_2)\ne\lim\tilde\Xi_1+\lim\tilde\Xi_2$, the difference being the interference term. Read against the divide-as-a-count, that is the sharp statement: the second partition is removed for one ray and restored by the sum, so the removal belongs to the propagation and not to the description. The limit does not act on the algebra either: no contraction is taken and no basis preferred.

### 8. Where the limit exists

Four strata, with the free Proca field the one that refuses: the limit needs a phase to differentiate and an amplitude to transport, and a real field whose word is a scale and a boost has neither, so no substitution produces $S$ and $A$. The refusal is structural, not a gap in a derivation: the free Proca word has no phase slot, so the criterion has nothing to size and no order can be collected; coupled to a connection the phase comes from the connection and the limit exists. Schrödinger, Klein–Gordon and Dirac all admit the limit, the Dirac one on the square.

| $L$ | $\epsilon$ | $1/(\nu_mL)$ | The limit |
| --- | --- | --- | --- |
| $2.468\times10^{22}$ | $38.61$ | $0.386$ | fails |
| $2.468\times10^{25}$ | $3.861\times10^{-2}$ | $3.862\times10^{-4}$ | holds to $7.5\times10^{-4}$ |
| $2.468\times10^{28}$ | $3.861\times10^{-5}$ | $3.862\times10^{-7}$ | holds to $7.5\times10^{-10}$ |

The electron at $\beta=0.01$: $2\pi\nu_m=1.049\times10^{-22}$, $1/(2\pi\nu_m)=9.532\times10^{21}$, $\lambda_m=5.989\times10^{22}$; the Gaussian ratio agrees with a fourth-order difference of $\frac{1}{\nu_\Phi^{2}}\lvert\Delta_\Phi A/A\rvert$ at one hundred values of $x/\sigma$ to $1.4\times10^{-6}$, the sign change included. And the macroscopic end is true and empty: for the Earth in its orbit over $L=3.692\times10^{45}$ the parameter is $4.0\times10^{-75}$, and one radian of phase reaches the Planck length at momentum $1$.

## What the Limit Does Not Do

It does not act on the algebra: no contraction is taken and no basis preferred, and it does not land in the centre, which the corpus names as the canonical classical sector. It does not commute with superposition. It removes a partition and not a wave: wave phenomena are not the criterion. It does not remove the quantum from the theory at fixed mass, since a limit at fixed mass deepens the mass term instead.

## Five-Sentence Summary

1. The algebra carries no action constant, and its three appearances disagree, so the quantum cannot be cut from an element.
2. The limit therefore acts on solutions, cutting on $\epsilon=1/(2\pi\nu_\Phi L)$, the only dimensionless parameter that is not the $\beta$ family's.
3. Limit and approximation differ: the limit discards a term, the approximation states an order and a region with a positional error.
4. The orders are the eikonal, the momentum correction and the quantum potential, and the limit keeps the first and drops the third.
5. The error is an operator that reaches one at $x\simeq2\sigma/\epsilon$, so the expansion is never uniform, and the limit does not commute with superposition.

## One-Sentence Version

Because the algebra holds no quantum constant, the non-quantum limit cuts on the amplitude's slowness $\epsilon=1/(2\pi\nu_\Phi L)$, giving Hamilton–Jacobi with an untouched continuity equation and an error that is a position-dependent operator.

## What This Simplification Omits

- The full derivation of the two real equations from the Schrödinger form; the notation table and further reading; the summary's recap of companion attributions.

Kept: the claim; the symbol list; the three-row disagreement over the action constant with the fixed-wavelength collapse and its numbers; the criterion and all four candidate parameters; limit-versus-approximation; the three orders and the $\beta$-limit contrast; the mass-below-derivative rule with both determinants; the classical equations and the flow; the Gaussian ratio with all five values and the non-uniformity; the non-commutation with superposition; the sector table; the three-row validity table, the check tolerance and the Earth figure.
