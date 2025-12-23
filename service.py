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
        return datetime.now()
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


async def get_repair_jobs(db: Session):

    query = db.query(models.RepairJobs)

    repair_jobs_all = query.all()
    repair_jobs_all = (
        [new_data.to_dict() for new_data in repair_jobs_all]
        if repair_jobs_all
        else repair_jobs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_jobs_all": repair_jobs_all},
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


async def get_devices(db: Session):

    query = db.query(models.Devices)

    devices_all = query.all()
    devices_all = (
        [new_data.to_dict() for new_data in devices_all] if devices_all else devices_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_all": devices_all},
    }
    return res


async def get_devices_id(db: Session, id: int):

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))

    devices_one = query.first()

    devices_one = (
        (
            devices_one.to_dict()
            if hasattr(devices_one, "to_dict")
            else vars(devices_one)
        )
        if devices_one
        else devices_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_one": devices_one},
    }
    return res


async def post_devices(db: Session, raw_data: schemas.PostDevices):
    imei: str = raw_data.imei
    model_name: str = raw_data.model_name
    acquisition_cost: float = raw_data.acquisition_cost
    status: str = raw_data.status
    final_grade: str = raw_data.final_grade
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "imei": imei,
        "status": status,
        "model_name": model_name,
        "final_grade": final_grade,
        "created_at_dt": created_at_dt,
        "acquisition_cost": acquisition_cost,
    }
    new_devices = models.Devices(**record_to_be_added)
    db.add(new_devices)
    db.commit()
    db.refresh(new_devices)
    devices_inserted_record = new_devices.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_inserted_record": devices_inserted_record},
    }
    return res


async def put_repair_jobs_id(db: Session, raw_data: schemas.PutRepairJobsId):
    id: int = raw_data.id
    device_id: int = raw_data.device_id
    technician_id: int = raw_data.technician_id
    status: str = raw_data.status
    diagnostic_notes: str = raw_data.diagnostic_notes
    parts_consumed_json: str = raw_data.parts_consumed_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RepairJobs)
    query = query.filter(and_(models.RepairJobs.id == id))
    repair_jobs_edited_record = query.first()

    if repair_jobs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "device_id": device_id,
            "created_at_dt": created_at_dt,
            "technician_id": technician_id,
            "diagnostic_notes": diagnostic_notes,
            "parts_consumed_json": parts_consumed_json,
        }.items():
            setattr(repair_jobs_edited_record, key, value)

        db.commit()
        db.refresh(repair_jobs_edited_record)

        repair_jobs_edited_record = (
            repair_jobs_edited_record.to_dict()
            if hasattr(repair_jobs_edited_record, "to_dict")
            else vars(repair_jobs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_jobs_edited_record": repair_jobs_edited_record},
    }
    return res


async def delete_repair_jobs_id(db: Session, id: int):

    query = db.query(models.RepairJobs)
    query = query.filter(and_(models.RepairJobs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        repair_jobs_deleted = record_to_delete.to_dict()
    else:
        repair_jobs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_jobs_deleted": repair_jobs_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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


async def post_sales_orders(db: Session, raw_data: schemas.PostSalesOrders):
    device_id: int = raw_data.device_id
    sale_agent_id: int = raw_data.sale_agent_id
    customer_email: str = raw_data.customer_email
    final_selling_price: float = raw_data.final_selling_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "device_id": device_id,
        "created_at_dt": created_at_dt,
        "sale_agent_id": sale_agent_id,
        "customer_email": customer_email,
        "final_selling_price": final_selling_price,
    }
    new_sales_orders = models.SalesOrders(**record_to_be_added)
    db.add(new_sales_orders)
    db.commit()
    db.refresh(new_sales_orders)
    sales_orders_inserted_record = new_sales_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_inserted_record": sales_orders_inserted_record},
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


async def put_sales_orders_id(db: Session, raw_data: schemas.PutSalesOrdersId):
    id: int = raw_data.id
    device_id: int = raw_data.device_id
    sale_agent_id: int = raw_data.sale_agent_id
    customer_email: str = raw_data.customer_email
    final_selling_price: float = raw_data.final_selling_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))
    sales_orders_edited_record = query.first()

    if sales_orders_edited_record:
        for key, value in {
            "id": id,
            "device_id": device_id,
            "created_at_dt": created_at_dt,
            "sale_agent_id": sale_agent_id,
            "customer_email": customer_email,
            "final_selling_price": final_selling_price,
        }.items():
            setattr(sales_orders_edited_record, key, value)

        db.commit()
        db.refresh(sales_orders_edited_record)

        sales_orders_edited_record = (
            sales_orders_edited_record.to_dict()
            if hasattr(sales_orders_edited_record, "to_dict")
            else vars(sales_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_edited_record": sales_orders_edited_record},
    }
    return res


async def delete_devices_id(db: Session, id: int):

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        devices_deleted = record_to_delete.to_dict()
    else:
        devices_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_deleted": devices_deleted},
    }
    return res


async def get_sales_orders(db: Session):

    query = db.query(models.SalesOrders)

    sales_orders_all = query.all()
    sales_orders_all = (
        [new_data.to_dict() for new_data in sales_orders_all]
        if sales_orders_all
        else sales_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_all": sales_orders_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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


async def delete_sales_orders_id(db: Session, id: int):

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sales_orders_deleted = record_to_delete.to_dict()
    else:
        sales_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_deleted": sales_orders_deleted},
    }
    return res


