from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import List, Optional

class DocStatus(Enum):
    DRAFT = "Черновик"
    REGISTERED = "Зарегистрирован"
    IN_REVIEW = "На согласовании"
    IN_EXECUTION = "На исполнении"
    ARCHIVED = "В архиве"

class Role(Enum):
    ADMIN = "Администратор"
    CLERK = "Делопроизводитель"
    MANAGER = "Руководитель"
    EXECUTOR = "Исполнитель"
    ARCHIVIST = "Архивариус"

@dataclass
class User:
    username: str
    full_name: str
    role: Role

@dataclass
class Document:
    reg_number: str
    title: str
    author: str
    created_at: date
    status: DocStatus = DocStatus.DRAFT
    resolution: Optional[str] = None
    executor: Optional[str] = None
    due_date: Optional[date] = None
    history: List[str] = field(default_factory=list)
