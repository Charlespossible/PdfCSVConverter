from pydantic import BaseModel

class ProcessResponse(BaseModel):
    task_id: str
    detail: str

class StatusResponse(BaseModel):
    status: str
    xls_url: str = None
    csv_url: str = None