# Chvátal–Sankoff Upper Bounds (`q = 25, 26, 27`) with 12-Letter Buffer

Sonny (`GoCheckYourself.org`) · 28 December 2026 · Unrefereed

Three strict upper bounds on the Chvátal–Sankoff constants $\gamma_q$ for $q \in \{25, 26, 27\}$, applying Jiarui Xu's block theorem ([`[Xu2026blocks]`](https://github.com/kryptonite309/lcs-block-bounds/tree/4b9028cb584df88da88f737da1a1ac43468fd8d2), Theorem 5.1 and Lemma 7.1) with newly computed integer block laws (length $\le 8$, $L = 3q + 54$, $\lambda = (3q + 54)/32$) and a twelve-letter lookahead buffer (vs. nine in Xu's Table 2). Companion to [`q = 13, 14, 15`](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12/tree/b0d607e605acd23c08f8711e86fe2140327975d6), [`q = 19, 20, 21`](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12-q19-21/tree/9175373ab3348af2a8a88bf622dab6fa176b98c1), and [`q = 16, 17, 18, 22, 23, 24`](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12-q16-18-22-24/tree/2c75f23f2eaac3fd1639ae52b2bb6759108c159b). No upstream numerical witness is imported.

## Bounds

| Letters ($q$) | $\lambda$ | Xu eq. (8) floor | Exact upper bound | Strict upper bound (`*`) |
| ---: | ---: | ---: | --- | ---: |
| 25 | `129/32` | `0.3522279` | `35043840899557/100000000000000` | `0.35043840899558` |
| 26 | `132/32` | `0.3461646` | `447889289003593/1300000000000000` | `0.34453022231046` |
| 27 | `135/32` | `0.3404218` | `33892539504651/100000000000000` | `0.33892539504652` |

For each alphabet, two independent C++17 integer checkers (`check.cpp` and `independent.cpp`) verify `2,605` nonnegative integer laws (including `1,050` five-distinct-letter length-8 patterns), `2,419,783` local threshold inequalities (eq. (19), $L = 3q + 54$), `820,988` shorter canonical buffer states, and `4,213,597` full length-12 buffer actions, with zero floating-point arithmetic, plus `rate - 1`, absent len-8 action, 5 malformed inputs, `+1` law `00` violation (`q = 25`), and tight boundary control (`tight.py`: `q = 25` row `3696818`, `V - 1` accepted, `V - 2` rejected). See [PROOF.md](PROOF.md). Marked `*` pending independent third-party replay.

## Self-contained offline replay

```sh
sha256sum --strict -c SHA256SUMS.txt
python3 -B -I -S -O -W error verify.py --summary
JOBS=2 python3 -B -I -S -O -W error verify.py
```

Verified locally (`x86_64` Ubuntu Linux, `g++ 15.2.0`, Python `3.14.4`): `20.61s` wall time, `350.3 MiB` peak RSS, matching [replay.log](replay.log) line-for-line.

## Provenance and disclosures

Credits and snapshot SHAs are listed in [SOURCES.md](SOURCES.md). Prepared using the GCY Standard AI-enabled workflow under Sonny's direction (GoCheckYourself.org); Sonny reviewed the claims, references, checksums, and verification outputs and takes responsibility for the submission.
