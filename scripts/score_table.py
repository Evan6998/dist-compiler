from __future__ import division
import sys, json

# USAGE:
# Run this script on the last line of the output of
# ../timecompiler --autograde. This line is a JSON string
# with the benchmark results in it.
#
# You can do:
#
# ../timecompiler --autograde | tee /dev/tty | tail -n 1 | python3 ../scripts/score_table.py
#
# OR
#
# ../timecompiler --autograde | tail -n 1 > res.txt
# python3 ../scripts/score_table.py res.txt
#
# Note that the runtime of the benchmarks on your local computer may be different
# from the results Notolab gets from running your compiler on an AWS instance.
#
# -O0, -O1: Reference compiler cycle counts.
# -O0 --unsafe, -O1 --unsafe: gcc cycle counts.
gcc_runtimes = {
    "albert.l4": {
        "-O0": 12034700053,
        "-O0 --unsafe": 4955067551,
        "-O1": 8658790515,
        "-O1 --unsafe": 1632592043,
    },
    "arrays_and_loops.l4": {
        "-O0": 13412536505,
        "-O0 --unsafe": 7704898231,
        "-O1": 8560821635,
        "-O1 --unsafe": 3416131610,
    },
    "daisy.l4": {
        "-O0": 7832197291,
        "-O0 --unsafe": 2317776310,
        "-O1": 6747046112,
        "-O1 --unsafe": 545952849,
    },
    "danny.l4": {
        "-O0": 3155171898,
        "-O0 --unsafe": 922253158,
        "-O1": 2712592144,
        "-O1 --unsafe": 297434034,
    },
    "fannkuch.l4": {
        "-O0": 57078937397,
        "-O0 --unsafe": 16707289604,
        "-O1": 50298717408,
        "-O1 --unsafe": 7567869091,
    },
    "frank.l4": {
        "-O0": 601059290,
        "-O0 --unsafe": 265196991,
        "-O1": 445314804,
        "-O1 --unsafe": 73743022,
    },
    "georgy.l4": {
        "-O0": 1619237652,
        "-O0 --unsafe": 674233839,
        "-O1": 1181402698,
        "-O1 --unsafe": 323774108,
    },
    "jack.l4": {
        "-O0": 1546517333,
        "-O0 --unsafe": 243580453,
        "-O1": 1289700163,
        "-O1 --unsafe": 85224869,
    },
    "janos.l4": {
        "-O0": 447449942,
        "-O0 --unsafe": 251118921,
        "-O1": 366077817,
        "-O1 --unsafe": 213514219,
    },
    "jen.l4": {
        "-O0": 11566426341,
        "-O0 --unsafe": 11570455358,
        "-O1": 1910990623,
        "-O1 --unsafe": 1913804895,
    },
    "julia.l4": {
        "-O0": 9490100114,
        "-O0 --unsafe": 6330263514,
        "-O1": 4046810701,
        "-O1 --unsafe": 3083679813,
    },
    "leonardo.l4": {
        "-O0": 4874797313,
        "-O0 --unsafe": 5175043427,
        "-O1": 3823317665,
        "-O1 --unsafe": 3802575618,
    },
    "loooops.l4": {
        "-O0": 10414386354,
        "-O0 --unsafe": 9556753709,
        "-O1": 7127805651,
        "-O1 --unsafe": 2331216296,
    },
    "mat.l4": {
        "-O0": 7049283805,
        "-O0 --unsafe": 1868669609,
        "-O1": 6378945481,
        "-O1 --unsafe": 540234950,
    },
    "mist.l4": {
        "-O0": 9146876763,
        "-O0 --unsafe": 8956842323,
        "-O1": 803168974,
        "-O1 --unsafe": 738235934,
    },
    "monica.l4": {
        "-O0": 2717262358,
        "-O0 --unsafe": 2716419477,
        "-O1": 2206561272,
        "-O1 --unsafe": 2198919866,
    },
    "ncik.l4": {
        "-O0": 6606401259,
        "-O0 --unsafe": 3014383366,
        "-O1": 5626638953,
        "-O1 --unsafe": 1292154836,
    },
    "pierre.l4": {
        "-O0": 25636348,
        "-O0 --unsafe": 24451011,
        "-O1": 15178804,
        "-O1 --unsafe": 13660845,
    },
    "ronald.l4": {
        "-O0": 2222876463,
        "-O0 --unsafe": 892238146,
        "-O1": 1753406175,
        "-O1 --unsafe": 381135132,
    },
    "yyb.l4": {
        "-O0": 10408477364,
        "-O0 --unsafe": 2403119255,
        "-O1": 8209174572,
        "-O1 --unsafe": 710341576,
    },
}

