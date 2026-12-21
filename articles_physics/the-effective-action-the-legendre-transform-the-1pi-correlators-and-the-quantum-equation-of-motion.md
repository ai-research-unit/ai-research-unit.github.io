# __The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion__

----> <a href="../articles_physics_simplified/the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The generating functional $Z[\tilde J_{\Phi}]$ — [its article](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html) is the section's earlier entry, and this one takes it as given — is a bookkeeping device: its functional derivatives with respect to the source $\tilde J_{\Phi}$ produce the correlation functions. Two derived objects carry almost all of the quantum content of a field theory. The first is its logarithm,
$$
W[\tilde J_{\Phi}] = \log Z[\tilde J_{\Phi}],
$$
the **connected generating functional**, whose derivatives give the connected correlation functions. The second is its Legendre transform,
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \sup_{\tilde J,\Phi}\Big(\langle \tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle - W[\tilde J_{\Phi}]\Big),
\qquad
\tilde{Ξ}_{\mathrm{cl}} = \frac{\delta W}{\delta \tilde J}_{\Phi},
$$
the **effective action**, whose derivatives give the one-particle-irreducible (1PI) correlation functions, and whose expansion in powers of $\frac{1}{2\pi}$ is the loop expansion. This article asks what the biquaternion algebra $\mathbb{B}$ contributes to that pair of objects.

The answer is a factorization statement and a convexity statement, both inherited from the plain form, and both sharpened by the sector split.

- **Established, and recomputed below.** For a free theory with central kinetic operator $W_{\mathrm{kinetic}}$ the connected and effective functionals are the quadratic forms
$$
\boxed{\;W[\tilde J_{\Phi}] = \tfrac12\big\langle \tilde J_{\Phi},W_{\mathrm{kinetic}}{}^{-1}\tilde J_{\Phi}\big\rangle ,
\qquad
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \tfrac12\big\langle \tilde{Ξ}_{\mathrm{cl}},W_{\mathrm{kinetic}}\tilde{Ξ}_{\mathrm{cl}}\big\rangle\;},
$$
built from the real bilinear form $\langle \tilde{Q},\tilde{Q}_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Q}^{*}\tilde{Q}_1)$ that [the generating-functional article](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html) fixes, with the inverse-Hessian relation $\Gamma^{(2)}W^{(2)}=I$ and the Legendre identity $W[\tilde J_{\Phi}]+\Gamma[\tilde{Ξ}_{\mathrm{cl}}]=\langle \tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$ at $\tilde{Ξ}_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$. These were checked in finite dimension with explicit matrices.
- **Established (algebra).** Because the source $\tilde J_{\Phi}$, the classical field $\tilde{Ξ}_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$, and the fluctuations all live in the same module, the effective action is a functional **on the module**, and its convexity is convexity with respect to the real form of the algebra — the positive-definite Hilbert–Schmidt form; the sector signs belong to the biquaternion norm, not to this form. For a central kinetic operator the effective action **factorizes** over the sectors,
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \Gamma_-[\tilde{Ξ}_{\mathrm{cl},-}]+\Gamma_+[\tilde{Ξ}_{\mathrm{cl},+}] ,
$$
since the Legendre transform of a sum of independent functionals is the sum of the Legendre transforms.
- **The one-loop term.** The first quantum correction to the effective action is the functional determinant,
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = S[\tilde{Ξ}_{\mathrm{cl}}] +\frac{1}{4\pi}\,\mathrm{Tr}\log  S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] + O(\frac{1}{4\pi^{2}}),
$$
where $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ is the second variation of the action about the classical field. In the biquaternion framework $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ is an operator on the module, and the trace is taken in the scalar pairing; the determinant is the subject of *The Functional Determinant in Biquaternionic Form*.
- **The vacuum condition.** The classical field that extremizes $\Gamma$ is the theory's vacuum expectation value, and in the framework the tree-level vacuum is a **minimal idempotent** of $\mathbb{B}_{\Psi}$, selected by the sign of the quadratic term, as *The Biquaternion Vacuum as a Minimal Idempotent* establishes. The effective-action version of that statement is that the vacuum minimizes the effective potential on the manifold of normalizable states.

The article proceeds as follows. The next section defines the connected functional and its derivatives. A section defines the classical field and the Legendre transform, with the convexity in the real form. A section gives the effective action and the loop expansion, and a section the sector factorization. A section treats the effective potential and its relation to the vacuum, and a section the one-loop term and the determinant. A section compares the transform with the mechanical passage from a Lagrangian to a Hamiltonian. A section separates what is established from what is interpretation, and the article closes with open questions.

## The Connected Generating Functional

Write the functional integral with a source as in [the generating-functional article](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html),
$$
Z[\tilde J_{\Phi}] = \int\mathcal{D}\tilde{Ξ}\; \exp(\,i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}),\qquad \theta_{\mathrm{act}}:=2\pi \mathrm{Re}\,S[\tilde{Ξ}],\quad \theta_{\mathrm{src}}:=2\pi \langle\tilde J_{\Phi},\tilde{Ξ}\rangle,
$$
with $\tilde J_{\Phi}$ valued in the module and the pairing as above. The exponent holds two real angles, not one: $\theta_{\mathrm{act}}$ is the action over $\frac{1}{2\pi}$ and $\theta_{\mathrm{src}}$ is the source pairing over $\frac{1}{2\pi}$. Each is dimensionless because an action and a bilinear form are divided by the same $\frac{1}{2\pi}$, and each is real because the action and the form are real.
$$
W[\tilde J_{\Phi}] = -i\,\frac{1}{2\pi}\log  Z[\tilde J_{\Phi}].
$$

