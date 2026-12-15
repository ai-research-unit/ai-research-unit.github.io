# __The One-Loop Coefficient of QCD+QED: The Two Beta Functions, the Sign of $b_0$ and the Screening of $2\pi\alpha_u$ (simplified)__


----> <a href="../articles_physics/the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At one loop the colour coupling is asymptotically free with $b_0=11-\tfrac23N_f=7$ for six flavours, while the electric coupling is screened with $b_{\mathrm{em}}=\tfrac43\sum_\psi N_cQ_\psi^2=\tfrac{32}{3}$.

## The Load-Bearing Ideas

### 1. The two beta functions
$$
\mu\frac{dg_s}{d\mu}=-\frac{b_0g_s^3}{16\pi^2},\qquad
\mu\frac{de}{d\mu}=+\frac{b_{\mathrm{em}}e^3}{16\pi^2}.
$$

### 2. The colour coefficient
Gluon self-interaction (including the necessary ghost loop) contributes $+\tfrac{11}{3}C_A=11$; each Dirac quark flavour subtracts $\tfrac43T_R=\tfrac23$:
$$
b_0=\frac{11}{3}C_A-\frac43T_RN_f
=11-\frac23N_f.
$$
With $N_f=6$: $b_0=11-4=7>0$. Quark charges and masses do not enter. Below a quark mass the flavour decouples and $N_f$ drops, raising $b_0$ (five active: $23/3$; three: $9$).

### 3. The electric coefficient
Only fermion loops contribute (no photon self-interaction). Per Dirac fermion of charge $Q$ and colour factor $N_c$, the contribution is $+\tfrac43N_cQ^2$. Summing the nine species:
$$
\sum_\psi N_cQ_\psi^2
=3\left[3\cdot\frac49+3\cdot\frac19\right]+3\cdot1
=5+3=8,
$$
so
$$
b_{\mathrm{em}}=\frac43\cdot8=\frac{32}{3}>0.
$$
There is no $W$-boson, scalar or neutrino contribution.

### 4. Running solutions
With $\alpha_s=g_s^2/(4\pi)$ and $\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023$:
$$
\alpha_s(\mu)=\frac{\alpha_s(\mu_0)}{1+\frac{b_0\alpha_s(\mu_0)}{2\pi}\ln(\mu/\mu_0)}
$$
(decreases at high $\mu$; $\Lambda_{\mathrm{QCD}}$ follows by dimensional transmutation), and
$$
2\pi\alpha_u(\mu)=\frac{2\pi\alpha_u(\mu_0)}{1-\frac{b_{\mathrm{em}}2\pi\alpha_u(\mu_0)}{2\pi}\ln(\mu/\mu_0)}
$$
(increases at high $\mu$). At one loop, $\alpha_s$ drops by roughly $30\%$ per decade in the six-flavour regime near $M_Z$; $2\pi\alpha_u$ rises by roughly $3\%$ per decade in the leading-log approximation.

### 5. Universality
The one-loop coefficients are scheme- and gauge-independent, depending only on the field content and representations. The two-loop coefficients are scheme-dependent. The theta term does not enter either beta function.


### 6. Additional review points
- The colour coefficient with all six quark flavours is $b_0=11-4=7$, so the colour coupling decreases asymptotically.
- The electromagnetic coefficient with all nine charged species is $b_{\mathrm{em}}=\tfrac43(5+3)=\tfrac{32}{3}$, so the electric coupling increases with scale.
- Only fermion loops contribute to the photon self-energy because the photon has no self-coupling; the gluon also receives gluon and ghost loops.
- At each heavy-fermion threshold the active species count changes and the corresponding coefficient steps.
- The signs and normalisations are fixed by the convention for the beta function and by $N_c=3$, $C_A=3$, and the electric charges.

### Why this article is longer than a bare definition

The full article computes both one-loop coefficients from the loop content, compares their signs, writes the one-loop running formulas, and tracks the threshold changes in the active species.


### 7. Key checks and limits

**Derivation snapshot.** The gluon self-energy receives gluon-loop, ghost-loop, and quark-loop contributions. The gluon and ghost loops give the $\tfrac{11}{3}C_A=\tfrac{11}{3}\cdot3=11$ term, and each Dirac quark flavour contributes $-\tfrac{2}{3}$, so with six flavours $b_0=11-4=7$ in the convention $\beta(g_s)=-b_0g_s^3/(16\pi^2)$.

**Counting check.** With six quark flavours and $N_c=3$, $b_0=11-6\cdot\tfrac23=7$. With six quark charges summing to $5/3$ and three unit-charged leptons, $b_{\mathrm{em}}=\tfrac43(3\cdot\tfrac53+3)=\tfrac{32}{3}$.

**Limit check.** Remove all quarks and leptons: both coefficients vanish and the free layer has no running. Remove the colour factor: the QED coefficient with nine unit-or-fractional charges is obtained by setting $N_c=1$ in the quark sum and keeping the lepton sum.


**Place in the category.** The coefficients follow from the counterterms of The Counterterms and the amplitudes of The Mixed One-Loop Contributions. Their consequences are in What the Coefficient Is For and The Running of the Two Couplings. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The colour beta function has $b_0=11-\tfrac23N_f$, equalling $7$ with six active quarks because gluon and ghost antiscreening beats quark screening. The electric beta function has $b_{\mathrm{em}}=\tfrac43\sum_\psi N_cQ_\psi^2=32/3$ because only fermion loops contribute. Hence $\alpha_s$ decreases at high energy and $2\pi\alpha_u$ increases. The running of $\alpha_s$ generates $\Lambda_{\mathrm{QCD}}$, while $2\pi\alpha_u$ grows toward a distant Landau pole. Both one-loop coefficients are universal and independent of scheme, gauge, theta and absent weak or scalar content.

## The One-Sentence Version
$b_0=11-\tfrac23\cdot6=7$ gives asymptotic freedom for colour, and $b_{\mathrm{em}}=\tfrac43\cdot8=\tfrac{32}{3}$ gives screening for the photon.

## What This Simplification Omits
The loop-diagram derivation of each term, the Landau-pole expressions, the detailed scheme-dependence discussion, and the numerical running estimates are compressed. The full article spells out the contributions and the checks.
