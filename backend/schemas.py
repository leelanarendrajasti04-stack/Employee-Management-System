from pydantic import BaseModel,ConfigDict
from typing import Literal

class Employeecreate(BaseModel):
    employee_id:int
    name:str
    email:str
    department:str
    designation:str
    
class Employeeresponse(BaseModel):
    employee_id:int
    name:str
    email:str
    department:str
    designation:str

class Taskcreate(BaseModel):
    title: str
    description: str
    employee_id: int
    assigned_by: int


class Taskresponse(BaseModel):
    task_id: int
    title: str
    description: str
    employee_id: int
    assigned_by: int
    status: str

    model_config=ConfigDict(from_attributes = True)