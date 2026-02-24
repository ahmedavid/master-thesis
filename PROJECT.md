# Generation of test scripts for electronics for end of line electrical testing

## Problem statement

Let's imagine we have a production line for some kind of electronic components. We have robotic testers that given a testing script can automaticly perform all tests sequentially. But we have to write these test scripts as a test engineer with domain knowledge also provided with test description document and device datasheet. Our goal is to automate the script generation.

Utilizing LLMs and context extracted from provided documents we can somehow propose an automated solution. One solution might be to extract a knowledge graph from documents and store in a graph database such as Neo4J. We can extract all entities and relationship that are relevant to testing the device. Once we have a Knowledge Graph we can write a complex query to assemble all necessary context in right order to generate a final which will bu used as a grounding context in prompt that will instruct the test script generation LLM to generate a comprehensive test script.

Unfortunately I don't have access to dataset of such document and test script pairs. So we have to think about a strategy how to generate such pairs so that we can evaluate if system works as expected. At first I want to keep content of the document simple. And see end to end working solution. In real production device descriptions and datasheet are much more complex but we can worry about that later. I am assuming if we can develop a PoC on a small scale, later we can think about how to scale it up for more realistic setup.

Now about expected software components. A user can use a web app (React) to create a project and upload test_description.md and datasheet.md files. We proceed in two stages. In first stage we try to extract a schema that is relevant to testing context. These are presented to the user. User can accept or dismiss them. At second stage we use accepted schema to extract Entities and Relationships and persist them in the Knowledge Graph database such as Neo4J. It is also expected that system can handle similar entity merging and deduplication. This requests are processed in the backend (python FastAPI). Schema and Graph extraction ofcourse is implemented in the backend. Once processing is done user can either directly generate a test script or he can choose to query to get testing context knowledge graph just for visualisation and analysis.

One additional software component is test simulator. It should take in a test script and simulate a test run.

Before we start with software components development at first we should generate at least 10 different examples test cases. Each consisting of test_description, datasheet and expected test_script. This way we have some thing that we can test against. So we need to think about intelligently generating such documents. They should be not too simple , but also we are trying to avoid complexity of a real world use case. So we need to strike a balance.

This are just my rough ideas that we need to plan and iterate over.