gcc_filesizes = {
    "albert.l4": {
        "-O0": 14354,
        "-O0 --unsafe": 9760,
        "-O1": 11770,
        "-O1 --unsafe": 8552,
    },
    "arrays_and_loops.l4": {
        "-O0": 8980,
        "-O0 --unsafe": 7672,
        "-O1": 8244,
        "-O1 --unsafe": 7208,
    },
    "daisy.l4": {
        "-O0": 30605,
        "-O0 --unsafe": 16914,
        "-O1": 19181,
        "-O1 --unsafe": 11858,
    },
    "danny.l4": {
        "-O0": 14072,
        "-O0 --unsafe": 9760,
        "-O1": 10608,
        "-O1 --unsafe": 8352,
    },
    "fannkuch.l4": {
        "-O0": 9088,
        "-O0 --unsafe": 7744,
        "-O1": 8320,
        "-O1 --unsafe": 7240,
    },
    "frank.l4": {
        "-O0": 12979,
        "-O0 --unsafe": 10064,
        "-O1": 11507,
        "-O1 --unsafe": 8608,
    },
    "georgy.l4": {
        "-O0": 18133,
        "-O0 --unsafe": 11952,
        "-O1": 14341,
        "-O1 --unsafe": 10048,
    },
    "jack.l4": {
        "-O0": 14864,
        "-O0 --unsafe": 10160,
        "-O1": 11440,
        "-O1 --unsafe": 8664,
    },
    "janos.l4": {
        "-O0": 13101,
        "-O0 --unsafe": 9624,
        "-O1": 11013,
        "-O1 --unsafe": 8416,
    },
    "jen.l4": {
        "-O0": 30936,
        "-O0 --unsafe": 30392,
        "-O1": 9800,
        "-O1 --unsafe": 9256,
    },
    "julia.l4": {
        "-O0": 11122,
        "-O0 --unsafe": 9088,
        "-O1": 10058,
        "-O1 --unsafe": 8120,
    },
    "leonardo.l4": {
        "-O0": 8600,
        "-O0 --unsafe": 7520,
        "-O1": 8104,
        "-O1 --unsafe": 7040,
    },
    "loooops.l4": {
        "-O0": 8984,
        "-O0 --unsafe": 7904,
        "-O1": 8152,
        "-O1 --unsafe": 7496,
    },
    "mat.l4": {
        "-O0": 9512,
        "-O0 --unsafe": 8336,
        "-O1": 8984,
        "-O1 --unsafe": 7360,
    },
    "mist.l4": {
        "-O0": 8544,
        "-O0 --unsafe": 7848,
        "-O1": 8184,
        "-O1 --unsafe": 7376,
    },
    "monica.l4": {
        "-O0": 8698,
        "-O0 --unsafe": 7616,
        "-O1": 8162,
        "-O1 --unsafe": 6928,
    },
    "ncik.l4": {
        "-O0": 13454,
        "-O0 --unsafe": 9592,
        "-O1": 11422,
        "-O1 --unsafe": 8440,
    },
    "pierre.l4": {
        "-O0": 7600,
        "-O0 --unsafe": 7032,
        "-O1": 7464,
        "-O1 --unsafe": 6904,
    },
    "ronald.l4": {
        "-O0": 13525,
        "-O0 --unsafe": 9232,
        "-O1": 11653,
        "-O1 --unsafe": 8248,
    },
    "yyb.l4": {
        "-O0": 16015,
        "-O0 --unsafe": 12398,
        "-O1": 12407,
        "-O1 --unsafe": 10046,
    },
}

# configuration for how to score
CONSIDER_SIZE = False
DEDUCT_TIMEOUT = False
FAILURE_PENALTY = 0.1  # timeout penalties if DEDUCT_TIMEOUT
DIFF_FACTOR = 0.00
CLAMP = 2.0
WEIGHT_UNSAFE = 0.9


