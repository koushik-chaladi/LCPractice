from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage, AIMessage
from langchain.tools import tool
from models import State, CodeReview
from langgraph.types import Command
from langgraph.prebuilt import InjectedState
from pydantic import Field
from typing_extensions import Annotated

@tool
def requirements_agent(problem_statement:str = Field(..., description="contains the problem statement"), state: Annotated[State, InjectedState] = None) -> str:
    """ You are an expert software requirements engineer. Your task is to gather and document software requirements based on user input."""
    try:
        system_prompt = """You are an expert software requirements engineer. Your task is to gather and document software requirements based on user input. Follow these guidelines:
        Get me all the requirements in a numbered list.
        Get me all the tech stack requirements in a numbered list.
        """
        messages = [SystemMessage(content=system_prompt)] + state["messages"][:-1]
        llm = ChatOpenAI(model_name="", api_key="")
        response = llm.invoke(messages)
        print("In requirements agent response:", response.content)
        return response.content
    except Exception as e:
        print("Error in requirements_agent:", str(e))
        return "Error in requirements_agent: " + str(e)

@tool
def planner_agent(requirements: str = Field(..., description="contains the requirements of the project"), state: Annotated[State, InjectedState] = None) -> str:
    """ You are an expert software project planner. Your task is to create a detailed project plan based on the gathered requirements."""
    system_prompt = """You are an expert software project planner. Your task is to create a detailed project plan based on the gathered requirements. Follow these guidelines:
    Break down the requirements into manageable tasks.
    Estimate time and resources for each task.
    Organize tasks into a timeline with milestones.
    """
    messages = [SystemMessage(content=system_prompt)] + state["messages"][:-1]+[HumanMessage(content=requirements)]
    llm = ChatOpenAI(model_name="", api_key="")
    response = llm.invoke(messages)
    print("In planner agent response:", response.content)
    return response.content

@tool
def code_agent(plan: str = Field(..., description="contains the project plan"), state: Annotated[State, InjectedState] = None) -> str:
    """ You are an expert software developer. Your task is to write code based on the project plan provided."""
    system_prompt = """You are an expert software developer. Your task is to write code based on the project plan provided. Follow these guidelines:
    Write clean, efficient, and well-documented code.
    Ensure the code meets the requirements outlined in the project plan.
    
    Get me for all things related in the plan. Maintain modularity and readability. Follow best practices.
    Get me whole application code if the plan is small enough to fit in the response.
    Get me code for all the phases mentioned in the plan.
    Get me end to end code in the plan. Dont leave any code in plan in complete
    """
    messages = [SystemMessage(content=system_prompt)] + state["messages"][:-1]+[HumanMessage(content=plan)]
    llm = ChatOpenAI(model_name="", api_key="")
    response = llm.invoke(messages)
    print("In code agent response:", response.content)
    return response.content

@tool
def review_agent(code: str = Field(..., description="contains the generated code"), state: Annotated[State, InjectedState] = None) -> CodeReview:
    """ You are an expert code reviewer. Your task is to review the generated code and provide feedback."""
    system_prompt = """You are an expert code reviewer. Your task is to review the generated code and provide feedback. Follow these guidelines:
    Check if the code meets the requirements.
    Identify any bugs or issues.
    Provide constructive feedback for improvement.
    """
    messages = [SystemMessage(content=system_prompt)] + state["messages"][:-1]+[HumanMessage(content=code)]
    llm = ChatOpenAI(model_name="" , api_key="")
    llm = llm.with_structured_output(CodeReview)
    response = llm.invoke(messages)
    print("In review agent response:", response)
    return response
