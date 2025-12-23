from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Devices(Base):
    __tablename__ = 'devices'
    id = Column(Integer, primary_key=True, autoincrement=True )
    imei = Column(String, primary_key=False )
    model_name = Column(String, primary_key=False )
    acquisition_cost = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    final_grade = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Parts(Base):
    __tablename__ = 'parts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    part_sku = Column(String, primary_key=False )
    part_name = Column(String, primary_key=False )
    current_stock = Column(Integer, primary_key=False )
    unit_cost = Column(Float, primary_key=False )
    min_stock_level = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class RepairJobs(Base):
    __tablename__ = 'repair_jobs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    device_id = Column(Integer, primary_key=False )
    technician_id = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    diagnostic_notes = Column(String, primary_key=False )
    parts_consumed_json = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class SalesOrders(Base):
    __tablename__ = 'sales_orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    device_id = Column(Integer, primary_key=False )
    sale_agent_id = Column(Integer, primary_key=False )
    customer_email = Column(String, primary_key=False )
    final_selling_price = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


