import os
import sys

# '.' 'S' 'E' -> '1' (open), '#' -> '0' (wall); int(bytes, 2) packs a
# row into one Python int bitmask, least-significant bit = column 0
# (rows are reversed before parsing so the first char lands on bit 0).
_TR = bytes.maketrans(b".#SE", b"1011")


def _shortest(op, sr, sc, er, ec, R, C):
    """Flat bitset bidirectional BFS. One Python int holds the whole grid,
    bit r*C+c = cell (r, c). One layer expands with a handful of big-int
    ops in C: horizontal shifts masked against row wrap, vertical shifts
    by C. Returns the fewest steps S->E, or -1 when unreachable."""
    nbits = R * C
    allbits = (1 << nbits) - 1
    col0 = allbits // ((1 << C) - 1)  # bits with c == 0
    mr = allbits ^ col0  # keep c != 0: right move (<<1) without row wrap
    ml = allbits ^ (col0 << (C - 1))  # keep c != C-1: left move (>>1)
    sbit = 1 << (sr * C + sc)
    ebit = 1 << (er * C + ec)
    vs = sbit
    ve = ebit
    fs = sbit
    fe = ebit
    ds = 0
    de = 0
    ss = 1
    se = 1
    while True:
        if ss <= se:
            ds += 1
            x = ((((fs << 1) & mr) | ((fs >> 1) & ml)
                  | (fs << C) | (fs >> C)) & op & ~vs)
            if x & ve:
                return ds + de
            if not x:
                return -1
            vs |= x
            fs = x
            ss = x.bit_count()
        else:
            de += 1
            x = ((((fe << 1) & mr) | ((fe >> 1) & ml)
                  | (fe << C) | (fe >> C)) & op & ~ve)
            if x & vs:
                return ds + de
            if not x:
                return -1
            ve |= x
            fe = x
            se = x.bit_count()


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    i = 1
    out = []
    for _ in range(t):
        r, c = lines[i].split()
        R = int(r)
        C = int(c)
        i += 1
        op = 0
        sh = 0
        sr = sc = er = ec = -1
        for rr in range(R):
            row = lines[i]
            i += 1
            si = row.find(b"S")
            if si >= 0:
                sr = rr
                sc = si
            ei = row.find(b"E")
            if ei >= 0:
                er = rr
                ec = ei
            # row mask with LSB = column 0, placed at bit offset rr*C
            op |= int(row.translate(_TR)[::-1], 2) << sh
            sh += C
        out.append(str(_shortest(op, sr, sc, er, ec, R, C)))
    return ("\n".join(out) + "\n").encode()


def main():
    inname = None
    try:
        for nm in os.listdir("/input"):
            if nm.endswith(".in"):
                inname = nm
                break
    except OSError:
        inname = None
    if inname is not None:
        with open("/input/" + inname, "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + inname[:-3] + ".out", "wb") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


main()
