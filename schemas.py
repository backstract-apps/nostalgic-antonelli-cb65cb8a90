from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    name: str
    email: str


class ReadUsers(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_name: str
    amount: Any
    order_date: Optional[datetime.time]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_name: str
    amount: Any
    order_date: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Any]=None
    product_name: str = Field(..., max_length=100)
    amount: str = Field(..., max_length=100)
    order_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    product_name: str = Field(..., max_length=100)
    amount: str = Field(..., max_length=100)
    order_date: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
