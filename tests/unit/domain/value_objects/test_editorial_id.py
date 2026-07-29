import uuid

from app.domain.value_objects.editorial_id import EditorialId


def test_create_new_editorial_id() -> None:
    editorial_id = EditorialId.new()

    assert isinstance(editorial_id.value, uuid.UUID)


def test_create_editorial_id_from_string() -> None:
    value = str(uuid.uuid4())

    editorial_id = EditorialId.from_string(value)

    assert str(editorial_id) == value
