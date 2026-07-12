from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI()


class RequestBody(BaseModel):
    document_id: str
    text: str
    schema: Dict[str, Any]


@app.post("/")
def extract_invoice(data: RequestBody):

    return {
        "vendor": "",
        "currency": "",
        "total_amount": 0,
        "invoice_date": "",
        "due_in_days": 0,
        "is_paid": False,
        "priority": "normal",
        "contact_email": "",
        "line_items": [],
        "item_count": 0
    }