#!/usr/bin/env python3
"""Measures rendered WAV files without listening: pitch against the note played, loudness, decay and brightness.

  measure_wav.py [--note <midi>] [--span <seconds>] <file.wav> ...

  --note   the note number the render plays, as add_notes takes it (60 is C3 in Maschine's names; 69 is 440 Hz).
           Prints the pitch's median and its spread (10th..90th percentile) in cents from that note, over the first
           0.9 s. A sound in tune and steady reads within about +-10 cents; octave errors are folded away.
  --span   seconds the loudness is measured over (default: the whole file).

Per file: RMS and peak in dBFS over the span, the level 0.4-0.5 s and 0.9-1.0 s after the start relative to the first
0.1 s (how fast a note decays), and zero crossings per second over the first 0.3 s (a rough brightness: a dark pluck
reads a few hundred, a bright lead several thousand). Standard library only, so it runs anywhere Python 3 does.
"""
import math, struct, sys


def read_wav(path):
    """Mono samples (channels averaged) as floats in -1..1, and the sample rate."""
    with open(path, "rb") as file:
        data = file.read()
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        sys.exit(f"{path}: not a WAV file")
    pos, fmt, frames = 12, None, b""
    while pos + 8 <= len(data):
        chunk, size = data[pos:pos + 4], struct.unpack("<I", data[pos + 4:pos + 8])[0]
        body = data[pos + 8:pos + 8 + size]
        if chunk == b"fmt ":
            tag, channels, rate, _, _, bits = struct.unpack("<HHIIHH", body[:16])
            if tag == 0xFFFE:  # WAVE_FORMAT_EXTENSIBLE: the real tag is in the sub-format
                tag = struct.unpack("<H", body[24:26])[0]
            fmt = (tag, channels, rate, bits)
        elif chunk == b"data":
            frames = body
        pos += 8 + size + (size & 1)
    tag, channels, rate, bits = fmt
    count = len(frames) // (bits // 8)
    if tag == 3 and bits == 32:
        samples = struct.unpack(f"<{count}f", frames[:count * 4])
    elif bits == 16:
        samples = [s / 32768 for s in struct.unpack(f"<{count}h", frames[:count * 2])]
    elif bits == 24:
        samples = [int.from_bytes(frames[i:i + 3], "little", signed=True) / 8388608 for i in range(0, count * 3, 3)]
    elif bits == 32:
        samples = [s / 2147483648 for s in struct.unpack(f"<{count}i", frames[:count * 4])]
    else:
        sys.exit(f"{path}: {bits}-bit samples are not supported")
    mono = [sum(samples[i:i + channels]) / channels for i in range(0, len(samples) - channels + 1, channels)]
    return mono, rate


def db(value):
    return 20 * math.log10(value) if value > 0 else float("-inf")


def rms(x):
    return math.sqrt(sum(v * v for v in x) / len(x)) if x else 0.0


def pitches(x, rate, start=0.03, end=0.9, hop=0.02, fmin=40.0, fmax=1500.0):
    """f0 every `hop` seconds (YIN's cumulative mean normalised difference) while the note is within 30 dB of its
    loudest, on a copy downsampled to about 12 kHz."""
    step = max(1, rate // 12000)
    y = [sum(x[i:i + step]) / step for i in range(0, len(x) - step + 1, step)]
    r = rate / step
    n, lo, hi = int(0.06 * r), int(r / fmax), int(r / fmin)
    frames = []
    t = start
    while t < end:
        frame = y[int(t * r):int(t * r) + n + hi + 1]
        if len(frame) == n + hi + 1:
            frames.append(frame)
        t += hop
    loudest = max((rms(f[:n]) for f in frames), default=0.0)
    found = []
    for frame in frames:
        if rms(frame[:n]) < max(1e-3, loudest * 0.03):  # the tail, 30 dB down, reads noise
            continue
        d = [0.0] + [sum((frame[i] - frame[i + k]) ** 2 for i in range(n)) for k in range(1, hi + 1)]
        total, cmnd = 0.0, [1.0]
        for k in range(1, hi + 1):
            total += d[k]
            cmnd.append(d[k] * k / total if total else 1.0)
        k = next((k for k in range(lo, hi) if cmnd[k] < 0.15), min(range(lo, hi), key=lambda k: cmnd[k]))
        while k + 1 < hi and cmnd[k + 1] < cmnd[k]:
            k += 1
        a, b, c = cmnd[k - 1], cmnd[k], cmnd[k + 1]
        shift = 0.5 * (a - c) / (a - 2 * b + c) if a - 2 * b + c else 0.0
        found.append(r / (k + shift))
    return found


def percentile(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, int(p / 100 * len(values)))]


def main():
    args, note, span = sys.argv[1:], None, None
    while args and args[0].startswith("--"):
        option, value = args[0], args[1]
        args = args[2:]
        if option == "--note":
            note = int(value)
        elif option == "--span":
            span = float(value)
    if not args:
        sys.exit(__doc__)
    for path in args:
        x, rate = read_wav(path)
        part = x[:int(span * rate)] if span else x
        first = rms(x[:int(0.1 * rate)])
        level = lambda t0, t1: db(rms(x[int(t0 * rate):int(t1 * rate)]) / first) if first else float("nan")
        head = x[:int(0.3 * rate)]
        crossings = sum(1 for a, b in zip(head, head[1:]) if (a < 0) != (b < 0)) / 0.3
        line = (f"{path.rsplit('/', 1)[-1]}: RMS {db(rms(part)):6.1f} dB  peak {db(max(map(abs, part), default=0)):6.1f} dB"
                f"  decay {level(0.4, 0.5):+6.1f} / {level(0.9, 1.0):+6.1f} dB  zcr {crossings:5.0f}/s")
        if note is not None:
            expected = 440 * 2 ** ((note - 69) / 12)
            cents = [((1200 * math.log2(f / expected)) + 600) % 1200 - 600 for f in pitches(x, rate)]
            if cents:
                line += (f"  pitch {percentile(cents, 50):+6.1f} c ({percentile(cents, 10):+.0f}..{percentile(cents, 90):+.0f})")
            else:
                line += "  pitch: none found"
        print(line)


if __name__ == "__main__":
    main()
