"""
EXAMPLE(S)
Bishops: [(0, 0), (2, 2), (1, 2), (3, 0)]
This would look like this:

x . . . .
. . x . .
. . x . .
x . . . .
. . . . .

    (0, 0), (2, 2), (1, 2), (3, 0)]
x-y.  0.      0.      -1.     3
x+y   0.      4.       3      3
numOfPairs = 2
tl-br: {
0: 2,    --> 1
-1: 1,
3: 1
}

tr-bl: {
0: 1,
4: 1,
3: 2 -----> 1
}
In this case, there are 2 pairs of bishops attacking each other.
"""


# n * (n-1) // 2
def numberOfBishops(bishops):
    numOfPairs = 0
    mp_tl_br = {}
    mp_bl_tr = {}

    tl_br = []  # x - y
    bl_tr = []  # x + y
    for bishop in bishops:
        tl_br.append(bishop[0] - bishop[1])
        bl_tr.append(bishop[0] + bishop[1])

    for i in range(len(bishops)):
        mp_tl_br[tl_br[i]] = mp_tl_br.get(tl_br[i], 0) + 1
        mp_bl_tr[bl_tr[i]] = mp_bl_tr.get(bl_tr[i], 0) + 1

    for value in mp_tl_br.values():
        if value >= 2:
            numOfPairs += value * (value - 1) // 2

    for value in mp_bl_tr.values():
        if value >= 2:
            numOfPairs += value * (value - 1) // 2

    return numOfPairs


arr = [(0, 0), (2, 2), (1, 2), (3, 0)]
print(numberOfBishops(arr))
