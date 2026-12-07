# electromagnetism-in-media-the-local-complex-structure-at-work

Class A, **ten sites in one file**. The mirror was clean and is untouched except for the `\pi` spacing sweep.

The five hits are all the same defect: **the page describes its quantities in SI**, which under these units is not a
description of anything — `in metres`, `in volts per metre`, `in amperes per metre`, `in ohms`, and the blanket claim
"every displayed quantity in SI units of integer dimension".

## The rewrites, in the order they occur

| printed | replaced by |
|---|---|
| "$r'_t$ the temporal length in metres" | "$r'_t$ the temporal length, a number in these units" |
| "Both are electric field strengths, in volts per metre" | "Both are electric field strengths in the frame's field dimension" |
| "keeps every displayed quantity in SI units of integer dimension" | "keeps every displayed quantity homogeneous, in integer powers of the frame's dimensions" |
| "$\vec{\mathcal E}$ in volts per metre, $\vec{\mathcal H}$ in amperes per metre, $Z_\star$ in ohms, the sources in volts per square metre and amperes per square metre" | "$\vec{\mathcal E}$ and $c\vec B$ share the field's dimension, $\vec{\mathcal H}$ is $\vec B$ over the medium's permeability, $Z_\star$ is the ratio of the two, and the two sources share one power of the inverse length" |
| "$Z_\star$ … the constant in ohms that puts $Z_\star\vec{\mathcal H}$ in volts per metre beside $\vec{\mathcal E}$" | "$Z_\star$ … the impedance ratio that puts $Z_\star\vec{\mathcal H}$ in the same dimension as $\vec{\mathcal E}$" |

## What was deliberately not done

**No number on the page changes.** The article is a structural one: it says the medium supplies $c=1/\sqrt{\epsilon\mu}$
and $Z=\sqrt{\mu/\epsilon}$, and every quantity it names is a symbol. So the migration here is a change of *vocabulary* —
naming the frame's dimensions instead of the SI ones — and the equations are untouched. That is a different job from the
usual site, and worth stating because a reader comparing the diff expects digits.

**$Z_\star$ is not set to $1$.** The vacuum impedance is a number in these units, but $\mu_\star$ and $\epsilon_\star$
are the medium's, so $Z_\star$ is a ratio that varies from material to material. Setting it to one would be the
$c=1$ mistake applied to a medium.

## Sentences

Article: once, before the first `##` section. Mirror: none needed (no number in it).
Sweep eleven zeros on both; gate `PASS` on both.
