"""HTTP client for Agent Manager lab-entity APIs (same VM, localhost by default)."""
from __future__ import annotations

import logging
from typing import Any

import requests

from config.settings import Config

logger = logging.getLogger(__name__)

TOPOLOGY_TEMPLATE_NAME = "Lab Host Topology Report"

ENMAAS_FREE_MODELS = [
    {
        "id": "enmaas/rits/zai-org/glm-5-3",
        "title": "GLM 5.3",
        "badge": "free (EnMaaS)",
    },
    {
        "id": "enmaas/rits/thinkingmachines/Inkling-2-Small",
        "title": "Inkling 2 Small",
        "badge": "free (EnMaaS)",
    },
    {
        "id": "enmaas/rits/meta-models/Muse-Spark-Open-816B-A42B-NVFP4",
        "title": "Muse-Spark Open 816B A42B",
        "badge": "free (EnMaaS)",
    },
]

DEFAULT_ENMAAS_MODEL = ENMAAS_FREE_MODELS[0]["id"]


def agent_manager_settings() -> dict[str, str]:
    # Lazy import avoids circular import with app.routes package init.
    from app.routes import load_settings

    settings = load_settings()
    am = settings.get("agent_manager") or {}
    base = (
        am.get("url")
        or getattr(Config, "AGENT_MANAGER_URL", None)
        or "http://127.0.0.1:8080"
    ).rstrip("/")
    model = am.get("default_model") or DEFAULT_ENMAAS_MODEL
    public = (
        am.get("public_url")
        or getattr(Config, "AGENT_MANAGER_PUBLIC_URL", None)
        or base
    ).rstrip("/")
    return {"url": base, "public_url": public, "default_model": model}


class AgentManagerError(Exception):
    """Raised when Agent Manager request fails."""

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


def _request(method: str, path: str, **kwargs) -> Any:
    am = agent_manager_settings()
    url = f"{am['url']}{path}"
    timeout = kwargs.pop("timeout", 30)
    try:
        resp = requests.request(method, url, timeout=timeout, **kwargs)
    except requests.RequestException as exc:
        logger.warning("Agent Manager request failed: %s %s (%s)", method, path, exc)
        raise AgentManagerError(
            f"Could not reach Agent Manager at {am['url']}: {exc}. "
            "Check AGENT_MANAGER_URL / Settings, and that AM is running on :8080."
        ) from exc

    if resp.status_code >= 400:
        detail = resp.text[:300]
        try:
            detail = resp.json().get("error") or detail
        except ValueError:
            pass
        raise AgentManagerError(
            f"Agent Manager error ({resp.status_code}): {detail}",
            status_code=resp.status_code,
        )

    if resp.status_code == 204 or not resp.content:
        return None
    return resp.json()


def list_lab_entities() -> list[dict]:
    data = _request("GET", "/api/lab-entities/")
    return list((data or {}).get("entities") or [])


def get_lab_entity(cloud_name: str) -> dict:
    return _request("GET", f"/api/lab-entities/{cloud_name}")


def get_report_content(report_id: str) -> dict:
    return _request("GET", f"/api/lab-entities/reports/{report_id}/content")


def get_report_html(report_id: str) -> str:
    """Fetch Agent Manager rendered HTML for a saved report (embed mode)."""
    am = agent_manager_settings()
    url = f"{am['url']}/saved-reports/{report_id}/html"
    try:
        resp = requests.get(url, params={"embed": "1"}, timeout=30)
    except requests.RequestException as exc:
        raise AgentManagerError(
            f"Could not fetch report HTML from Agent Manager: {exc}. "
            "Check AGENT_MANAGER_URL and that AM is running."
        ) from exc
    if resp.status_code >= 400:
        raise AgentManagerError(
            f"Agent Manager report HTML error ({resp.status_code})",
            status_code=resp.status_code,
        )
    return resp.text


def launch_topology_report(
    variables: dict[str, str],
    model: str | None = None,
    name: str | None = None,
) -> dict:
    am = agent_manager_settings()
    body = {
        "template_name": TOPOLOGY_TEMPLATE_NAME,
        "variables": variables,
        "model": (model or am["default_model"]).strip(),
        "notify": True,
    }
    if name:
        body["name"] = name
    result = _request("POST", "/api/templates/launch-by-name", json=body, timeout=60)
    public = am["public_url"]
    session_url = (result or {}).get("session_url") or ""
    if session_url.startswith("/"):
        result["session_url"] = f"{public}{session_url}"
    return result


def absolute_am_url(path: str | None) -> str:
    if not path:
        return ""
    public = agent_manager_settings()["public_url"]
    if path.startswith("http://") or path.startswith("https://"):
        # AM sometimes stamps localhost into absolute URLs; rewrite to public.
        for local in ("http://127.0.0.1:8080", "http://localhost:8080"):
            if path.startswith(local):
                return public + path[len(local):]
        return path
    return f"{public}{path}"
