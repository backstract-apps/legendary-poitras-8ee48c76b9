from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_newsletter_subscribers(
    request: Request,
    db: Session,
):

    query = db.query(models.NewsletterSubscribers)

    newsletter_subscribers_all = query.all()
    newsletter_subscribers_all = (
        [new_data.to_dict() for new_data in newsletter_subscribers_all]
        if newsletter_subscribers_all
        else newsletter_subscribers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newsletter_subscribers_all": newsletter_subscribers_all},
    }
    return res


async def get_contacts(
    request: Request,
    db: Session,
):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": contacts_all},
    }
    return res


async def get_categories(
    request: Request,
    db: Session,
):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_orders(
    request: Request,
    db: Session,
):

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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJtZGxhd2hlbWFoZnV6eDdAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiNzEwOWI2NzMzMmFlNDg5Y2JiYjViMTU3MDFkNWUzODMiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjExNCIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiTUQgTGF3aGUgTWFoZnV6TGlraG9uIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzgxMzYwNzQ1LCAiZXhwaXJ5X3RpbWUiOiAxNzgxMzYwNzQ1fV9kECTp0DuPYRCZpozt7_AXWX2ggPcELj-dIb-ZdtomfYDDwOdc8kGPLZM-uxRuuxqSVREgiT5pAK_FhrfJsAM",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_35263001474c4401a75b3602a0ec312a",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """XhAqkrHc1xwyzkwz17HioYJX0PbnlM9f5v3F5OWZttI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_books(
    request: Request,
    db: Session,
):

    query = db.query(models.Books)

    books_all = query.all()
    books_all = (
        [new_data.to_dict() for new_data in books_all] if books_all else books_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_all": books_all},
    }
    return res


async def get_order_items(
    request: Request,
    db: Session,
):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def get_books_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    books_one = query.first()

    books_one = (
        (books_one.to_dict() if hasattr(books_one, "to_dict") else vars(books_one))
        if books_one
        else books_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_one": books_one},
    }
    return res


async def post_books(
    request: Request,
    db: Session,
    raw_data: schemas.PostBooks,
):
    title: str = raw_data.title
    author: str = raw_data.author
    category: str = raw_data.category
    cover_image_url: str = raw_data.cover_image_url
    price: float = raw_data.price
    rating: float = raw_data.rating
    in_stock: Union[int, float] = raw_data.in_stock
    synopsis: str = raw_data.synopsis
    badge: str = raw_data.badge
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "badge": badge,
        "price": price,
        "title": title,
        "author": author,
        "rating": rating,
        "category": category,
        "in_stock": in_stock,
        "synopsis": synopsis,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "cover_image_url": cover_image_url,
    }
    new_books = models.Books(**record_to_be_added)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    books_inserted_record = new_books.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_inserted_record": books_inserted_record},
    }
    return res


async def put_books_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBooksId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    author: str = raw_data.author
    category: str = raw_data.category
    cover_image_url: str = raw_data.cover_image_url
    price: float = raw_data.price
    rating: float = raw_data.rating
    in_stock: Union[int, float] = raw_data.in_stock
    synopsis: str = raw_data.synopsis
    badge: str = raw_data.badge
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))
    books_edited_record = query.first()

    if books_edited_record:
        for key, value in {
            "id": id,
            "badge": badge,
            "price": price,
            "title": title,
            "author": author,
            "rating": rating,
            "category": category,
            "in_stock": in_stock,
            "synopsis": synopsis,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "cover_image_url": cover_image_url,
        }.items():
            setattr(books_edited_record, key, value)

        db.commit()

        db.refresh(books_edited_record)

        books_edited_record = (
            books_edited_record.to_dict()
            if hasattr(books_edited_record, "to_dict")
            else vars(books_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_edited_record": books_edited_record},
    }
    return res


async def delete_books_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        books_deleted = record_to_delete.to_dict()
    else:
        books_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_deleted": books_deleted},
    }
    return res


async def get_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def post_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrderItems,
):
    order_id: Union[int, float] = raw_data.order_id
    book_id: Union[int, float] = raw_data.book_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price

    record_to_be_added = {
        "book_id": book_id,
        "order_id": order_id,
        "quantity": quantity,
        "unit_price": unit_price,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def put_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrderItemsId,
):
    id: str = raw_data.id
    order_id: Union[int, float] = raw_data.order_id
    book_id: Union[int, float] = raw_data.book_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "book_id": book_id,
            "order_id": order_id,
            "quantity": quantity,
            "unit_price": unit_price,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_newsletter_subscribers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.NewsletterSubscribers)
    query = query.filter(and_(models.NewsletterSubscribers.id == id))

    newsletter_subscribers_one = query.first()

    newsletter_subscribers_one = (
        (
            newsletter_subscribers_one.to_dict()
            if hasattr(newsletter_subscribers_one, "to_dict")
            else vars(newsletter_subscribers_one)
        )
        if newsletter_subscribers_one
        else newsletter_subscribers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newsletter_subscribers_one": newsletter_subscribers_one},
    }
    return res


async def post_newsletter_subscribers(
    request: Request,
    db: Session,
    raw_data: schemas.PostNewsletterSubscribers,
):
    email: str = raw_data.email
    is_active: Union[int, float] = raw_data.is_active
    subscribed_at_dt: str = convert_to_datetime(raw_data.subscribed_at_dt)
    unsubscribed_at_dt: str = convert_to_datetime(raw_data.unsubscribed_at_dt)

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "subscribed_at_dt": subscribed_at_dt,
        "unsubscribed_at_dt": unsubscribed_at_dt,
    }
    new_newsletter_subscribers = models.NewsletterSubscribers(**record_to_be_added)
    db.add(new_newsletter_subscribers)
    db.commit()
    db.refresh(new_newsletter_subscribers)
    newsletter_subscribers_inserted_record = new_newsletter_subscribers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "newsletter_subscribers_inserted_record": newsletter_subscribers_inserted_record
        },
    }
    return res


async def put_newsletter_subscribers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNewsletterSubscribersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    is_active: Union[int, float] = raw_data.is_active
    subscribed_at_dt: str = convert_to_datetime(raw_data.subscribed_at_dt)
    unsubscribed_at_dt: str = convert_to_datetime(raw_data.unsubscribed_at_dt)

    query = db.query(models.NewsletterSubscribers)
    query = query.filter(and_(models.NewsletterSubscribers.id == id))
    newsletter_subscribers_edited_record = query.first()

    if newsletter_subscribers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "subscribed_at_dt": subscribed_at_dt,
            "unsubscribed_at_dt": unsubscribed_at_dt,
        }.items():
            setattr(newsletter_subscribers_edited_record, key, value)

        db.commit()

        db.refresh(newsletter_subscribers_edited_record)

        newsletter_subscribers_edited_record = (
            newsletter_subscribers_edited_record.to_dict()
            if hasattr(newsletter_subscribers_edited_record, "to_dict")
            else vars(newsletter_subscribers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "newsletter_subscribers_edited_record": newsletter_subscribers_edited_record
        },
    }
    return res


async def delete_newsletter_subscribers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.NewsletterSubscribers)
    query = query.filter(and_(models.NewsletterSubscribers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        newsletter_subscribers_deleted = record_to_delete.to_dict()
    else:
        newsletter_subscribers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newsletter_subscribers_deleted": newsletter_subscribers_deleted},
    }
    return res


async def get_contacts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": contacts_one},
    }
    return res


async def post_contacts(
    request: Request,
    db: Session,
    raw_data: schemas.PostContacts,
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "created_at_dt": created_at_dt,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": contacts_inserted_record},
    }
    return res


async def put_contacts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutContactsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "message": message,
            "subject": subject,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()

        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": contacts_edited_record},
    }
    return res


async def delete_contacts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": contacts_deleted},
    }
    return res


async def get_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostCategories,
):
    label: str = raw_data.label
    icon: str = raw_data.icon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {"icon": icon, "label": label, "created_at_dt": created_at_dt}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCategoriesId,
):
    id: str = raw_data.id
    label: str = raw_data.label
    icon: str = raw_data.icon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "icon": icon,
            "label": label,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """XhAqkrHc1xwyzkwz17HioYJX0PbnlM9f5v3F5OWZttI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrders,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    shipping_address: str = raw_data.shipping_address
    city: str = raw_data.city
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "city": city,
        "email": email,
        "status": status,
        "country": country,
        "user_id": user_id,
        "full_name": full_name,
        "postal_code": postal_code,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "shipping_address": shipping_address,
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


async def put_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrdersId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    shipping_address: str = raw_data.shipping_address
    city: str = raw_data.city
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "email": email,
            "status": status,
            "country": country,
            "user_id": user_id,
            "full_name": full_name,
            "postal_code": postal_code,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "shipping_address": shipping_address,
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


async def delete_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """XhAqkrHc1xwyzkwz17HioYJX0PbnlM9f5v3F5OWZttI=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
