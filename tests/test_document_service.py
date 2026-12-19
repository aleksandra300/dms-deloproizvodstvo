from datetime import date
from src.models import Role, User, DocStatus
from src.document_service import DocumentService

def run_tests():
    service = DocumentService()
    clerk = User("clerk", "Иванова А.А.", Role.CLERK)
    manager = User("manager", "Петров П.П.", Role.MANAGER)
    archivist = User("arch", "Сидорова С.С.", Role.ARCHIVIST)

    doc = service.register_document(clerk, "ВХ-002/2026", "Приказ о премии")
    assert doc.status == DocStatus.REGISTERED
    service.assign_resolution(manager, "ВХ-002/2026", "Исполнить", "Иванова А.А.", date(2026, 12, 30))
    assert doc.status == DocStatus.IN_EXECUTION
    service.archive_document(archivist, "ВХ-002/2026")
    assert doc.status == DocStatus.ARCHIVED
    print("Тесты успешно пройдены")

if __name__ == "__main__":
    run_tests()
