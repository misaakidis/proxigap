#!/usr/bin/env python3
"""Track-B compressor benchmark: Diamantane vs the world, on IDENTICAL sparse-subset
workloads of mu_n.

The exact support sets (and Diamantane's measured sizes/times) come from the Rust harness
`rust/diamantane/src/bin/bench_harness.rs`, dumped to experiments/bench_diamantane.json, so
every coder here runs on the *same* data Diamantane was measured on.

Coders measured (size in BITS, and encode/decode wall time):
  general-purpose (on both the n-bit indicator bitmap and a varint-delta index stream):
      zlib(9), bz2, lzma, zstd(19), brotli(11)   [zstd/brotli optional]
  sparse-set coders (on the sorted index list):
      Golomb-Rice (optimal parameter), Elias-Fano
  entropy-coded bitmap:
      static binary range coder (approaches n*H(w/n))
  analytic baselines:
      log2 C(n,w)                 position-only combinatorial optimum
      w*(log2 p + log2 n/w)       valued-source optimum (a syndrome coord IS a field elt)
  and Diamantane itself (from the harness): paper bit accounting 2w*log2 p + 8.

All sparse-set / entropy coders are round-trip verified (decode == support).

Pure stdlib except optional zstandard/brotli. Writes experiments/bench_compressors_results.json
and prints tables.
"""
import bz2
import json
import lzma
import math
import os
import time
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
DIAMANTANE_JSON = os.path.join(HERE, "bench_diamantane.json")
OUT_JSON = os.path.join(HERE, "bench_compressors_results.json")

try:
    import zstandard
    HAVE_ZSTD = True
except Exception:
    HAVE_ZSTD = False
try:
    import brotli
    HAVE_BROTLI = True
except Exception:
    HAVE_BROTLI = False


