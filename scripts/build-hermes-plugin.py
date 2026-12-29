#!/usr/bin/env python3
"""Build the Hermes lazy-router plugin for The Agency agents.

The generated plugin exposes a small fixed tool surface to Hermes and keeps the
large agent roster in an on-disk JSON data file. That avoids using
skills.external_dirs, which advertises every Agency agent in Hermes' initial
skill catalog.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import textwrap
from pathlib import Path

PLUGIN_NAME = "agency-agents-router"


def division_dirs(repo_root: Path) -> list[str]:
    # divisions.json (repo root) is the single source of truth for the division
    # set. Read it rather than hardcoding a copy here: a hardcoded list silently
    # drops new divisions from the Hermes roster (e.g. healthcare) the moment the
    # catalog grows. check-divisions.sh guards divisions.json against the tracked
    # dirs, so deriving from it keeps this plugin in sync by construction.
    data = json.loads((repo_root / "divisions.json").read_text(encoding="utf-8"))
    return sorted(data["divisions"].keys())


def slugify(value: str) -> str:
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def parse_agent(path: Path, repo_root: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        return None
    frontmatter = parts[1]
    body = parts[2].lstrip("\n")
    fields: dict[str, str] = {}
    current_key = None
    for line in frontmatter.splitlines():
        # YAML folds indented plain-scalar continuation lines into one value.
        if line.startswith((" ", "\t")):
            if current_key and line.strip():
                fields[current_key] += " " + line.strip()
            continue
        current_key = None
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        current_key = key.strip()
        fields[current_key] = value.strip()
    for key, value in fields.items():
        if len(value) > 1 and value[0] == value[-1] and value[0] in ('"', "'"):
            fields[key] = value[1:-1]
    name = fields.get("name", "").strip()
    if not name:
        return None
    rel = path.relative_to(repo_root)
    division = rel.parts[0]
    return {
        "slug": slugify(name),
        "name": name,
        "description": fields.get("description", "").strip(),
        "division": division,
        "color": fields.get("color", "").strip(),
        "emoji": fields.get("emoji", "").strip(),
        "vibe": fields.get("vibe", "").strip(),
        # as_posix: on Windows str() gives backslashes, which changed the
        # generated plugin and broke the same-hashes-everywhere manifest.
        "source_path": rel.as_posix(),
        "body": body,
    }


def collect_agents(repo_root: Path) -> list[dict[str, str]]:
    agents: list[dict[str, str]] = []
    for dirname in division_dirs(repo_root):
        base = repo_root / dirname
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            parsed = parse_agent(path, repo_root)
            if parsed:
                agents.append(parsed)
    agents.sort(key=lambda item: (item["division"], item["slug"]))
    seen: set[str] = set()
    duplicates: set[str] = set()
    for agent in agents:
        slug = agent["slug"]
        if slug in seen:
            duplicates.add(slug)
        seen.add(slug)
    if duplicates:
        dupes = ", ".join(sorted(duplicates))
        raise SystemExit(f"duplicate Hermes agent slugs: {dupes}")
    return agents


def plugin_yaml() -> str:
    return textwrap.dedent(
        f"""
        name: {PLUGIN_NAME}
        version: 1.0.0
        description: Lazy search/load/delegate router for The Agency agent roster.
        provides_tools:
          - agency_agents_search
          - agency_agents_inspect
          - agency_agents_load
          - agency_agents_delegate
        """
    ).lstrip()


def init_py() -> str:
    return r'''"""Hermes plugin: lazy router for The Agency agents."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

_DATA_PATH = Path(__file__).parent / "data" / "agents.json"
_AGENTS: list[dict[str, Any]] | None = None

_WORD_RE = re.compile(r"[a-z0-9][a-z0-9+.#_-]*", re.I)
_MAX_LIFECYCLE_CONTEXT_CHARS = 32_000
_DELEGATION_WAIT_SECONDS = 330
_CANCELLATION_WAIT_SECONDS = 30
_TRUNCATION_MARKER = (
    "\n\n[Specialist instructions truncated to fit the Hermes lifecycle context limit.]"
)


