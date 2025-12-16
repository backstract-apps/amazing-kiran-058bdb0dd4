from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    reputation_score: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    reputation_score: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    seller_id: Optional[int]=None
    title: Optional[str]=None
    model_name: Optional[str]=None
    imei_number: Optional[str]=None
    listing_price: Optional[float]=None
    star_rating: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProducts(BaseModel):
    seller_id: Optional[int]=None
    title: Optional[str]=None
    model_name: Optional[str]=None
    imei_number: Optional[str]=None
    listing_price: Optional[float]=None
    star_rating: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    buyer_id: Optional[int]=None
    product_id: Optional[int]=None
    final_price: Optional[float]=None
    payment_status: Optional[str]=None
    transaction_status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadOrders(BaseModel):
    buyer_id: Optional[int]=None
    product_id: Optional[int]=None
    final_price: Optional[float]=None
    payment_status: Optional[str]=None
    transaction_status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class BargainOffers(BaseModel):
    order_id: Optional[int]=None
    offered_price: Optional[float]=None
    seller_counter_price: Optional[float]=None
    status: Optional[str]=None
    expires_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadBargainOffers(BaseModel):
    order_id: Optional[int]=None
    offered_price: Optional[float]=None
    seller_counter_price: Optional[float]=None
    status: Optional[str]=None
    expires_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Complaints(BaseModel):
    order_id: Optional[int]=None
    complainant_id: Optional[int]=None
    complaint_type: Optional[str]=None
    description: Optional[str]=None
    urgency: Optional[str]=None
    resolution_status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadComplaints(BaseModel):
    order_id: Optional[int]=None
    complainant_id: Optional[int]=None
    complaint_type: Optional[str]=None
    description: Optional[str]=None
    urgency: Optional[str]=None
    resolution_status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostOrders(BaseModel):
    buyer_id: Optional[int]=None
    product_id: Optional[int]=None
    final_price: Optional[Any]=None
    payment_status: Optional[str]=None
    transaction_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    buyer_id: Optional[int]=None
    product_id: Optional[int]=None
    final_price: Optional[Any]=None
    payment_status: Optional[str]=None
    transaction_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComplaints(BaseModel):
    order_id: Optional[int]=None
    complainant_id: Optional[int]=None
    complaint_type: Optional[str]=None
    description: Optional[str]=None
    urgency: Optional[str]=None
    resolution_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    seller_id: Optional[int]=None
    title: Optional[str]=None
    model_name: Optional[str]=None
    imei_number: Optional[str]=None
    listing_price: Optional[Any]=None
    star_rating: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: int = Field(...)
    seller_id: Optional[int]=None
    title: Optional[str]=None
    model_name: Optional[str]=None
    imei_number: Optional[str]=None
    listing_price: Optional[Any]=None
    star_rating: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    reputation_score: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    reputation_score: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutComplaintsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    complainant_id: Optional[int]=None
    complaint_type: Optional[str]=None
    description: Optional[str]=None
    urgency: Optional[str]=None
    resolution_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBargainOffers(BaseModel):
    order_id: Optional[int]=None
    offered_price: Optional[Any]=None
    seller_counter_price: Optional[Any]=None
    status: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBargainOffersId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    offered_price: Optional[Any]=None
    seller_counter_price: Optional[Any]=None
    status: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetComplaintsIdQueryParams(BaseModel):
    """Query parameter validation for get_complaints_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBargainOffersIdQueryParams(BaseModel):
    """Query parameter validation for get_bargain_offers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteComplaintsIdQueryParams(BaseModel):
    """Query parameter validation for delete_complaints_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBargainOffersIdQueryParams(BaseModel):
    """Query parameter validation for delete_bargain_offers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
