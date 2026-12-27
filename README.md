# Three new covering design upper bounds

New upper bounds for covering numbers C(v,k,t), each below the value listed on
coveringrepository.com on 27 Dec 2026.

| C(v,k,t) | listed 27 Dec 2026 | new bound | file |
|---|---|---|---|
| C(22,10,6) | 701 | **681** | `designs/22,10,6=681.txt` |
| C(29,13,5) | 204 | **197** | `designs/29,13,5=197.txt` |
| C(45,21,5) | 130 | **126** | `designs/45,21,5=126.txt` |

Format: one block per line, points numbered 1..v.

## How they were obtained

All three are derived from designs by Adam Morello (credit below), using the
standard construction: if B is a C(v,k,t) covering and p is a point, the blocks
of B that contain p, with p removed, form a C(v-1,k-1,t-1) covering. Taking p
of lowest degree gives:

- C(23,11,7)=1485 → C(22,10,6)=681 (unchanged after derivation)
- C(30,14,6)=461 → C(29,13,5)=199, then reduced to 197 by local search
- C(46,22,6)=289 → C(45,21,5)=126 (unchanged after derivation)

Changes made to the source designs: one point deleted and the blocks not
containing it dropped; points relabelled to 1..v; for C(29,13,5), blocks
removed or modified by local search.

## Verification

    python3 verify/check.py designs/*.txt

The script checks that each block has k distinct points in 1..v, that no block
is repeated, and that every t-subset of {1..v} lies in some block. Expected
output: `uncovered=0 OK` for all three. A negative control (deleting any block)
makes the check fail.

## Credit and licence

The source designs are from:

> Adam Morello, Covering designs, https://github.com/amorello77/covering-designs, CC BY 4.0

(files `designs/t7/23,11,07,07=1485.txt`, `designs/t6/30,14,06,06=461.txt`,
`designs/t6/46,22,06,06=289.txt`, commit 27ed087).

The design files here are released under CC BY 4.0 as well; the checker is MIT.
