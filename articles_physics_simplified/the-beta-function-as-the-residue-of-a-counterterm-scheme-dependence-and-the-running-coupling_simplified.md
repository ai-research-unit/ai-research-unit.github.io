# __The Beta Function as the Residue of a Counterterm: Scheme Dependence and the Running Coupling (simplified)__

----> <a href="../articles_physics/the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A beta function is the $\mu$-independence of the bare coupling turned into a derivative; its one-loop value is a residue, $b_0=-2c$, and it is not the transverse self-energy's coefficient, because $b_0=2C_A-\pi$.

## The Load-Bearing Ideas

### 1. The two definitions

$$
g_0=\mu^{\epsilon}Z_gg,\qquad
Z_g=1+c\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},\qquad
\beta_g=-\epsilon g-\frac{g^{3}}{16\pi^{2}}b_0 .
$$

### 2. The identity, and the factor of two

$$
0=\mu\frac{d}{d\mu}g_0\;\Longrightarrow\;
\beta_g=-\epsilon g\,\frac{1+ca}{1+3ca}=-\epsilon g+\frac{2c\,g^{3}}{16\pi^{2}}
\;\Longrightarrow\; b_0=-2c .
$$

The $3$ in the denominator is $1+2$: one $Z_g$ and one $g\partial_gZ_g$. The factor of two in $b_0=-2c$ is the vertex's three fields — a coupling sits on three legs, and each field strength contributes half an exponent. Drop it and every coefficient in the corpus is off by two.

### 3. The residue is not the self-energy

$Z_3=1-\pi a$ defines $\pi$; then $b_0=2C_A-\pi$ with $\pi=-\frac53C_A+\frac43T_RN_f+\frac16T_Sn_s$ in Feynman gauge, so

$$
b_0=\left(2+\tfrac53\right)C_A-\tfrac43T_RN_f-\tfrac16T_Sn_s=\tfrac{11}{3}C_A-\tfrac43T_RN_f-\tfrac16T_Sn_s .
$$

The gap $2C_A$ between $\frac53$ and $\frac{11}{3}$ is supplied by the vertex and the field strength, not by another diagram. In QED the Ward identity $Z_1=Z_2$ closes the gap and a single diagram suffices; in a non-Abelian theory it does not.

### 4. Signs fixed by QED

QED, one Dirac of unit charge: $\pi=+\frac43$, $c=+\frac23$, $b_0=-\frac43$ — the coupling grows in the infrared, as observed. QCD, $C_A=3$ and no matter: $\pi=-5$, $b_0=6+5=11$.

### 5. What the scheme buys

$\overline{\mathrm{MS}}$ removes the pole with $\gamma_E$ and $\ln4\pi$. $b_0$ and $b_1$ are scheme-independent; $b_2$, the value of $\alpha$ at a scale, the Landau pole's location in a scheme, and every threshold correction are not. The scheme is a four-dimensional-limit construction, and the algebra does not host it — [the renormalization-group article](../articles_physics/the-renormalization-group-in-biquaternionic-form.html)'s regulator gap, unchanged.

### 6. The line, and two slopes

$$
\frac1{\alpha(\mu)}=\frac1{\alpha(\mu_0)}+\frac{b_0}{2\pi}\ln\frac{\mu}{\mu_0} :
$$

$\frac{34}{3}$ gives $\frac{17}{3\pi}=1.8038$, quoted as $1.804$ in [the primordial coupling](../articles_physics/the-primordial-coupling.html); $\frac{23}{3}$ at $N_f=5$ gives $\frac{23}{6\pi}=1.2202$, quoted as $1.220$ in [the asymptotic-freedom article](../articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.html).

## Five-Sentence Summary

1. The bare coupling's scale-independence, differentiated, gives $\beta_g$ in terms of the residue $c$ of the coupling's counterterm, and $b_0=-2c$.
2. The factor of two is the vertex's three fields: each field strength contributes half an exponent, and omitting it halves every coefficient.
3. The transverse self-energy's residue $\pi$ is not $b_0$: $b_0=2C_A-\pi$, the difference being the vertex and field-strength constants.
4. In QED $Z_1=Z_2$ closes the gap — $\pi=\frac43$, $b_0=-\frac43$ — while in QCD the gap is $2C_A$, which is why $\frac53C_A$ and $\frac{11}{3}C_A$ are both correct and mean different things.
5. The line's slope is $b_0/2\pi$, checked at $1.804$ and $1.220$ against the corpus's own numbers.

## One-Sentence Version

$b_0$ is minus twice the residue of the coupling's counterterm, and it differs from the transverse self-energy's coefficient by $2C_A$ — the vertex's share, which QED's Ward identity hides.

## What This Simplification Omits

- The full expansion of $\beta_g$ in $a$, the derivation of the slope from $4\pi/g^2$, the scheme-independence theorem's proof sketch, the Landau-pole paragraph, and the notation table.
- The check list is compressed into the six numbered ideas.

Kept: both definitions; the identity and $b_0=-2c$ with the reason for the two; the $b_0=2C_A-\pi$ relation with the Feynman-gauge $\pi$ and the arithmetic to $\frac{11}{3}$; both QED and QCD sign calibrations; the scheme's content and its non-hosting by the algebra; and both slopes with the corpus numbers they reproduce.
