from sqlalchemy import Column, Integer, String
from database import Base
class Employee(Base):
    __tablename__="Employee"
    employee_id = Column(Integer, primary_key=True, index=True,unique=True)
    name = Column(String(100))
    email = Column(String(100), unique=True, nullable=False)
    department = Column(String(100))
    designation = Column(String(100))
    
class Task(Base):
    __tablename__="Task"
    task_id=Column(Integer, primary_key=True,autoincrement=True)
    employee_id=Column(Integer, index=True)
    title=Column(String(100))
    description=Column(String(100))
    status=Column(String(100),default="Pending")
    assigned_by =Column(String(100))