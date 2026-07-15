from ss16.btth.database import Base
from sqlalchemy import Column,INTEGER,String
from sqlalchemy.orm import relationship

class Car(Base):
    __tablename__ = "cars"
    id = Column(INTEGER, primary_key=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20))
    bookings = relationship("Booking", back_populates="car")

    drivers = relationship(
        "Driver",
        secondary="bookings",
        back_populates="cars"
    )