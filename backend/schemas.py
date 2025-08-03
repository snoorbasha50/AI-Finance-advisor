from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime

class UserFinancialData(BaseModel):
    phone: str
    fetchedAt: datetime

    bankTransactions: List[Dict[str, Any]]
    creditReport: Dict[str, Any]
    epfDetails: Dict[str, Any]
    mfTransactions: List[Dict[str, Any]]
    stockTransactions: List[Dict[str, Any]]

    netWorth: Dict[str, Any]

    raw: Dict[str, Any]
