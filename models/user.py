from datetime import datetime, timezone

from sqlalchemy.orm import Mapped, mapped_column

from .db import db

class User(db.Model):
    '''User DB model'''
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement='auto')
    email: Mapped[str] = mapped_column(unique=True,nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(default=lambda:datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(
        default=lambda:datetime.now(timezone.utc), 
        onupdate=lambda:datetime.now(timezone.utc),
    )

    def __repr__(self):
        return 'User: id -> {}, email -> {}'.format(self.id, self.email)


# from sqlalchemy import insert,select
# stm = insert(User).values()
# db.session.execute(stm)
# db.session.commit()
# getstm = select(User)