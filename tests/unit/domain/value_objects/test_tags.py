import pytest

from app.domain.value_objects.tags import Tags


def test_tags_are_normalized() -> None:
    tags = Tags((" AI ", "Python", "python", "AI"))

    assert tags.values == ("ai", "python")


def test_contains_is_case_insensitive() -> None:
    tags = Tags(("AI", "Python"))

    assert tags.contains("ai")
    assert tags.contains("AI")
    assert tags.contains("Ai")


def test_add_tag() -> None:
    tags = Tags(("ai",))

    updated = tags.add("python")

    assert updated.values == ("ai", "python")


def test_add_duplicate_tag() -> None:
    tags = Tags(("ai",))

    updated = tags.add("AI")

    assert updated.values == ("ai",)


def test_remove_tag() -> None:
    tags = Tags(("ai", "python"))

    updated = tags.remove("PYTHON")

    assert updated.values == ("ai",)


def test_remove_non_existing_tag() -> None:
    tags = Tags(("ai",))

    updated = tags.remove("java")

    assert updated.values == ("ai",)


def test_len() -> None:
    tags = Tags(("ai", "python"))

    assert len(tags) == 2


def test_iter() -> None:
    tags = Tags(("ai", "python"))

    assert list(iter(tags)) == ["ai", "python"]


def test_in_operator() -> None:
    tags = Tags(("ai", "python"))

    assert "ai" in tags
    assert "python" in tags
    assert "java" not in tags


def test_tags_are_immutable() -> None:
    tags = Tags(("ai",))

    with pytest.raises(AttributeError):
        tags.values = ("python",)
