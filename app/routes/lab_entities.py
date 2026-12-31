"""Lab Entity pages - HealthCrew UI over Agent Manager lab topology."""
from flask import Response, flash, redirect, render_template, request, url_for
from flask_login import login_required

from app.decorators import operator_required
from app.routes import dashboard_bp
from app.services.agent_manager_client import (
    ENMAAS_FREE_MODELS,
    AgentManagerError,
    absolute_am_url,
    agent_manager_settings,
    get_lab_entity,
    get_report_content,
    get_report_html,
    launch_topology_report,
    list_lab_entities,
)


def _enrich_entities(entities: list[dict]) -> list[dict]:
    for entity in entities:
        journey_next = entity.get("journey_next") or {}
        journey_next["url"] = absolute_am_url(journey_next.get("url"))
        entity["journey_next"] = journey_next

        journey = entity.get("journey") or {}
        journey["next_url"] = absolute_am_url(journey.get("next_url"))
        for stage in journey.get("stages") or []:
            stage["url"] = absolute_am_url(stage.get("url"))
        entity["journey"] = journey

        entity["am_card_url"] = absolute_am_url(entity.get("am_card_url"))
        for doc in entity.get("key_docs") or []:
            doc["view_url"] = absolute_am_url(doc.get("view_url"))
            doc["html_url"] = absolute_am_url(doc.get("html_url"))
        for phase in entity.get("phases") or []:
            for doc in phase.get("docs") or []:
                doc["view_url"] = absolute_am_url(doc.get("view_url"))
                doc["html_url"] = absolute_am_url(doc.get("html_url"))
                doc["paste_url"] = absolute_am_url(doc.get("paste_url"))
    return entities


def _load_sidebar_entities():
    """Return (entities, error)."""
    try:
        return _enrich_entities(list_lab_entities()), None
    except AgentManagerError as exc:
        return [], str(exc)


def _load_report(entity: dict | None) -> dict | None:
    if not entity or not entity.get("topology_report_id"):
        return None
    report = get_report_content(entity["topology_report_id"])
    if report:
        report["view_url"] = absolute_am_url(report.get("view_url"))
        report["html_url"] = absolute_am_url(report.get("html_url"))
    return report


@dashboard_bp.route("/lab-entities")
@login_required
def lab_entities_list():
    """Sidebar of labs; jump to first cloud when available."""
    entities, error = _load_sidebar_entities()
    if not error and entities:
        return redirect(
            url_for("dashboard.lab_entity_detail", cloud_name=entities[0]["cloud_name"])
        )
    return render_template(
        "lab_entities.html",
        active_page="lab-entities",
        entities=entities,
        selected=None,
        entity=None,
        report=None,
        report_html_url=None,
        cloud_name=None,
        error=error,
        am=agent_manager_settings(),
        enmaas_models=ENMAAS_FREE_MODELS,
    )


@dashboard_bp.route("/lab-entities/build", methods=["GET", "POST"])
@operator_required
def lab_entity_build():
    """Build / refresh a lab entity via AM Topology Report + free EnMaaS."""
    am = agent_manager_settings()
    prefill_cloud = (request.args.get("cloud") or "").strip()
    if request.method == "GET":
        return render_template(
            "lab_entity_build.html",
            active_page="lab-entities",
            am=am,
            enmaas_models=ENMAAS_FREE_MODELS,
            form={
                "allocation_source": prefill_cloud,
                "cluster_state": "pre-deploy",
                "ssh_user": "root",
                "ssh_password": "100yard-",
                "email_to": "",
                "model": am["default_model"],
                "session_name": (
                    f"Topology Report - {prefill_cloud}" if prefill_cloud else ""
                ),
            },
            return_cloud=prefill_cloud or None,
        )

    form = {
        "allocation_source": request.form.get("allocation_source", "").strip(),
        "cluster_state": request.form.get("cluster_state", "pre-deploy").strip(),
        "ssh_user": request.form.get("ssh_user", "root").strip() or "root",
        "ssh_password": request.form.get("ssh_password", "").strip(),
        "email_to": request.form.get("email_to", "").strip(),
        "model": request.form.get("model", am["default_model"]).strip(),
        "session_name": request.form.get("session_name", "").strip(),
    }
    return_cloud = (request.form.get("return_cloud") or "").strip() or None
    if not form["allocation_source"]:
        flash(
            "allocation_source is required (QUADS email path, host list, or existing report).",
            "error",
        )
        return render_template(
            "lab_entity_build.html",
            active_page="lab-entities",
            am=am,
            enmaas_models=ENMAAS_FREE_MODELS,
            form=form,
            return_cloud=return_cloud,
        )

    allowed = {m["id"] for m in ENMAAS_FREE_MODELS}
    if form["model"] not in allowed:
        form["model"] = am["default_model"]

    variables = {
        "allocation_source": form["allocation_source"],
        "cluster_state": form["cluster_state"],
        "ssh_user": form["ssh_user"],
        "ssh_password": form["ssh_password"],
        "email_to": form["email_to"],
        "deployer_config": "",
        "jetlag_vars_source": "",
        "kubeconfig_path": "",
        "mgmt_user": "quads",
        "mgmt_password": "",
    }
    try:
        result = launch_topology_report(
            variables=variables,
            model=form["model"],
            name=form["session_name"] or None,
        )
    except AgentManagerError as exc:
        flash(str(exc), "error")
        return render_template(
            "lab_entity_build.html",
            active_page="lab-entities",
            am=am,
            enmaas_models=ENMAAS_FREE_MODELS,
            form=form,
            return_cloud=return_cloud,
        )

    return render_template(
        "lab_entity_launch.html",
        active_page="lab-entities",
        result=result,
        am=am,
        return_cloud=return_cloud,
    )


@dashboard_bp.route("/lab-entities/reports/<report_id>/html")
@login_required
def lab_entity_report_html(report_id):
    """Proxy Agent Manager rendered topology HTML into HealthCrew."""
    try:
        html = get_report_html(report_id)
    except AgentManagerError as exc:
        return Response(
            f"<html><body><h1>Report unavailable</h1><p>{exc}</p></body></html>",
            status=exc.status_code or 502,
            mimetype="text/html",
        )
    return Response(html, mimetype="text/html")


@dashboard_bp.route("/lab-entities/<cloud_name>")
@login_required
def lab_entity_detail(cloud_name):
    """Left labs list + full selected lab entity page."""
    am = agent_manager_settings()
    entities, list_error = _load_sidebar_entities()
    entity = None
    report = None
    error = list_error
    try:
        entity = get_lab_entity(cloud_name)
        entity = _enrich_entities([entity])[0]
        report = _load_report(entity)
    except AgentManagerError as exc:
        error = str(exc)

    selected = cloud_name
    report_html_url = None
    if report and report.get("id"):
        report_html_url = url_for(
            "dashboard.lab_entity_report_html", report_id=report["id"]
        )

    return render_template(
        "lab_entities.html",
        active_page="lab-entities",
        entities=entities,
        selected=selected,
        entity=entity,
        report=report,
        report_html_url=report_html_url,
        cloud_name=cloud_name,
        error=error,
        am=am,
        enmaas_models=ENMAAS_FREE_MODELS,
    )
