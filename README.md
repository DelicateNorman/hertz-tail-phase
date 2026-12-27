# Does a Hertz pulse remember lattice phase?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each, including equal supervision and computing resources).

[21-page note](proof.pdf) · [Source](proof.md) · [Audit](log.md) · [Selected development records](development.jsonl)

Section 1 asks if the leading negative logarithm of every even log-concave Hertz strain pulse has a nonconstant periodic coefficient. The sphere exponent 3/2 remains open here. The results below are for review.

- Sections 3–10: existence in this class, phase limits, the slope and the correction to the leading exponential.
- Sections 11–14: a separation proof for all powers at least 48.
- Sections 15–18: compactness, finite comparisons and a theoretical stopping rule for the sphere exponent.
- Sections 19–21: exploratory runs, failed controls and references.

## Reproduce the checks

Tested on Python 3.12.3 with assertions enabled, and Linux C++17 with extended long double.

```sh
python -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1
python -B rational.py
python -B large.py
python -B bracket.py
python -B spline.py
g++ -std=c++17 -O3 independent.cpp -o independent
./independent
```

[rational.py](rational.py) and [large.py](large.py) check Section 14 independently. [bracket.py](bracket.py) accepts bounds on negative logarithms for the sphere exponent and tests the implication (16). Its demonstration uses hypothetical bounds. It does not establish them. [spline.py](spline.py) and [independent.cpp](independent.cpp) estimate a very small first harmonic. No numerical profile or approximation rate at 3/2 is certified.

PDF: Pandoc with pdflatex and [layout.tex](layout.tex), A4, 12 pt newtxtext, 1.15 inch margins.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
