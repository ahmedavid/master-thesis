from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Azure OpenAI
    azure_openai_api_key: str = ""
    azure_openai_endpoint: str = ""
    azure_openai_api_version: str = "2024-12-01-preview"
    azure_openai_deployment: str = "gpt-4o"

    # Neo4j
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "testscriptgen"

    # SQLite
    sqlite_url: str = "sqlite+aiosqlite:///./data.db"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
