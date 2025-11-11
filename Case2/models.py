from typing_extensions import TypedDict, Annotated
from langgraph.graph.message import add_messages
from pydantic import Field, BaseModel

class State(TypedDict):
    messages: Annotated[list, add_messages]

class CodeReview(BaseModel):
    is_approved: bool = Field(..., description="Indicates if the code is approved or not. Approve if the code meets the requirements and is of high quality.")
    feedback: str = Field(..., description="Detailed feedback on the code. If not approved, provide specific reasons and suggestions for improvement.")