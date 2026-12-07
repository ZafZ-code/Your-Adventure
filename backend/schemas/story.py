
# Verification of the data going to our FastAPI 
# Validation using pydantic
from typing import List, Optional, Dict
from datetime import datetime
from pydantic import BaseModel


class StoryOptionSchema(BaseModel):
    text : str
    node_id : Optional[int] = None

# Won't be used directly in my API (Base) ; used as parent class 
class StoryNodeBase(BaseModel):
    content : str
    is_ending : bool = False
    is_winning_ending : bool = False

# Response from my API will be (data going from backend to frontend)
class CompleteStoryNodeResponse(StoryNodeBase):
    id : int 
    options : List[StoryOptionSchema] = []

    class Config: 
        from_attributes = True

class StoryBase(BaseModel):
    title : str 
    session_id : Optional[str] = None

    class Config : 
        from_attributes = True

# The data going to my API (from frontend to backend)
class CreateStoryRequest(BaseModel):
    theme : str 

class CompleteStoryResponse(StoryBase):
    id : int 
    created_at : datetime
    root_node : CompleteStoryNodeResponse
    all_nodes : Dict[int, CompleteStoryNodeResponse]

    # When we define the class we can specify the attributes of the class 
    class Config: 
        from_attributes = True