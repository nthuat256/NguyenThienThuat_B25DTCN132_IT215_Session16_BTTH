from ss16.btth.database import Base
from sqlalchemy import Column,INTEGER,ForeignKey
from sqlalchemy.orm import relationship

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(INTEGER, primary_key=True)
    driver_id = Column(INTEGER, ForeignKey("drivers.id"))
    car_id = Column(INTEGER, ForeignKey("cars.id"))

    driver = relationship("Driver", back_populates="bookings")
    car = relationship("Car", back_populates="bookings")