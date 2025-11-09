# app/models/schemas.py
from pydantic import BaseModel, Field
from typing import List


class ClienteInput(BaseModel):
    """
    Schema para os dados de entrada de um cliente, vindos do formulário.
    Os nomes dos campos devem corresponder exatamente às colunas do dataset original.
    """
    gender: str = Field(..., example="Female")
    SeniorCitizen: int = Field(..., example=0)
    Partner: str = Field(..., example="Yes")
    Dependents: str = Field(..., example="No")
    tenure: int = Field(..., example=1)
    PhoneService: str = Field(..., example="No")
    MultipleLines: str = Field(..., example="No phone service")
    InternetService: str = Field(..., example="DSL")
    OnlineSecurity: str = Field(..., example="No")
    OnlineBackup: str = Field(..., example="Yes")
    DeviceProtection: str = Field(..., example="No")
    TechSupport: str = Field(..., example="No")
    StreamingTV: str = Field(..., example="No")
    StreamingMovies: str = Field(..., example="No")
    Contract: str = Field(..., example="Month-to-month")
    PaperlessBilling: str = Field(..., example="Yes")
    PaymentMethod: str = Field(..., example="Electronic check")
    MonthlyCharges: float = Field(..., example=29.85)
    TotalCharges: float = Field(..., example=29.85)


class PredicaoOutput(BaseModel):
    """
    Schema para a resposta da API, incluindo a predição e a explicação.
    """
    predicao: str
    probabilidade_churn: float
    explicacao: List[str]