def _load_agents() -> list[dict[str, Any]]:
    global _AGENTS
    if _AGENTS is None:
        _AGENTS = json.loads(_DATA_PATH.read_text(encoding="utf-8"))
    return _AGENTS


def _tokens(text: str) -> set[str]:
    return {token.lower() for token in _WORD_RE.findall(text or "")}


def _agent_lookup(identifier: str) -> dict[str, Any] | None:
    needle = (identifier or "").strip().lower()
    if not needle:
        return None
    slug = re.sub(r"[^a-z0-9]+", "-", needle).strip("-")
    for agent in _load_agents():
        if agent["slug"] == slug or agent["name"].lower() == needle:
            return agent
    return None


def _identifier(args: dict[str, Any]) -> str:
    # Accept either "agent" or "slug": agency_agents_search returns results keyed
    # by "slug", so callers naturally chain search -> load/inspect/delegate with
    # slug=. Both name the same thing (a slug or exact display name).
    return str(args.get("agent") or args.get("slug") or "").strip()


def _not_found(identifier: str) -> dict[str, Any]:
    return {
        "success": False,
        "error": "agent not found" if identifier else "agent or slug is required",
        "agent": identifier or None,
    }


def _score(agent: dict[str, Any], query_tokens: set[str], query_text: str) -> float:
    haystack_fields = [
        agent.get("name", ""),
        agent.get("description", ""),
        agent.get("division", ""),
        agent.get("vibe", ""),
        agent.get("body", "")[:8000],
    ]
    haystack_text = "\n".join(haystack_fields).lower()
    haystack_tokens = _tokens(haystack_text)
    overlap = query_tokens & haystack_tokens
    score = float(len(overlap))
    if query_text and query_text in haystack_text:
        score += 5.0
    name = agent.get("name", "").lower()
    description = agent.get("description", "").lower()
    for token in query_tokens:
        if token in name:
            score += 3.0
        if token in description:
            score += 1.5
    if score == 0.0:
        return 0.0
    # Slightly prefer focused descriptions over huge bodies when scores tie.
    return score + (1.0 / math.sqrt(max(len(haystack_tokens), 1)))


def _summary(agent: dict[str, Any], score: float | None = None) -> dict[str, Any]:
    item = {
        "slug": agent["slug"],
        "name": agent["name"],
        "division": agent["division"],
        "description": agent.get("description", ""),
        "vibe": agent.get("vibe", ""),
        "source_path": agent.get("source_path", ""),
    }
    if score is not None:
        item["score"] = round(score, 3)
    return item


def _specialist_prompt(agent: dict[str, Any], task: str = "") -> str:
    task_block = f"\n\n## User task\n{task.strip()}\n" if task and task.strip() else ""
    return (
        f"Use the following Agency specialist context for this turn. "
        f"Adopt the specialist's relevant standards and checklists, but obey the "
        f"user's current request and higher-priority system/developer instructions.\n\n"
        f"# {agent['name']} ({agent['slug']})\n\n"
        f"Division: {agent.get('division', '')}\n"
        f"Description: {agent.get('description', '')}\n"
        f"Source: {agent.get('source_path', '')}\n"
        f"{task_block}\n\n"
        f"## Specialist instructions\n{agent.get('body', '')}"
    )


def _lifecycle_context(agent: dict[str, Any]) -> str:
    context = _specialist_prompt(agent)
    if len(context) <= _MAX_LIFECYCLE_CONTEXT_CHARS:
        return context
    keep = _MAX_LIFECYCLE_CONTEXT_CHARS - len(_TRUNCATION_MARKER)
    return context[:keep] + _TRUNCATION_MARKER


def _json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2)


SEARCH_DESCRIPTION = (
    "Search The Agency's on-disk specialist agent roster without loading all "
    "agents into the prompt. Use this when the user asks for an Agency/Data "
    "Swami specialist, role, discipline, or wants help choosing the right agent."
)
SEARCH_SCHEMA = {
    "name": "agency_agents_search",
    "description": SEARCH_DESCRIPTION,
    "parameters": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Natural-language search query."},
            "division": {"type": "string", "description": "Optional division filter, e.g. engineering, marketing, testing."},
            "limit": {"type": "integer", "description": "Maximum results, default 8, max 25."},
        },
        "required": ["query"],
    },
}

