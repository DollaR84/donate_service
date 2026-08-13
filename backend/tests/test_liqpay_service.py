import base64
import hashlib
import json
from unittest.mock import MagicMock

import pytest

from application.services import LiqPayService


@pytest.fixture
def liqpay_service() -> LiqPayService:
    mock_config = MagicMock()
    mock_config.private_key.get_secret_value.return_value = "my_private_key_123"
    return LiqPayService(config=mock_config)


def test_verify_signature_valid(liqpay_service: LiqPayService):
    data = "test_payload_string"
    private_key = "my_private_key_123"

    sign_str = private_key + data + private_key
    valid_signature = base64.b64encode(
        hashlib.sha1(sign_str.encode("utf-8")).digest()
    ).decode("utf-8")

    assert liqpay_service.verify_signature(data, valid_signature) is True


def test_verify_signature_invalid(liqpay_service: LiqPayService):
    data = "test_payload_string"
    invalid_signature = "wrong_signature_hash"

    assert liqpay_service.verify_signature(data, invalid_signature) is False


def test_decode_data_success(liqpay_service: LiqPayService):
    original_payload = {
        "status": "success",
        "amount": 500.0,
        "currency": "UAH",
        "order_id": "order_123"
    }

    json_bytes = json.dumps(original_payload).encode("utf-8")
    encoded_base64_data = base64.b64encode(json_bytes).decode("utf-8")

    result = liqpay_service.decode_data(encoded_base64_data)

    assert result == original_payload
    assert result["status"] == "success"
    assert result["amount"] == 500.0
