# __Audit SI: Progress__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status.* All 75 articles of §5 of [the audit](audit-SI.html) are repaired. The final scan reports M-eV 0/0, E-eV 6 lines in 2 files, L-nonm 0/0, T-nons 0/0, M-nonkg 0/0, union 2 files. The six residual lines are refusal quotes, listed below with their reasons; each of the two files is a doctrine article that names the refused spelling in order to forbid it.

**Method.** Every converted number was computed in python from the exact 2019 constants, never by hand: $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$, $1\ \mathrm{GeV}/c^{2}=1.782\,661\,921\times10^{-27}\ \mathrm{kg}$, $1\ \mathrm{fm}=10^{-15}\ \mathrm{m}$, $1\ \mathrm{ps}=10^{-12}\ \mathrm{s}$, $T=E/k_B$ with $k_B=1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$. The article's own precision was kept. Each repair was gated by the §4 scan, run from the repository root after the article was finished, and no article was left with a table that mixes kilograms and electronvolts.

**The note.** No article carries a per-article units note. The rule is stated once, in *Physics Units and Common Elements Conventions*, whose doctrine sentence already names the seven base units, the derived units and the refusal of any unit whose definition contains a constant, and whose tables print $c$, $h$, $k_B$ and $e$ at their exact values. The sentence that §6 of the audit asked for in every article was withdrawn on review: repeated in seventy-odd articles it was boilerplate, and it said nothing that the article's own numbers do not say.

## The Articles

