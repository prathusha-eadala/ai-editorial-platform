import pytest

from app.domain.value_objects.author import Author


def test_create_author() -> None:
    author = Author("John Doe")

    assert author.name == "John Doe"


def test_trim_author_name() -> None:
    author = Author("  Jane Smith  ")

    assert author.name == "Jane Smith"


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
    ],
)
def test_empty_author_name_raises_value_error(value: str) -> None:
    with pytest.raises(ValueError):
        Author(value)


def test_author_string_representation() -> None:
    author = Author("Alice")

    assert str(author) == "Alice"
