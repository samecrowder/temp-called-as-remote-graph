"""LangGraph five-node linear graph template.

Each node adds a number to the previous result.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, TypedDict

from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph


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


async def node_1(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """First node: adds 1 to the result."""
    return {"result": state.result + 1}


async def node_2(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Second node: adds 2 to the result."""
    return {"result": state.result + 2}


async def node_3(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Third node: adds 3 to the result."""
    return {"result": state.result + 3}


async def node_4(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Fourth node: adds 4 to the result."""
    return {"result": state.result + 4}


async def node_5(state: State, config: RunnableConfig) -> Dict[str, Any]:
    """Fifth node: adds 5 to the result."""
    return {"result": state.result + 5}


# Define the graph
graph = (
    StateGraph(State, config_schema=Configuration)
    .add_node("node_1", node_1)
    .add_node("node_2", node_2)
    .add_node("node_3", node_3)
    .add_node("node_4", node_4)
    .add_node("node_5", node_5)
    .add_edge("__start__", "node_1")
    .add_edge("node_1", "node_2")
    .add_edge("node_2", "node_3")
    .add_edge("node_3", "node_4")
    .add_edge("node_4", "node_5")
    .compile(name="Five Node Linear Graph")
)