| article | lines in §5 | classes | lines cleared | residual | gate |
|---|---|---|---|---|---|
| `the-three-wavenumbers-of-a-particle` | 86 | 45 eV, 39 len, 2 g | 86 | 0 | clean |
| `hadron-structure-from-qcd-the-bound-state-problem` | 47 | 47 eV | 47 | 0 | clean |
| `the-landau-pole-triviality-and-vacuum-stability` | 43 | 43 eV | 43 | 0 | clean |
| `the-hierarchy-problem-and-naturalness` | 40 | 40 eV | 40 | 0 | clean |
| `asymptotic-freedom-and-the-running-of-the-strong-coupling` | 29 | 29 eV | 29 | 0 | clean |
| `electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses` | 27 | 27 eV | 27 | 0 | clean |
| `the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure` | 27 | 10 eV, 17 len | 27 | 0 | clean |
| `what-the-standard-model-does-not-explain-dark-matter-baryogenesis-and-the-sphaleron` | 27 | 26 eV, 1 len | 27 | 0 | clean |
| `jets-the-qcd-cross-section-and-the-infrared-structure` | 25 | 25 eV | 25 | 0 | clean |
| `exercise-the-relativistic-kinematics-of-a-two-body-decay` | 22 | 22 eV | 22 | 0 | clean |
| `the-excitation-ladder-theory-of-flavour` | 20 | 20 eV | 20 | 0 | clean |
| `vacuum-value-normalization-energy-mass-wave-number-and-length` | 20 | 19 eV, 1 len | 18 | 2 legal | gate passes |
| `the-pmns-matrix-and-lepton-mixing` | 19 | 18 eV, 1 len | 19 | 0 | clean |
| `the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus` | 17 | 17 eV | 17 | 0 | clean |
| `the-standard-model-content-quantum-numbers-and-the-nineteen-parameters` | 15 | 15 eV | 15 | 0 | clean |
| `the-scalar-sector-and-the-leptoquark-bounds` | 13 | 13 eV | 13 | 0 | clean |
| `electroweak-precision-observables-the-oblique-parameters-s-t-u` | 12 | 12 eV | 12 | 0 | clean |
| `meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test` | 12 | 8 eV, 4 time | 12 | 0 | clean |
| `the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form` | 12 | 12 eV | 12 | 0 | clean |
| `energy-and-information-four-conservation-laws-from-one-identity` | 11 | 10 eV, 1 eV/c2 | 11 | 0 | clean |
| `the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form` | 11 | 11 eV | 11 | 0 | clean |
| `the-one-coupling-that-returns-the-standard-model` | 10 | 10 eV | 10 | 0 | clean |
| `particle-classification-three-grids-one-name-in-every-cell` | 9 | 9 eV | 9 | 0 | clean |
| `the-parton-model-and-deep-inelastic-scattering` | 9 | 9 eV | 9 | 0 | clean |
| `fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem` | 8 | 8 eV | 8 | 0 | clean |
| `the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form` | 8 | 8 eV | 8 | 0 | clean |
| `exercise-four-momentum-conservation-in-a-collision` | 7 | 7 eV | 7 | 0 | clean |
| `physics-units-and-common-elements-conventions` | 7 | 4 eV, 3 len | 3 | 4 legal | gate passes |
| `the-w-and-z-bosons-in-biquaternionic-form` | 7 | 7 eV | 7 | 0 | clean |
| `lepton-flavour-in-the-primordial-model-nothing-turns-the-lepton` | 6 | 6 eV | 6 | 0 | clean |
| `subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form` | 6 | 6 eV | 6 | 0 | clean |
| `the-parameter-count-as-the-measure-of-the-frameworks-boundary` | 6 | 6 eV | 6 | 0 | clean |
| `the-weak-force-in-biquaternionic-form` | 6 | 6 eV | 6 | 0 | clean |
| `an-introduction-to-flavour` | 5 | 5 eV | 5 | 0 | clean |
| `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form` | 5 | 5 eV | 5 | 0 | clean |
| `the-non-quantum-limit-of-the-biquaternion-model` | 5 | 5 len | 5 | 0 | clean |
| `the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form` | 5 | 2 eV, 3 eV/c2 | 5 | 0 | clean |
| `the-weinberg-angle-and-the-three-neutral-states` | 5 | 5 eV | 5 | 0 | clean |
| `spin-fluid-physics-in-biquaternionic-form` | 4 | 2 eV, 2 len | 4 | 0 | clean |
| `the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant` | 4 | 4 eV | 4 | 0 | clean |
| `the-lagrangian-and-the-higgs-field` | 4 | 4 eV | 4 | 0 | clean |
| `the-lagrangian-and-the-weak-force` | 4 | 4 eV | 4 | 0 | clean |
| `the-proton-in-biquaternionic-form` | 4 | 4 eV | 4 | 0 | clean |
| `causal-dissipative-fluid-physics-in-biquaternionic-form` | 3 | 3 len | 3 | 0 | clean |
| `the-standard-model-and-the-lagrangian-four-sectors-in-one-expression` | 3 | 3 eV | 3 | 0 | clean |
| `ai-physics-review` | 2 | 2 eV | 2 | 0 | clean |
| `dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form` | 2 | 2 eV | 2 | 0 | clean |
| `exercise-plane-wave-solutions-of-the-biquaternion-dirac-equation` | 2 | 1 eV, 1 eV/c2 | 2 | 0 | clean |
| `maxwells-theory-on-non-commutative-spaces-and-quaternions` | 2 | 2 eV | 2 | 0 | clean |
| `moller-scattering-in-biquaternionic-form` | 2 | 2 eV | 2 | 0 | clean |
| `relativistic-mechanics-from-the-dirac-wave` | 2 | 1 eV, 1 len | 2 | 0 | clean |
| `the-breaking-chain-and-the-boson-spectrum` | 2 | 2 eV | 2 | 0 | clean |
| `the-electron-in-biquaternionic-form` | 2 | 1 eV, 1 len | 2 | 0 | clean |
| `the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules` | 2 | 2 eV | 2 | 0 | clean |
| `the-lagrangian-and-the-nonlinear-sigma-model` | 2 | 2 eV | 2 | 0 | clean |
| `the-lagrangian-and-the-w-and-z-bosons` | 2 | 2 eV | 2 | 0 | clean |
| `the-neutron-in-biquaternionic-form` | 2 | 2 eV | 2 | 0 | clean |
| `the-spin-mass-formula-and-the-spectrum-of-elementary-particles-in-biquaternionic-form` | 2 | 2 eV | 2 | 0 | clean |
| `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation` | 2 | 1 eV, 1 len | 2 | 0 | clean |
| `the-two-fluid-model-in-biquaternionic-form` | 2 | 2 eV | 2 | 0 | clean |
| `thomson-and-compton-scattering-the-biquaternion-polarization-algebra` | 2 | 2 eV | 2 | 0 | clean |
| `bhabha-scattering-in-biquaternionic-form` | 1 | 1 eV | 1 | 0 | clean |
| `introduction-to-the-biquaternion-universe` | 1 | 1 eV | 1 | 0 | clean |
| `landau-levels-in-biquaternionic-form` | 1 | 1 eV | 1 | 0 | clean |
| `the-dirac-equation-in-biquaternionic-polar-variables` | 1 | 1 len | 1 | 0 | clean |
| `the-double-slit-experiment-in-biquaternionic-form` | 1 | 1 len | 1 | 0 | clean |
| `the-empirical-status-of-the-biquaternion-framework` | 1 | 1 eV | 1 | 0 | clean |
| `the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case` | 1 | 1 eV | 1 | 0 | clean |
| `the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form` | 1 | 1 eV | 1 | 0 | clean |
| `the-nonlinear-sigma-model-in-biquaternionic-form` | 1 | 1 eV | 1 | 0 | clean |
| `the-quantum-classical-divide-in-the-biquaternion-framework` | 1 | 1 len | 1 | 0 | clean |
| `the-relativistic-exchange-of-information-and-clock-synchronisation-in-biquaternionic-form` | 1 | 1 len | 1 | 0 | clean |
| `wave-particle-duality-and-the-fourier-transform` | 1 | 1 len | 1 | 0 | clean |
| `zitterbewegung-in-biquaternionic-form` | 1 | 1 eV | 1 | 0 | clean |