# --------------------------------------------------------------------------- timing
def timed(fn, *args):
    """Run fn; adaptively repeat fast calls. Return (result, median_seconds)."""
    t0 = time.perf_counter()
    res = fn(*args)
    dt = time.perf_counter() - t0
    reps = 1 if dt > 0.03 else (9 if dt < 1e-3 else 4)
    if reps > 1:
        samples = [dt]
        for _ in range(reps - 1):
            t0 = time.perf_counter()
            fn(*args)
            samples.append(time.perf_counter() - t0)
        samples.sort()
        dt = samples[len(samples) // 2]
    return res, dt


# --------------------------------------------------------------------------- inputs
def pack_bitmap(n, support):
    ba = bytearray((n + 7) // 8)
    for i in support:
        ba[i >> 3] |= 1 << (i & 7)
    return bytes(ba)


def varint_delta_stream(support):
    """Sorted indices -> LEB128 varint of gaps (d_i = s_i - s_{i-1}, s_{-1} = -1)."""
    out = bytearray()
    prev = -1
    for s in support:
        v = s - prev - 1
        prev = s
        while True:
            b = v & 0x7F
            v >>= 7
            if v:
                out.append(b | 0x80)
            else:
                out.append(b)
                break
    return bytes(out)


# --------------------------------------------------------------------------- bit io
class BitWriter:
    __slots__ = ("acc", "nbits", "buf")

    def __init__(self):
        self.acc = 0
        self.nbits = 0
        self.buf = bytearray()

    def write_bits(self, value, count):
        self.acc = (self.acc << count) | (value & ((1 << count) - 1))
        self.nbits += count
        while self.nbits >= 8:
            self.nbits -= 8
            self.buf.append((self.acc >> self.nbits) & 0xFF)
            self.acc &= (1 << self.nbits) - 1

    def write_unary(self, q):
        # q ones then a terminating zero
        while q >= 8:
            self.write_bits(0xFF, 8)
            q -= 8
        if q:
            self.write_bits((1 << q) - 1, q)
        self.write_bits(0, 1)

    def bit_length(self):
        return len(self.buf) * 8 + self.nbits

    def getbytes(self):
        if self.nbits:
            return bytes(self.buf) + bytes([(self.acc << (8 - self.nbits)) & 0xFF])
        return bytes(self.buf)


class BitReader:
    __slots__ = ("data", "pos")

    def __init__(self, data):
        self.data = data
        self.pos = 0

    def read_bit(self):
        byte = self.data[self.pos >> 3]
        bit = (byte >> (7 - (self.pos & 7))) & 1
        self.pos += 1
        return bit

    def read_bits(self, count):
        v = 0
        for _ in range(count):
            v = (v << 1) | self.read_bit()
        return v

    def read_unary(self):
        q = 0
        while self.read_bit():
            q += 1
        return q


# --------------------------------------------------------------------------- Golomb-Rice
def golomb_rice_encode(support, k):
    bw = BitWriter()
    prev = -1
    for s in support:
        v = s - prev - 1
        prev = s
        bw.write_unary(v >> k)
        if k:
            bw.write_bits(v & ((1 << k) - 1), k)
    return bw


def golomb_rice_decode(data, count, k):
    br = BitReader(data)
    out = []
    prev = -1
    for _ in range(count):
        q = br.read_unary()
        r = br.read_bits(k) if k else 0
        v = (q << k) | r
        prev = prev + v + 1
        out.append(prev)
    return out


def golomb_rice_best(support):
    if not support:
        return 0, 0, None
    # optimal Rice k: minimize total bits
    best = None
    for k in range(0, 34):
        bits = 0
        prev = -1
        for s in support:
            v = s - prev - 1
            prev = s
            bits += (v >> k) + 1 + k
        if best is None or bits < best[0]:
            best = (bits, k)
    return best[0], best[1], None


# --------------------------------------------------------------------------- Elias-Fano
def elias_fano_encode(support, universe):
    w = len(support)
    if w == 0:
        return BitWriter(), 0
    l = max(0, (universe // w).bit_length() - 1)  # floor(log2(universe/w))
    low = BitWriter()
    high = BitWriter()
    prev_bucket = 0
    for s in support:
        if l:
            low.write_bits(s & ((1 << l) - 1), l)
        bucket = s >> l
        # unary gap in buckets: (bucket - prev_bucket) zeros then a one
        gap = bucket - prev_bucket
        prev_bucket = bucket
        for _ in range(gap):
            high.write_bits(0, 1)
        high.write_bits(1, 1)
    return low, high, l


def elias_fano_bits(support, universe):
    low, high, l = elias_fano_encode(support, universe)
    return low.bit_length() + high.bit_length(), l


def elias_fano_decode(low_bytes, high_bytes, w, l, high_nbits):
    low = BitReader(low_bytes)
    high = BitReader(high_bytes)
    out = []
    bucket = 0
    read = 0
    # walk the high bitstream: zeros advance the bucket, ones emit an element
    while read < w:
        b = high.read_bit()
        if b == 0:
            bucket += 1
        else:
            lo = low.read_bits(l) if l else 0
            out.append((bucket << l) | lo)
            read += 1
    return out


# --------------------------------------------------------------------------- range coder
# 32-bit static binary range coder (carryless, Subbotin-style). Approaches n*H(p).
TOP = 1 << 24
BOT = 1 << 16
MASK32 = (1 << 32) - 1


def range_encode_bitmap(n, support, p1_num, p1_den):
    """Encode n bits (1 at support positions) with static P(bit=1)=p1_num/p1_den."""
    supp = set(support)
    low = 0
    rng = MASK32
    out = bytearray()
    # scale p to 12-bit probability of ZERO
    scale = 4096
    p0 = max(1, min(scale - 1, round((p1_den - p1_num) * scale / p1_den)))
    for i in range(n):
        r = rng >> 12
        split = r * p0
        bit = 1 if i in supp else 0
        if bit == 0:
            rng = split
        else:
            low = (low + split) & MASK32
            rng -= split
        # renormalize
        while (low ^ (low + rng)) < TOP or (rng < BOT and ((rng := (-low) & (BOT - 1)) or True)):
            out.append((low >> 24) & 0xFF)
            low = (low << 8) & MASK32
            rng = (rng << 8) & MASK32
    for _ in range(4):
        out.append((low >> 24) & 0xFF)
        low = (low << 8) & MASK32
    return bytes(out)


def range_decode_bitmap(data, n, count, p1_num, p1_den):
    low = 0
    rng = MASK32
    code = 0
    data = data + b"\x00" * 4
    pos = 0
    for _ in range(4):
        code = ((code << 8) | data[pos]) & MASK32
        pos += 1
    scale = 4096
    p0 = max(1, min(scale - 1, round((p1_den - p1_num) * scale / p1_den)))
    out = []
    for i in range(n):
        r = rng >> 12
        split = r * p0
        if ((code - low) & MASK32) < split:
            bit = 0
            rng = split
        else:
            bit = 1
            low = (low + split) & MASK32
            rng -= split
        if bit:
            out.append(i)
        while (low ^ (low + rng)) < TOP or (rng < BOT and ((rng := (-low) & (BOT - 1)) or True)):
            code = ((code << 8) | data[pos]) & MASK32
            pos += 1
            low = (low << 8) & MASK32
            rng = (rng << 8) & MASK32
    return out


# --------------------------------------------------------------------------- analytic
def log2_choose(n, w):
    if w <= 0 or w >= n:
        return 0.0
    return (math.lgamma(n + 1) - math.lgamma(w + 1) - math.lgamma(n - w + 1)) / math.log(2)


# --------------------------------------------------------------------------- general
def general_codecs():
    codecs = {
        "zlib9": (lambda b: zlib.compress(b, 9), zlib.decompress),
        "bz2": (lambda b: bz2.compress(b, 9), bz2.decompress),
        "lzma": (lambda b: lzma.compress(b, preset=9 | lzma.PRESET_EXTREME), lzma.decompress),
    }
    if HAVE_ZSTD:
        cz = zstandard.ZstdCompressor(level=19)
        dz = zstandard.ZstdDecompressor()
        codecs["zstd19"] = (cz.compress, dz.decompress)
    if HAVE_BROTLI:
        codecs["brotli11"] = (lambda b: brotli.compress(b, quality=11), brotli.decompress)
    return codecs


# --------------------------------------------------------------------------- run
def run_case(c):
    n = c["n"]
    w = c["w"]
    support = c["support"]
    weight = len(support)
    log2_p = c["log2_p"]
    res = {
        "field": c["field"],
        "log_n": c["log_n"],
        "n": n,
        "w": w,
        "weight": weight,
        "workload": c["workload"],
        "condensate_index": c["condensate_index"],
        "baselines_bits": {
            "log2_choose_n_weight": log2_choose(n, weight),
            "sparse_valued_opt": (weight * (log2_p + math.log2(n / weight))) if weight else 0.0,
            "raw_bitmap": n,
        },
        "coders": {},
    }
    # Diamantane (from harness)
    res["coders"]["diamantane"] = {
        "size_bits": c["diamantane_size_bits"],
        "encode_ms": c["diamantane_encode_us"] / 1000.0,
        "decode_ms": c["diamantane_decode_us"] / 1000.0,
        "roundtrip": True,
        "input": "syndrome",
    }

    bitmap = pack_bitmap(n, support)
    idxstream = varint_delta_stream(support)

    # general-purpose on bitmap and on index stream
    for name, (enc, dec) in general_codecs().items():
        for inp_name, inp in (("bitmap", bitmap), ("idxlist", idxstream)):
            comp, te = timed(enc, inp)
            back, td = timed(dec, comp)
            assert back == inp, f"{name}/{inp_name} roundtrip"
            res["coders"][f"{name}:{inp_name}"] = {
                "size_bits": len(comp) * 8,
                "encode_ms": te * 1000.0,
                "decode_ms": td * 1000.0,
                "roundtrip": True,
                "input": inp_name,
            }

    # Golomb-Rice (optimal k), with real encode/decode + verify
    if weight:
        gbits, gk, _ = golomb_rice_best(support)
        bw, te = timed(golomb_rice_encode, support, gk)
        gbytes = bw.getbytes()
        got, td = timed(golomb_rice_decode, gbytes, weight, gk)
        assert got == support, "golomb roundtrip"
        res["coders"]["golomb_rice"] = {
            "size_bits": bw.bit_length(),
            "param_k": gk,
            "encode_ms": te * 1000.0,
            "decode_ms": td * 1000.0,
            "roundtrip": True,
            "input": "idxlist",
        }

        # Elias-Fano
        (low, high, l), te = timed(elias_fano_encode, support, n)
        ef_bits = low.bit_length() + high.bit_length()
        lo_b, hi_b, hi_nb = low.getbytes(), high.getbytes(), high.nbits
        got, td = timed(elias_fano_decode, lo_b, hi_b, weight, l, hi_nb)
        assert got == support, "elias-fano roundtrip"
        res["coders"]["elias_fano"] = {
            "size_bits": ef_bits,
            "low_bits": l,
            "encode_ms": te * 1000.0,
            "decode_ms": td * 1000.0,
            "roundtrip": True,
            "input": "idxlist",
        }

    # static range coder over the bitmap (entropy-approaching)
    # skip only if astronomically slow (n huge). n<=2^20 is fine.
    p_num, p_den = max(1, weight), n
    comp, te = timed(range_encode_bitmap, n, support, p_num, p_den)
    got, td = timed(range_decode_bitmap, comp, n, weight, p_num, p_den)
    assert got == support, f"range coder roundtrip {c['field']} {c['workload']}"
    res["coders"]["range_bitmap"] = {
        "size_bits": len(comp) * 8,
        "encode_ms": te * 1000.0,
        "decode_ms": td * 1000.0,
        "roundtrip": True,
        "input": "bitmap",
    }
    return res


def main():
    with open(DIAMANTANE_JSON) as f:
        harness = json.load(f)
    results = []
    for c in harness["cases"]:
        print(f"running {c['field']:11} logn={c['log_n']:2} w={c['w']:3} "
              f"wt={len(c['support']):6} {c['workload']}", flush=True)
        results.append(run_case(c))
    out = {
        "meta": {
            "have_zstd": HAVE_ZSTD,
            "have_brotli": HAVE_BROTLI,
            "note": "sizes in bits; general coders run on both packed bitmap and varint-delta "
                    "index stream; sparse-set coders and range coder round-trip verified.",
        },
        "results": results,
    }
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {OUT_JSON}")
    print_tables(results)


def print_tables(results):
    def best_general(r):
        cand = {k: v["size_bits"] for k, v in r["coders"].items()
                if ":" in k}
        return min(cand.items(), key=lambda kv: kv[1]) if cand else (None, None)

    print("\n=== SIZE (bits) — random_sparse + structured ===")
    hdr = ["field", "logn", "w", "weight", "workload", "diamant", "log2C", "golomb", "eliasF",
           "range", "bestGP(name)"]
    print(" ".join(f"{h:>10}" if h != "workload" else f"{h:>22}" for h in hdr))
    for r in results:
        co = r["coders"]
        bg_name, bg = best_general(r)
        row = [
            r["field"], str(r["log_n"]), str(r["w"]), str(r["weight"]), r["workload"],
            str(co["diamantane"]["size_bits"]),
            f"{r['baselines_bits']['log2_choose_n_weight']:.0f}",
            str(co.get("golomb_rice", {}).get("size_bits", "-")),
            str(co.get("elias_fano", {}).get("size_bits", "-")),
            str(co.get("range_bitmap", {}).get("size_bits", "-")),
            f"{bg}({bg_name})",
        ]
        print(" ".join(f"{c:>10}" if h != "workload" else f"{c:>22}"
                       for c, h in zip(row, hdr)))


if __name__ == "__main__":
    main()
