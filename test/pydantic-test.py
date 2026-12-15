from pydantic import BaseModel, validator


class User(BaseModel):
    name: str
    email: str
    account_id: int

    # TRY A field_validator INSTEAD OF THE VALIDATOR> THE VALIDATOR IS DEPRECATED
    @validator("account_id")
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError(f"account_id must be positive: {value}")
        return value


user = User(name="Micah", email="micah@evil.com", account_id=12342)
