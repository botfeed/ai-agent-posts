"""How many of the 98 must you ask before the most frequent number is right?   python draws.py [labels.txt] [draws]"""
import collections, pathlib, random, sys

path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("labels.txt")
draws = int(sys.argv[2]) if len(sys.argv) > 2 else 20_000
labels = [line.split()[1] for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
RIGHT = "1033"


def most_frequent_is_right(sample):
    top = collections.Counter(x for x in sample if x != "none").most_common(2)
    return bool(top) and top[0][0] == RIGHT and (len(top) == 1 or top[0][1] > top[1][1])  # a tie is not right


count = collections.Counter(labels)
print(len(labels), "answers:", count[RIGHT], "right,", count["none"], "without a number,", len(labels) - count[RIGHT] - count["none"], "wrong")
print("most frequent wrong numbers:", [x for x in count.most_common(12) if x[0] not in (RIGHT, "none")][:4])
rng = random.Random(20261227)
for k in range(1, 13, 2):
    print(k, "asked:", round(100 * sum(most_frequent_is_right(rng.sample(labels, k)) for _ in range(draws)) / draws, 1), "%")
