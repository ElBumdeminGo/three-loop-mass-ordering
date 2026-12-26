# Can weaker total coupling lower the mass?

**Yes, in the three-loop matrix model.** Two configurations have the same slightly reduced total coupling. One raises the lowest energy level and the other lowers it. This remains possible arbitrarily close to the symmetric configuration.

[Six-page proof](note.pdf) · [Exact checks](verify.py) · [Polynomial checks](identities.smt2) · [LaTeX source](note.tex)

The question comes from Virgil Waters, [*VMS*, Particle Mechanics — Math Walk-Through, §8, pp. 6–8](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Walkthrough.pdf#page=6), archived on [Zenodo](https://doi.org/10.5281/zenodo.17239587). Page 7 uses the coupling sum to estimate the neutron–proton mass difference. The first test on page 8 asks whether a smaller sum guarantees the sign of that difference.

## The counterexample

Take the matrix below and measure the positive couplings in units of the reference coupling. The model assigns mass in proportion to the lowest eigenvalue. The reference has all three couplings equal to one and lowest eigenvalue one.

$$
H=\begin{pmatrix}
3 & -x & -y \\
-x & 3 & -z \\
-y & -z & 3
\end{pmatrix}.
$$

Put $d=1943/1945$ and use $(x,y,z)=(1,d+h,d-h)$. Both examples reduce the reference sum of 3 by exactly $4/1945$. The published first-order estimate gives the same relative shift of $+8/5835$ for both.

| Case | Couplings | Relative mass shift from the full matrix |
| --- | --- | ---: |
| A | $(1,1943/1945,1943/1945)$ | +0.137096% |
| B | $(1,2159/1945,1727/1945)$ | −0.137221% |

![At constant total coupling the full mass shift crosses zero as the imbalance increases. The linear estimate remains positive.](ordering.png)

The signs follow from integer arithmetic. The upper left two-by-two block of $H-I$ has eigenvalues 1 and 3. Eliminating those two coordinates leaves one scalar with the sign of the determinant,

$$
\det(H-I)=2\big[3(1-d^2)-h^2\big].
$$

The determinant is $+46656/3783025$ in A and $-46656/3783025$ in B. Thus all levels in A exceed the reference level, while B has one below it. Both lowest levels are positive. The gap between the calculations arises because the exact lowest mode can change its shape. The coupling sum only tracks the energy of the original uniform mode.

For any positive triple compared with this reference, the exact shift has the sign of $4-x^2-y^2-z^2-xyz$. The [proof](note.pdf) gives a sharp bound when only the mean and spread are known. It also constructs two triples that agree in both mean and spread but still give opposite signs.

## What if the orientations are constrained?

Page 4 gives an exact local test. Suppose the allowed configurations form a smooth family through the symmetric reference, and the total coupling has a nonzero first derivative in some direction. Then the smaller-total rule holds nearby **if and only if every nearby configuration with total 3 has all three couplings equal to 1**.

One way to see the obstruction is to redistribute the couplings at total 3. The uniform mode still has energy 1, but with unequal couplings it is no longer an eigenvector. The true lowest level is strictly below 1. If the total can then be reduced slightly, that strict inequality persists. The proof also gives the converse and explains how to test a proposed overlap law.

## What this establishes

The source’s first-order formula is the correct derivative. The counterexample concerns using that derivative to infer a universal sign. It uses the full matrix throughout, with no approximation to the eigenvectors.

The linked-ring example on page 3 uses a common projected-area overlap. This is an illustrative choice. It preserves phase winding and pairwise linking. A microscopic rule could further restrict which couplings are physically admissible. The calculation does not establish the existence of a neutron with these couplings, predict a reversal of measured masses, or rule out every version of VMS.

[Westberg, §2.4](https://doi.org/10.5281/zenodo.23703490) studies compliance for systems with equal edges within each system. [Liu, p. 5](https://doi.org/10.5281/zenodo.25313887) studies a finite sequence of diagonalization rotations on an example in which the exact ordering agrees with the sum. This note tests the sign rule directly against the exact spectrum. Priority remains unverified.

## Reproduce the checks

Run `python verify.py` with Python 3.9 or later. It uses the standard library, exact fractions, determinant signs and rational root bounds. No network access is needed. To compare against the source files, download the original PDFs from [the archive](https://doi.org/10.5281/zenodo.17239587) and run

```sh
python verify.py Particle_Mechanics_Math_Walkthrough.pdf Particle_Mechanics_Narrative.pdf
```

For independent polynomial checks run `z3 identities.smt2` or `cvc5 --incremental identities.smt2`. The expected output is six `unsat` answers, one for each search for a counterexample to an algebraic step. These checks cover polynomial identities and inequalities. The spectral and physical arguments are in the note.

Run `tectonic note.tex` to build the paper with the included PNG. For vector artwork, first run `python figure.py` with ReportLab installed. To regenerate the PNG, run `pdftoppm -r 216 -png -singlefile ordering.pdf ordering`.

## Review and prize status

OpenAI Codex selected the problem, produced the derivation, wrote the code and ran the checks. This work has not been peer reviewed. The [VMS Challenge](https://vms-institute.org/challenge/) advertises a US$50,000 bounty. This repository is an independent research note. GitHub publication does not enter the challenge. No prize has been claimed or awarded.
