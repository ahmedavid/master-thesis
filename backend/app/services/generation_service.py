"""Script generation service — queries KG context and generates YAML test script via LLM."""

from collections import defaultdict
from pathlib import Path

import yaml
from langchain_openai import AzureChatOpenAI

from app.config import settings
from app.models.test_script import TestScriptWrapper
from app.services.kg_service import get_project_context

PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


def _load_prompt(filename: str) -> str:
    return (PROMPTS_DIR / filename).read_text(encoding="utf-8")


def _get_llm() -> AzureChatOpenAI:
    return AzureChatOpenAI(
        azure_endpoint=settings.azure_openai_endpoint,
        api_key=settings.azure_openai_api_key,
        api_version=settings.azure_openai_api_version,
        azure_deployment=settings.azure_openai_deployment,
        temperature=0,
    )


def _format_device_context(device_data: list[dict]) -> str:
    if not device_data:
        return "No device data available."
    row = device_data[0]
    d = row.get("d", {})
    lines = [
        f"Name: {d.get('name', 'Unknown')}",
        f"Category: {d.get('category', 'Unknown')}",
        f"Description: {d.get('description', 'N/A')}",
    ]

    pins = row.get("pins", [])
    if pins:
        lines.append("\n### Pins")
        for p in pins:
            lines.append(f"- Pin {p.get('number')}: {p.get('name')} ({p.get('pin_type')}) — {p.get('description')}")

    protections = row.get("protections", [])
    if protections:
        lines.append("\n### Protection Features")
        for pf in protections:
            lines.append(f"- {pf.get('name')}: {pf.get('description')}")

    max_ratings = row.get("max_ratings", [])
    if max_ratings:
        lines.append("\n### Absolute Maximum Ratings")
        for amr in max_ratings:
            min_v = amr.get("min", "—")
            max_v = amr.get("max", "—")
            lines.append(f"- {amr.get('parameter')}: {min_v} to {max_v} {amr.get('unit')}")

    return "\n".join(lines)


def _format_parameters_context(device_data: list[dict]) -> str:
    if not device_data:
        return "No parameters available."
    params = device_data[0].get("parameters", [])
    if not params:
        return "No electrical parameters extracted."

    lines = []
    for ep in params:
        min_v = ep.get("min", "—")
        typ_v = ep.get("typ", "—")
        max_v = ep.get("max", "—")
        lines.append(
            f"- {ep.get('name')} ({ep.get('symbol')}): "
            f"min={min_v}, typ={typ_v}, max={max_v} {ep.get('unit')} "
            f"[{ep.get('condition')}]"
        )
    return "\n".join(lines)


def _format_tests_context(test_data: list[dict]) -> str:
    if not test_data:
        return "No test procedures available."

    lines = []
    for row in test_data:
        tp = row.get("tp", {})
        lines.append(f"\n### {tp.get('test_id')}: {tp.get('name')}")
        lines.append(f"Description: {tp.get('description')}")
        lines.append(f"Setup: {tp.get('setup')}")
        lines.append(f"Measurement: {tp.get('measurement')}")
        lines.append(
            f"Pass Criteria: {tp.get('pass_condition')} — "
            f"min={tp.get('pass_min')}, max={tp.get('pass_max')}, "
            f"value={tp.get('pass_value')} {tp.get('pass_unit')}"
        )
        lines.append(f"On Fail: {tp.get('on_fail')}")

        linked = row.get("linked_params", [])
        if linked:
            syms = [p.get("symbol", "?") for p in linked]
            lines.append(f"Tests parameters: {', '.join(syms)}")

        insts = row.get("linked_instruments", [])
        if insts:
            names = [f"{i.get('abbreviation')} ({i.get('name')})" for i in insts]
            lines.append(f"Uses instruments: {', '.join(names)}")

    return "\n".join(lines)


def _format_instruments_context(meta_data: list[dict]) -> str:
    if not meta_data:
        return "No instruments available."
    instruments = meta_data[0].get("instruments", [])
    if not instruments:
        return "No instruments extracted."
    lines = []
    for i in instruments:
        lines.append(f"- {i.get('abbreviation')}: {i.get('name')} — {i.get('purpose')}")
    return "\n".join(lines)


def _format_steps_context(steps_data: list[dict]) -> str:
    if not steps_data:
        return "No structured test steps available."

    # Group steps by test_id
    by_test: dict[str, list[dict]] = defaultdict(list)
    for row in steps_data:
        by_test[row.get("test_id", "?")].append(row)

    lines = []
    for test_id in sorted(by_test.keys()):
        lines.append(f"\n### {test_id} Steps")
        for s in sorted(by_test[test_id], key=lambda x: x.get("step_order", 0)):
            action = s.get("action", "?")
            order = s.get("step_order", 0)
            if action == "WAIT":
                lines.append(f"  {order}. WAIT {s.get('duration_seconds', 0)}s")
            elif action == "SET":
                params = s.get("parameters_json") or "{}"
                lines.append(
                    f"  {order}. SET {s.get('instrument', '?')}.{s.get('command', '?')} "
                    f"parameters={params}"
                )
            elif action == "MEASURE":
                params = s.get("parameters_json") or "{}"
                lines.append(
                    f"  {order}. MEASURE {s.get('instrument', '?')}.{s.get('command', '?')} "
                    f"parameters={params} -> save_as={s.get('save_as', '?')}"
                )
            else:
                lines.append(f"  {order}. {action} {s.get('instrument', '')} {s.get('command', '')}")

    return "\n".join(lines)


def _format_conditions_context(meta_data: list[dict]) -> str:
    if not meta_data:
        return "No test conditions available."
    conditions = meta_data[0].get("conditions", [])
    if not conditions:
        return "No test conditions extracted."
    lines = []
    for tc in conditions:
        lines.append(f"- {tc.get('name')}: {tc.get('value')}")
    return "\n".join(lines)


async def generate_script(project_id: int) -> str:
    """Generate a YAML test script from the KG context for a project."""
    context = await get_project_context(project_id)

    device_context = _format_device_context(context["device"])
    parameters_context = _format_parameters_context(context["device"])
    tests_context = _format_tests_context(context["tests"])
    steps_context = _format_steps_context(context.get("steps", []))
    instruments_context = _format_instruments_context(context["meta"])
    conditions_context = _format_conditions_context(context["meta"])

    system_prompt = _load_prompt("script_generation_system.md")
    user_template = _load_prompt("script_generation_user.md")
    user_prompt = user_template.format(
        device_context=device_context,
        parameters_context=parameters_context,
        tests_context=tests_context,
        steps_context=steps_context,
        instruments_context=instruments_context,
        conditions_context=conditions_context,
    )

    llm = _get_llm()
    structured_llm = llm.with_structured_output(TestScriptWrapper, method="function_calling")

    messages = [
        ("system", system_prompt),
        ("human", user_prompt),
    ]

    result: TestScriptWrapper = await structured_llm.ainvoke(messages)

    # Convert to YAML, cleaning empty parameters
    data = result.model_dump(exclude_none=True)
    _clean_empty_parameters(data)

    yaml_content = yaml.dump(
        data,
        default_flow_style=False,
        sort_keys=False,
        allow_unicode=True,
    )

    return yaml_content


def _clean_empty_parameters(obj):
    """Remove 'parameters' keys that are empty dicts (all fields were None)."""
    if isinstance(obj, dict):
        if "parameters" in obj and obj["parameters"] == {}:
            del obj["parameters"]
        for v in obj.values():
            _clean_empty_parameters(v)
    elif isinstance(obj, list):
        for item in obj:
            _clean_empty_parameters(item)
