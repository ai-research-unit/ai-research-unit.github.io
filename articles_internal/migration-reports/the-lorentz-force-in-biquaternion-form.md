# the-lorentz-force-in-biquaternion-form

Class A singleton (one unit shape), but the page is 699 lines and carries the most `c` in the corpus. Committed on
`migrate/ratios`.

## Values

None. The sweep's hit was a unit **named**, not a number measured: "$\rho_E/\epsilon = \mathrm{div}\,\vec E$,
$c\,\rho_H$, $c\,\mu\,\vec j_E$ and $\vec j_H$ are all in $\mathrm{V\,m^{-2}}$, the unit of $\tilde F$ over a metre".

| before | after | site |
|---|---|---|
| "are all in $\mathrm{V\,m^{-2}}$, the unit of $\tilde F$ over a metre, so the four coefficients of the element share it" | "are each a field strength divided by a length, so the four coefficients of the element share one dimension" | §*The Power–Force Density Biquaternion* |

The sentence exists to say the four coefficients share one dimension. Naming volts per square metre was incidental,
and with $\epsilon_0 = \mu_0 = 1$ the Planck field unit is the only one left, so the sentence now says what it needs
to say. Nothing else in the sentence moved: "the speed of light carries the two conversions, and the impedance is
never named: it is $c\,\mu$, which is also $1/(c\,\epsilon)$" is kept, because on this page $c$ survives (below).

## Constants replaced

**$c_0$, and only $c_0$.** The notation table carried the vacuum constant as $c_0 = 1/\sqrt{\epsilon_0\mu_0}$; with
$\epsilon_0=\mu_0=1$ it reads

| before | after |
|---|---|
| $c_0 = 1/\sqrt{\epsilon_0\mu_0}$ | $c_0 = 1$, from $\epsilon_0 = \mu_0 = 1$ |

**Why the letter $c$ is not deleted on this page.** This is the one page in the corpus where $c$ is not the anchor.
The page distinguishes them itself, in two rows of its own notation table:

- $c = 1/\sqrt{\epsilon\mu}$ — "speed of light in the medium";
- $c_0 = 1/\sqrt{\epsilon_0\mu_0}$ — "speed of light in vacuum".

So $c$ on this page is a *material* number, like $\epsilon$ and $\mu$: in vacuum it equals $1$, in a medium it is
$1/\sqrt{\epsilon\mu}$. Deleting it would assert $\epsilon\mu=1$ for every medium the page discusses, which is the
one claim the page's density section is built to make. The constants that are anchors here are $\epsilon_0$, $\mu_0$
and $c_0$, all three now $1$; the letters $\epsilon$, $\mu$, $c$ stay as the material parameters the section is
about. This is the "letter is already converted" rule, not an exemption: a letter carries no unit.

**One issue this leaves, recorded rather than silently fixed.** The same letter $c$ is used inside $\gamma =
1/\sqrt{1-\vec v^2/c^2}$ and the mass shell, where special relativity requires the *vacuum* speed. Under the page's
own convention those formulas are exact in vacuum ($c=1$) and loose in a medium. Migrating by deleting $c$ there
would make the Lorenz factor's speed the medium speed by definition, which is a physics change, not a unit change.
Left as written; flagged in the runbook's corrections.

## Convention sentence

**Not needed.** After the unit phrase is gone the page measures nothing: its numbers are "residuals at machine
precision", "the factor of $i$", and the four coefficients — ratios and integers, no Planck number. The sweep
reports `sentence: absent` for both files, and the pair passes.

## What was left

- $\epsilon$, $\mu$, $c$, $c_0$, $\vec D = \epsilon\vec E$, $\vec B = \mu\vec H$: material parameters and the one
  vacuum letter that is now $1$.
- $I_1 = \vec E^2 - c^2\vec B^2$, <span>$I_2$</span>, the eigenvalues $\eta_\pm$: invariants in $c$ (the medium letter).
- The whole §*Power–Force Density*: it reproduces a companion programme's coefficients, and the difference it records
  between the source and the derivation is exactly a factor of $c$ — deleting $c$ there would erase the remark.

Sweep: `0 0 0 0 0 0 0 0 0` in both files. Gate: 0 hard. KaTeX: 466 spans, 0 failed (the ϙ font warnings are the
page's own, present before this commit).