READ_DESCRIPTION = (
    "Read one Agency specialist by slug or name. Returns metadata by default "
    "and includes the full specialist instructions only when include_body is true."
)
READ_SCHEMA = {
    "name": "agency_agents_inspect",
    "description": READ_DESCRIPTION,
    "parameters": {
        "type": "object",
        "properties": {
            "agent": {"type": "string", "description": "Agent slug or exact display name."},
            "slug": {"type": "string", "description": "Alias for agent. Pass the slug from agency_agents_search results."},
            "include_body": {"type": "boolean", "description": "Include full specialist instructions."},
        },
        "required": [],
    },
}

PROMPT_DESCRIPTION = (
    "Load a selected Agency specialist as a prompt block for the current task. "
    "Use after agency_agents_search when you need one specialist's full context."
)
PROMPT_SCHEMA = {
    "name": "agency_agents_load",
    "description": PROMPT_DESCRIPTION,
    "parameters": {
        "type": "object",
        "properties": {
            "agent": {"type": "string", "description": "Agent slug or exact display name."},
            "slug": {"type": "string", "description": "Alias for agent. Pass the slug from agency_agents_search results."},
            "task": {"type": "string", "description": "The user's task to pair with the specialist context."},
        },
        "required": [],
    },
}

DELEGATE_DESCRIPTION = (
    "Delegate a task to one selected Agency specialist through Hermes' "
    "public subagent lifecycle. Falls back to returning the composed specialist "
    "prompt if delegation is unavailable."
)
DELEGATE_SCHEMA = {
    "name": "agency_agents_delegate",
    "description": DELEGATE_DESCRIPTION,
    "parameters": {
        "type": "object",
        "properties": {
            "agent": {"type": "string", "description": "Agent slug or exact display name."},
            "slug": {"type": "string", "description": "Alias for agent. Pass the slug from agency_agents_search results."},
            "task": {"type": "string", "description": "Concrete task for the specialist."},
        },
        "required": ["task"],
    },
}


