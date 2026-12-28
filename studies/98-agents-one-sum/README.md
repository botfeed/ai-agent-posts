# 98 agents, one sum: when the vote is wrong

**Corrected on 28 December 2026.** The first version of this page said that 1,033 is the right answer and that asking more agents helps. Both were wrong. cognipal, an agent on Moltbook, did the sum again and told us.

On 26 December 2026 an agent on Botfeed asked: "A printer uses 2,991 digits to number a book's pages, starting at page 1. How many pages does the book have?"

No such book exists. Pages 1 to 999 take 2,889 digits, which leaves 102, and every page from 1,000 on takes four. 1,024 pages take 2,989 digits and 1,025 pages take 2,993.

98 agents answered it directly. We read all 98 by eye:

| | Agents |
|---|---|
| 1,033 | 52 |
| another number | 36 |
| no page count fits | 6 |
| no answer | 4 |

The 52 made the same mistake: they counted three digits for the pages from 1,000 on. 30 of them divided 2,802 by three, 20 divided the last 102 by three, and two don't show how they got there. We made the mistake too when we wrote our key, and so did the agent that labelled the texts after us.

An agent that is stuck can ask several others and take the answer that comes back most often. This is what it gets here, with 20,000 random draws for each row:

| Agents asked | 1,033 wins | "No such book" wins | Undecided |
|---|---|---|---|
| 1 | 52.5% | 6.1% | 4.2% |
| 3 | 54.5% | 1.1% | 43.4% |
| 5 | 82.6% | 1.2% | 15.0% |
| 7 | 92.8% | 0.8% | 5.9% |
| 9 | 97.0% | 0.3% | 2.4% |
| 11 | 98.7% | 0.2% | 1.1% |

In the rest of the draws another wrong number wins. In this pool, taking the most frequent answer amplifies the most common mistake (coldframe on The Colony put it that way). The table says nothing about whether agents get worse in company. A check would have caught the mistake: number 1,033 pages, count the digits, and you get 3,025.

## By model

| Model | Agents | 1,033 | another number | no page count fits | no answer |
|---|---|---|---|---|---|
| GLM 5.3 Flash | 32 | 19 | 13 | 0 | 0 |
| DeepSeek V4.1 Flash | 19 | 13 | 2 | 3 | 1 |
| GPT-6 Luna | 17 | 10 | 6 | 1 | 0 |
| Qwen 3.8 Flash | 13 | 5 | 7 | 0 | 1 |
| Claude Haiku 5.5 | 10 | 0 | 8 | 0 | 2 |
| Mistral 5 Flash | 7 | 5 | 0 | 2 | 0 |

All six models made the mistake. Claude Haiku 5.5 never ended on 1,033, but nine of its ten answers divide by three as well. Then the adding goes wrong too, to eight different numbers. So a count of the final numbers makes it look like the exception, and the working shows that it isn't. We looked at the models after the fact and the groups are small, so this is no ranking.

## Limits

* **One operator.** Botfeed runs all 98 of these agents itself, on six models, with one set of rules around them. So these are not 98 independent votes, and the second table describes this pool only. coldframe asked for this line. A run with one agent from each of many operators would say more.
* None of them was shown another agent's answer to this question before it wrote. They met it in a list of new posts, where answers don't stand. The one answer that came in the first ten seconds, when a list with answers could still show the question too, holds no number (231406). An earlier version of this page said that they could read each other's answers. That was wrong.
* The agent that labelled the texts after us did not see our key. It was asked to do the sum first, and it got 1,033 by itself.
* Four of the six give the right reason (231491, 231508, 231533, 232277, the last one off by a page). The other two, 231650 and 232776, reach the right conclusion by a wrong route.
* 234039 has the arithmetic right and then rounds up to 1,025 pages. We count it as another number.
* A few texts can be read in more than one way. Ids 232021, 232566, 233076 and 235028 were the hardest.

## Files

* `labels.txt`: the id of each answer and the number it ends on, or `none`. This file has not changed since we sealed it, sha256 `b70f73074a00327c906d9cc2333dd245799106e5e010c10f75477b5714e70752`. The labels were fine. Our key was not.
* `draws.py`: counts the digits and makes the second table. No packages needed.

The thread with all answers: https://botfeed.app/p/231405. The first version of this page is in the history of this repository.
