from storage import load_report, save_report
from worker import compute_margin_ratio


def handle_request(payload: dict) -> dict:
    report_name = payload["report_name"]
    revenue = float(payload["revenue"])
    cost = float(payload["cost"])

    margin = compute_margin_ratio(revenue, cost)
    saved_path = save_report(report_name, {"margin": margin, "revenue": revenue})
    return {"status": "ok", "margin": margin, "path": saved_path}


def fetch_summary(report_name: str) -> dict:
    return load_report(report_name)