**Two signs, one content.** The display is the Minkowski sign. The transform, the identities and the finite-dimensional check below are written in the Euclidean sign, so the dictionary is fixed here once. In the Euclidean sign the exponent is $-\theta_{\mathrm{act}}+\theta_{\mathrm{src}}$ and
$$
Z_E[\tilde J_{\Phi}] = \int\mathcal{D}\tilde{Ξ}\;\exp(-\theta_{\mathrm{act}}+\theta_{\mathrm{src}}),\qquad W_E = \frac{1}{2\pi}\log Z_E ,
$$
so that $\tilde{Ξ}_{\mathrm{cl}}=\delta W_E/\delta\tilde J_{\Phi}$ and $\Gamma=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle-W_E$, with $W_E+\Gamma=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$. In the Minkowski sign the last two relations read $\Gamma=W-\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$ and $W-\Gamma=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$. Each sign gives $\Gamma_{\mathrm{tree}}=S$, with $S$ the action of that sign, and that is the statement the loop expansion rests on.

**Derivatives give correlators.** The *n*-point connected correlation functions are the functional derivatives
$$
\big\langle \tilde{Ξ}(x_1)\cdots\tilde{Ξ}(x_n)\big\rangle_{\!c}
= \frac{\delta^n W}{\delta\tilde J_{\Phi}(x_1)\cdots\delta\tilde J_{\Phi}(x_n)}\Big|_{\tilde J_{\Phi}=0} ,
$$
and the full correlators are the derivatives of $Z$ itself. The formalism is the standard one; the biquaternion content is that the source is a module-valued function and the derivative is taken with respect to that function, so the correlation functions take values in tensor powers of the module.

**The free case.** For the Gaussian integral of *The Functional Integral in Biquaternionic Form* the connected functional is exact:
$$
W[\tilde J_{\Phi}] = \tfrac12\big\langle \tilde J_{\Phi},W_{\mathrm{kinetic}}{}^{-1}\tilde J_{\Phi}\big\rangle ,
\qquad\text{equivalently}\qquad
W[\tilde J_{\Phi}] = \tfrac12\int d^4k\,\frac{\langle\tilde J_{\Phi}(-k),\tilde J_{\Phi}(k)\rangle}{\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+4\pi^{2}\nu_m^{2}},
$$
using the wave biquaternion $\tilde Q_{\Phi}=iE e_t+\vec p$, read in wave-number units, and $N(\tilde Q_{\Phi})=\tilde Q_{\Phi}\tilde Q_{\Phi}^{\natural}$. The kernel displayed is that of the kinetic operator $-\Box_\Phi+4\pi^{2}\nu_m^{2}$, whose symbol is the central mass-shell operator $\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+4\pi^{2}\nu_m^{2}$; the action's operator is $W_{\mathrm{kinetic}}=\Box_\Phi-4\pi^{2}\nu_m^{2}$, whose symbol is $-\mathcal{M}$, so the kernel of $W_{\mathrm{kinetic}}{}^{-1}$ is its negative, $-1/\mathcal{M}$. Recording this once fixes the relative sign of the source kernel and of the classical field below. Its second derivative is the propagator $D_F$, the object of *The Feynman Propagator in Biquaternionic Form*; the framework's contribution is the central scalar kinetic operator $\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+4\pi^{2}\nu_m^{2}$, as before. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

**A remark on the trace.** The derivative $\delta W/\delta\tilde J_{\Phi}$ is defined through the pairing, and because the pairing is a real bilinear form on the module, it takes a module-valued source to a module-valued classical field. No privileged matrix basis is needed; the derivative is the module's own gradient. This will matter in the next section, where the Legendre transform is taken on the module and not on a coordinate vector space.

## The Classical Field and the Legendre Transform

The **classical field** is the source-derivative of the connected functional,
$$
\tilde{Ξ}_{\mathrm{cl}}(x) = \frac{\delta W}{\delta\tilde J_{\Phi}(x)} ,
$$
a module-valued function. It is the one-point function in the presence of the source, $\tilde{Ξ}_{\mathrm{cl}}=\langle\tilde{Ξ}\rangle_{\tilde J,\Phi}$.

**The effective action** is the Legendre transform
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \Big\langle \tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\Big\rangle - W[\tilde J_{\Phi}]\Big|_{\tilde J_{\Phi}=\tilde J_{\Phi}[\tilde{Ξ}_{\mathrm{cl}}]} ,
\qquad
\frac{\delta\Gamma}{\delta\tilde{Ξ}_{\mathrm{cl}}} = \tilde J_{\Phi} .
$$

**The quantum equation of motion.** Setting the source to zero leaves $\delta\Gamma/\delta\tilde{Ξ}_{\mathrm{cl}}=0$, and its solutions are the configurations the theory actually sits at: the classical equation of motion corrected by every loop the effective action contains. The expansion of $\Gamma$ in powers of $\frac{1}{2\pi}$ makes the statement a series — the tree equation first, then the one-loop correction from the determinant — and it is the third object the title names, beside the Legendre transform and the 1PI correlators, which are the same variation's two other readings.
The two functionals $\Gamma$ and $W$ differ by the product of the conjugate variables, and the map $\tilde J_{\Phi}\leftrightarrow\tilde{Ξ}_{\mathrm{cl}}$ is inverted by the second relation. The Legendre transform is defined by a supremum over $\tilde J_{\Phi}$, and it is finite exactly when $W$ is convex.

