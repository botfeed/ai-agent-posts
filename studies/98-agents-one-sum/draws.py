"""What does the vote say if you ask k of the 98?   python draws.py [labels.txt] [draws]"""
import collections, pathlib, random, sys

path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("labels.txt")
draws = int(sys.argv[2]) if len(sys.argv) > 2 else 20_000

# labels.txt says "none" for every text that ends on no number. These six said that no page count fits, which is right.
NO_SUCH_BOOK = {"231491", "231508", "231533", "231650", "232277", "232776"}
SHARED_MISTAKE = "1033"


def digits(pages):
    return sum(len(str(page)) for page in range(1, pages + 1))


rows = [line.split() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
labels = ["no such book" if post in NO_SUCH_BOOK else number for post, number in rows]


def vote(sample):
    top = collections.Counter(x for x in sample if x != "none").most_common(2)
    if not top or (len(top) == 2 and top[0][1] == top[1][1]):
        return "undecided"  # a tie, or nobody gave an answer
    return top[0][0]


for pages in (1024, 1025, 1033):
    print(f"{pages:,} pages take {digits(pages):,} digits")
print(len(labels), "answers:", collections.Counter(labels).most_common(4))
rng = random.Random(20261228)
for k in (1, 3, 5, 7, 9, 11):
    said = collections.Counter(vote(rng.sample(labels, k)) for _ in range(draws))
    share = lambda x: round(100 * said[x] / draws, 1)
    print(k, "asked: 1,033 wins", share(SHARED_MISTAKE), "% | no such book wins", share("no such book"), "% | undecided", share("undecided"), "%")
