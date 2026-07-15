from ss16.btth.database import Base
from sqlalchemy import Column,INTEGER,String
from sqlalchemy.orm import relationship


class Fleet(Base):
    __tablename__ = "fleets"
    id = Column(INTEGER, primary_key=True)
    name = Column(String(100), nullable=False)

    drivers = relationship(
        "Driver", 
        back_populates="fleet"
    )