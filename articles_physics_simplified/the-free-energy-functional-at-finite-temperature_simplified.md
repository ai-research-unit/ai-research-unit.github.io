# __The Free-Energy Functional at Finite Temperature (simplified)__

----> <a href="../articles_physics/the-free-energy-functional-at-finite-temperature.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The object the corpus's chain from the fluid's equations to its thermodynamics has been assuming and never writing is the free-energy functional $\Gamma_\beta[\varrho]$ — the Legendre transform of $\log Z$ (the logarithm of the partition function) at inverse temperature $\beta$ — whose stationarity is the fluid's field equation at temperature and whose value is its thermodynamic potential, $\Omega_\beta=-p_{\mathrm{th}}V_0=\Gamma_\beta[\varrho_*]$ ($p_{\mathrm{th}}$ the thermal pressure, $V_0$ the volume, $\varrho_*$ the stationary amplitude): the finite-temperature face of the action, one Legendre transform later.

## The Load-Bearing Ideas

### 1. The construction: generating functional, logarithm, Legendre transform

With a source $J$ coupled to the field $\tilde\Xi$,

$$
Z_\beta[J]=\int_{\text{periodic}}\mathcal{D}\tilde\Xi\;\exp\Bigl(-S_E[\tilde\Xi]+\int d^{4}r\;J\,\tilde\Xi\Bigr),\qquad W_\beta[J]=\log Z_\beta[J],
$$

the integral over fields periodic on the thermal circle of circumference $\beta$, so that $W_\beta$ is the free energy in the presence of the source and its derivatives are the connected correlators ($S_E$ the Euclidean action). Then

$$
\Gamma_\beta[\varrho]:=W_\beta[J]-\int d^{4}r\;J\,\varrho,\qquad \varrho:=\frac{\delta W_\beta}{\delta J},
$$

with $\varrho$ the amplitude whose square is the proper density, $\varrho^{2}=\rho_{\mathrm{num}}$. $\Gamma_\beta$ is the effective action at temperature $\beta$, and its two properties are the whole content:

$$
\frac{\delta\Gamma_\beta}{\delta\varrho}\Big|_{\varrho=\varrho_*}=0\ \Longleftrightarrow\ \text{the field equation at }\beta,\qquad \Omega_\beta:=-p_{\mathrm{th}}V_0=\Gamma_\beta[\varrho_*].
$$

Stationarity and value, one object: the physical configuration is a stationary point; the thermodynamic potential is the value there. The first is the equation of state as a variational principle, the second is the pressure.

Why the Legendre transform and not the action: the action's stationarity gives the equation of motion but not the pressure, because the action is not the potential whose derivatives are the response functions; the Legendre transform converts a functional of the configuration into one whose *value* is a thermodynamic potential — which is why the closure needs $\Gamma$ and not $S$. The source read as the fluid's own variables: $J$ is conjugate to the amplitude and plays the role of an external potential; $J=0$ after the transform is a closed fluid, $J\neq0$ a fluid in an external field, and the grand-canonical version replaces $J$ by a chemical potential.

### 2. What it reproduces: one function's calculus

The field equation is the stationarity condition — the same equation the classical variation gives, with thermal corrections summed into its coefficients; at one loop the correction is the thermal mass, and the gap equation says the mass the field sees is its own.

The response functions are its derivatives:

$$
p_{\mathrm{th}}=-\frac{\Omega_\beta}{V_0},\qquad s_{\mathrm{ent}}=-\frac{\partial\Omega_\beta}{\partial T},\qquad n_{\mathrm{num}}=-\frac{\partial\Omega_\beta}{\partial\mu_{\mathrm{chm}}},\qquad w_{\mathrm{fl}}=\Omega_\beta+Ts_{\mathrm{ent}}+\mu_{\mathrm{chm}}n_{\mathrm{num}},
$$