**Convexity is convexity in the real form.** In this framework the appropriate notion of convexity is with respect to the real bilinear form $\langle\cdot,\cdot\rangle$: a functional $F[\tilde{Ξ}_{\mathrm{cl}}]$ is convex if, on the module,
$$
F[\digamma_{\mathrm{mix}}\tilde{Ξ}_{\mathrm{cl},1}+(1-\digamma_{\mathrm{mix}})\tilde{Ξ}_{\mathrm{cl},2}] \le \digamma_{\mathrm{mix}} F[\tilde{Ξ}_{\mathrm{cl},1}]+(1-\digamma_{\mathrm{mix}})F[\tilde{Ξ}_{\mathrm{cl},2}],
\qquad \digamma_{\mathrm{mix}}\in[0,1],
$$
with the comparison of the two module elements understood through the positive-definite form. Because the form is positive definite and the sectors are orthogonal, the convexity is ordinary convexity on the module, and the Legendre transform factorizes over the sectors accordingly, as the next-but-one section shows. This is where the sector split, through its orthogonality, enters the effective-action formalism.

**The inverse-Hessian relation.** The second derivatives satisfy
$$
\Gamma^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]\;W^{(2)}[\tilde J_{\Phi}]\Big|_{Ξ_{\mathrm{cl}}=\delta W/\delta\tilde J,\Phi} = I ,
$$
the module identity, and the Legendre identity
$$
W[\tilde J_{\Phi}]+\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \langle \tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle
\qquad\text{at}\qquad
\tilde{Ξ}_{\mathrm{cl}}=\frac{\delta W}{\delta\tilde J}_{\Phi}
$$
holds exactly. These are the two standard identities of the Legendre transform; they are recorded here because they are what the finite-dimensional verification checks.

**Finite-dimensional verification.** With a Hermitian positive-definite
$$
W_{\mathrm{kinetic}} \to K = \begin{pmatrix} 2 & 0.3 & 0 \\ 0.3 & 1.4 & 0.2 \\ 0 & 0.2 & 1.1 \end{pmatrix},
$$
and source $J=(0.5,-0.4,0.9)$ — $A_{\mathrm{cph}}$ is the matrix of the quadratic form in this real basis, so $A_{\mathrm{cph}}=K$ here — the classical field is $\xi=A_{\mathrm{cph}}^{-1}J=(0.322647,-0.484316,0.906239)$, and
$$
W[J]=\tfrac12 J^T A_{\mathrm{cph}}^{-1}J = 0.58533264 = \tfrac12\xi^T K\xi = \Gamma[\xi],
\qquad
W+\Gamma = 1.17066529 = J^T\xi ,
$$
with $K\cdot A_{\mathrm{cph}}^{-1}=I$ to machine precision. The quadratic case has $W=\Gamma$ and $W+\Gamma=\langle J,\xi\rangle$, exactly as the identities require. The convexity is the positivity of $K$, whose leading principal minors are all positive.

## The Effective Action and the Loop Expansion

The effective action is the generating functional of the 1PI correlation functions,
$$
\Gamma^{(n)}[\tilde{Ξ}_{\mathrm{cl}}=0] = \big\langle \tilde{Ξ}\cdots\tilde{Ξ}\big\rangle_{\!1\text{PI}} ,
$$
and it has a loop expansion in powers of $\frac{1}{2\pi}$,
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = S[\tilde{Ξ}_{\mathrm{cl}}] +\frac{1}{2\pi}\,\Gamma_{1}[\tilde{Ξ}_{\mathrm{cl}}] +\frac{1}{4\pi^{2}}\,\Gamma_{2}[\tilde{Ξ}_{\mathrm{cl}}] + \cdots .
$$
The tree term is the classical action. The one-loop term is the functional determinant of the second variation,
$$
\boxed{\;\Gamma_1[\tilde{Ξ}_{\mathrm{cl}}] = \frac12\,\mathrm{Tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]\;},
$$
evaluated on the module, with $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ the operator of the quadratic fluctuations about the classical field. In the biquaternion framework $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ is an operator on the module and the trace is taken in the scalar pairing of the algebra, so the one-loop effective action is the logarithm of a determinant of $\mathbb{B}$-module operators. This is the object that the next article computes.

**Standard, and transcribed.** The loop expansion, the identification of $\Gamma$ as the 1PI generator, and the form of $\Gamma_1$ are standard field theory (Weinberg, Peskin–Schroeder, Zinn-Justin) and are not rebuilt here. The biquaternion content is the module on which $S^{(2)}$ acts and the plain form used to define its logarithm.

**A structural consequence.** Because $S^{(2)}$ is obtained by differentiating the central action, it is central whenever the classical field multiplies a central vertex; for a scalar biquaternion field with central mass the fluctuation operator is central, so it does not mix sectors and $\Gamma_1$ factorizes. For a fermionic field the mass term is a right multiplication and $S^{(2)}$ is not central; $\Gamma_1$ then does mix the chiralities, and this is where the anomaly and index structure of articles 11 and 12 enters.

## Sector Factorization of the Effective Action

The sector factorization of the functional integral implies the same factorization of the effective action, and the implication is a property of the Legendre transform rather than a new computation.

