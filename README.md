# Upper Set Sort

[![DOI](https://img.shields.io/badge/DOI-10.13140%2FRG.2.2.26726.46409-blue)](https://doi.org/10.13140/RG.2.2.26726.46409)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Upper Set Sort** is a comparison-based sorting algorithm that transforms ordering into a frequency-counting problem via exhaustive pairwise comparison expansion.

Rather than maintaining an explicit rank counter, the algorithm materializes each satisfied inequality $a_i \le a_j$ by appending $a_i$ to an auxiliary multiset $R$. Because the normalized frequency of each distinct element $v$ equals the cardinality of its upper set $G(v) = \{j \mid v \le a_j\}$, the resulting frequency distribution directly encodes the sorted sequence.

## Technical Note
* **Preprint / Technical Note:** [Read on ResearchGate](https://www.researchgate.net/publication/419222741_Upper_Set_Sort_Frequency-Induced_Ordering_via_Pairwise_Comparison_Expansion)
* **DOI:** [10.13140/RG.2.2.26726.46409](https://doi.org/10.13140/RG.2.2.26726.46409)
* **Author:** Waqar Farooq Ganai

## Algorithm Overview
Given an array $A = [a_1, a_2, \dots, a_n]$:
1. **Expansion Phase:** For all pairs $(i, j) \in \{1, \dots, n\}^2$, if $a_i \le a_j$, append $a_i$ to the raw array $R$.
2. **Frequency & Rank Extraction:** For each distinct value $v \in A$ with multiplicity $k(v)$ and frequency $f_R(v)$ in $R$, compute the normalized rank score:
   $$m(v) = \frac{f_R(v)}{k(v)}$$
3. **Reconstruction Phase:** Order distinct elements in strictly decreasing order of $m(v)$, and append each $v$ exactly $k(v)$ times to the output array $B$.

## Complexity
| Metric | Complexity | Notes |
| :--- | :---: | :--- |
| **Time Complexity** | $\Theta(n^2)$ | Exhaustive $n^2$ pairwise comparisons |
| **Auxiliary Space** | $\Theta(n^2)$ | $\vert{}R\vert{} = \frac{n(n+1)}{2}$ (distinct) up to $n^2$ (all equal) |

*Note: Upper Set Sort is formally equivalent to classical Comparison Counting Sort (Rank Sort) with physical multiset expansion replacing $O(n)$ integer counters. It is intended as a didactic and mathematical formulation rather than a production sorting algorithm.*

## Usage
Run the interactive script directly:
```bash
python upper_set_sort.py
