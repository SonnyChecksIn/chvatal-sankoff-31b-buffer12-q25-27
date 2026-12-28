# Sources

- Xu, [Upper bounds for random common subsequences from local letter repetitions](https://github.com/kryptonite309/lcs-block-bounds/tree/4b9028cb584df88da88f737da1a1ac43468fd8d2), Theorems 1.3 and 5.1 and Lemma 7.1.
- [31b](https://github.com/teorth/optimizationproblems/blob/main/constants/31b.md), Git blob 5d02bbde8745db09ed245b11f0c3089a9e4244dd. [PR 1612](https://github.com/teorth/optimizationproblems/pull/1612) and [previous buffer laws](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12/tree/b0d607e) plus [q=19..21](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12-q19-21/tree/9175373ab3348af2a8a88bf622dab6fa176b98c1) and [q=16..18, 22..24](https://github.com/SonnyChecksIn/chvatal-sankoff-31b-buffer12-q16-18-22-24/tree/2c75f23f2eaac3fd1639ae52b2bb6759108c159b) for the preceding constructions.

From this directory run `JOBS=1 python3 -B -I -S -O -W error verify.py`. The included laws are the authoritative inputs. Search is optional. No previous archive or download is needed.