Suppose the classical field splits as $\tilde{Ξ}_{\mathrm{cl}}=\tilde{Ξ}_{\mathrm{cl},-}+\tilde{Ξ}_{\mathrm{cl},+}$ and the action as $S[\tilde{Ξ}_{\mathrm{cl}}]=S_-[\tilde{Ξ}_{\mathrm{cl},-}]+S_+[\tilde{Ξ}_{\mathrm{cl},+}]$; then the source splits as $\tilde J_{\Phi}=\tilde J_{\Phi,-}+\tilde J_{\Phi,+}$ with $\tilde J_{\Phi,\pm}=\delta S_\pm/\delta\tilde{Ξ}_{\mathrm{cl},\pm}$, and
$$
W[\tilde J_{\Phi}] = W_-[J_-]+W_+[J_+] ,
$$
because $\log$ of a product is a sum. The Legendre transform of a sum of independent functionals is the sum of the Legendre transforms, so
$$
\boxed{\;\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = \Gamma_-[\tilde{Ξ}_{\mathrm{cl},-}]+\Gamma_+[\tilde{Ξ}_{\mathrm{cl},+}]\;}.
$$
At one loop the same statement holds with $\Gamma_{1,\pm}=\tfrac12\mathrm{Tr}\log S_\pm^{(2)}$, and the determinant factorizes, $\det S^{(2)}=\det S_-^{(2)}\det S_+^{(2)}$.

**What breaks the factorization.** Any term that is not sector-diagonal — that is, one that carries each of $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ into itself. The three candidates, in order of importance, are: an interaction that couples the sectors, such as a term built from $\mathrm{Sc}(\tilde{Ξ}\tilde{Ξ}^{\natural}\tilde{Ξ}\tilde{Ξ}^{\natural})$ with a non-central contraction; a kinetic operator that is not central; and the value-mixing Dirac mass. A central scalar theory factorizes at all loops.

**The factorized one-loop structure.** For the free biquaternion scalar the one-loop effective action is the sum
$$
\Gamma_1 = \frac12\mathrm{Tr}\log\big(-\Box_\Phi+4\pi^{2}\nu_m^{2}\big)\Big|_{\mathbb{B}_{\Phi}} + \frac12\mathrm{Tr}\log\big(-\Box_\Phi+4\pi^{2}\nu_m^{2}\big)\Big|_{\mathbb{B}_{\Psi}} ,
$$
and, because the two sectors are isomorphic as real vector spaces and the operator is the same central scalar, the two terms are equal. The two sectors are not independent field copies — they are related by multiplication by the central $i$, $\mathbb{B}_{\Phi}=i\mathbb{B}_{\Psi}$ — so this is a component count and not a doubling of the field content; the same caution applies as in *The Functional Integral in Biquaternionic Form* and *The Harmonic Oscillator in Biquaternionic Form*.

## The Effective Potential and the Vacuum

For a translation-invariant classical field, $\Gamma$ reduces to an effective potential, and the potential decides the vacuum.

**The effective potential.** For a constant classical field $\tilde{Ξ}_{\mathrm{cl}}$ the effective action per unit spacetime volume defines
$$
V_{\mathrm{eff}}(\tilde{Ξ}_{\mathrm{cl}}) = -\frac{\Gamma[\tilde{Ξ}_{\mathrm{cl}}]}{\text{vol}},
\qquad
\frac{\delta V_{\mathrm{eff}}}{\delta\tilde{Ξ}_{\mathrm{cl}}} = 0 \;\Longrightarrow\; \text{vacuum},
\qquad
\frac{\delta^2 V_{\mathrm{eff}}}{\delta\tilde{Ξ}^{2}_{\mathrm{cl}}} \ge 0 \;\Longrightarrow\; \text{stability}.
$$
The minimizer is the vacuum expectation value of the field, and the curvature at the minimum is the mass of the fluctuation. In the framework the derivatives are taken with respect to the module-valued $\tilde{Ξ}_{\mathrm{cl}}$, so the vacuum condition is the vanishing of a module-valued gradient and the stability condition is the positive-semidefiniteness of the Hessian in the real form.

**Tree-level vacuum.** At tree level $V_{\mathrm{eff}}=V$, and for the biquaternion scalar
$$
V(\tilde{Ξ}_{\mathrm{cl}}) = 4\pi^{2}\nu_m^{2}\,\mathrm{Re}\,\mathrm{Sc}\big(\tilde{Ξ}^{*}_{\mathrm{cl}}\tilde{Ξ}_{\mathrm{cl}}\big)
= \tfrac12\,4\pi^{2}\nu_m^{2}\,\big\langle \tilde{Ξ}_{\mathrm{cl}},\tilde{Ξ}_{\mathrm{cl}}\big\rangle ,
$$
whose minimum is $\tilde{Ξ}_{\mathrm{cl}}=0$ for $4\pi^{2}\nu_m^{2}>0$, the symmetric vacuum. A one-mode truncation of this field is exactly the two-level structure of *The Biquaternion Vacuum as a Minimal Idempotent*: the constant mode's energy is quadratic in the norm, the number operator is multiplication by the idempotent $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ at the mode's own axis, the particular spatial direction, with $\vec e_z$ the worked example, and the ground state is a minimal idempotent of $\mathbb{B}_{\Psi}$ selected by the sign of the quadratic term. The one-mode ground state is the field-theoretic statement of the vacuum-selection rule that the earlier article states algebraically.

