import pytest
from invoice_parser import parse_invoice_response


def test_plain_json():
    content = '{"name": "ABC Traders", "client_name": "John", "payment": "5000"}'

    result = parse_invoice_response(content)

    assert result["name"] == "ABC Traders"
    assert result["client_name"] == "John"


def test_json_inside_markdown_fence():
    content = '''```json
{
    "name": "ABC Traders",
    "client_name": "John",
    "payment": "5000"
}
```'''

    result = parse_invoice_response(content)

    assert result["payment"] == "5000"


def test_empty_response():
    with pytest.raises(ValueError):
        parse_invoice_response("")


def test_invalid_json():
    with pytest.raises(ValueError):
        parse_invoice_response("This is not JSON")


def test_json_array_is_rejected():
    with pytest.raises(ValueError):
        parse_invoice_response('["ABC", "John"]')