with $s_{\mathrm{ent}}$ the entropy density, $n_{\mathrm{num}}$ the number density, $\mu_{\mathrm{chm}}$ the chemical potential and $w_{\mathrm{fl}}$ the enthalpy density. The four displays are one function's derivatives, which makes Euler's relation an identity rather than a constraint — the last line is the first three substituted into the Legendre structure, and it is Euler's relation because a homogeneous function's derivatives reconstruct it. Gibbs–Duhem is the statement that the derivatives are not independent: differentiating Euler's relation and using the first law gives $dp_{\mathrm{th}}=s_{\mathrm{ent}}dT+n_{\mathrm{num}}d\mu_{\mathrm{chm}}$; in the functional's language this is trivial, being the chain rule for $-\Omega/V_0$ in the variables $(T,\mu)$. The Maxwell relations are the symmetry of second derivatives, $\partial^{2}\Omega/\partial T\partial\mu=\partial^{2}\Omega/\partial\mu\partial T$ giving $\partial s_{\mathrm{ent}}/\partial\mu=\partial n_{\mathrm{num}}/\partial T$; a pressure written as a formula with no $\Omega$ behind it satisfies Euler and Gibbs–Duhem by construction and violates a Maxwell relation somewhere — the violation is the signature of a fit, invisible in the two identities alone.

### 3. The three tests of the local thermal state are three properties of one object

| test of the local state | what it asks | what it is in $\Gamma_\beta$ | when it fails |
| --- | --- | --- | --- |
| determinacy | the pressure at an event is a function of that event's data | $\Gamma_\beta$ is local to a stated derivative order | the derivative expansion is truncated; the next order is a gradient correction |
| consistency | the local fields satisfy Euler and Gibbs–Duhem | the response functions are $\Gamma_\beta$'s derivatives | the thermal and quantum parts are mixed in one symbol |
| integrability | one potential generates the response functions | $\Gamma_\beta$ is one functional | the pressure is fitted, and a Maxwell relation fails |

Determinacy is the interesting row, and the corpus already knows its answer. $\Gamma_\beta$ is nonlocal in general — the Legendre transform of a nonlocal $W_\beta$ — so a strictly local equation of state cannot come from it. What is local is its derivative expansion, whose first two orders are the corpus's own split: the zeroth order is $p_{\mathrm{th}}$, the second is $p_{\mathrm{qnt}}$ (the quantum pressure), and the statement that the effective pressure is local to order $\frac{h^{2}}{4\pi^{2}}$ is the statement that the expansion is truncated there. The split is a truncation, and this is where that becomes visible.

Consistency's failure mode is a labelling failure: $p_{\mathrm{qnt}}$ does not satisfy Euler and Gibbs–Duhem, and must not be made to — it is a gradient correction and its "entropy" would be spurious. The functional makes the reason structural: the gradient orders are not homogeneous in the extensive data at fixed $\beta$, so Euler's theorem does not apply to them. Integrability's failure mode is the ledger's: every entry marked assumed is an entry where the functional is unknown or truncated.

### 4. The one-loop form places the quantum part

Splitting the field into background and fluctuation and integrating the fluctuation,

$$
\Gamma_\beta[\varrho]=S_E[\varrho]+\tfrac12\,\mathrm{STr}\log\Bigl(\frac{\delta^{2}S_E}{\delta\tilde\Xi\,\delta\tilde\Xi^{*}}\Bigr)\Big|_{\tilde\Xi=\varrho}+\cdots,
$$

with $\mathrm{STr}$ the rung's own (supertrace) reading; the effective potential for uniform $\varrho$ is $V_{\mathrm{eff}}(\varrho)=V_0(\varrho)+\tfrac12\mathrm{STr}\log(\hat K(\varrho))$, $\hat K$ the fluctuation operator, its finite-temperature part the thermal sum over Matsubara frequencies. Three readings of one display: *the minimum is the state* — $\partial V_{\mathrm{eff}}/\partial\varrho=0$ at $\varrho_*$ is the gap equation and $-V_{\mathrm{eff}}(\varrho_*)=p_{\mathrm{th}}$, the sign the same one that makes $F=-pV$ at vanishing chemical potential; *the curvature is the mass* — $\partial^{2}V_{\mathrm{eff}}/\partial\varrho^{2}$ at the minimum is the thermal mass the fluid's linear response sees; *the difference is the quantum pressure* — $V_{\mathrm{eff}}-V_0$ is the sum of gradient and vacuum corrections, so $p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}}$ is the split of $V_{\mathrm{eff}}$ into its thermal and zero-temperature-plus-gradient parts.