async def get_parts(db: Session):

    query = db.query(models.Parts)

    parts_all = query.all()
    parts_all = (
        [new_data.to_dict() for new_data in parts_all] if parts_all else parts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parts_all": parts_all},
    }
    return res


async def post_parts(db: Session, raw_data: schemas.PostParts):
    part_sku: str = raw_data.part_sku
    part_name: str = raw_data.part_name
    current_stock: int = raw_data.current_stock
    unit_cost: float = raw_data.unit_cost
    min_stock_level: int = raw_data.min_stock_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "part_sku": part_sku,
        "part_name": part_name,
        "unit_cost": unit_cost,
        "created_at_dt": created_at_dt,
        "current_stock": current_stock,
        "min_stock_level": min_stock_level,
    }
    new_parts = models.Parts(**record_to_be_added)
    db.add(new_parts)
    db.commit()
    db.refresh(new_parts)
    parts_inserted_record = new_parts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parts_inserted_record": parts_inserted_record},
    }
    return res


async def put_parts_id(db: Session, raw_data: schemas.PutPartsId):
    id: int = raw_data.id
    part_sku: str = raw_data.part_sku
    part_name: str = raw_data.part_name
    current_stock: int = raw_data.current_stock
    unit_cost: float = raw_data.unit_cost
    min_stock_level: int = raw_data.min_stock_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Parts)
    query = query.filter(and_(models.Parts.id == id))
    parts_edited_record = query.first()

    if parts_edited_record:
        for key, value in {
            "id": id,
            "part_sku": part_sku,
            "part_name": part_name,
            "unit_cost": unit_cost,
            "created_at_dt": created_at_dt,
            "current_stock": current_stock,
            "min_stock_level": min_stock_level,
        }.items():
            setattr(parts_edited_record, key, value)

        db.commit()
        db.refresh(parts_edited_record)

        parts_edited_record = (
            parts_edited_record.to_dict()
            if hasattr(parts_edited_record, "to_dict")
            else vars(parts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parts_edited_record": parts_edited_record},
    }
    return res


async def delete_parts_id(db: Session, id: int):

    query = db.query(models.Parts)
    query = query.filter(and_(models.Parts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parts_deleted = record_to_delete.to_dict()
    else:
        parts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parts_deleted": parts_deleted},
    }
    return res


async def get_repair_jobs_id(db: Session, id: int):

    query = db.query(models.RepairJobs)
    query = query.filter(and_(models.RepairJobs.id == id))

    repair_jobs_one = query.first()

    repair_jobs_one = (
        (
            repair_jobs_one.to_dict()
            if hasattr(repair_jobs_one, "to_dict")
            else vars(repair_jobs_one)
        )
        if repair_jobs_one
        else repair_jobs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_jobs_one": repair_jobs_one},
    }
    return res


async def post_repair_jobs(db: Session, raw_data: schemas.PostRepairJobs):
    device_id: int = raw_data.device_id
    technician_id: int = raw_data.technician_id
    status: str = raw_data.status
    diagnostic_notes: str = raw_data.diagnostic_notes
    parts_consumed_json: str = raw_data.parts_consumed_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "device_id": device_id,
        "created_at_dt": created_at_dt,
        "technician_id": technician_id,
        "diagnostic_notes": diagnostic_notes,
        "parts_consumed_json": parts_consumed_json,
    }
    new_repair_jobs = models.RepairJobs(**record_to_be_added)
    db.add(new_repair_jobs)
    db.commit()
    db.refresh(new_repair_jobs)
    repair_jobs_inserted_record = new_repair_jobs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_jobs_inserted_record": repair_jobs_inserted_record},
    }
    return res


async def get_sales_orders_id(db: Session, id: int):

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))

    sales_orders_one = query.first()

    sales_orders_one = (
        (
            sales_orders_one.to_dict()
            if hasattr(sales_orders_one, "to_dict")
            else vars(sales_orders_one)
        )
        if sales_orders_one
        else sales_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_one": sales_orders_one},
    }
    return res


async def put_devices_id(db: Session, raw_data: schemas.PutDevicesId):
    id: int = raw_data.id
    imei: str = raw_data.imei
    model_name: str = raw_data.model_name
    acquisition_cost: float = raw_data.acquisition_cost
    status: str = raw_data.status
    final_grade: str = raw_data.final_grade
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))
    devices_edited_record = query.first()

    if devices_edited_record:
        for key, value in {
            "id": id,
            "imei": imei,
            "status": status,
            "model_name": model_name,
            "final_grade": final_grade,
            "created_at_dt": created_at_dt,
            "acquisition_cost": acquisition_cost,
        }.items():
            setattr(devices_edited_record, key, value)

        db.commit()
        db.refresh(devices_edited_record)

        devices_edited_record = (
            devices_edited_record.to_dict()
            if hasattr(devices_edited_record, "to_dict")
            else vars(devices_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_edited_record": devices_edited_record},
    }
    return res


async def get_parts_id(db: Session, id: int):

    query = db.query(models.Parts)
    query = query.filter(and_(models.Parts.id == id))

    parts_one = query.first()

    parts_one = (
        (parts_one.to_dict() if hasattr(parts_one, "to_dict") else vars(parts_one))
        if parts_one
        else parts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parts_one": parts_one},
    }
    return res
