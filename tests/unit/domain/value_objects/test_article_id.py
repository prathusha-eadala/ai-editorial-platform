import uuid

from app.domain.value_objects.article_id import ArticleId


def test_generate_new_article_id() -> None:
    article_id = ArticleId.new()

    assert isinstance(article_id.value, uuid.UUID)


def test_create_article_id_from_string() -> None:
    value = str(uuid.uuid4())

    article_id = ArticleId.from_string(value)

    assert str(article_id) == value


def test_article_ids_are_unique() -> None:
    assert ArticleId.new() != ArticleId.new()
