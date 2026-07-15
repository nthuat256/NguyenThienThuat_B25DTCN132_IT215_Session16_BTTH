from ss16.btth.database import Base
from sqlalchemy import Column,INTEGER,String,ForeignKey
from sqlalchemy.orm import relationship

class Driver(Base):
    __tablename__ = "drivers"

    id = Column(INTEGER, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))
    fleet_id = Column(INTEGER, ForeignKey("fleets.id"))

    fleet = relationship("Fleet", back_populates="drivers")

    bookings = relationship("Booking", back_populates="driver")

    cars = relationship(
        "Car",
        secondary="bookings",
        back_populates="drivers"
    )
