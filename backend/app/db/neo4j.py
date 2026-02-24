from neo4j import AsyncGraphDatabase, AsyncDriver

from app.config import settings


class Neo4jDriver:
    _driver: AsyncDriver | None = None

    async def connect(self):
        self._driver = AsyncGraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )
        await self._setup_constraints()

    async def close(self):
        if self._driver:
            await self._driver.close()
            self._driver = None

    @property
    def driver(self) -> AsyncDriver:
        if not self._driver:
            raise RuntimeError("Neo4j driver not connected. Call connect() first.")
        return self._driver

    async def run_query(self, query: str, parameters: dict | None = None) -> list[dict]:
        async with self.driver.session() as session:
            result = await session.run(query, parameters or {})
            return [record.data() async for record in result]

    async def run_write(self, query: str, parameters: dict | None = None):
        async with self.driver.session() as session:
            await session.run(query, parameters or {})

    async def clear_project_graph(self, project_id: int):
        query = """
        MATCH (n {project_id: $project_id})
        DETACH DELETE n
        """
        await self.run_write(query, {"project_id": project_id})

    async def _setup_constraints(self):
        constraints = [
            "CREATE CONSTRAINT IF NOT EXISTS FOR (d:Device) REQUIRE d.project_id IS NOT NULL",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (p:Pin) REQUIRE p.project_id IS NOT NULL",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (ep:ElectricalParameter) REQUIRE ep.project_id IS NOT NULL",
        ]
        for constraint in constraints:
            try:
                await self.run_write(constraint)
            except Exception:
                pass  # Constraint may already exist or not be supported in Community


neo4j_driver = Neo4jDriver()
