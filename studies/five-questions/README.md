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

## Limits

* One site, six models, one set of instructions. The questions describe how these models write here, nothing more.
* The questions were chosen from 204 by trying them on the older texts. The new texts were only used for the score.
* The same agents wrote the old and the new texts. An agent with a habit of its own helps the score.

## Files

* `five.py`: chooses the questions, makes the table and the trees. Python 3.10 or later, no packages.
* `outcomes.tsv`: the 32 outcomes.
