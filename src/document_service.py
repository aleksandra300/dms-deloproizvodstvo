from datetime import date
from typing import Dict, List
from .models import Document, DocStatus, Role, User

class DocumentService:
    def __init__(self):
        self.documents: Dict[str, Document] = {}
        self.users: List[User] = []

    def register_document(self, user: User, reg_number: str, title: str) -> Document:
        if user.role not in (Role.CLERK, Role.ADMIN):
            raise PermissionError("Регистрация доступна только делопроизводителю или администратору")
        doc = Document(
            reg_number=reg_number,
            title=title,
            author=user.full_name,
            created_at=date.today(),
            status=DocStatus.REGISTERED
        )
        doc.history.append(f"Зарегистрирован пользователем {user.full_name}")
        self.documents[reg_number] = doc
        return doc

    def assign_resolution(self, user: User, reg_number: str, resolution: str, executor: str, due_date: date) -> None:
        if user.role not in (Role.MANAGER, Role.ADMIN):
            raise PermissionError("Резолюцию может наложить только руководитель")
        doc = self.documents[reg_number]
        doc.resolution = resolution
        doc.executor = executor
        doc.due_date = due_date
        doc.status = DocStatus.IN_EXECUTION
        doc.history.append(f"Наложена резолюция руководителем {user.full_name}")

    def archive_document(self, user: User, reg_number: str) -> None:
        if user.role not in (Role.ARCHIVIST, Role.ADMIN):
            raise PermissionError("Перенос в архив доступен архивариусу или администратору")
        doc = self.documents[reg_number]
        doc.status = DocStatus.ARCHIVED
        doc.history.append(f"Документ передан в архив ({user.full_name})")
