# The route to L1

Every step of the route to L1 is borrowed. Sasha Rush's [Tensor Puzzles](../rte-01-puzzles)
come first, then chapters 2 to 5 of Sebastian Raschka's *Build a Large Language
Model (From Scratch)*. This folder holds the answers to those chapters and the
tests that grade them.

| | Step | What grades it |
|---|---|---|
| 1 | Tensor Puzzles: 21 puzzles, one expression each, twenty of them inside eighty columns | the checker inside the notebook |
| 2 | Text data: tokenizer, sliding window, embeddings | `test_ch02.py`: upstream's test and four of mine |
| 3 | Causal attention: scores, mask, multiple heads | `test_ch03.py` |
| 4 | The GPT: blocks, normalisation, residuals, logits | `test_ch04.py` |
| 5 | Pretraining: the loop, train and validation loss, sampling | `test_ch05.py` |

Raschka's book ships almost no assertions. So the tests of steps 2 to 5 are
written here, against what each chapter states, and each suite was broken on
purpose to prove it can fail
([why](../../DECISIONS.md#borrowed-graders-not-written-lessons)). They run once
this directory is copied into a clone of the book.
