# AI Handoff Toolkit

Give a new assistant the decisions and sources it needs to continue a project.

[Try the interactive demo](https://jtcorthorn.github.io/ai-handoff-toolkit/) · [Download v1.0.0](https://github.com/jtcorthorn/ai-handoff-toolkit/archive/refs/tags/v1.0.0.zip)

## Try a product launch

Extract the ZIP. Open a terminal in its root with Python 3.10+ and run:

```sh
python check_files.py --demo
python check_transfer.py --demo
```

The first test catches an altered instruction. The second catches an unsafe launch recommendation and shows the corrected result. Both demos run locally without an AI account.

## Copy these prompts

**Outgoing assistant**

> Fill in HANDOFF.md from approved sources only. Identify the last verified outcome, each decision with its source, exceptions, open questions and next reversible step. Flag gaps. Omit secrets and do not take external actions.

**Incoming assistant**

> Read only the handoff and the supplied evidence. For each case return a JSON array entry with case, decision, source and pending as exact strings from the supplied vocabulary. If evidence is missing, stop and state what is missing. Do not carry out the decisions.

Give the receiver only [launch.md](example/launch.md) for the exercise. Keep the answer key separate. Save their JSON in a new file. The included answers deliberately fail case C. Compare them first, then substitute your own paths:

```sh
python check_transfer.py --key example/key.json --answers example/answers.json
python check_files.py --approved example/launch.md --received received.md
```

For the second command obtain a separate received copy first. For real work the owner prepares three cases (replay, transfer, exception) and an independent key following the example schema. Never put confidential data into an unapproved assistant.

Exit 0 means match, 1 different, 2 invalid or incomplete. Exact strings and byte comparisons cannot prove comprehension or permission. Run `python -m unittest discover -s tests`.

## Credits and license

The comparison tools adapt [OS Forge](https://github.com/jtcorthorn/os-forge) under MIT. The workspace approach was informed by [ICM Architect](https://github.com/RinDig/icm-architect) by Jake Van Clief and the [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021) by Jake Van Clief and David McDermott. This independent project does not bundle their skill or imply endorsement.

MIT. See [LICENSE](LICENSE) and [credits](THIRD_PARTY_NOTICES.md).
