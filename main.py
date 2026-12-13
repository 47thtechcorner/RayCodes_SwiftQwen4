import html
import json
import os
import time
from pathlib import Path
import matplotlib  # pyright: ignore
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # pyright: ignore
import pandas as pd  # pyright: ignore
import requests  # pyright: ignore

BASE_URL = os.getenv("AI_BASE_URL", "http://127.0.0.1:8080/v1").rstrip("/")
API_KEY = os.getenv("AI_API_KEY", "local")
MODEL = os.getenv("AI_MODEL", "Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS")
FOOTPRINT = "15.54 GB Shard + 21.76 GB PLE"


def verify_runtime() -> None:
    try:
        resp = requests.get(f"{BASE_URL}/models", headers={"Authorization": f"Bearer {API_KEY}"}, timeout=10)
        resp.raise_for_status()
    except Exception as exc:
        raise RuntimeError(f"Inference server unreachable at {BASE_URL}. Start llama-server first.") from exc


def query_model(prompt: str) -> tuple[str, int, float]:
    t0 = time.perf_counter()
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 2048,
    }
    resp = requests.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json=payload,
        timeout=600,
    )
    resp.raise_for_status()
    data = resp.json()
    elapsed = max(time.perf_counter() - t0, 0.01)
    content = data["choices"][0]["message"]["content"]
    tokens = data.get("usage", {}).get("completion_tokens") or max(len(content.split()), 1)
    return content, int(tokens), elapsed


def parse_json_block(raw: str) -> dict:
    start, end = raw.find("{"), raw.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Model response did not contain a valid JSON object.")
    return json.loads(raw[start : end + 1])


def render_template(template_path: str, replacements: dict[str, str], out_path: str) -> None:
    text = Path(template_path).read_text(encoding="utf-8")
    for key, val in replacements.items():
        text = text.replace(f"{{{{{key}}}}}", val)
    Path(out_path).write_text(text, encoding="utf-8")


def task_1_repo_doctor() -> dict:
    files = {p.name: p.read_text(encoding="utf-8") for p in sorted(Path("inputs/1_repo_doctor").glob("*.py"))}
    bundle = "\n\n".join(f"### {name}\n{code}" for name, code in files.items())
    prompt = (
        "Audit these Python modules for bugs, security risks, and import dependencies. "
        "Return strict JSON with keys: status_badge, stats_html, hot_files_html, graph_svg, findings_html, patch_text.\n\n"
        f"{bundle}"
    )
    raw, tokens, elapsed = query_model(prompt)
    parsed = parse_json_block(raw)
    Path("outputs/1_repo_doctor.patch").write_text(parsed.get("patch_text", ""), encoding="utf-8")
    render_template(
        "templates/1_repo_doctor_template.html",
        {
            "status_badge": html.escape(str(parsed.get("status_badge", "Audit Complete"))),
            "stats_html": str(parsed.get("stats_html", "")),
            "hot_files_html": str(parsed.get("hot_files_html", "")),
            "graph_svg": str(parsed.get("graph_svg", "")),
            "findings_html": str(parsed.get("findings_html", "")),
            "patch_text": html.escape(str(parsed.get("patch_text", ""))),
        },
        "outputs/1_repo_doctor.html",
    )
    return {"task": "Python Repo Doctor", "deliverable": "outputs/1_repo_doctor.html", "tokens": tokens, "time": elapsed}


