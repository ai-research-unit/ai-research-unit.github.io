# exercise-the-relativistic-doppler-effect

Class A, 16 units, all of them **lengths and one frequency** — and the first page in the corpus where the quantity
being converted is a *wavelength*, so the table's four rows, its four shifts and its header all move.

## Values

| printed | replaced by | arithmetic |
|---|---|---|
| $\lambda_0=656.281$ nm (three sites: §*statement*, §*solution (a)*, §*numbers*) | $1.61991\times10^{28}$ | $\times2.468\,312\times10^{25}$ per nm |
| $4.568050\times10^{14}$ Hz | $6.17319\times10^{-29}$ | $\times1.351\,385\times10^{-43}$ per Hz |
| $725.545945$ nm / $+69.264945$ nm | $1.79087\times10^{28}$ / $+1.70967\times10^{27}$ | |
| $593.628500$ nm / $-62.652500$ nm | $1.46526\times10^{28}$ / $-1.54646\times10^{27}$ | |
| $652.991350$ nm / $-3.289650$ nm | $1.61179\times10^{28}$ / $-8.11988\times10^{25}$ | |
| $659.587222$ nm / $+3.306222$ nm | $1.62807\times10^{28}$ / $+8.16079\times10^{25}$ | |
| $1136.712$ nm, $378.904$ nm ($\beta=0.5$, both files) | $2.80576\times10^{28}$, $9.35253\times10^{27}$ | |
| $725.546$, $593.629$, $652.991$, $659.587$ (§*numbers*) | the same four values as the table | |
| $\Theta=0.1$ rad | $\Theta=0.1$ | an angle is a ratio |
| header `$\lambda_2$ (nm)` / `Shift (nm)` | `$\lambda_2$` / `Shift` | |

## The structural fact: $\nu=1/\lambda$, and it is the check

In these units $c=1$, so a wavelength and a frequency are **reciprocals**: $1/1.61991\times10^{28}=6.1732\times10^{-29}$,
and the printed $4.568050\times10^{14}$ Hz converts to $6.17319\times10^{-29}$. They agree to five figures, which is
the only independent check the page offers — the two entries ($\mathrm m$ and $\mathrm s$) were derived separately and
must reproduce $c=1$ when multiplied.

The ratios are the untouched part: $1.79087/1.61991=1.10554$, and the table's own $1/0.9045340337=1.10554$. Every one
of the eight rows keeps its ratio to four decimals, which is what "the wavelength column and the ratio column still
disagree by nothing" means.

The shift column is a **difference of lengths**, so it converts with the same entry and the same sign; the four shifts
are no longer $(1-\text{ratio})\times\lambda_0$ in any visible way, but they are still what the page says they are:
$1.79087-1.61991=1.7096\times10^{27}$.

## $c$ is kept, and this is the third page of that class

Line 20 is explicit: "throughout, $c=1/\sqrt{\epsilon\mu}$ is the speed of light **in the medium** and $c_0$ its vacuum
value; the numerical instance is in vacuum". The page's whole apparatus — the four-wavevector
$i\omega/c\,e_t+2\pi\vec\nu$, its norm $-\omega^2/c^2+4\pi^2\nu^2$, the dispersion $2\pi\nu=\omega/c$ — is written so
that the medium stays visible. Setting $c=1$ would make the medium's speed equal the vacuum's and delete the point of
problem 3. So this is `electromagnetism-in-media`'s class: **units migrated, $c$ retained because the constant's
medium value is the subject.** Recorded, not silently done.

One typesetting fix was required by the gate: `2\pi c` is a letter immediately after `\pi`, so it is written
`2\pi\,c` in both files.

## Sentences

Article: one, above §*statement* at the first Planck number. Mirror: one, above the same paragraph. Both `once`;
sweep nine zeros; gate `PASS`.
