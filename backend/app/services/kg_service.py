"""Knowledge Graph service — persists extraction results to Neo4j and queries them back."""

from app.db.neo4j import neo4j_driver
from app.models.kg_entities import ExtractionResult


async def persist_extraction(project_id: int, result: ExtractionResult):
    """Write all extracted entities and relationships to Neo4j."""

    # Clear existing graph for this project
    await neo4j_driver.clear_project_graph(project_id)

    # Create Device node
    await neo4j_driver.run_write(
        """
        CREATE (d:Device {
            project_id: $pid,
            name: $name,
            category: $category,
            description: $description
        })
        """,
        {"pid": project_id, **result.device.model_dump()},
    )

    # Create Pin nodes + HAS_PIN relationships
    for pin in result.pins:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (p:Pin {
                project_id: $pid,
                number: $number,
                name: $name,
                pin_type: $pin_type,
                description: $description
            })
            CREATE (d)-[:HAS_PIN]->(p)
            """,
            {"pid": project_id, **pin.model_dump()},
        )

    # Create ElectricalParameter nodes + HAS_PARAMETER relationships
    for param in result.electrical_parameters:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (ep:ElectricalParameter {
                project_id: $pid,
                name: $name,
                symbol: $symbol,
                condition: $condition,
                min: $min,
                typ: $typ,
                max: $max,
                unit: $unit
            })
            CREATE (d)-[:HAS_PARAMETER]->(ep)
            """,
            {"pid": project_id, **param.model_dump()},
        )

    # Create AbsoluteMaxRating nodes + HAS_MAX_RATING relationships
    for amr in result.absolute_max_ratings:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (amr:AbsoluteMaxRating {
                project_id: $pid,
                parameter: $parameter,
                min: $min,
                max: $max,
                unit: $unit
            })
            CREATE (d)-[:HAS_MAX_RATING]->(amr)
            """,
            {"pid": project_id, **amr.model_dump()},
        )

    # Create ProtectionFeature nodes + HAS_PROTECTION relationships
    for pf in result.protection_features:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (pf:ProtectionFeature {
                project_id: $pid,
                name: $name,
                description: $description
            })
            CREATE (d)-[:HAS_PROTECTION]->(pf)
            """,
            {"pid": project_id, **pf.model_dump()},
        )

    # Create TestCondition nodes + HAS_TEST_CONDITION relationships
    for tc in result.test_conditions:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (tc:TestCondition {
                project_id: $pid,
                name: $name,
                value: $value
            })
            CREATE (d)-[:HAS_TEST_CONDITION]->(tc)
            """,
            {"pid": project_id, **tc.model_dump()},
        )

    # Create TestProcedure nodes + HAS_TEST_PROCEDURE relationships
    for tp in result.test_procedures:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (tp:TestProcedure {
                project_id: $pid,
                test_id: $test_id,
                name: $name,
                description: $description,
                setup: $setup,
                measurement: $measurement,
                pass_min: $pass_min,
                pass_max: $pass_max,
                pass_value: $pass_value,
                pass_condition: $pass_condition,
                pass_unit: $pass_unit,
                on_fail: $on_fail
            })
            CREATE (d)-[:HAS_TEST_PROCEDURE]->(tp)
            """,
            {"pid": project_id, **tp.model_dump()},
        )

    # Create Instrument nodes + USES_INSTRUMENT relationships
    for inst in result.instruments:
        await neo4j_driver.run_write(
            """
            MATCH (d:Device {project_id: $pid})
            CREATE (i:Instrument {
                project_id: $pid,
                name: $name,
                abbreviation: $abbreviation,
                purpose: $purpose
            })
            CREATE (d)-[:USES_INSTRUMENT]->(i)
            """,
            {"pid": project_id, **inst.model_dump()},
        )

    # Create TESTS_PARAMETER relationships
    for link in result.parameter_test_links:
        await neo4j_driver.run_write(
            """
            MATCH (tp:TestProcedure {project_id: $pid, test_id: $test_id})
            MATCH (ep:ElectricalParameter {project_id: $pid, symbol: $symbol})
            MERGE (tp)-[:TESTS_PARAMETER]->(ep)
            """,
            {"pid": project_id, "test_id": link.test_id, "symbol": link.parameter_symbol},
        )

    # Create TestStep nodes + HAS_STEP relationships
    for step in result.test_steps:
        await neo4j_driver.run_write(
            """
            MATCH (tp:TestProcedure {project_id: $pid, test_id: $test_id})
            CREATE (ts:TestStep {
                project_id: $pid,
                test_id: $test_id,
                step_order: $step_order,
                action: $action,
                instrument: $instrument,
                command: $command,
                parameters_json: $parameters_json,
                duration_seconds: $duration_seconds,
                save_as: $save_as
            })
            CREATE (tp)-[:HAS_STEP]->(ts)
            """,
            {"pid": project_id, **step.model_dump()},
        )

    # Create test-instrument relationships
    for link in result.test_instrument_links:
        await neo4j_driver.run_write(
            """
            MATCH (tp:TestProcedure {project_id: $pid, test_id: $test_id})
            MATCH (i:Instrument {project_id: $pid, abbreviation: $abbreviation})
            MERGE (tp)-[:USES_INSTRUMENT]->(i)
            """,
            {"pid": project_id, "test_id": link.test_id, "abbreviation": link.instrument_abbreviation},
        )


