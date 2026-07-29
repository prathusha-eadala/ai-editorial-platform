import uuid

from app.domain.value_objects.research_id import ResearchId


def test_create_new_research_id() -> None:
    research_id = ResearchId.new()

    assert isinstance(research_id.value, uuid.UUID)


def test_create_from_string() -> None:
    value = str(uuid.uuid4())

    research_id = ResearchId.from_string(value)

    assert str(research_id) == value
