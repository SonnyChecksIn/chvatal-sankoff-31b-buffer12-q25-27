# Upper bounds with a twelve-letter buffer

For two independent uniform words of length $n$ over $q$ letters let $L_n$ denote their longest common subsequence length and $\gamma_q=\lim_n E[L_n]/n$. We obtain these candidates.

| q | λ | rate numerator over 100000000000000 | exact upper bound | strict upper bound |
|---:|---:|---:|---:|---:|
| 25 | 129/32 | 18918840899557 | 35043840899557/100000000000000 | 0.35043840899558 |
| 26 | 132/32 | 18587637615661 | 447889289003593/1300000000000000 | 0.34453022231046 |
| 27 | 135/32 | 18267539504651 | 33892539504651/100000000000000 | 0.33892539504652 |

## Basis and change

This application uses Xu, [Upper bounds for random common subsequences from local letter repetitions](https://github.com/kryptonite309/lcs-block-bounds/blob/4b9028cb584df88da88f737da1a1ac43468fd8d2/block-bounds.pdf), Theorem 5.1, Lemma 7.1 and equations (17) through (25), especially the integer e in (19). Xu's Table 2 uses a buffer of nine. We retain the maximum paid block length eight, and inspect twelve letters before each action. This lets the decision account for more repeats straddling a cut. To limit the search we supply every pattern through length seven and selected patterns at length eight. For each of the three alphabets include all with at least five distinct symbols and the 105 pair partitions. Each file has 2605 laws. Use L=3q+54. The length-eight set includes 1050 patterns with exactly five distinct letters. A shorter buffer of nine guided the choice of L. The proof uses only the displayed rational values and the complete twelve-letter checks. The singleton remains available. This application uses the mathematical block theorem. No optimality is asserted.

## Local hypothesis of the cited theorem

For each candidate block $w$ of length $k$, index its law by binary strings $b$. Bit zero of a file index is the first position. For each binary vector $c$, write $B_i,C_i$ for the first $i$ bit sums of $b,c$ respectively. Include the zero prefix. Define
$$h=\max_i(B_i-C_i),\quad g=h+C_k-B_k,\quad
a=|\{w_i:1\le i\le k,\ B_{i-1}-C_i=h\}|.$$
The braces denote distinct letters. For each integer $e$ from 0 to $C_k$, check
$$\sum_{b:g\ge e}m_b(32a-L\mathbf1_{h>0})\le0.$$
Here $m_b$ are nonnegative integers with positive sum $M$. Define $N=\sum_b m_bB_k$. This is exactly the block test multiplied by 32, with $\lambda=L/32$. Theorem 5.1 then bounds the expected score against a **fixed** target partition by $\lambda n/q+\sum N/M$ over blocks. This is why looking ahead in the target is valid. The other random word is independent. No independence between the chosen blocks is required.

check.cpp scans the difference of prefix sums to identify the active indices. Subtract the next c bit first, mark an index when the difference equals the running maximum, then add the b bit. When a new maximum is reached all older marks must be discarded. Grouping contributions by g and taking reverse sums checks every threshold e. independent.cpp instead stores explicit prefix sums, computes the maximum first and then tests every position and every applicable threshold directly.

## Global certificate

Put $S=10^{14}$ and let $R$ denote the rate numerator in the table. Canonicalize by naming letters in order of first occurrence, beginning at zero. There are 4,213,597 words at length twelve and 820,988 shorter words including the empty word. All are realizable since $q\ge12$. If a shorter word u has d letters, append each old letter with probability $1/q$ and a fresh label with probability $(q-d)/q$. Construct integer potentials V of shorter words in descending length by rounding the expected next V upward. For each full word $w=uv$ choose a nonempty prefix u of length $j\le8$ with a supplied law. Require
$$SN\le M(V(w)+jR-V([v])).$$
Brackets mean canonicalization. This is the only condition on the full potentials besides their finite range.

Start empty. Read a new uniform target letter whenever the buffer is short. Whenever full, pay the prefix cost, delete it and rename the suffix. The quantity
$$ S\,\text{accumulated cost} - R\,\text{number deleted} + V(\text{current buffer}) $$
has nonpositive conditional drift at each operation. Every read exposes a new independent target letter. There are at most $2n$ operations before the last full buffer is processed. Hence the expected cost through that time is at most $nR/S+(V(\varnothing)-\min V)/S$. Finishing with singletons costs at most eleven. Apply the fixed-target inequality and divide by n. This gives $\gamma_q\le\lambda/q+R/S$. The endpoint check uses rational numbers. Strict decimals are rounded outward.

## Construction and verification

Each .law line is a canonical prefix and $2^k$ decimal weights. For discovery, ../search/block.py uses SciPy HiGHS, rounds at scale $2^{45}$, and adds a common integer sufficient to remove positive row violations and any negative coordinates. The all-ones row sums must be nonpositive, and rows of sum zero must already be feasible. Only the final integer laws are trusted after checking. Optional regeneration on Linux from a fresh directory uses `OPENBLAS_NUM_THREADS=1 python3 /path/to/search/block.py 26 4`. Repeat for other q. The q=25 local test only uses the alphabet size through L=129, which coincides with the earlier parameter for q=24. That file reuses 1555 integer laws and adds the 1050 five-letter patterns. Each law and every alphabet-dependent global inequality is checked at q=25. The q=26 and 27 files were computed afresh. File order and solver differences may affect the search transcript. Versions here were SciPy 1.17.0 and NumPy 2.3.5. Floating solver versions may yield other witnesses.

The larger potential table is encoded procedurally. Start all full potentials at zero. Extend short potentials by ceiling averages. For each full state add the minimum over its available actions of
$$ \left\lceil\frac{\lceil SN/M\rceil+V([v])-V(w)}{j}\right\rceil .$$
Then subtract the first full state's new value everywhere on that level. Repeat 142 times. The implementation uses a large sentinel for absent actions during construction only. After the final extension the verifier uses exclusively available actions, takes the first minimizing one and recomputes the maximum rate over these choices. No convergence or rounding assumptions are required. The actual inequalities are checked at the end. At most $2^{47}$ law mass and coefficients of magnitude at most 256 keep the sums in signed 64 bits. Potentials stay within $100S$ by an explicit check, averages have at most 27 terms, and cross-products involving M use signed 128 bits. The proof run uses no floats.

check.cpp emits V and the action, in lexicographic order of length-twelve canonical words, as signed 64-bit little-endian and unsigned 8-bit fields per word. verify.py checks the digest of this temporary file before the second pass. independent.cpp uses a different ranking algorithm. With d labels already seen, the number of length-t continuations is $F(t,d)=dF(t-1,d)+F(t-1,d+1)$ with $F(0,d)=1$. Each skipped label below the current choice has $F(t-1,d)$ completions. This reconstructs suffix addresses independently. The second pass uses the supplied action only, recomputes shorter potentials, and tests the exact cross-product above. The replay then removes temporary files. A hash alone would not validate these inequalities.

All checks are computation within one investigation. There has been no external review or formal verification of this extension.

## Comparing the three certificates to Xu’s general formula

We compare with the entire admissible family in Theorem 1.3, equation (8). This comparison does not prove priority among all methods. Write u = 1/(1+λ), z = u(1-u)^d and b = z(1-(d+1)u)/(1-z). For d ≤ λ, b is nonnegative and at most u, since z ≤ u and 1-(d+1)u ≤ 1-z. The geometric weights sum to at most one, so the right side is at least λ/q, which suffices from λ = 12 on.

On each half-open cell [L,R) of length 1/1000 in [1,12), include all d through floor(L). The minimum right side at fixed λ uses all admissible d. The function z = λ^d/(1+λ)^(d+1) is nonincreasing for λ ≥ d. Bound z/(1-z) above at L and the other nonnegative factor of b above at R. Bound the two positive summands below by L/q and 1/(1+R). Taking the minimum of these rational lower bounds and 12/q, then rounding down to seven places, gives the comparison floor in the log. This is a lower bound on a family of upper estimates, not a lower bound on the LCS constant.


## Negative controls

For each alphabet the independent checker rejects reducing R by one while holding the proposed actions and potentials fixed. The first canonical full word is constant and lacks a length-eight law. Forcing this otherwise in-range action must fail. For q=25, add one to the first mass in the law for 00. At c=2 and e=1 the left side 32m₀−129m₁ changes from −25 to +7. Both programs must reject this mutation. The second receives the original action file after hash verification. Five malformed or infeasible inputs are also tested.

For a separate boundary test at q=25 use zero-based row 3696818, word 012340111122. The chosen length is 2, V=113694200708271, and V+jR−V(suffix)=39751552795039. The exact cross-product slack is 60874608084604 with M=35184372088836. It lies strictly between M and 2M. The renamed suffix 0123444400 cannot extend to the mutated word, so the potential of this suffix is unchanged by lowering that full V. All other full rows can only benefit from lower continuation values. The independent checker accepts V−1 and rejects V−2. The driver compares both outcomes to tight.log.