Total deviating lines in the worklist: 725. Lines cleared: 719. Residual: 6.

## The Residual Lines, and Why Each Is Legal

| file | line | what it is |
|---|---|---|
| `physics-units-and-common-elements-conventions` | 72 | the definition $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$ and the femtometre, printed inside the sentence that refuses both |
| `physics-units-and-common-elements-conventions` | 74 | the bare mass the paragraph refuses, $m=0.511\ \mathrm{MeV}$, quoted to be marked a defect |
| `physics-units-and-common-elements-conventions` | 78 | the root in an energy unit, $\sqrt{m_e}=0.714\,842\ \mathrm{MeV}^{1/2}$, quoted as the refused spelling |
| `physics-units-and-common-elements-conventions` | 128 | the same refused mass, quoted once more in the paragraph that states the legal writing beside it |
| `vacuum-value-normalization-energy-mass-wave-number-and-length` | 13 | the prose that names the bare number of MeV as the $c=1$ declaration |
| `vacuum-value-normalization-energy-mass-wave-number-and-length` | 204 | rule 5 of the doctrine, quoting $\sqrt{m_e}=0.714\,842\ \mathrm{MeV}^{1/2}$ as the refused form |

Every other electronvolt, femtometre, picosecond and gram in the corpus is gone.

## The Review Pass

After the worklist closed, every conversion was re-checked against the exact constants and against the article's own neighbouring numbers. Ten defects were found and repaired. None of them shows in the §4 scan, whose classes were already at zero: each is a wrong number, a wrong derived unit or a wrong symbol, which is where a unit repair hides its errors.