def task_2_csv_chart_analyst() -> dict:
    df = pd.read_csv("inputs/2_csv_chart_analyst.csv")
    df["parsed_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
    df["revenue_usd"] = pd.to_numeric(df["revenue_usd"], errors="coerce")
    df["revenue_usd"] = df["revenue_usd"].fillna(round(float(df["revenue_usd"].median()), 2))
    df["month"] = df["parsed_date"].dt.to_period("M").astype(str)
    df["hour"] = df["parsed_date"].dt.hour
    df.to_csv("outputs/2_csv_chart_analyst_cleaned.csv", index=False)

    fig, axes = plt.subplots(2, 2, figsize=(11, 7), dpi=130)
    monthly = df.groupby("month")["revenue_usd"].sum()
    axes[0, 0].plot(range(len(monthly)), monthly.values, color="#3B82F6", linewidth=2.2)
    axes[0, 0].set_title("Monthly Revenue Trend (USD)")
    cat_counts = df["category"].value_counts()
    axes[0, 1].bar(cat_counts.index, cat_counts.values, color="#059669")
    axes[0, 1].set_title("Top Product Categories")
    hr_counts = df["hour"].value_counts().sort_index()
    axes[1, 0].bar(hr_counts.index, hr_counts.values, color="#7E22CE")
    axes[1, 0].set_title("Orders by Hour of Day")
    reg_counts = df["region"].value_counts()
    axes[1, 1].bar(reg_counts.index, reg_counts.values, color="#EF4444")
    axes[1, 1].set_title("Orders by Region")
    plt.tight_layout()
    plt.savefig("outputs/2_csv_chart_analyst.png", dpi=130)
    plt.close(fig)

    summary_csv = df.describe(include="all").to_string()
    prompt = (
        "Analyze this cleaned sales dataset summary and identify trends, data-cleaning fixes, and anomalies. "
        "Return strict JSON with keys: summary_headline, chart_bullets_html, log_items_html.\n\n"
        f"{summary_csv}"
    )
    raw, tokens, elapsed = query_model(prompt)
    parsed = parse_json_block(raw)
    render_template(
        "templates/2_csv_chart_analyst_template.html",
        {
            "summary_headline": html.escape(str(parsed.get("summary_headline", ""))),
            "chart_path": "2_csv_chart_analyst.png",
            "chart_bullets_html": str(parsed.get("chart_bullets_html", "")),
            "log_items_html": str(parsed.get("log_items_html", "")),
        },
        "outputs/2_csv_chart_analyst.html",
    )
    return {"task": "Sales Chart & Data Analyst", "deliverable": "outputs/2_csv_chart_analyst.html", "tokens": tokens, "time": elapsed}


def task_3_workflow_generator() -> dict:
    trace = Path("inputs/3_workflow_generator.json").read_text(encoding="utf-8")
    prompt = (
        "Reconstruct these sequential desktop UI events into a 4-step automation workflow and runnable Python script. "
        "Return strict JSON with keys: event_count_badge, workflow_subtitle, steps_cards_html, generated_code.\n\n"
        f"{trace}"
    )
    raw, tokens, elapsed = query_model(prompt)
    parsed = parse_json_block(raw)
    Path("outputs/3_workflow_generator.py").write_text(str(parsed.get("generated_code", "")), encoding="utf-8")
    render_template(
        "templates/3_workflow_generator_template.html",
        {
            "event_count_badge": html.escape(str(parsed.get("event_count_badge", "Trace Reconstructed"))),
            "workflow_subtitle": html.escape(str(parsed.get("workflow_subtitle", ""))),
            "steps_cards_html": str(parsed.get("steps_cards_html", "")),
            "generated_code": html.escape(str(parsed.get("generated_code", ""))),
        },
        "outputs/3_workflow_generator.html",
    )
    return {"task": "Workflow Automation Builder", "deliverable": "outputs/3_workflow_generator.html", "tokens": tokens, "time": elapsed}


TASKS = [task_1_repo_doctor, task_2_csv_chart_analyst, task_3_workflow_generator]


def update_benchmark_report(records: list[dict]) -> None:
    lines = [
        "# Swift-Qwen4-35B-A3B Generation Benchmark Report",
        "",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in records:
        speed = r["tokens"] / r["time"]
        lines.append(f"| {r['task']} | {r['deliverable']} | {r['tokens']} | {r['time']:.1f} | {speed:.2f} | {FOOTPRINT} |")
    Path("outputs/generation_benchmark_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    os.makedirs("outputs", exist_ok=True)
    verify_runtime()
    results = [task_fn() for task_fn in TASKS]
    update_benchmark_report(results)
    print("All 3 workflows completed. Benchmark saved to outputs/generation_benchmark_report.md")


if __name__ == "__main__":
    main()

