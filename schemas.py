from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Devices(BaseModel):
    imei: Optional[str]=None
    model_name: Optional[str]=None
    acquisition_cost: Optional[float]=None
    status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDevices(BaseModel):
    imei: Optional[str]=None
    model_name: Optional[str]=None
    acquisition_cost: Optional[float]=None
    status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Parts(BaseModel):
    part_sku: Optional[str]=None
    part_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit_cost: Optional[float]=None
    min_stock_level: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadParts(BaseModel):
    part_sku: Optional[str]=None
    part_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit_cost: Optional[float]=None
    min_stock_level: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RepairJobs(BaseModel):
    device_id: Optional[int]=None
    technician_id: Optional[int]=None
    status: Optional[str]=None
    diagnostic_notes: Optional[str]=None
    parts_consumed_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRepairJobs(BaseModel):
    device_id: Optional[int]=None
    technician_id: Optional[int]=None
    status: Optional[str]=None
    diagnostic_notes: Optional[str]=None
    parts_consumed_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SalesOrders(BaseModel):
    device_id: Optional[int]=None
    sale_agent_id: Optional[int]=None
    customer_email: Optional[str]=None
    final_selling_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSalesOrders(BaseModel):
    device_id: Optional[int]=None
    sale_agent_id: Optional[int]=None
    customer_email: Optional[str]=None
    final_selling_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDevices(BaseModel):
    imei: Optional[str]=None
    model_name: Optional[str]=None
    acquisition_cost: Optional[Any]=None
    status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRepairJobsId(BaseModel):
    id: int = Field(...)
    device_id: Optional[int]=None
    technician_id: Optional[int]=None
    status: Optional[str]=None
    diagnostic_notes: Optional[str]=None
    parts_consumed_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSalesOrders(BaseModel):
    device_id: Optional[int]=None
    sale_agent_id: Optional[int]=None
    customer_email: Optional[str]=None
    final_selling_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSalesOrdersId(BaseModel):
    id: int = Field(...)
    device_id: Optional[int]=None
    sale_agent_id: Optional[int]=None
    customer_email: Optional[str]=None
    final_selling_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParts(BaseModel):
    part_sku: Optional[str]=None
    part_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit_cost: Optional[Any]=None
    min_stock_level: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPartsId(BaseModel):
    id: int = Field(...)
    part_sku: Optional[str]=None
    part_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit_cost: Optional[Any]=None
    min_stock_level: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRepairJobs(BaseModel):
    device_id: Optional[int]=None
    technician_id: Optional[int]=None
    status: Optional[str]=None
    diagnostic_notes: Optional[str]=None
    parts_consumed_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDevicesId(BaseModel):
    id: int = Field(...)
    imei: Optional[str]=None
    model_name: Optional[str]=None
    acquisition_cost: Optional[Any]=None
    status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDevicesIdQueryParams(BaseModel):
    """Query parameter validation for get_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRepairJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_repair_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDevicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalesOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_sales_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRepairJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_repair_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSalesOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_sales_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPartsIdQueryParams(BaseModel):
    """Query parameter validation for get_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
