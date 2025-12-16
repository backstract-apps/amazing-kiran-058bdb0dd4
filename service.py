from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    buyer_id: int = raw_data.buyer_id
    product_id: int = raw_data.product_id
    final_price: float = raw_data.final_price
    payment_status: str = raw_data.payment_status
    transaction_status: str = raw_data.transaction_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "buyer_id": buyer_id,
        "created_at": created_at,
        "product_id": product_id,
        "final_price": final_price,
        "payment_status": payment_status,
        "transaction_status": transaction_status,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    buyer_id: int = raw_data.buyer_id
    product_id: int = raw_data.product_id
    final_price: float = raw_data.final_price
    payment_status: str = raw_data.payment_status
    transaction_status: str = raw_data.transaction_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "buyer_id": buyer_id,
            "created_at": created_at,
            "product_id": product_id,
            "final_price": final_price,
            "payment_status": payment_status,
            "transaction_status": transaction_status,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_complaints_id(db: Session, id: int):

    query = db.query(models.Complaints)
    query = query.filter(and_(models.Complaints.id == id))

    complaints_one = query.first()

    complaints_one = (
        (
            complaints_one.to_dict()
            if hasattr(complaints_one, "to_dict")
            else vars(complaints_one)
        )
        if complaints_one
        else complaints_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"complaints_one": complaints_one},
    }
    return res


async def post_complaints(db: Session, raw_data: schemas.PostComplaints):
    order_id: int = raw_data.order_id
    complainant_id: int = raw_data.complainant_id
    complaint_type: str = raw_data.complaint_type
    description: str = raw_data.description
    urgency: str = raw_data.urgency
    resolution_status: str = raw_data.resolution_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "urgency": urgency,
        "order_id": order_id,
        "created_at": created_at,
        "description": description,
        "complainant_id": complainant_id,
        "complaint_type": complaint_type,
        "resolution_status": resolution_status,
    }
    new_complaints = models.Complaints(**record_to_be_added)
    db.add(new_complaints)
    db.commit()
    db.refresh(new_complaints)
    complaints_inserted_record = new_complaints.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"complaints_inserted_record": complaints_inserted_record},
    }
    return res


async def get_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    seller_id: int = raw_data.seller_id
    title: str = raw_data.title
    model_name: str = raw_data.model_name
    imei_number: str = raw_data.imei_number
    listing_price: float = raw_data.listing_price
    star_rating: int = raw_data.star_rating
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "seller_id": seller_id,
        "created_at": created_at,
        "model_name": model_name,
        "imei_number": imei_number,
        "star_rating": star_rating,
        "listing_price": listing_price,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(db: Session, raw_data: schemas.PutProductsId):
    id: int = raw_data.id
    seller_id: int = raw_data.seller_id
    title: str = raw_data.title
    model_name: str = raw_data.model_name
    imei_number: str = raw_data.imei_number
    listing_price: float = raw_data.listing_price
    star_rating: int = raw_data.star_rating
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "seller_id": seller_id,
            "created_at": created_at,
            "model_name": model_name,
            "imei_number": imei_number,
            "star_rating": star_rating,
            "listing_price": listing_price,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    reputation_score: int = raw_data.reputation_score
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "reputation_score": reputation_score,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    reputation_score: int = raw_data.reputation_score
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "reputation_score": reputation_score,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_complaints_id(db: Session, raw_data: schemas.PutComplaintsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    complainant_id: int = raw_data.complainant_id
    complaint_type: str = raw_data.complaint_type
    description: str = raw_data.description
    urgency: str = raw_data.urgency
    resolution_status: str = raw_data.resolution_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Complaints)
    query = query.filter(and_(models.Complaints.id == id))
    complaints_edited_record = query.first()

    if complaints_edited_record:
        for key, value in {
            "id": id,
            "urgency": urgency,
            "order_id": order_id,
            "created_at": created_at,
            "description": description,
            "complainant_id": complainant_id,
            "complaint_type": complaint_type,
            "resolution_status": resolution_status,
        }.items():
            setattr(complaints_edited_record, key, value)

        db.commit()
        db.refresh(complaints_edited_record)

        complaints_edited_record = (
            complaints_edited_record.to_dict()
            if hasattr(complaints_edited_record, "to_dict")
            else vars(complaints_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"complaints_edited_record": complaints_edited_record},
    }
    return res


async def get_bargain_offers_id(db: Session, id: int):

    query = db.query(models.BargainOffers)
    query = query.filter(and_(models.BargainOffers.id == id))

    bargain_offers_one = query.first()

    bargain_offers_one = (
        (
            bargain_offers_one.to_dict()
            if hasattr(bargain_offers_one, "to_dict")
            else vars(bargain_offers_one)
        )
        if bargain_offers_one
        else bargain_offers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bargain_offers_one": bargain_offers_one},
    }
    return res


async def post_bargain_offers(db: Session, raw_data: schemas.PostBargainOffers):
    order_id: int = raw_data.order_id
    offered_price: float = raw_data.offered_price
    seller_counter_price: float = raw_data.seller_counter_price
    status: str = raw_data.status
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "order_id": order_id,
        "created_at": created_at,
        "expires_at": expires_at,
        "offered_price": offered_price,
        "seller_counter_price": seller_counter_price,
    }
    new_bargain_offers = models.BargainOffers(**record_to_be_added)
    db.add(new_bargain_offers)
    db.commit()
    db.refresh(new_bargain_offers)
    bargain_offers_inserted_record = new_bargain_offers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bargain_offers_inserted_record": bargain_offers_inserted_record},
    }
    return res


async def put_bargain_offers_id(db: Session, raw_data: schemas.PutBargainOffersId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    offered_price: float = raw_data.offered_price
    seller_counter_price: float = raw_data.seller_counter_price
    status: str = raw_data.status
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.BargainOffers)
    query = query.filter(and_(models.BargainOffers.id == id))
    bargain_offers_edited_record = query.first()

    if bargain_offers_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "order_id": order_id,
            "created_at": created_at,
            "expires_at": expires_at,
            "offered_price": offered_price,
            "seller_counter_price": seller_counter_price,
        }.items():
            setattr(bargain_offers_edited_record, key, value)

        db.commit()
        db.refresh(bargain_offers_edited_record)

        bargain_offers_edited_record = (
            bargain_offers_edited_record.to_dict()
            if hasattr(bargain_offers_edited_record, "to_dict")
            else vars(bargain_offers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bargain_offers_edited_record": bargain_offers_edited_record},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def delete_complaints_id(db: Session, id: int):

    query = db.query(models.Complaints)
    query = query.filter(and_(models.Complaints.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        complaints_deleted = record_to_delete.to_dict()
    else:
        complaints_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"complaints_deleted": complaints_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_bargain_offers_id(db: Session, id: int):

    query = db.query(models.BargainOffers)
    query = query.filter(and_(models.BargainOffers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bargain_offers_deleted = record_to_delete.to_dict()
    else:
        bargain_offers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bargain_offers_deleted": bargain_offers_deleted},
    }
    return res


async def get_bargain_offers(db: Session):

    query = db.query(models.BargainOffers)

    bargain_offers_all = query.all()
    bargain_offers_all = (
        [new_data.to_dict() for new_data in bargain_offers_all]
        if bargain_offers_all
        else bargain_offers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bargain_offers_all": bargain_offers_all},
    }
    return res


async def get_complaints(db: Session):

    query = db.query(models.Complaints)

    complaints_all = query.all()
    complaints_all = (
        [new_data.to_dict() for new_data in complaints_all]
        if complaints_all
        else complaints_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"complaints_all": complaints_all},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
