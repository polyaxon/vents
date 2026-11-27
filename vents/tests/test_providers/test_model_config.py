from unittest import TestCase

from vents.providers.base import BaseService


BASE_MODEL_CONFIG = {
    "populate_by_name": True,
    "validate_assignment": True,
    "arbitrary_types_allowed": True,
    "use_enum_values": True,
    "ser_json_timedelta": "float",
    "protected_namespaces": (),
}


class TestModelConfig(TestCase):
    def test_base_service_config(self):
        expected = {**BASE_MODEL_CONFIG, "extra": "allow"}
        assert {k: BaseService.model_config.get(k) for k in expected} == expected
        assert "Config" not in vars(BaseService)
