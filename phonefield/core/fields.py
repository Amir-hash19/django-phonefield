from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError
import phonenumbers


def validate_and_format_phone(value, default_region="IR"):
    try:
        region = None if str(value).startswith("+") else default_region
        parsed = phonenumbers.parse(value, region)
        if not phonenumbers.is_valid_number(parsed):
            raise ValidationError("Invalid phone number.")
        return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
    except phonenumbers.NumberParseException:
        raise ValidationError("Invalid phone number format.")


class PhoneStringField(models.CharField):
    description = "Phone number as plain string, validated & normalized by phonenumbers"

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("max_length", 20)
        self.default_region = kwargs.pop(
            "region", getattr(settings, "PHONESTRINGFIELD_DEFAULT_REGION", "IR")
        )
        super().__init__(*args, **kwargs)

    def from_db_value(self, value, expression, connection):
        return str(value) if value is not None else value

    def to_python(self, value):
        if value is None:
            return value
        return str(value)

    def get_prep_value(self, value):
        if value is None:
            return value
        return validate_and_format_phone(value, default_region=self.default_region)
