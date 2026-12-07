# exercise-spin-precession-in-a-magnetic-field

**The pair the old sweep called clean.** Both files passed every shape before this session — nine zeros, gate `PASS` —
and both carried the action constant as `h`. Twenty-eight sites (15 article / 13 mirror) that no instrument could see,
because the sweep read `\hbar` and never `h`, and the doctrine said "the corpus works with $h=1$" without asking whether
the page still printed it.

## Values

| printed | replaced by | sites |
|---|---|---|
| $\frac{h}{4\pi}$ (the spin quantum $\hbar/2$) | $\frac{1}{4\pi}$ | 23 |
| $\frac{h}{8\pi}$ | $\frac{1}{8\pi}$ | 4 |
| $\dfrac{2\pi i\,Hr'_t}{h\,c}$ (the evolution operator's exponent) | $2\pi\,i\,Hr'_t$ | 2 |

## Why $1/(4\pi)$ and not $1/(2\pi)$

$h=1$ and $\hbar=h/2\pi=1/(2\pi)$, so the spin quantum $\hbar/2$ is $1/(4\pi)=0.0796$ — the value the page's own table
prints at $r'_t=0$ and at full period, with the sign flipped at the half period. **The three-row table is the check**: if
the substitution had been $\hbar\to1$ the whole column would be $2\pi$ times too large and the $\pm$ pattern would survive,
which is exactly the failure mode a wrong constant leaves behind.

## The exponent, where $h$ and $c$ cancel together

$\exp(-2\pi i Hr'_t/(hc))$ is $\exp(-iHt/\hbar)$: the $2\pi$ is already the turn that $\hbar$ supplies, and $h=c=1$, so
the denominator is $1$ and the exponent is $-2\pi iHr'_t$. **Nothing is left over and nothing is missing** — the page's
second form, $\exp(-\tfrac{\omega_L r'_t}{2c}\vec e_z)$, is unchanged, which is the check that the fold is right: the
identity $\exp(\theta\vec e_z)=\cos\theta+\sin\theta\,\vec e_z$ still closes with $\theta=-\omega_Lr'_t/2c$.

## Left alone

$\sigma_3$, $\vec e_z$, $\omega_L$, $B_0$, $\gamma$, $c$ as the frame's $c=1$, every $\pm$ in the three-row table, and
the $2\pi$ of the period ($\omega_Lr'_t/c=2\pi$), which is a turn and not a constant.

## Sentences

Neither file prints a dimensional quantity after the edit — the exercise is ratios only — so neither needs the sentence
(`sentence: absent`, and the sweep passes). Sweep eleven zeros; gate `PASS` on both.
