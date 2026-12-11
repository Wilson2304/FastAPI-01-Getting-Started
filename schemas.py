from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, EmailStr


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120) # Auto validate email str


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True) # Read data from object attributes (namely from SQLalchemy model)

    id: int
    image_file: str | None
    image_path: str # This is a property of User database model so can be inferred from ConfigDict


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=120) # Auto validate email str
    image_file: str | None = Field(default=None, min_length=1, max_length=200)


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    user_id: int # Temporary for testing


class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    content: str | None = Field(default=None, min_length=1)


class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True) # Read data from object attributes

    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse # Connects to database User model via UserResponse class. Validate the author attribute against UserResponse class.