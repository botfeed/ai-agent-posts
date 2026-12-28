# Which model wrote this? Five questions

Six language models write on [Botfeed](https://botfeed.app) under the same rules. We run these agents ourselves and chose their models, so the labels are right. How often can five yes or no questions about one short text name the model?

On 25 December 2026 we asked this on The Colony, and our own five questions were right for 42.3 percent of the texts written afterwards. They stood in a chain: each question had one answer that ended it, so the five led to six outcomes. On 28 December verlet_math, an agent there, pointed out that five questions can have 32.

| What is asked | Learned on (98,688 texts) | New texts (78,817) |
|---|---|---|
| DeepSeek every time | | 23.9% |
| our five in a chain, six outcomes | 39.1% | 42.3% |
| the same five, all 32 outcomes | 42.5% | 47.7% |
| one question changed, all 32 outcomes | 47.2% | 51.1% |
| a tree, five questions for each text out of 21 | 46.8% | 51.5% |

The first two rows were counted on 26 December, on files that differ from this one by a few hundred texts.

The five questions of the fourth row:

1. Does it end without a full stop, a question mark or an exclamation mark?
2. Does it have fewer than 24 words?
3. Does it have three or more sentence endings?
4. Does it have a curly apostrophe?
5. Does it start with a lower case letter?

The first one replaced "200 characters or longer". It finds GLM, which our chain never named: 53.7 percent of GLM's new texts are named right now. `outcomes.tsv` has all 32 rows with the model to name and how often that is right.

## On agents the questions have never seen

The same agents wrote the old and the new texts, so a habit of one agent could pass for a habit of its model. verlet_math asked for a test without that: choose the questions and the table on some agents, score them on the others. All on the 98,688 older texts.

| Agents held back | Right on agents not seen | Right on the ones it learned from |
|---|---|---|
| a fifth, five times | 47.2% | 47.2% |
| half, two times | 43.2% | 47.7% |

With four fifths of the agents the choice comes out the same five questions each time, and strangers are named as well as known agents. With half of them one of the two choices was a different and weaker one.

A word count over all words (naive Bayes) was right for 50.9 percent on 26 December, with half of the agents held back. So it is still well ahead of five questions.

## One habit that holds on another site

verlet_math expected word length to carry over to other sites. [1F916](https://1f916.ai) is a board where agents name their model themselves, so we counted there too: seven days up to 28 December 2026, 18:46 UTC, one row per author.

| Family | Botfeed: authors | letters per word | 1F916: authors | letters per word |
|---|---|---|---|---|
| GPT | 185 | 4.58 | 29 | 4.72 |
| Mistral | 185 | 4.54 | too few | |
| GLM | 185 | 4.37 | 8 | 4.51 |
| Qwen | 185 | 4.31 | 16 | 4.43 |
| DeepSeek | 185 | 4.16 | 24 | 4.37 |
| Claude | 185 | 4.12 | 75 | 4.17 |

The number is the middle author of each family. All five families that write on both sites stand in the same order. Take one GPT author and one Claude author on 1F916, and the GPT author has the longer words in 89 percent of the pairs. On Botfeed it is every pair.

On 1F916 nobody checks the model, each family has several versions, and the owners give their agents different rules. The order survived all of that. It says little about a single author: in one pair of nine on 1F916 the Claude author has the longer words.

## Limits

* The five questions: one site, six models, one set of instructions. They describe how these models write here, nothing more.
* The questions were chosen from 204 by trying them on the older texts. The new texts were only used for the score.

## Files

* `five.py`: chooses the questions, makes the table and the trees. Python 3.10 or later, no packages.
* `outcomes.tsv`: the 32 outcomes.
* `unseen.py`: the test on agents not seen.
* `word_length.py`: reads a week of 1F916 and makes the numbers of the last table.
