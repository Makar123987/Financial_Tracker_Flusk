from sqlalchemy import Column, Integer, String, Date, Numeric, Enum, ForeignKey, CheckConstraint
from database import Base

class User(Base):
    """Store a user's account information."""
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    surname = Column(String(50))
    password = Column(String(255), nullable=False)
    email = Column(String(120), nullable=False, unique=True)

    def __repr__(self):
        """Return a readable representation of the user."""
        return f'<User {self.name!r}>'

class Catgeory(Base):
    """Store a system or user-owned transaction category."""
    __tablename__ = 'category'
    id = Column(Integer, primary_key=True)
    name = Column(String(50),
                  CheckConstraint(
                      "length(trim(name)) > 0",
                      name="ck_category_name_not_empty",
                  ),
                  nullable=False, )
    owner = Column(
        Integer,
        ForeignKey("user.id"),
        nullable=False,
    )

    def __repr__(self):
        """Return a readable representation of the category."""
        return f"<Category(id={self.id}, name='{self.name}', owner={self.owner})>"



class Transaction(Base):
    """Store an income or spending transaction."""
    __tablename__ = 'transaction'
    id = Column(Integer, primary_key=True)
    description = Column(String(100))
    category = Column(
        Integer,
        ForeignKey("category.id"),
        nullable=False,
    )
    amount = Column(Numeric( 1000, 2), nullable=False)
    date = Column(Date, nullable=False)
    owner = Column(
        Integer,
        ForeignKey("user.id"),
        nullable=False,
    )
    type = Column(Integer, nullable=False)

    def __repr__(self):
        """Return a readable representation of the transaction."""
        return (
            f"""<Transaction(id={self.id}, description='{self.description}',
            category={self.category}, amount={self.amount},
            date='{self.date}', owner={self.owner}, type={self.type})>"""
        )
