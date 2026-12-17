from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    customer_id: str = Field(min_length=1, max_length=80)
    message: str = Field(min_length=1, max_length=4000)

class ChatResponse(BaseModel):
    customer_id: str
    reply: str
    memories_used: list[str]
    memory_status: str

class ResolutionRequest(BaseModel):
    customer_id: str = Field(min_length=1, max_length=80)
    issue_summary: str = Field(min_length=3, max_length=1000)
    resolution: str = Field(min_length=3, max_length=1000)

class SeedRequest(BaseModel):
    customer_id: str = Field(default="rahul", min_length=1, max_length=80)
