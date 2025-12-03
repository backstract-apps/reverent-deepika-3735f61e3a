from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Targets(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTargets(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vasoolis(BaseModel):
    target_id: Optional[int]=None
    operator_id: Optional[int]=None
    original_amount: Optional[float]=None
    collected_amount: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadVasoolis(BaseModel):
    target_id: Optional[int]=None
    operator_id: Optional[int]=None
    original_amount: Optional[float]=None
    collected_amount: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Communications(BaseModel):
    vasooli_id: Optional[int]=None
    operator_id: Optional[int]=None
    type: Optional[str]=None
    duration_seconds: Optional[int]=None
    notes: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadCommunications(BaseModel):
    vasooli_id: Optional[int]=None
    operator_id: Optional[int]=None
    type: Optional[str]=None
    duration_seconds: Optional[int]=None
    notes: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PostVasoolis(BaseModel):
    target_id: Optional[int]=None
    operator_id: Optional[int]=None
    original_amount: Optional[Any]=None
    collected_amount: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVasoolisId(BaseModel):
    id: int = Field(...)
    target_id: Optional[int]=None
    operator_id: Optional[int]=None
    original_amount: Optional[Any]=None
    collected_amount: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTargets(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTargetsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCommunications(BaseModel):
    vasooli_id: Optional[int]=None
    operator_id: Optional[int]=None
    type: Optional[str]=None
    duration_seconds: Optional[int]=None
    notes: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommunicationsId(BaseModel):
    id: int = Field(...)
    vasooli_id: Optional[int]=None
    operator_id: Optional[int]=None
    type: Optional[str]=None
    duration_seconds: Optional[int]=None
    notes: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVasoolisIdQueryParams(BaseModel):
    """Query parameter validation for get_vasoolis_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVasoolisIdQueryParams(BaseModel):
    """Query parameter validation for delete_vasoolis_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommunicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_communications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTargetsIdQueryParams(BaseModel):
    """Query parameter validation for get_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTargetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommunicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_communications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
