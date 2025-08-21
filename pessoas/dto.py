from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class PessoaDTO:
    nome: str
    data_nasc: date
    cpf: str
    sexo: str
    altura: float
    peso: float
    id: Optional[int] = None
    
    def __post_init__(self):
        if self.sexo not in ['M', 'F']:
            raise ValueError("Sexo deve ser 'M' ou 'F'")
        
        if self.altura <= 0:
            raise ValueError("Altura deve ser maior que zero")
            
        if self.peso <= 0:
            raise ValueError("Peso deve ser maior que zero")


@dataclass
class PessoaResponseDTO:
    id: int
    nome: str
    data_nasc: date
    cpf: str
    sexo: str
    altura: float
    peso: float
    idade: int
    created_at: str
    updated_at: str


@dataclass
class PesoIdealDTO:
    peso_ideal: float
    pessoa_id: int
    nome: str
    sexo: str
    altura: float
    peso_atual: float