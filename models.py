from __future__ import annotations # Handle linter for old python versions

from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class User(Base):
    __tablename__ = "users" # Table name

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) # Mapped[int] is typehint for IDE, mapped_column defines the actual column
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    image_file: Mapped[str | None] = mapped_column( # Typehint str or None -> store filename (not path) of images. filename only to decouple from file structure
        String(200),
        nullable=True,
        default=None,
    )

    posts: Mapped[list[Post]] = relationship(back_populates="author", cascade="all, delete-orphan") # Defines relationship, in this case one (User) to many (list[Post]). back_populate links User class to author field in Post class

    @property
    def image_path(self) -> str: # Get full image filepath as image_path depending on whether image_file is set.
        if self.image_file:
            return f"/media/profile_pics/{self.image_file}"
        return "/static/profile_pics/default.jpg"


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), # __tablename__.column from primary key table/model
        nullable=False,
        index=True,
    )
    date_posted: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
    )

    author: Mapped[User] = relationship(back_populates="posts") # Many-to-one relationship, back_population to posts attribute from User class