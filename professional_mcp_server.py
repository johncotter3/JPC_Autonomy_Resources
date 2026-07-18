from pathlib import Path
import csv
import json
import os
import re

from mcp.server.fastmcp import FastMCP

WORKSPACE = Path(os.environ.get("PRO_WORKSPACE", "professional_workspace")).resolve()
mcp = FastMCP("Professional Workspace MCP", json_response=True)


def safe_path(relative_path: str) -> Path:
    root = WORKSPACE.resolve()
    path = (root / relative_path).resolve()
    if not str(path).startswith(str(root)):
        raise ValueError("Unsafe path outside workspace")
    return path


def read_json(relative_path: str):
    return json.loads(safe_path(relative_path).read_text(encoding="utf-8"))


@mcp.tool()
def search_docs(query: str, max_results: int = 5) -> list[dict[str, str]]:
    "Search demo workspace documents, emails, policies, tasks, and CSVs."
    terms = [t.lower() for t in re.findall(r"[a-zA-Z0-9]+", query)]
    results = []
    for path in WORKSPACE.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".txt", ".json", ".csv"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        score = sum(text.lower().count(term) for term in terms)
        if score:
            lines = [line.strip() for line in text.splitlines() if any(term in line.lower() for term in terms)]
            results.append({
                "file": str(path.relative_to(WORKSPACE)),
                "score": str(score),
                "snippet": " | ".join(lines[:4])[:700],
            })
    results.sort(key=lambda item: int(item["score"]), reverse=True)
    return results[:max_results]


@mcp.tool()
def read_file_mcp(relative_path: str) -> str:
    "Read a file from the demo workspace."
    return safe_path(relative_path).read_text(encoding="utf-8")


@mcp.tool()
def lookup_account_mcp(company: str) -> dict:
    "Look up a customer account in the fake CRM."
    accounts = read_json("crm/accounts.json")
    for name, info in accounts.items():
        if company.lower() in name.lower() or name.lower() in company.lower():
            return {"company": name, **info}
    return {"error": f"No account found for {company}"}


@mcp.tool()
def list_tasks_mcp(project: str = "") -> list[dict]:
    "List open tasks from the fake task tracker."
    tasks = read_json("tasks/tasks.json")
    open_tasks = [task for task in tasks if task.get("status") != "done"]
    if project:
        open_tasks = [task for task in open_tasks if task.get("project", "").lower() == project.lower()]
    return open_tasks


@mcp.tool()
def sales_pipeline_mcp() -> dict:
    "Summarize fake sales pipeline CSV data."
    path = safe_path("sales/pipeline.csv")
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    total = sum(int(row["amount"]) for row in rows)
    return {
        "total_pipeline": total,
        "opportunity_count": len(rows),
        "opportunities": rows,
        "risks": [{"account": row["account"], "risk": row["risk"]} for row in rows],
    }


@mcp.tool()
def save_report_mcp(relative_path: str, content: str) -> str:
    "Save a report inside outputs/ in the demo workspace."
    if not relative_path.startswith("outputs/"):
        relative_path = "outputs/" + relative_path
    path = safe_path(relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"Saved to {path.relative_to(WORKSPACE)}"


@mcp.resource("policy://customer-data")
def customer_data_policy() -> str:
    "Customer data policy resource."
    return safe_path("policies/customer_data_policy.txt").read_text(encoding="utf-8")


@mcp.prompt()
def customer_update_prompt(company: str, issue: str) -> str:
    "Create a prompt template for a customer-safe status update."
    return f"Write a customer-safe status update for {company} about this issue: {issue}. Include impact, owner, timeline, mitigation, and next checkpoint."


if __name__ == "__main__":
    mcp.run(transport="stdio")
