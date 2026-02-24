"""Entity extraction service using AzureOpenAI with structured output."""

from pathlib import Path

from langchain_openai import AzureChatOpenAI

from app.config import settings
from app.models.kg_entities import ExtractionResult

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


async def extract_entities(
    test_description: str,
    datasheet: str,
) -> ExtractionResult:
    """Extract entities from test description and datasheet using LLM."""
    llm = _get_llm()
    structured_llm = llm.with_structured_output(ExtractionResult, method="function_calling")

    system_prompt = _load_prompt("entity_extraction_system.md")
    user_template = _load_prompt("entity_extraction_user.md")
    user_prompt = user_template.format(
        test_description=test_description,
        datasheet=datasheet,
    )

    messages = [
        ("system", system_prompt),
        ("human", user_prompt),
    ]

    result = await structured_llm.ainvoke(messages)
    return result
