from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_entries_id(db: Session, id: int):

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))

    entries_one = query.first()

    entries_one = (
        (
            entries_one.to_dict()
            if hasattr(entries_one, "to_dict")
            else vars(entries_one)
        )
        if entries_one
        else entries_one
    )

    res = {
        "entries_one": entries_one,
    }
    return res


async def post_entries(db: Session, raw_data: schemas.PostEntries):
    entry_type: str = raw_data.entry_type
    name: str = raw_data.name
    description: str = raw_data.description
    value: float = raw_data.value
    date_recorded: datetime.date = raw_data.date_recorded
    email: str = raw_data.email
    address: str = raw_data.address
    quantity: int = raw_data.quantity
    age: int = raw_data.age

    record_to_be_added = {
        "age": age,
        "name": name,
        "email": email,
        "value": value,
        "address": address,
        "quantity": quantity,
        "entry_type": entry_type,
        "description": description,
        "date_recorded": date_recorded,
    }
    new_entries = models.Entries(**record_to_be_added)
    db.add(new_entries)
    db.commit()
    db.refresh(new_entries)
    entries_inserted_record = new_entries.to_dict()

    res = {
        "entries_inserted_record": entries_inserted_record,
    }
    return res


async def put_entries_id(db: Session, raw_data: schemas.PutEntriesId):
    id: int = raw_data.id
    entry_type: str = raw_data.entry_type
    name: str = raw_data.name
    description: str = raw_data.description
    value: float = raw_data.value
    date_recorded: datetime.date = raw_data.date_recorded
    email: str = raw_data.email
    address: str = raw_data.address
    quantity: int = raw_data.quantity
    age: int = raw_data.age

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))
    entries_edited_record = query.first()

    if entries_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "email": email,
            "value": value,
            "address": address,
            "quantity": quantity,
            "entry_type": entry_type,
            "description": description,
            "date_recorded": date_recorded,
        }.items():
            setattr(entries_edited_record, key, value)

        db.commit()
        db.refresh(entries_edited_record)

        entries_edited_record = (
            entries_edited_record.to_dict()
            if hasattr(entries_edited_record, "to_dict")
            else vars(entries_edited_record)
        )
    res = {
        "entries_edited_record": entries_edited_record,
    }
    return res


async def delete_entries_id(db: Session, id: int):

    query = db.query(models.Entries)
    query = query.filter(and_(models.Entries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        entries_deleted = record_to_delete.to_dict()
    else:
        entries_deleted = record_to_delete
    res = {
        "entries_deleted": entries_deleted,
    }
    return res


async def get_entries(db: Session):

    query = db.query(models.Entries)

    entries_all = query.all()
    entries_all = (
        [new_data.to_dict() for new_data in entries_all] if entries_all else entries_all
    )
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
