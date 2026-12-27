# TokenIQ paired benchmark
Agent payloads use cl100k_base. Elapsed times include serialization and tokenization. No inference API was called.
| Order | Full tokens | Meko tokens | Full ms | Meko ms | Full exact | Meko exact |
|---|---|---|---|---|---|---|
| Order410 | 1297 | 175 | 12.106 | 159.175 | True | True |
| Order411 | 1297 | 175 | 1.31 | 209.29 | True | True |
| Order412 | 1297 | 175 | 1.132 | 147.204 | True | True |
| Order413 | 1297 | 175 | 1.24 | 134.029 | True | True |
| Order414 | 1297 | 175 | 1.173 | 118.111 | True | True |
| Order415 | 1297 | 175 | 1.227 | 131.665 | True | True |
| Order416 | 1297 | 175 | 1.128 | 136.38 | True | True |
| Order417 | 1297 | 175 | 1.17 | 122.767 | True | True |
| Order418 | 1297 | 175 | 1.118 | 130.012 | True | True |
| Order419 | 1297 | 175 | 1.128 | 129.881 | True | True |
| Order420 | 1297 | 175 | 1.059 | 180.633 | True | True |
| Order421 | 1297 | 175 | 1.522 | 185.952 | True | True |

full: 15564 tokens, 1297.0 per task, 2.109 ms mean, 12/12 correct, USD 0 model cost.

selective: 2100 tokens, 175.0 per task, 148.758 ms mean, 12/12 correct, USD 0 model cost.

Separate setup: 420 source tokens, 479.37 ms of writes. Excludes datapack creation and transport.