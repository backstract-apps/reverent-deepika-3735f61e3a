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


async def get_vasoolis_id(db: Session, id: int):

    query = db.query(models.Vasoolis)
    query = query.filter(and_(models.Vasoolis.id == id))

    vasoolis_one = query.first()

    vasoolis_one = (
        (
            vasoolis_one.to_dict()
            if hasattr(vasoolis_one, "to_dict")
            else vars(vasoolis_one)
        )
        if vasoolis_one
        else vasoolis_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vasoolis_one": vasoolis_one},
    }
    return res


async def post_vasoolis(db: Session, raw_data: schemas.PostVasoolis):
    target_id: int = raw_data.target_id
    operator_id: int = raw_data.operator_id
    original_amount: float = raw_data.original_amount
    collected_amount: float = raw_data.collected_amount
    due_date: datetime.date = raw_data.due_date
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "due_date": due_date,
        "target_id": target_id,
        "created_at": created_at,
        "operator_id": operator_id,
        "original_amount": original_amount,
        "collected_amount": collected_amount,
    }
    new_vasoolis = models.Vasoolis(**record_to_be_added)
    db.add(new_vasoolis)
    db.commit()
    db.refresh(new_vasoolis)
    vasoolis_inserted_record = new_vasoolis.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vasoolis_inserted_record": vasoolis_inserted_record},
    }
    return res


async def put_vasoolis_id(db: Session, raw_data: schemas.PutVasoolisId):
    id: int = raw_data.id
    target_id: int = raw_data.target_id
    operator_id: int = raw_data.operator_id
    original_amount: float = raw_data.original_amount
    collected_amount: float = raw_data.collected_amount
    due_date: datetime.date = raw_data.due_date
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vasoolis)
    query = query.filter(and_(models.Vasoolis.id == id))
    vasoolis_edited_record = query.first()

    if vasoolis_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "due_date": due_date,
            "target_id": target_id,
            "created_at": created_at,
            "operator_id": operator_id,
            "original_amount": original_amount,
            "collected_amount": collected_amount,
        }.items():
            setattr(vasoolis_edited_record, key, value)

        db.commit()
        db.refresh(vasoolis_edited_record)

        vasoolis_edited_record = (
            vasoolis_edited_record.to_dict()
            if hasattr(vasoolis_edited_record, "to_dict")
            else vars(vasoolis_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vasoolis_edited_record": vasoolis_edited_record},
    }
    return res


async def post_targets(db: Session, raw_data: schemas.PostTargets):
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "created_at": created_at,
        "phone_number": phone_number,
    }
    new_targets = models.Targets(**record_to_be_added)
    db.add(new_targets)
    db.commit()
    db.refresh(new_targets)
    targets_inserted_record = new_targets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_inserted_record": targets_inserted_record},
    }
    return res


async def put_targets_id(db: Session, raw_data: schemas.PutTargetsId):
    id: int = raw_data.id
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))
    targets_edited_record = query.first()

    if targets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "created_at": created_at,
            "phone_number": phone_number,
        }.items():
            setattr(targets_edited_record, key, value)

        db.commit()
        db.refresh(targets_edited_record)

        targets_edited_record = (
            targets_edited_record.to_dict()
            if hasattr(targets_edited_record, "to_dict")
            else vars(targets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_edited_record": targets_edited_record},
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


async def post_communications(db: Session, raw_data: schemas.PostCommunications):
    vasooli_id: int = raw_data.vasooli_id
    operator_id: int = raw_data.operator_id
    type: str = raw_data.type
    duration_seconds: int = raw_data.duration_seconds
    notes: str = raw_data.notes
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "type": type,
        "notes": notes,
        "timestamp": timestamp,
        "vasooli_id": vasooli_id,
        "operator_id": operator_id,
        "duration_seconds": duration_seconds,
    }
    new_communications = models.Communications(**record_to_be_added)
    db.add(new_communications)
    db.commit()
    db.refresh(new_communications)
    communications_inserted_record = new_communications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communications_inserted_record": communications_inserted_record},
    }
    return res


async def put_communications_id(db: Session, raw_data: schemas.PutCommunicationsId):
    id: int = raw_data.id
    vasooli_id: int = raw_data.vasooli_id
    operator_id: int = raw_data.operator_id
    type: str = raw_data.type
    duration_seconds: int = raw_data.duration_seconds
    notes: str = raw_data.notes
    timestamp: str = raw_data.timestamp

    query = db.query(models.Communications)
    query = query.filter(and_(models.Communications.id == id))
    communications_edited_record = query.first()

    if communications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "notes": notes,
            "timestamp": timestamp,
            "vasooli_id": vasooli_id,
            "operator_id": operator_id,
            "duration_seconds": duration_seconds,
        }.items():
            setattr(communications_edited_record, key, value)

        db.commit()
        db.refresh(communications_edited_record)

        communications_edited_record = (
            communications_edited_record.to_dict()
            if hasattr(communications_edited_record, "to_dict")
            else vars(communications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communications_edited_record": communications_edited_record},
    }
    return res


async def delete_vasoolis_id(db: Session, id: int):

    query = db.query(models.Vasoolis)
    query = query.filter(and_(models.Vasoolis.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vasoolis_deleted = record_to_delete.to_dict()
    else:
        vasoolis_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vasoolis_deleted": vasoolis_deleted},
    }
    return res


async def get_targets(db: Session):

    query = db.query(models.Targets)

    targets_all = query.all()
    targets_all = (
        [new_data.to_dict() for new_data in targets_all] if targets_all else targets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_all": targets_all},
    }
    return res


async def get_vasoolis(db: Session):

    query = db.query(models.Vasoolis)

    vasoolis_all = query.all()
    vasoolis_all = (
        [new_data.to_dict() for new_data in vasoolis_all]
        if vasoolis_all
        else vasoolis_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vasoolis_all": vasoolis_all},
    }
    return res


async def get_communications(db: Session):

    query = db.query(models.Communications)

    communications_all = query.all()
    communications_all = (
        [new_data.to_dict() for new_data in communications_all]
        if communications_all
        else communications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communications_all": communications_all},
    }
    return res


async def get_communications_id(db: Session, id: int):

    query = db.query(models.Communications)
    query = query.filter(and_(models.Communications.id == id))

    communications_one = query.first()

    communications_one = (
        (
            communications_one.to_dict()
            if hasattr(communications_one, "to_dict")
            else vars(communications_one)
        )
        if communications_one
        else communications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communications_one": communications_one},
    }
    return res


async def get_targets_id(db: Session, id: int):

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))

    targets_one = query.first()

    targets_one = (
        (
            targets_one.to_dict()
            if hasattr(targets_one, "to_dict")
            else vars(targets_one)
        )
        if targets_one
        else targets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_one": targets_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "username": username,
        "created_at": created_at,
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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "username": username,
            "created_at": created_at,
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


async def delete_targets_id(db: Session, id: int):

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        targets_deleted = record_to_delete.to_dict()
    else:
        targets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_deleted": targets_deleted},
    }
    return res


async def delete_communications_id(db: Session, id: int):

    query = db.query(models.Communications)
    query = query.filter(and_(models.Communications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        communications_deleted = record_to_delete.to_dict()
    else:
        communications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"communications_deleted": communications_deleted},
    }
    return res
