"""LangGraph five-node linear graph template.

Each node adds a number to the previous result.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, TypedDict

from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph
import langsmith as ls
from contextlib import contextmanager


class Configuration(TypedDict):
    """Configurable parameters for the agent.

    Set these when creating assistants OR when invoking the graph.
    See: https://langchain-ai.github.io/langgraph/cloud/how-tos/configuration_cloud/
    """

    my_configurable_param: str


@dataclass
class State:
    """Input state for the agent.

    Defines the initial structure of incoming data.
    See: https://langchain-ai.github.io/langgraph/concepts/low_level/#state
    """

    result: int = 0


async def called_as_remote_graph_2(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Second node: adds 2 to the result."""
    return {"result": state.result + 2}


async def called_as_remote_graph_3(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Third node: adds 3 to the result."""
    return {"result": state.result + 3}


async def called_as_remote_graph_4(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Fourth node: adds 4 to the result."""
    return {"result": state.result + 4}


# Define the graph
compiled_graph = (
    StateGraph(State, config_schema=Configuration)
    .add_node("called_as_remote_graph_2", called_as_remote_graph_2)
    .add_node("called_as_remote_graph_3", called_as_remote_graph_3)
    .add_node("called_as_remote_graph_4", called_as_remote_graph_4)
    .add_edge("__start__", "called_as_remote_graph_2")
    .add_edge("called_as_remote_graph_2", "called_as_remote_graph_3")
    .add_edge("called_as_remote_graph_3", "called_as_remote_graph_4")
    .compile(name="Five Node Linear Graph")
)
print("COMPILED GRAPH", compiled_graph)

@contextmanager
def graph(config):
    print("CONFIG", config)
    conf = config["configurable"]
    with ls.tracing_context(parent=conf.get("langsmith-trace"), project=conf.get("langsmith-project")):
        yield compiled_graph