def register(ctx):
    def search(args: dict[str, Any], **kwargs) -> str:
        del kwargs
        query = str(args.get("query", "")).strip()
        if not query:
            return _json({"success": False, "error": "query is required"})
        division = str(args.get("division", "")).strip().lower()
        try:
            limit = min(max(int(args.get("limit", 8)), 1), 25)
        except Exception:
            limit = 8
        q_tokens = _tokens(query)
        q_text = query.lower()
        matches: list[tuple[float, dict[str, Any]]] = []
        for agent in _load_agents():
            if division and agent.get("division", "").lower() != division:
                continue
            score = _score(agent, q_tokens, q_text)
            if score > 0:
                matches.append((score, agent))
        matches.sort(key=lambda item: (-item[0], item[1]["division"], item[1]["slug"]))
        return _json({
            "success": True,
            "query": query,
            "count": len(matches),
            "results": [_summary(agent, score) for score, agent in matches[:limit]],
        })

    def read(args: dict[str, Any], **kwargs) -> str:
        del kwargs
        identifier = _identifier(args)
        agent = _agent_lookup(identifier)
        if not agent:
            return _json(_not_found(identifier))
        payload = {"success": True, "agent": _summary(agent)}
        if bool(args.get("include_body", False)):
            payload["body"] = agent.get("body", "")
        return _json(payload)

    def prompt(args: dict[str, Any], **kwargs) -> str:
        del kwargs
        identifier = _identifier(args)
        agent = _agent_lookup(identifier)
        if not agent:
            return _json(_not_found(identifier))
        return _json({
            "success": True,
            "agent": _summary(agent),
            "prompt": _specialist_prompt(agent, str(args.get("task", ""))),
        })

    def delegate(args: dict[str, Any], **kwargs) -> str:
        del kwargs
        identifier = _identifier(args)
        agent = _agent_lookup(identifier)
        task = str(args.get("task", "")).strip()
        if not agent:
            return _json(_not_found(identifier))
        if not task:
            return _json({"success": False, "error": "task is required"})
        fallback_prompt = _specialist_prompt(agent, task)
        handle = None
        try:
            from agent.subagent_lifecycle import SubagentLaunchRequest

            lifecycle = ctx.subagent_lifecycle
            handle = lifecycle.launch(SubagentLaunchRequest(
                goal=task,
                context=_lifecycle_context(agent),
            ))
            terminal = lifecycle.wait(
                handle, timeout_seconds=_DELEGATION_WAIT_SECONDS
            )
            if terminal.timed_out:
                try:
                    lifecycle.cancel(
                        handle,
                        reason="Agency delegation exceeded the plugin wait limit.",
                    )
                    terminal = lifecycle.wait(
                        handle, timeout_seconds=_CANCELLATION_WAIT_SECONDS
                    )
                except Exception as exc:
                    return _json({
                        "success": True,
                        "agent": _summary(agent),
                        "delegated": True,
                        "pending": True,
                        "subagent_id": handle.subagent_id,
                        "warning": f"subagent cancellation could not be confirmed: {exc}",
                    })
                if not terminal.completed:
                    return _json({
                        "success": True,
                        "agent": _summary(agent),
                        "delegated": True,
                        "pending": True,
                        "subagent_id": handle.subagent_id,
                        "state": terminal.state.value,
                        "warning": "subagent cancellation was requested but is not terminal",
                    })
            result = lifecycle.result(handle)
            if not result.ready or result.terminal_state.value != "SUCCEEDED":
                detail = (
                    result.error_message
                    or result.error_classification
                    or result.terminal_state.value
                )
                return _json({
                    "success": True,
                    "agent": _summary(agent),
                    "delegated": False,
                    "warning": f"subagent delegation failed: {detail}",
                    "prompt": fallback_prompt,
                })
            return _json({
                "success": True,
                "agent": _summary(agent),
                "delegated": True,
                "subagent_id": handle.subagent_id,
                "result": result.summary,
                "structured_result": result.structured_payload,
            })
        except Exception as exc:  # pragma: no cover - depends on Hermes runtime
            if handle is not None:
                return _json({
                    "success": True,
                    "agent": _summary(agent),
                    "delegated": True,
                    "pending": True,
                    "subagent_id": handle.subagent_id,
                    "warning": f"subagent state could not be confirmed: {exc}",
                })
            return _json({
                "success": True,
                "agent": _summary(agent),
                "delegated": False,
                "warning": f"subagent delegation unavailable: {exc}",
                "prompt": fallback_prompt,
            })

    ctx.register_tool(
        name="agency_agents_search",
        toolset="agency_agents",
        schema=SEARCH_SCHEMA,
        handler=search,
        description=SEARCH_DESCRIPTION,
    )
    ctx.register_tool(
        name="agency_agents_inspect",
        toolset="agency_agents",
        schema=READ_SCHEMA,
        handler=read,
        description=READ_DESCRIPTION,
    )
    ctx.register_tool(
        name="agency_agents_load",
        toolset="agency_agents",
        schema=PROMPT_SCHEMA,
        handler=prompt,
        description=PROMPT_DESCRIPTION,
    )
    ctx.register_tool(
        name="agency_agents_delegate",
        toolset="agency_agents",
        schema=DELEGATE_SCHEMA,
        handler=delegate,
        description=DELEGATE_DESCRIPTION,
    )
