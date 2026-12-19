from datetime import date
from .models import Role, User
from .document_service import DocumentService

if __name__ == "__main__":
    service = DocumentService()
    clerk = User("clerk", "Иванова А.А.", Role.CLERK)
    manager = User("manager", "Петров П.П.", Role.MANAGER)
    archivist = User("arch", "Сидорова С.С.", Role.ARCHIVIST)

    doc = service.register_document(clerk, "ВХ-001/2026", "Заявление на отпуск")
    service.assign_resolution(manager, "ВХ-001/2026", "Согласовать", "Иванова А.А.", date(2026, 12, 25))
    service.archive_document(archivist, "ВХ-001/2026")
    print(doc.status, doc.history)