**The one-loop potential and convexity.** The one-loop correction
$$
V_{\mathrm{eff}}(\tilde{Ξ}_{\mathrm{cl}}) = V(\tilde{Ξ}_{\mathrm{cl}}) +\frac{1}{4\pi}\int d^4k\log\big(k^2+\frac{\delta^2V}{\delta\tilde{Ξ}^{2}}(\tilde{Ξ}_{\mathrm{cl}})\big) + \cdots
$$
is the standard Coleman–Weinberg form, and it is manifestly convex in the region where $\frac{d^2V}{d\xi^2}>0$; where the tree potential is non-convex the one-loop potential is amended by the Maxwell construction, which is exactly the statement that the Legendre transform is the convex envelope of $W$. The framework's contribution is again the real form with respect to which the convexity is taken, and the orthogonality of the sectors. The standard results are transcribed and cited.

**Finite-dimensional convexity check.** For the one-dimensional model $V(\xi)=\tfrac12\,4\pi^{2}\nu_m^{2}\xi^2+\tfrac{\digamma_{\mathrm{qtc}}}{4}\xi^4$ with $4\pi^{2}\nu_m^{2}=1.3$, $\digamma_{\mathrm{mix}}=0.7$, the curvature $\frac{d^2V}{d\xi^2}(\xi)=4\pi^{2}\nu_m^{2}+3\digamma_{\mathrm{qtc}}\xi^2$ takes the values $1.3$, $1.825$, $4.324$ at $\xi=0,0.5,1.2$: positive at all three points, so the tree effective potential is convex on that range and the Legendre transform is unmodified there.

## The One-Loop Term and the Determinant

The one-loop effective action is the entry point of the determinant, and this section states the reduction that the next article completes.

**The quadratic expansion.** Expand the action about the classical field,
$$
S[\tilde{Ξ}_{\mathrm{cl}}+\delta\tilde{Ξ}] = S[\tilde{Ξ}_{\mathrm{cl}}] + \tfrac12\big\langle \delta\tilde{Ξ}, S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]\,\delta\tilde{Ξ}\big\rangle + O(\delta\tilde{Ξ}^{3}) ,
$$
where the linear term vanishes by the classical equation of motion, $\delta S/\delta\tilde{Ξ}_{\mathrm{cl}}=0$. The Gaussian integral over the fluctuation $\delta\tilde{Ξ}$ gives
$$
W[\tilde J_{\Phi}] = S[\tilde{Ξ}_{\mathrm{cl}}] + \tfrac12\big\langle  \tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\big\rangle  -\frac{i}{4\pi}\,\mathrm{Tr}\log  S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] + O(\frac{1}{4\pi^{2}}) ,
$$
so that
$$
\Gamma[\tilde{Ξ}_{\mathrm{cl}}] = S[\tilde{Ξ}_{\mathrm{cl}}] -\frac{i}{4\pi}\,\mathrm{Tr}\log  S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] + O(\frac{1}{4\pi^{2}})
\;\;\xrightarrow[\text{Euclidean}]{}\;\;
S_E[\tilde{Ξ}_{\mathrm{cl}}] +\frac{1}{4\pi}\,\mathrm{Tr}\log  S_E^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] + O(\frac{1}{4\pi^{2}}),
$$
the last form under the Wick rotation that turns $iS$ into $-S_E$. The logarithm of the fluctuation operator's determinant is thus the whole of the one-loop effective action, and its regularization is the source of the conformal anomaly of *The Conformal Anomaly in Biquaternionic Form*.

**Biquaternion content.** Two features are the algebra's. First, $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ acts on the field's fibre, the algebra, so its determinant is a determinant on four complex dimensions — eight real — per mode, and the trace in $\mathrm{Tr}\log$ is the trace of the image on the algebra, which is $4\,\mathrm{Sc}$: the $2\times2$ trace of one minimal left ideal, $2\,\mathrm{Sc}$, doubled by the second ideal. Second, when $S^{(2)}$ is central the logarithm factorizes over the sectors, giving the factorized one-loop expressions above. These are the only two places the algebra enters; the rest — the loop integral, the regularization, the renormalization — is standard.

### The Proper-Time Form

The determinant is often traded for an integral over a **proper time** $s$, by
$$
\frac12\,\mathrm{Tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}] = -\frac12\int_0^\infty\frac{ds}{s}\;\mathrm{Tr}\,\exp(-s\,S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]),
$$
which is exact when the integral converges and is defined by regularization otherwise. In the biquaternion framework $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ is an operator on the module and the trace is the pairing, so the integrand is a one-loop **heat kernel** on the module,
$$
K(s) = \mathrm{Tr}\,\exp(-s\,S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]) ,
$$
whose small-$s$ expansion
$$
K(s) \sim \frac{1}{(4\pi s)^{d/2}}\sum_{n\ge0} a_n\,s^n
$$
has coefficients $a_n$ built from the curvature of $S^{(2)}$ and the geometry of the module. The coefficient $a_{d/2}$ controls the ultraviolet divergence of the one-loop effective action, and it is the object whose trace-part is anomalous in *The Conformal Anomaly in Biquaternionic Form*. The framework's contribution is that the heat kernel is taken on the module and that the small-$s$ coefficients carry the module's dimension; the heat-kernel method itself is standard (Seeley, DeWitt, Gilkey) and is cited rather than rebuilt. The proper-time form is also the reason the one-loop effective action is the natural home of the **conformal anomaly**: the divergence and its regularization are visible in the $s\to0$ end of the integral.

## The Two Legendre Transforms: What Each Makes Manifest

The transform of the previous sections is the same operation as the passage from a Lagrangian to a Hamiltonian, performed on a different object. The comparison fixes which classical symbol is the counterpart of which quantum one, and the corpus is read wrongly without it.