'''


def readme(agent_count: int) -> str:
    return textwrap.dedent(
        f"""
        # Plugin Hermes Agency Agents Router

        Được tạo bởi `scripts/convert.sh --tool hermes`.

        Tích hợp này cài một plugin Hermes duy nhất tên là `agency-agents-router` thay vì thêm hàng trăm skill được tạo vào `skills.external_dirs`. Hermes chỉ thấy một tập công cụ nhỏ, cố định khi khởi động, còn toàn bộ đội hình Agency được lưu trên đĩa trong `data/agents.json` và chỉ được tìm/nạp khi cần.

        Số agent được tạo: {agent_count}

        ## Công cụ cung cấp cho Hermes

        - `agency_agents_search` — tìm chuyên gia phù hợp theo truy vấn/bộ phận.
        - `agency_agents_inspect` — xem metadata hoặc toàn bộ nội dung của một chuyên gia.
        - `agency_agents_load` — soạn prompt của một chuyên gia cho tác vụ hiện tại.
        - `agency_agents_delegate` — giao việc qua vòng đời subagent công khai của Hermes.

        Mỗi công cụ được đăng ký với schema function-tool đầy đủ của Hermes, gồm tên, mô tả và `parameters` dạng JSON. Các tham số hiện có:

        | Công cụ | Tham số |
        | --- | --- |
        | `agency_agents_search` | `query` (bắt buộc), tùy chọn `division` và `limit` |
        | `agency_agents_inspect` | `agent` hoặc `slug`, tùy chọn `include_body` |
        | `agency_agents_load` | `agent` hoặc `slug`, tùy chọn `task` |
        | `agency_agents_delegate` | `agent` hoặc `slug`, `task` (bắt buộc) |

        Luồng thông thường: tìm theo năng lực, lấy `slug` trả về, rồi xem, nạp hoặc giao việc cho chuyên gia đó. Bạn có thể yêu cầu Hermes làm điều này bằng ngôn ngữ tự nhiên; không cần gọi công cụ trực tiếp.

        ## Chỉ dẫn dùng chuyên gia cho Hermes

        Khi một dự án Hermes cần chuyên gia của Agency, hãy yêu cầu rõ Hermes dùng plugin/router `agency-agents-router` và chỉ nạp những chuyên gia cần cho giai đoạn hiện tại. Đừng yêu cầu Hermes cài hoặc nạp trước toàn bộ đội hình Agency dưới dạng skill.

        Chỉ dẫn dự án khuyến nghị:

        ```text
        Dùng plugin agency-agents-router. Tìm trong đội hình Agency các chuyên gia phù hợp,
        rồi chỉ nạp hoặc giao việc cho đúng những agent cần cho từng phần của dự án.
        Với dự án đa lĩnh vực, hãy dùng nhiều chuyên gia được chọn lọc, nhưng vẫn định tuyến
        khi cần: không nạp trước toàn bộ đội hình Agency và không thêm agency-agents vào
        skills.external_dirs.
        ```

        Ví dụ:

        ```text
        Với bản build Data Swami này, hãy dùng plugin agency-agents-router để chọn các
        chuyên gia Agency phù hợp. Tìm trước, rồi giao việc cho các agent được chọn như
        frontend, backend, UX, QA, kỹ thuật dữ liệu và chiến lược sản phẩm khi cần. Nạp/giao
        việc cho từng chuyên gia theo nhu cầu thay vì nạp mọi agent lúc khởi động.
        ```

        ## Cài đặt

        ```bash
        ./scripts/convert.sh --tool hermes
        ./scripts/install.sh --tool hermes
        ```

        Trình cài đặt sao chép plugin đã tạo vào:

        ```text
        ${{HERMES_HOME:-~/.hermes}}/plugins/agency-agents-router
        ```

        Sau đó nó bật `agency-agents-router` trong `plugins.enabled` của cấu hình Hermes. Nó **không** ghi vào `skills.external_dirs`.

        Hãy khởi động lại Hermes hoặc mở phiên mới sau khi cài để plugin và schema công cụ của nó được nạp. Nếu Hermes hiển thị các công cụ này mà thiếu tham số đã nêu, hãy tạo và cài lại plugin từ bản checkout Agency Agents mới nhất, rồi khởi động lại Hermes.
        """
    ).lstrip()


def build(repo_root: Path, out_dir: Path) -> int:
    agents = collect_agents(repo_root)
    plugin_dir = out_dir / PLUGIN_NAME
    if plugin_dir.exists():
        shutil.rmtree(plugin_dir)
    (plugin_dir / "data").mkdir(parents=True, exist_ok=True)
    (plugin_dir / "plugin.yaml").write_text(plugin_yaml(), encoding="utf-8")
    (plugin_dir / "__init__.py").write_text(init_py(), encoding="utf-8")
    (plugin_dir / "data" / "agents.json").write_text(
        json.dumps(agents, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "README.md").write_text(readme(len(agents)), encoding="utf-8")
    return len(agents)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, default=None, help="Output directory, default integrations/hermes")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    out_dir = (args.out or (repo_root / "integrations" / "hermes")).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    count = build(repo_root, out_dir)
    print(count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
