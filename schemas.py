from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Books(BaseModel):
    title: str
    author: str
    category: str
    cover_image_url: Optional[str]=None
    price: float
    rating: Optional[float]=None
    in_stock: int
    synopsis: Optional[str]=None
    badge: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadBooks(BaseModel):
    title: str
    author: str
    category: str
    cover_image_url: Optional[str]=None
    price: float
    rating: Optional[float]=None
    in_stock: int
    synopsis: Optional[str]=None
    badge: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    label: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    label: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    name: str
    email: str
    subject: str
    message: str
    created_at_dt: Optional[Any]=None


class ReadContacts(BaseModel):
    name: str
    email: str
    subject: str
    message: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class NewsletterSubscribers(BaseModel):
    email: str
    is_active: int
    subscribed_at_dt: Optional[Any]=None
    unsubscribed_at_dt: Optional[Any]=None


class ReadNewsletterSubscribers(BaseModel):
    email: str
    is_active: int
    subscribed_at_dt: Optional[Any]=None
    unsubscribed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    book_id: int
    quantity: int
    unit_price: float


class ReadOrderItems(BaseModel):
    order_id: int
    book_id: int
    quantity: int
    unit_price: float
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    email: str
    shipping_address: str
    city: str
    postal_code: str
    country: str
    total_amount: float
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    email: str
    shipping_address: str
    city: str
    postal_code: str
    country: str
    total_amount: float
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBooks(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=150)
    category: str = Field(..., max_length=100)
    cover_image_url: Optional[str]=None
    price: Any = Field(...)
    rating: Optional[Any]=None
    in_stock: Union[int, float] = Field(...)
    synopsis: Optional[str]=None
    badge: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBooksId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=150)
    category: str = Field(..., max_length=100)
    cover_image_url: Optional[str]=None
    price: Any = Field(...)
    rating: Optional[Any]=None
    in_stock: Union[int, float] = Field(...)
    synopsis: Optional[str]=None
    badge: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    book_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    book_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)

    class Config:
        from_attributes = True



class PostNewsletterSubscribers(BaseModel):
    email: str = Field(..., max_length=255)
    is_active: Union[int, float] = Field(...)
    subscribed_at_dt: Optional[str]=None
    unsubscribed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNewsletterSubscribersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    is_active: Union[int, float] = Field(...)
    subscribed_at_dt: Optional[str]=None
    unsubscribed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    name: str = Field(..., max_length=150)
    email: str = Field(..., max_length=255)
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    email: str = Field(..., max_length=255)
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    label: str = Field(..., max_length=100)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    label: str = Field(..., max_length=100)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str = Field(..., max_length=255)
    email: str = Field(..., max_length=255)
    shipping_address: str = Field(..., max_length=100)
    city: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: str = Field(..., max_length=255)
    email: str = Field(..., max_length=255)
    shipping_address: str = Field(..., max_length=100)
    city: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetBooksIdQueryParams(BaseModel):
    """Query parameter validation for get_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNewsletterSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for get_newsletter_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewsletterSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for delete_newsletter_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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
