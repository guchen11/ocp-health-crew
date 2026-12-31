"""Lab Entity pages - HealthCrew UI over Agent Manager lab topology."""
from flask import flash, render_template, request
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
    return entities


@dashboard_bp.route("/lab-entities")
@login_required
def lab_entities_list():
    """List lab entities from Agent Manager."""
    am = agent_manager_settings()
    entities = []
    error = None
    try:
        entities = _enrich_entities(list_lab_entities())
    except AgentManagerError as exc:
        error = str(exc)

    return render_template(
        "lab_entities.html",
        active_page="lab-entities",
        entities=entities,
        error=error,
        am=am,
        enmaas_models=ENMAAS_FREE_MODELS,
    )


@dashboard_bp.route("/lab-entities/build", methods=["GET", "POST"])
@operator_required
def lab_entity_build():
    """Build / refresh a lab entity via AM Topology Report + free EnMaaS."""
    am = agent_manager_settings()
    if request.method == "GET":
        return render_template(
            "lab_entity_build.html",
            active_page="lab-entities",
            am=am,
            enmaas_models=ENMAAS_FREE_MODELS,
            form={
                "allocation_source": "",
                "cluster_state": "pre-deploy",
                "ssh_user": "root",
                "ssh_password": "100yard-",
                "email_to": "",
                "model": am["default_model"],
                "session_name": "",
            },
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
        )

    return render_template(
        "lab_entity_launch.html",
        active_page="lab-entities",
        result=result,
        am=am,
    )


@dashboard_bp.route("/lab-entities/<cloud_name>")
@login_required
def lab_entity_detail(cloud_name):
    """Entity card + full topology report content."""
    am = agent_manager_settings()
    entity = None
    report = None
    error = None
    try:
        entity = get_lab_entity(cloud_name)
        entities = _enrich_entities([entity])
        entity = entities[0]
        report_id = entity.get("topology_report_id")
        if report_id:
            report = get_report_content(report_id)
            if report:
                report["view_url"] = absolute_am_url(report.get("view_url"))
                report["html_url"] = absolute_am_url(report.get("html_url"))
    except AgentManagerError as exc:
        error = str(exc)

    return render_template(
        "lab_entity_detail.html",
        active_page="lab-entities",
        cloud_name=cloud_name,
        entity=entity,
        report=report,
        error=error,
        am=am,
        enmaas_models=ENMAAS_FREE_MODELS,
    )