Why one loop is the right level here: every functional integral the corpus writes is one-loop or Gaussian, the determinant is its one-loop coefficient, the trace is the corpus's own scalar part at $2\times2$ — so the functional is not a new formalism but the assembly of three objects the corpus already has, and the assembly is what the closure was missing.

### 5. Two faces of one $Z$: the circle and the closed time path

The functional above is built on the thermal circle, so it is the imaginary-time face: it gives the equilibrium potential and nothing about real-time response. The real-time face is built on the closed time path, with the field doubled. The two are analytic continuations of one another. What each can do: the imaginary-time face gives $p$, $s$, $n$, $w$ and the Maxwell relations — the whole equilibrium thermodynamics, exactly; the real-time face gives the response functions at finite frequency and the dissipation, which the imaginary-time face cannot. A reader who wants the equation of state wants the first; one who wants transport coefficients wants the second — and the fluid's closure needs only the first, its subject being the state and its functionals, not the departures. The continuation: the Matsubara sum becomes an integral over real frequencies by contour deformation, the crossed poles being the thermal excitations; that is where the $i\epsilon$ of the real-time propagator comes from, and why the two faces are two readings of one object rather than two theories.

## What the Article Does Not Claim

- It does not give the transport coefficients: those need the doubled functional and a gradient expansion of it.
- It does not give the exact nonlocal functional in closed form: it gives the construction and the one-loop term, and the exact $\Gamma_\beta$ is a sum to all orders that the corpus truncates, as every treatment does.
- It does not resolve a first-order transition: $\Gamma_\beta$ is convex, so such a transition makes it non-analytic and its minimum jump — the two phases' minima cross and the equation of state between is a mixture; the Maxwell construction is the convex hull of the functional, and the mechanism is stated, the construction not carried out.
- It does not fix the renormalisation: the one-loop term is divergent and needs the same subtraction the zero-temperature articles perform, the finite-temperature part being finite because the thermal sum's ultraviolet behaviour is the zero-temperature one — which is why the thermal pressure can be quoted without a counterterm and the vacuum energy cannot.
- It does not write the matrix rung's effective potential: the functional is column-general but the trace is not, and the scalar column is what is worked.

## Five-Sentence Summary

1. The free-energy functional is the Legendre transform of $\log Z$ at inverse temperature, its stationarity giving the field equation at temperature and its value the thermodynamic potential $\Omega_\beta=-p_{\mathrm{th}}V_0$.
2. Its derivatives are the response functions $p_{\mathrm{th}}$, $s_{\mathrm{ent}}$, $n_{\mathrm{num}}$ and $w_{\mathrm{fl}}$, so Euler's relation is an identity, Gibbs–Duhem is the chain rule, and the Maxwell relations are the symmetry of second derivatives.
3. The three tests of the local thermal state are its determinacy (a derivative expansion truncated at order $\frac{h^{2}}{4\pi^{2}}$), its consistency (the response functions are its derivatives) and its integrability (it is one functional).
4. The one-loop form splits $p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}}$ into the zeroth and second orders of one expansion, so that split is a truncation, with the minimum the state, the curvature the mass and the difference the quantum pressure.
5. It gives the imaginary-time face of the equilibrium thermodynamics exactly, the real-time face being the analytic continuation built on the closed time path, while transport, the exact functional, first-order transitions and renormalisation lie outside it.

## One-Sentence Version

The free-energy functional — the Legendre transform of $\log Z$ at inverse temperature — is the variational principle the fluid-to-thermodynamics closure was missing, generating the field equation, the pressure and every response function as its stationarity, its value and its derivatives.

## What This Simplification Omits

- The introduction's framing of the corpus's chain and its list of parent articles, the discussion of why the metric is column-general while the trace is not, the zero-temperature one-loop derivation, and the summary, notation table and further reading.

Kept: the construction with the periodicity, the source and the Legendre transform; both boxed properties; the four response functions with Euler, Gibbs–Duhem and Maxwell; the three-test table with its failure modes and the $\frac{h^{2}}{4\pi^{2}}$ order; the one-loop display and its three readings; the two faces with the $i\epsilon$ origin; and all five "does not give" qualifications.
