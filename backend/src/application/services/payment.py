import base64
import hashlib
import json
from typing import Any, cast

from core.config.app import LiqPayConfig


class LiqPayService:

    def __init__(self, config: LiqPayConfig):
        self.config = config

    def verify_signature(self, data: str, signature: str) -> bool:
        private_key = self.config.private_key.get_secret_value()
        sign_str = private_key + data + private_key
        expected_sign = base64.b64encode(hashlib.sha1(sign_str.encode("utf-8")).digest()).decode("utf-8")
        return expected_sign == signature

    def decode_data(self, data: str) -> dict[str, Any]:
        decoded_bytes = base64.b64decode(data)
        parsed_json = json.loads(decoded_bytes.decode("utf-8"))
        return cast(dict[str, Any], parsed_json)
