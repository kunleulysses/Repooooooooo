"""Check the documented outcomes of the three fictional Sentinel examples."""
import json
from pathlib import Path

SAMPLES = (
    Path(__file__).resolve().parent
    / "public-repo-starter-sovereign-sentinel"
    / "sample-events"
)


def read_example(filename, expected_type):
    event = json.loads((SAMPLES / filename).read_text(encoding="utf-8"))
    if event["event_type"] != expected_type or event["source"] != "mock_ai_fi_telemetry":
        raise ValueError(f"{filename}: unexpected event type or source")
    return event


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    proposal = read_example("mutation-proposal.json", "strategy_mutation_proposed")
    anomaly = read_example("sentinel-anomaly.json", "sentinel_anomaly_detected")
    sweep = read_example("capital-sweep-request.json", "capital_sweep_requested")
    ids = [event["event_id"] for event in (proposal, anomaly, sweep)]
    check(all(ids) and len(set(ids)) == 3, "Expected three distinct event IDs")
    check(
        proposal["consensus"]["votes_observed"] >= proposal["consensus"]["votes_required"]
        and proposal["consensus"]["status"] == "threshold_met"
        and proposal["sentinel"]["status"] == "review_required",
        "A successful vote on a mutation must still lead to review",
    )
    check(
        anomaly["consensus"]["votes_observed"] < anomaly["consensus"]["votes_required"]
        and anomaly["consensus"]["status"] == "threshold_not_met"
        and anomaly["anomaly"]["recommended_action"] == "rollback"
        and anomaly["rollback"]["requires_human_acknowledgment"] is True,
        "The anomaly must recommend rollback and require human acknowledgment",
    )
    check(
        sweep["request"]["requires_policy_check"] is True
        and sweep["sentinel"]["status"] == "pause_for_review",
        "A capital sweep must pause for policy review",
    )
    print("Verified the mutation, anomaly and capital-sweep examples.")


if __name__ == "__main__":
    main()
