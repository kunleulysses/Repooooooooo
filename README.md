# AI-Fi Sovereign Sentinel

A UiPath AgentHack case-design prototype for reviewing changes proposed by autonomous agents. Three fictional events show how a human reviewer can distinguish a proposal with enough votes, a failed safety check and a request to move capital.

| Sample | What the reviewer sees |
| --- | --- |
| [Mutation proposal](public-repo-starter-sovereign-sentinel/sample-events/mutation-proposal.json) | Four of four required votes. The risk-policy change still requires human review. |
| [Safety anomaly](public-repo-starter-sovereign-sentinel/sample-events/sentinel-anomaly.json) | Two of four required votes. The proposed rollback requires human acknowledgment. |
| [Capital sweep](public-repo-starter-sovereign-sentinel/sample-events/capital-sweep-request.json) | A simulated transfer pauses for policy review. |

### Walk through the prototype

Start with the [architecture](public-repo-starter-sovereign-sentinel/docs/architecture.md), then follow the [demo script](public-repo-starter-sovereign-sentinel/docs/demo-script.md). The [Maestro case notes](public-repo-starter-sovereign-sentinel/uipath/maestro-case-notes.md) describe how to model the workflow. This repository supplies agent briefs, case notes and sample inputs. A hosted Maestro workflow and a production agent runtime are outside this package.

### Verify the examples

Run the fixture check from the repository root using Python 3. It reads the three JSON examples, checks their event identities and verifies each documented review outcome.

```sh
python3 verify_examples.py
```

[Original prototype overview](public-repo-starter-sovereign-sentinel/README.md) · [License](LICENSE)
