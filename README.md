# TokenIQ

ContextCon · Challenge 8 · Do More With Fewer Tokens

Inventory, dispatch and writing agents process the same twelve orders in both modes.

Open TokenIQ.html from the extracted ZIP. Compare all tasks, select Order414 and inspect its hold decision. Toggle latency to see the trade-off.

[Live Meko verification](https://github.com/ankit-parekh-io/token-iq/actions/runs/52143759807) · [Pitch](./TokenIQ-Pitch.pdf) · [Video](./TokenIQ.mp4)

## Design and limits

The paired experiment runs twelve orders in both modes, alternating execution order. Each agent receives its role, order key, prior result and either all twelve orders or one exact match selected from a Meko search. An independent oracle computes the exact final string. Each turn counts compact sorted JSON inputs and outputs with tiktoken cl100k_base. The metric excludes Meko CLI transport, search candidates discarded before the agent boundary, setup, and message protocol overhead. The full-history baseline deliberately repeats the complete list. A local keyed lookup could also reduce payload size.

Full history used 1,297 tokens per task versus 175 with selective retrieval. Mean latency was 2.109 ms vs 148.758 ms. Each mode scored 12/12. The separate ingestion step used 420 source tokens and about 479 ms of writes. The agents are deterministic, so actual model cost is USD 0 in both arms. There is no estimate of model quality or billing savings. Run python3 report.py to regenerate benchmark.md from live.json.

## Reproduce

Use Python 3.10+ from the extracted directory. The interactive viewer replays the supplied live results locally. No live credentials are bundled.

    python3 -m pip install -r requirements.txt
    python3 -m unittest
    python3 main.py
    python3 dashboard.py

Offline mode writes fixture.json. The viewer reads only live.json at build time. For a fresh run start [Meko](https://docs.mekodata.ai/quick-start/) with meko-cli on PATH and use a copy of this folder. Each invocation creates new synthetic datapacks and leaves them for inspection. Live mode never silently switches to fixtures.

    python3 main.py --live
    python3 report.py
    python3 dashboard.py

The recorded run used the official Meko 1.20261215.0 Linux x64 release. The temporary verification workflow was removed. The slides and video document that run. All records are synthetic.