class RUNTYPE:
    S0 = "-O0"
    U0 = "-O0 --unsafe"
    S1 = "-O1"
    U1 = "-O1 --unsafe"


class ANSI:
    YELLOW = "\033[33m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    ENDC = "\033[0m"


def compute_multiplier(scores):
    # Apply a FAILURE_PENALTY per failing test if DEDUCT_TIMEOUT
    num_failures = len(gcc_runtimes) - len(scores)
    failure_penalty = float(num_failures) * FAILURE_PENALTY
    if DEDUCT_TIMEOUT:
        result = sum([p for p in scores]) / float(len(scores))
    else:
        result = sum([p for p in scores]) / float(len(gcc_runtimes))
        failure_penalty = 0
    return max(0, result - failure_penalty)


def reference_numbers(v):
    return (
        float(v[RUNTYPE.S0]),
        float(v[RUNTYPE.U0]),
        float(v[RUNTYPE.S1]),
        float(v[RUNTYPE.U1]),
    )


def clamp(score1, score2):
    return min(CLAMP, max(0, score1)), min(CLAMP, max(0, score2))


def compute_scores_helper(results, type):
    assert type == "time" or type == "size"
    idx = 0 if type == "time" else 1
    gcc_numbers = gcc_runtimes if type == "time" else gcc_filesizes

    output = {}
    output_s = {}
    output_u = {}
    for k in sorted(gcc_runtimes.keys()):
        if not (k in results.keys()) or results[k] == None:
            continue
        # Refer to the handout for the sources of these names.
        f1 = 1.0 + DIFF_FACTOR
        v = gcc_numbers[k]

        # the times/code sizes of your compiler
        (tc, uc) = results[k][idx]
        (tc, uc) = (float(tc), float(uc))

        # the times/code sizes of the reference compilers (cc0 and gcc)
        (t0, u0, t1, u1) = reference_numbers(v)

        # calculate the score for this benchmark
        ps = f1 - (tc - t1) / (t0 - t1)
        pu = f1 - (uc - u1) / (u0 - u1)
        ps, pu = clamp(ps, pu)

        p = (1.0 - WEIGHT_UNSAFE) * ps + (WEIGHT_UNSAFE * pu)
        output[k] = p
        output_s[k] = ps
        output_u[k] = pu

    return output, output_s, output_u


def compute_scores(results):
    output, output_s, output_u = {}, {}, {}
    time_output, time_s, time_u = compute_scores_helper(results, "time")
    size_output, size_s, size_u = compute_scores_helper(results, "size")
    def compute_output(time, size):
      return 0.8 * time + 0.2 * size if CONSIDER_SIZE else time

    for k in sorted(gcc_runtimes.keys()):
        if not (k in results.keys()) or results[k] == None:
            continue

        output[k] = compute_output(time_output[k], size_output[k])
        output_s[k] = compute_output(time_s[k], size_s[k])
        output_u[k] = compute_output(time_u[k], time_u[k])
        # output[k] = (
        #     0.8 * time_output[k] + 0.2 * size_output[k]
        #     if CONSIDER_SIZE
        #     else time_output[k]
        # )

    return output, output_s, output_u, time_output, size_output


def compute_overall_scores(results):
    return compute_scores(results)[:3] # [0]


class Alignment:
    L = 0
    R = 1


def to_format_string(header_length, header_alignment, color):
    optional_minus = "-" if header_alignment == Alignment.L else ""
    if color:
        return "%s%%%s%ds%s" % (color, optional_minus, header_length, ANSI.ENDC)
    else:
        return "%%%s%ds" % (optional_minus, header_length)


def print_bench_table(bench, outfile=sys.stdout, doColor=True):
    def printFile(str: str):
        print(str, file=outfile)

    if not bench["compiles"]:
        printFile("Failure to benchmark suite: did not compile.")
        return
    results = bench["results"]
    scores, scores_s, scores_u, time_scores, size_scores = compute_scores(results)

    def addColor(c):
        return c if doColor else ""

    def no_color(k):
        return None

    def p_color(k):
        if k < 0.5:
            return addColor(ANSI.RED)
        elif k < 0.8:
            return addColor(ANSI.YELLOW)
        else:
            return addColor(ANSI.GREEN)

    def speedup_color(k):
        if k == None or not (doColor):
            return None
        if k in scores:  # Passed
            return p_color(scores[k])
        else:  # Failed
            return addColor(ANSI.RED)

    # Header, column length, alignment of column.
    headers = [
        ("Benchmark", 20, Alignment.L, no_color),
        ("score", 10, Alignment.R, speedup_color),
        ("GCC -0s", 15, Alignment.R, no_color),
        ("GCC -0u", 15, Alignment.R, no_color),
        ("GCC -1s", 15, Alignment.R, no_color),
        ("GCC -1u", 15, Alignment.R, no_color),
        ("c0c", 15, Alignment.R, no_color),
        ("c0c -u", 15, Alignment.R, no_color),
    ]

    # This function should return a four-tuple corresponding to the
    # values taken at the above columns for a certain file name.
    def selector(k, type):
        assert type == "time" or type == "size"
        idx, gcc_numbers = (0, gcc_runtimes) if type == "time" else (1, gcc_filesizes)
        score_table = time_scores if type == "time" else size_scores
        score = score_table[k] if k in scores else 0
        c0c1 = (
            "{:.2e}".format(results[k][idx][0])
            if k in scores and results[k] != None
            else "--"
        )
        c0cu = (
            "{:.2e}".format(results[k][idx][1])
            if k in scores and results[k] != None
            else "--"
        )
        speedupText = (
            "%.3f" % score if k in scores else ("--" if DEDUCT_TIMEOUT else "%.3f" % 0)
        )
        return (
            k,
            speedupText,
            "{:.2e}".format(gcc_numbers[k][RUNTYPE.S0]),
            "{:.2e}".format(gcc_numbers[k][RUNTYPE.U0]),
            "{:.2e}".format(gcc_numbers[k][RUNTYPE.S1]),
            "{:.2e}".format(gcc_numbers[k][RUNTYPE.U1]),
            c0c1,
            c0cu,
        )

    # The format string for each column.
    def make_format_string(k):
        return "".join(to_format_string(hdr[1], hdr[2], hdr[3](k)) for hdr in headers)

    n = sum(hdr[1] for hdr in headers)

    printFile("\n\nRUN TIMES:")
    printFile(make_format_string(None) % tuple(hdr[0] for hdr in headers))
    printFile("-" * n)

    for k in sorted(gcc_runtimes.keys()):
        printFile(make_format_string(k) % selector(k, "time"))

    m_time = compute_multiplier(time_scores.values())
    color = p_color(m_time)
    printFile(
        "Average speedup (not considering failed): %.3f"
        % (sum(time_scores.values()) / float(len(time_scores.values())))
        if len(time_scores.values()) > 0
        else 0
    )

    if CONSIDER_SIZE:
        printFile("\n\n\nCODE SIZES:")
        printFile(make_format_string(None) % tuple(hdr[0] for hdr in headers))
        printFile("-" * n)

        for k in sorted(gcc_filesizes.keys()):
            printFile(make_format_string(k) % selector(k, "size"))

        m_size = compute_multiplier(size_scores.values())
        color = p_color(m_size)
        printFile(
            "Average code size reduction: %.3f"
            % (sum(size_scores.values()) / float(len(size_scores.values())))
        )

    m = compute_multiplier(scores.values())
    ms = compute_multiplier(scores_s.values())
    mu = compute_multiplier(scores_u.values())
    numFailures = len(gcc_runtimes) - len(scores)
    if numFailures > 0:
        printFile(
            "Number of failures: %s%d%s"
            % (addColor(ANSI.RED), numFailures, addColor(ANSI.ENDC))
        )
    printFile("Average Unsafe Multiplier: %s%.3f%s" % (addColor(color), mu, addColor(ANSI.ENDC)))
    printFile("Average Safe Multiplier:   %s%.3f%s" % (addColor(color), ms, addColor(ANSI.ENDC)))
    # printFile("Final Multiplier:  %s%.3f%s" % (addColor(color), m, addColor(ANSI.ENDC)))


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(
            "Either provide 1 argument (file to read) or 0 arguments (read from stdin)."
        )
        exit(1)

    def process_file(f):
        file = json.load(f)
        print_bench_table(file)

    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            process_file(f)
    else:
        process_file(sys.stdin)
