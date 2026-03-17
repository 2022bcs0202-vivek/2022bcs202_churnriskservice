from pydantic import BaseModel

class CustomerData(BaseModel):
    monthly_charges: float
    contract_type: str
    ticket_count_30d: int
    complaint_ticket: bool