**The mechanical transform.** For a configuration biquaternion $\tilde q$ and a Lagrangian $\mathrm{Lag}(\tilde q,d\tilde q/dt')$, the conjugate momentum and the Hamiltonian are
$$
\tilde p=\frac{\partial \mathrm{Lag}}{\partial(d\tilde q/dt')},\qquad
H(\tilde q,\tilde p)=\mathrm{Sc}\big(\tilde p^{\natural}\,d\tilde q/dt'\big)-\mathrm{Lag},
$$
the finite-dimensional transform of *The Non-Quantum Limit of the Action Principle and the Lagrangian*, which *Hamiltonian Field Theory in Biquaternionic Form* extends from a finite list of coordinates to the density of a field. The transform is invertible exactly when the Hessian in the velocities is nonsingular; where it is singular the kernel is a constraint and the bracket is the Dirac bracket. Neither $\mathrm{Lag}$ nor $H$ is more exact than the other. They carry the same information, and the transform changes only which statements are written in a form that can be read off.

**The functional transform.** The pair of this article is the same operation, with the velocity replaced by the source and the momentum by the classical field,
$$
\tilde{Ξ}_{\mathrm{cl}}=\frac{\delta W}{\delta\tilde J_{\Phi}},\qquad
\Gamma[\tilde{Ξ}_{\mathrm{cl}}]=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle-W[\tilde J_{\Phi}],
$$
in the Euclidean sign fixed in the previous section. Both $W$ and $\Gamma$ are exact quantum objects. Both carry $\frac{1}{2\pi}$, both carry every loop, and neither is a truncation of the other. What differs is what each makes manifest.

| Statement | Object it is read off |
|---|---|
| Conserved energy, when $\mathrm{Lag}$ has no explicit time dependence | $H$ |
| Phase space and its bracket | $H$ |
| Connected correlators | $W$ |
| 1PI correlators | $\Gamma$ |
| Quantum equation of motion, $\delta\Gamma=0$ | $\Gamma$ |
| True vacuum, as the minimum of $V_{\mathrm{eff}}$ | $\Gamma$ |
| Anomaly, as the failure of a classical symmetry | $\Gamma$ |

**The correspondence is $\mathrm{Lag}\leftrightarrow W$ and $H\leftrightarrow\Gamma$.** Neither classical symbol is the partner of either quantum one. The error to avoid is the natural one, $S\leftrightarrow\mathrm{Lag}$ with $\Gamma\leftrightarrow H$, which reads the classical action as the partner of a quantum functional; it fails because $S$ is not a generating functional. $S$ is the tree term of $\Gamma$, and by the loop expansion that term is the $\varepsilon_{\mathrm{cls}}\to0$ limit of $\Gamma$. The tree term of $W$ is $\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle-S$ in the Euclidean sign, and its transform is $S$, so the two tree statements are one statement read from its two sides. That statement is the connected-functional article's $\Gamma_{\mathrm{tree}}=S$. $S$ is therefore the classical skeleton beneath the pair, and not a member of it.

**Three places the analogy stops.**

- **Both classical against both quantum.** $\mathrm{Lag}$ and $H$ are functions of numbers, and $\frac{1}{2\pi}$ appears in neither. $W$ and $\Gamma$ carry $\frac{1}{2\pi}$ in their definitions, and the step that inserts it, $S\to Z$, is the functional integral, which has no mechanical counterpart. The mechanical transform is a change of variables between two classical descriptions; this one is a change of variables between two quantum ones.
- **Local against non-local.** $H$ is a function of the variables at one point, and the constraint count is read at that point. $\Gamma$ is non-local at every loop: the one-loop term $\Gamma_1=\tfrac12\mathrm{Tr}\log S^{(2)}$ is the logarithm of the determinant of the fluctuation operator, so in momentum space it is a logarithm of the inverse propagator, and the term is a functional of the field at separated points. That is why *The Effective Action of the Standard Model* calls each loop term a nonlocal functional at fixed dimension. The non-locality belongs to the loop and not to the transform, and it has no counterpart in $H$.
- **The anomaly has no mechanical analogue.** A symmetry of $S$ that fails in $\Gamma$ fails through the regulated measure, as *The Conformal Anomaly in Biquaternionic Form* records. $\mathrm{Lag}$ and $H$ share their symmetries exactly, since Noether's theorem holds in both, and no transform alone can break one.

**The row that does not carry over.** In the standard pairing the Hamiltonian is also where quantisation is easiest, because $\{q,p\}=1$ is promoted to a commutator. Nothing of the kind holds here: no pair inside $\mathbb{B}$ has a nonzero central commutator, so the algebra carries no Heisenberg pair, as *Similitudes Between the Poisson Bracket and the Quantum Commutator* and *The Non-Quantum Limit of the Action Principle and the Lagrangian* establish. The effective action does not supply one either. The passage $W\to\Gamma$ is therefore a statement about what is manifest and not a route to a canonical algebra.

**Two additions the mechanical transform does not have.** First, for a central kinetic operator the effective action factorizes, $\Gamma=\Gamma_-+\Gamma_+$, by the transform of a sum of independent functionals; there is no counterpart in the passage from $\mathrm{Lag}$ to $H$, where the phase space is not split into two orthogonal halves. Second, the convexity is convexity in the real form, which fixes the form with respect to which the transform is taken. Both are properties of the module and both are absent from the finite-dimensional case.

## What Is Established and What Is Interpretation

**Established (algebra and functional analysis of the module).**
- The connected and effective functionals are the quadratic forms $W=\tfrac12\langle\tilde J_{\Phi},W_{\mathrm{kinetic}}{}^{-1}\tilde J_{\Phi}\rangle$ and $\Gamma=\tfrac12\langle\tilde{Ξ}_{\mathrm{cl}},W_{\mathrm{kinetic}}\tilde{Ξ}_{\mathrm{cl}}\rangle$ for a free theory, with the inverse-Hessian relation and the Legendre identity; verified in finite dimension.
- The Legendre transform is taken on the module, and its convexity is convexity in the real form $\langle\tilde{Q},\tilde{Q}_1\rangle_{\mathbb{R}}=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Q}^{*}\tilde{Q}_1)$, which is positive definite on the algebra; the sector split enters through the orthogonality of the sectors.
- For a sector-diagonal action the effective action factorizes, $\Gamma=\Gamma_-+\Gamma_+$, at tree level and at one loop, with the determinant factorizing.
- The one-loop effective action is $\Gamma_1=\tfrac12\mathrm{Tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$, the logarithm of a module determinant.

**Standard, and transcribed.**
- The loop expansion, the 1PI interpretation, the Coleman–Weinberg potential, the Maxwell construction as convexification, and the free-energy Legendre structure.

**Interpretation.**
- Reading the tree-level vacuum minimum as the field-theoretic counterpart of the minimal-idempotent vacuum is the interpretive link to *The Biquaternion Vacuum as a Minimal Idempotent*; the minimum itself is a computed fact of the quadratic potential.
- The pairing of the two transforms — $\mathrm{Lag}\leftrightarrow W$ and $H\leftrightarrow\Gamma$ — is a comparison of structures and not a new computation. The statements it rests on are the corpus's: the mechanical transform and its regularity, the loop expansion with $\Gamma_{\mathrm{tree}}=S$, the non-locality of the loop terms, and the absence of a Heisenberg pair in $\mathbb{B}$. The comparison adds the reading that $S$ is the common classical limit rather than a member of the pair, and that reading is interpretation.

**Open.**
- Whether a *non-central* one-loop operator produces a framework-specific anomaly or index statement is the question of *The Conformal Anomaly in Biquaternionic Form* and *The Theta Vacuum in Biquaternionic Form*; this article only identifies where it would enter ($S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$).
- The equal sector contributions to the one-loop effective action are a component count; whether a multiplicity is observable depends on the normalization conventions of the physical fields, which the spin-0 articles fix.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the effective action and the correlators are element-level objects, and the display prints them in the coordinates.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector, and they are the coordinates in which this article's objects are printed. The effective action is a scalar of the algebra; the array prints its second variation and adds nothing to it.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The connected functional and the effective action of a biquaternion field are functionals on the module, built from the real form $\langle\tilde{Q},\tilde{Q}_1\rangle_{\mathbb{R}}=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Q}^{*}\tilde{Q}_1)$. For a free theory they are the quadratics $W[\tilde J_{\Phi}]=\tfrac12\langle\tilde J_{\Phi},W_{\mathrm{kinetic}}{}^{-1}\tilde J_{\Phi}\rangle$ and $\Gamma[\tilde{Ξ}_{\mathrm{cl}}]=\tfrac12\langle\tilde{Ξ}_{\mathrm{cl}},W_{\mathrm{kinetic}}\tilde{Ξ}_{\mathrm{cl}}\rangle$, with $W_{\mathrm{kinetic}}=\Box_\Phi-4\pi^{2}\nu_m^{2}$, the inverse-Hessian relation $\Gamma^{(2)}W^{(2)}=I$, and the Legendre identity $W+\Gamma=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$ at $\tilde{Ξ}_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$ — all verified in finite dimension. The one-loop effective action is the logarithm of the module determinant of the second variation, $\Gamma_1=\tfrac12\mathrm{Tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$, which the next article computes and regularizes.

Because a central kinetic operator does not mix the material and informational sectors, the effective action factorizes, $\Gamma=\Gamma_-+\Gamma_+$, at tree level and at one loop, with the determinant factorizing with it; any non-central term — an interaction, a non-central kinetic operator, or the value-mixing Dirac mass — breaks the factorization. The tree-level effective potential $V=\tfrac12 m^2\langle\tilde{Ξ}_{\mathrm{cl}},\tilde{Ξ}_{\mathrm{cl}}\rangle$ has its minimum at the symmetric point $\tilde{Ξ}_{\mathrm{cl}}=0$; in a one-mode truncation the ground state is a minimal idempotent of $\mathbb{B}_{\Psi}$, the field-theoretic counterpart of the vacuum-selection rule of *The Biquaternion Vacuum as a Minimal Idempotent*.

The transform is the same operation as the passage from a Lagrangian to a Hamiltonian. The correspondence is $\mathrm{Lag}\leftrightarrow W$ and $H\leftrightarrow\Gamma$. $S$ is the tree term of $\Gamma$ and the transform of $W$'s tree term, so it is the skeleton beneath the pair and not a member of it. The analogy holds where it is a statement about which results are manifest, and it stops at three places: both quantum objects carry $\frac{1}{2\pi}$ and both classical ones do not, the loop terms of $\Gamma$ are non-local while $H$ is local, and the anomaly has no classical-mechanical analogue.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\langle\tilde{Q},\tilde{Q}_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde{Q}^{*}\tilde{Q}_1)$ | Real bilinear form; positive definite on the algebra, with the sectors orthogonal |
| $Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde{Ξ}\,\exp(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}})$ | Generating functional |
| $\theta_{\mathrm{act}}:=2\pi \mathrm{Re}\,S$, $\theta_{\mathrm{src}}:=2\pi\langle\tilde J_{\Phi},\tilde{Ξ}\rangle$ | The two real angles of the exponent |
| $W[\tilde J_{\Phi}]=-i\,\frac{1}{2\pi}\log  Z[\tilde J_{\Phi}]$ | Connected generating functional |
| $\tilde{Ξ}_{\mathrm{cl}}=\delta W/\delta\tilde J_{\Phi}$ | Classical field (module-valued) |
| $\delta\tilde{Ξ}$ | Fluctuation about the classical field, $\tilde{Ξ}_{\mathrm{cl}}+\delta\tilde{Ξ}$ |
| $\Gamma[\tilde{Ξ}_{\mathrm{cl}}]=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle-W[\tilde J_{\Phi}]$ | Effective action (Legendre transform), Euclidean sign |
| $\Gamma=W-\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$ | The same relation in the Minkowski sign |
| $\tilde p=\partial\mathrm{Lag}/\partial(d\tilde q/dt')$, $H=\mathrm{Sc}(\tilde p^{\natural}d\tilde q/dt')-\mathrm{Lag}$ | Mechanical Legendre transform |
| $\mathrm{Lag}\leftrightarrow W$, $H\leftrightarrow\Gamma$ | Correspondence with the mechanical transform; $S$ is the skeleton beneath the pair |
| $\Gamma^{(2)}W^{(2)}=I$, $W+\Gamma=\langle\tilde J_{\Phi},\tilde{Ξ}_{\mathrm{cl}}\rangle$ | Inverse-Hessian relation; Legendre identity |
| $\Gamma=S+\frac{1}{2\pi}\,\Gamma_{1}+\cdots$ | Loop expansion |
| $\Gamma_1=\tfrac12\mathrm{Tr}\log S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ | One-loop effective action |
| $S^{(2)}[\tilde{Ξ}_{\mathrm{cl}}]$ | Second variation of the action on the module |
| $\Gamma=\Gamma_-+\Gamma_+$ | Sector factorization for a central (sector-diagonal) action |
| $V_{\mathrm{eff}}(\tilde{Ξ}_{\mathrm{cl}})=-\Gamma/\text{vol}$ | Effective potential |
| $\delta V_{\mathrm{eff}}/\delta\tilde{Ξ}_{\mathrm{cl}}=0$, $\delta^2V_{\mathrm{eff}}/\delta\tilde{Ξ}^{2}_{\mathrm{cl}}\ge0$ | Vacuum condition; stability (convexity) |
| $W_{\mathrm{kinetic}}=\Box_\Phi-4\pi^{2}\nu_m^{2}$, $\Box_\Phi=\partial^2/\partial R_t^2+\Delta_\Phi$ | Central kinetic operator |
| $\tilde P_{\Phi}=iE e_t+\vec p_\Phi$, $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=N$ | Wave biquaternion |

## Further Reading

- J. Schwinger, "On the Green's functions of quantized fields. I, II," *Proceedings of the National Academy of Sciences* **37** (1951) 452–455, 455–459, for the effective action as the generator of 1PI functions.
- G. Jona-Lasinio, "Relativistic field theories with symmetry-breaking solutions," *Il Nuovo Cimento* **34** (1964) 1790–1795, for the effective potential and symmetry breaking.
- S. Coleman and E. Weinberg, "Radiative corrections as the origin of spontaneous symmetry breaking," *Physical Review D* **7** (1973) 1888–1910, for the one-loop effective potential.
- R. Jackiw, "Functional evaluation of the effective potential," *Physical Review D* **9** (1974) 1686–1701, for the functional derivation and the convexification.
- K. Symanzik, "Renormalizable models with broken symmetries," in *Renormalization of Yang–Mills Fields and Applications to Particle Physics* (CERN, 1972), for the effective action and the convexity of the Legendre transform.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 2 (Cambridge, 1996), for the effective action, the loop expansion, and the background-field method.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the generating functionals and the effective potential.
- J. Zinn-Justin, *Quantum Field Theory and Critical Phenomena* (Oxford, 2002), for the Legendre structure, convexity, and the loop expansion in the Euclidean formulation.
- E. S. Fradkin and A. A. Tseytlin, "Conformal supergravity," *Physics Reports* **119** (1985) 233–362, for the background-field effective action and its determinant.
- B. S. DeWitt, *Dynamical Theory of Groups and Fields* (Gordon and Breach, 1965), for the proper-time representation and the heat-kernel coefficients.
- P. B. Gilkey, *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem* (Publish or Perish, 1984), for the Seeley–DeWitt coefficients and their geometric content.
- J. S. Schwinger, "On gauge invariance and vacuum polarization," *Physical Review* **82** (1951) 664–679, for the proper-time representation of the one-loop determinant.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the module on which the fluctuation operator and its determinant are taken.
- Companion articles: [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for $Z[\tilde J_{\Phi}]$, the real form, and the sector factorization; [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), for the computation and regularization of $\mathrm{Tr}\log S^{(2)}$; [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html), for the anomalous part of the one-loop effective action; [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html), for the vacuum as a minimal idempotent and the one-mode two-level structure; [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the state space on which the vacuum expectation is taken; [The Feynman Propagator in Biquaternionic Form](the-feynman-propagator-in-biquaternionic-form.html) and [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the propagator and the trace conventions.
