from langchain_openai import ChatOpenAI
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, AnyMessage
from typing_extensions import TypedDict, Annotated
from pydantic import Field
from models import State
from agents import requirements_agent, planner_agent, code_agent, review_agent

def supervisor_agent(state: State) -> str:
    """ You are an expert software development supervisor. Your task is to oversee the entire software development process from requirements gathering to code review."""
    system_prompt = """You are an expert software development supervisor. Your task is to oversee the entire software development process from requirements gathering to code review. Follow these guidelines:
    Ensure that each stage of the process is completed thoroughly and accurately.
    Coordinate between different agents to ensure smooth transitions and communication.
    Provide feedback and guidance to improve the overall quality of the project.
    Follow the steps:
    1. Requirements Gathering
    2. Project Planning
    3. Code Generation
    4. Code Review

    If you feel that any step needs to be revisited, do so before moving to the next step.
    """
    messages = [SystemMessage(content=system_prompt)] + state["messages"]
    llm = ChatOpenAI(model_name="",
                     api_key="")
    llm = llm.bind_tools([requirements_agent, planner_agent, code_agent, review_agent])
    response = llm.invoke(messages)
    state["messages"].append(response)
    print("Supervisor response:", response)
    return state

graph = StateGraph(State)
graph.add_node("supervisor", supervisor_agent)
graph.add_node("tools", ToolNode([requirements_agent, planner_agent, code_agent, review_agent]), handle_tool_errors=True)
graph.add_edge(START, "supervisor")
graph.add_conditional_edges("supervisor", tools_condition, {"tools": "tools", "__end__":END})
graph.add_edge("tools", "supervisor")
graph.add_edge("supervisor", END)

graph_compiled = graph.compile()


message = "Build a spark based data processing application that reads data from a CSV file, performs data cleaning, and outputs the cleaned data to a new CSV file."
response = graph_compiled.invoke({"messages": [message]})
print("Final Response: ", response)
