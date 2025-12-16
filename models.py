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
    reputation_score = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Products(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True )
    seller_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    model_name = Column(String, primary_key=False )
    imei_number = Column(String, primary_key=False )
    listing_price = Column(Float, primary_key=False )
    star_rating = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    buyer_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    final_price = Column(Float, primary_key=False )
    payment_status = Column(String, primary_key=False )
    transaction_status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class BargainOffers(Base):
    __tablename__ = 'bargain_offers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    offered_price = Column(Float, primary_key=False )
    seller_counter_price = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    expires_at = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Complaints(Base):
    __tablename__ = 'complaints'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    complainant_id = Column(Integer, primary_key=False )
    complaint_type = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    urgency = Column(String, primary_key=False )
    resolution_status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


