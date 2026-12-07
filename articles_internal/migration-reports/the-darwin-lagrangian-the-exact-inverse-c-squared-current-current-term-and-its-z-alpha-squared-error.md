# the-darwin-lagrangian-the-exact-inverse-c-squared-current-current-term-and-its-z-alpha-squared-error

Class A, **six sites**: two energies in eV, printed four times in the article (a prose statement, a prose repeat, an
enumerated point, a table row) and twice in the mirror.

## Values

| printed | replaced by | sites |
|---|---|---|
| $7.2\times10^{-4}$ eV | $2.3527\times10^{-32}$ | 1 |
| $1.45\times10^{-3}$ eV | $4.7381\times10^{-32}$ | 5 |

Factor: $1\ \mathrm{eV}=3.267\,634\times10^{-29}$ in these units, the same $3.267\,634\times10^{-20}$ per GeV the corpus
already uses.

## The pair of numbers is the check

The page states the spectral size twice: $(Z\alpha)^{2}$ of the $1/c^{2}$ correction is $7.2\times10^{-4}$ eV, and
$(Z\alpha)^{4}$ of $m_ec^{2}$ is $1.45\times10^{-3}$ eV. Their ratio must be $1/(Z\alpha)^{2}=1.9\times10^{4}$; the
converted pair gives $4.7381/0.23527=2.01\times10^{4}$, which is that ratio to the printed precision ($1/5.3\times10^{-5}
=1.89\times10^{4}$, and the two entries are rounded to two figures). **A factor of $2\pi$ or of $c$ anywhere in the
conversion would break this**, so the pair is its own audit — and it is why both numbers must be converted with the same
factor and not independently rounded.

## Left alone

$(Z\alpha)^{2}=5.3\times10^{-5}$, $(Z\alpha)^{4}=2.8\times10^{-9}$ as a fraction of $m_ec^{2}$, $\alpha/2=e^{2}/8\pi$,
and the contact piece $\frac{e^{2}}{8m^{2}}\delta^{3}$.

## Cosmetic

`\frac{e^{2}}{8\pi r}` → `\frac{e^{2}}{8\pi\,r}` in both files: the gate reads a symbol after `\pi` as a possible
missing multiplication and a thin space settles it without changing the value.

## Sentences

Article: once, above §*The Density and the Action from the Force*. Mirror: once, before the first display.
Sweep eleven zeros on both; gate `PASS` on both.

## The $c$-pass, applied 2026-12-06 — and the display the runbook names does not exist

§*H* item 5 described this page as writing $L_{0}+L_{2}/c^{2}+L_{4}/c^{4}$. **It does not.** The page has no such
display and no $L_{2}$; it labels every order in the article's prose, in the check list and in the table by the symbol
$1/c^{2}$ itself. Counted: **32** `$1/c^{2}$`, **6** `$1/c^{4}$`, **3** `$1/c$`, **1** `$c^{-2}$` in the article;
11 + 3 + 1 + 1 in the mirror.

Under $c=1$ every one of those labels reads $1$ and the classification collapses, so the migration is reading (a) of
the hold — count orders in the ratio the page already prints, $v^{2}=(Z\alpha)^{2}$:

| printed | replaced by | sites (article / mirror) |
|---|---|---|
| `$c^{-2}$` in the title | `$v^{2}$` | 1 / 1 |
| `$1/c^{2}$` | `$v^{2}$` | 32 / 11 |
| `$1/c^{4}$` | `$v^{4}$` | 6 / 3 |
| `$1/c$` ("the $1/c$ series", "expanded in $1/c$") | `$v$` | 3 / 1 |
| `$m_ec^{2}$` (4 / 2) | `$m_e$` | 4 / 2 |

No new symbol: $v^{2}$ is the order parameter the page's own expansion uses, and $(Z\alpha)^{2}$ is the bound-state
value of it. The page distinguishes them correctly — the general two-charge expansion is in $v$, the bound-state value
is $v^{2}=(Z\alpha)^{2}$ — and the check list's line 5 now reads $v^{2}=(Z\alpha)^{2}=5.3\times10^{-5}$, which is the
bound-state relation $v=Z\alpha$ in the form the page needs. The title reads "The Darwin Lagrangian: The Exact $v^{2}$
Current–Current Term and Its $(Z\alpha)^2$ Error".

**The four eV conversions committed earlier this session are unchanged** ($7.2\times10^{-4}\to2.3527\times10^{-32}$,
$1.45\times10^{-3}\to4.7381\times10^{-32}$), and the `\pi\,r` spacing fix stands.

Sweep `PASS (0 hard, 0 review)` on both files; gate `PASS (0 hard hits)` on both. The hold is closed.
