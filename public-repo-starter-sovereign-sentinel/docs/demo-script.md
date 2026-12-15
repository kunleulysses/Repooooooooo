# Walk through a Sentinel case

A proposed change reduces the position limit of a simulated trading strategy. Four of the five nodes vote for it, which meets the quorum. Can it go live? Open the [proposal](../sample-events/mutation-proposal.json) and compare `consensus.status` with `sentinel.status`. The vote passed. A person still has to approve the risk-policy change.

## Reproduce the review from a clone

Run the following from the repository root with Python 3.

```sh
python3 verify_examples.py
```

The script reads three fictional JSON events. It prints `Verified the mutation, anomaly and capital-sweep examples.` when their IDs, sources and expected review outcomes pass its checks. It runs locally without a UiPath account.

| Open the evidence | Decision recorded in the fixture |
| --- | --- |
| [Mutation proposal](../sample-events/mutation-proposal.json) | Four votes meet the four-vote threshold. The risk-policy change requires human review. |
| [Safety anomaly](../sample-events/sentinel-anomaly.json) | Two votes fall short. A failed safety check recommends rollback, which requires human acknowledgment. |
| [Capital sweep](../sample-events/capital-sweep-request.json) | The simulated transfer requests a policy check and pauses for review. |

To see a failing check, use a disposable clone and change `votes_observed` in the mutation fixture from `4` to `3`. Run the same command again. The checker flags the inconsistency between the votes and the recorded outcome.

## Present the design in UiPath

The [Maestro case notes](../uipath/maestro-case-notes.md) describe the case stages to configure in your own Automation Cloud workspace. Once configured, submit a fixture, inspect the mutation, safety and consensus reviews, and record the human decision. The final audit should identify the original event and the route the reviewer selected.