| article | defect | repair |
|---|---|---|
| `the-w-and-z-bosons-in-biquaternionic-form` | the $M_W$ and $M_Z$ uncertainties had been converted with the exponent of the mass, $2.1\times10^{-28}$ and $3.7\times10^{-29}$ kg | $2.1\times10^{-29}$ and $3.7\times10^{-30}$ kg |
| `the-parameter-count-as-the-measure-of-the-frameworks-boundary` | the Higgs mass read $2.2303\times10^{-25}$ kg, off the §3 value in the fourth figure | $2.2299\times10^{-25}$ kg |
| `the-lagrangian-and-the-weak-force` | the Fermi constant read $1.86874\times10^{-15}$ J$^{-2}$, which multiplies by $1.602\times10^{-10}$ instead of dividing by its square, and carried a stray `$$` | $4.544\times10^{14}$ J$^{-2}$ |
| `subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form` | an energy symbol carried a mass unit, $m_ec^{2}=9.11\times10^{-31}$ kg | $m_e=9.11\times10^{-31}$ kg, twice |
| `the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form` | the energy table had been converted as MeV when the numbers are eV, so every cell was $10^{6}$ too large and the table contradicted its own $mc^{2}=8.187\times10^{-14}$ J | the four rows recomputed from the electronvolt values, $8.1875\times10^{-14}$ J at $\beta=0.01$ |
| `what-the-standard-model-does-not-explain-dark-matter-baryogenesis-and-the-sphaleron` | three cross-sections in cm$^{2}$ and one in picobarns, the §6 table's own example among them | $4\times10^{-37}$, $2.6\times10^{-51}$ and $2.6\times10^{-51}$ m$^{2}$, and the ratio display below them |
| `thomson-and-compton-scattering-the-biquaternion-polarization-algebra` | the Thomson cross-section in barns, and a stray `\;}` in the display | $6.6524587\times10^{-29}$ m$^{2}$, four places |
| `the-weak-force-in-biquaternionic-form` | the muon lifetime in microseconds and in $\mu\mathrm{s}$ | $2.1873\times10^{-6}$ and $2.1969811\times10^{-6}$ s |
| `moller-scattering-in-biquaternionic-form` | a product written in the unit "kg J" with a number that belongs to GeV$^{2}$ | $m_ec^{2}E_{\mathrm{beam}}\sim2.6\times10^{-22}$ J$^{2}$ |
| `the-three-wavenumbers-of-a-particle` | a length in $\mu\mathrm{m}$ | $1\times10^{-6}$ m |

**Outside the worklist, repaired too.** Two prefixed units survived in physics articles that §5 does not list, because no scan class covers them. They were repaired on the same rule. $29.79$ km/s and $30$ km/s in *The Lorentz Transformation as a Biquaternionic Rotation* became $2.979\times10^{4}$ and $3.0\times10^{4}$ m s$^{-1}$; $42.577$ MHz T$^{-1}$ and $28.025$ GHz T$^{-1}$ in *Larmor Precession and the Classical Magnetic Moment* became $4.2577\times10^{7}$ and $2.8025\times10^{10}$ s$^{-1}$ T$^{-1}$, with the $1$ T frequency written $2.6752\times10^{8}$ s$^{-1}$. Arcseconds remain in the Lorentz article: angle is not one of the quantities §1 lists, and the second is defined by a frequency rather than by an angle.

## What the Repair Changed Beyond the Unit Token

- **Temperatures** in the sphaleron and excitation-ladder articles became kelvin through $T=E/k_B$, and the Boltzmann-suppressed exponent was written $E/(k_BT)$ so that it stays a number.
- **Squared units**: $\mathrm{GeV}^{2}$ became $\mathrm{kg}^{2}$ or $\mathrm{J}^{2}$ according to whether the quantity was a mass squared or an energy squared, and $\mathrm{GeV}^{-2}$ in the Fermi coupling became $\mathrm{J}^{-2}$ with the value $4.544\times10^{14}$.
- **Energy densities**: $\mathrm{GeV}^{4}$ in the vacuum-energy displays became $\mathrm{J\,m^{-3}}$.
- **Doctrine**: *Physics Units and Common Elements Conventions* now refuses the electronvolt for an energy as well as for a mass, and *Vacuum Value Normalization* rule 2 was rewritten from "an energy may be quoted in electronvolts" to "an energy is written in joules"; its $hc$ is $1.986\,445\,86\times10^{-25}\ \mathrm{J\,m}$.
- **Tables** were converted cell by cell where the unit stood in the header: the $Z$ partial widths of the Weinberg article, the relativistic energy table of the non-relativistic-limit article, and the lepton masses of the excitation ladder.
