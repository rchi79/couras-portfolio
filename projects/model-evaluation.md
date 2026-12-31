# Does the result travel to another set of examples?

[Portfolio](../README.md) · NYU Big Data · December 2026

My model identification work asks which language model wrote a passage. One experiment compared a baseline against a method that used the order of tokens. I tracked precision and recall separately for each target.

For the GLM-5.3 target, the token method got 65 of 73 predictions right on the development folds. On a previously used comparison panel it got 13 of 19 right. Both sets had been used in the research process, so the comparison is exploratory.

| Same method, one target | Correct predictions | Precision | Recall |
|---|---:|---:|---:|
| Development folds | 65 of 73 | 89.04% | 54.17% |
| Reused comparison panel | 13 of 19 | 68.42% | 43.33% |

The smaller sample makes the second estimate especially uncertain. I would reserve a fresh set of prompts before making a general claim.

## The question for Couras

What did the test actually measure? In the [order correction test](../couras/engineering.md), six checks showed which messages reached the model. To measure whether it understood them, I would score the final quantity across new scenarios, including ambiguous revisions and multilingual input. I also plan to use this research to compare candidate models and explore local fine-tuning on a Mac mini. That work is separate from the models serving the web preview.