async def get_project_context(project_id: int) -> dict:
    """Query the KG to assemble full context for script generation."""

    # Query 1: Device info, pins, parameters, max ratings
    device_data = await neo4j_driver.run_query(
        """
        MATCH (d:Device {project_id: $pid})
        OPTIONAL MATCH (d)-[:HAS_PIN]->(p:Pin)
        OPTIONAL MATCH (d)-[:HAS_PARAMETER]->(ep:ElectricalParameter)
        OPTIONAL MATCH (d)-[:HAS_MAX_RATING]->(amr:AbsoluteMaxRating)
        OPTIONAL MATCH (d)-[:HAS_PROTECTION]->(pf:ProtectionFeature)
        RETURN d, collect(DISTINCT p) as pins,
               collect(DISTINCT ep) as parameters,
               collect(DISTINCT amr) as max_ratings,
               collect(DISTINCT pf) as protections
        """,
        {"pid": project_id},
    )

    # Query 2: Test procedures with linked parameters and instruments
    test_data = await neo4j_driver.run_query(
        """
        MATCH (d:Device {project_id: $pid})-[:HAS_TEST_PROCEDURE]->(tp:TestProcedure)
        OPTIONAL MATCH (tp)-[:TESTS_PARAMETER]->(ep:ElectricalParameter)
        OPTIONAL MATCH (tp)-[:USES_INSTRUMENT]->(i:Instrument)
        RETURN tp, collect(DISTINCT ep) as linked_params, collect(DISTINCT i) as linked_instruments
        ORDER BY tp.test_id
        """,
        {"pid": project_id},
    )

    # Query 3: Test conditions and instruments
    meta_data = await neo4j_driver.run_query(
        """
        MATCH (d:Device {project_id: $pid})
        OPTIONAL MATCH (d)-[:HAS_TEST_CONDITION]->(tc:TestCondition)
        OPTIONAL MATCH (d)-[:USES_INSTRUMENT]->(i:Instrument)
        RETURN collect(DISTINCT tc) as conditions, collect(DISTINCT i) as instruments
        """,
        {"pid": project_id},
    )

    # Query 4: Test steps ordered by test_id and step_order
    steps_data = await neo4j_driver.run_query(
        """
        MATCH (tp:TestProcedure {project_id: $pid})-[:HAS_STEP]->(ts:TestStep)
        RETURN ts.test_id as test_id, ts.step_order as step_order,
               ts.action as action, ts.instrument as instrument,
               ts.command as command, ts.parameters_json as parameters_json,
               ts.duration_seconds as duration_seconds, ts.save_as as save_as
        ORDER BY ts.test_id, ts.step_order
        """,
        {"pid": project_id},
    )

    return {
        "device": device_data,
        "tests": test_data,
        "meta": meta_data,
        "steps": steps_data,
    }


async def get_graph_for_visualization(project_id: int) -> dict:
    """Return nodes and edges for frontend graph visualization."""
    nodes = await neo4j_driver.run_query(
        """
        MATCH (n {project_id: $pid})
        RETURN id(n) as id, labels(n) as labels, properties(n) as props
        """,
        {"pid": project_id},
    )

    edges = await neo4j_driver.run_query(
        """
        MATCH (a {project_id: $pid})-[r]->(b {project_id: $pid})
        RETURN id(a) as source, id(b) as target, type(r) as relationship
        """,
        {"pid": project_id},
    )

    return {"nodes": nodes, "edges": edges}
