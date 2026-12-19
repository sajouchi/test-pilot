from pydantic import BaseModel,Field
from typing import Annotated,Optional,List

class filterSchema(BaseModel):
    technology:Annotated[List[str],Field(default_factory=list)]
    dependencies:Annotated[List[str],Field(default_factory=list)]
    existing_tests:Annotated[List[str],Field(default_factory=list)]
    selected_code:Annotated[List[str],Field(default_factory=list)]

class analysisSchema(BaseModel):
    file_path:str = Field(default=None)
    purpose:str  = Field(default=None)
    components:Annotated[List[str],Field(default_factory=list)]
    issues:Annotated[List[str],Field(default_factory=list)]