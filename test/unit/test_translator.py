from mock import patch

from src.translator import client, query_llm_robust


@patch.object(client, 'chat')
def test_unexpected_language(mocker):
    # we mock the model's response to return a random message
    mocker.return_value.message.content = "I don't understand your request"

    # TODO assert the expected behavior
    result = query_llm_robust("Hier ist dein erstes Beispiel.")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


@patch.object(client, 'chat')
def test_empty_response(mocker):
    # Test 2: Model returns an empty string
    mocker.return_value.message.content = ""
    result = query_llm_robust("Bonjour tout le monde.")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


@patch.object(client, 'chat')
def test_api_exception(mocker):
    # Test 3: API raises an exception (e.g. server is down)
    mocker.side_effect = Exception("Connection refused")
    result = query_llm_robust("Hello world.")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


@patch.object(client, 'chat')
def test_none_content(mocker):
    # Test 4: Model returns None as content
    mocker.return_value.message.content = None
    result = query_llm_robust("Ciao, come stai?")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)