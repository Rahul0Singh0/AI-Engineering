from pydantic import BaseModel, EmailStr, Field, field_validator

class User(BaseModel):
    id: int = Field(gt=0, description="The positive integer ID of the user")
    name: str = Field(min_length=3, description="The name of the user")
    email: EmailStr
    age: int = Field(gt=0, lt=200, description="The age of the user")
    username: str
    is_active: bool = True

    # Custom validation
    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")

        return v.lower()

# user = User(id=1, name="John", email="john@gmail.com")
# user = User(id="one", name="John", email="john@gmail.com") # validation
user = User(id="1", name="John Doe", email="john.doe@example.com", age=25, username="johndoe123")

raw_data = {
    "id": 2,
    "name": "Adam",
    "email": "adam.smith@example.com",
    "age": 100,
    "is_active": False,
    "username": "adamsmith99"
}

# user2 = User(**raw_data) # parsing

user2 = User.model_validate(raw_data)

# print(user2.model_dump)
print(user2.model_dump_json)


# print(user)

# print(user.name)
# print(user.email)
# print(user.is_active)