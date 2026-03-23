from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date



class Address(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    city : str  | None  = Field(default = None)
    state : str  | None  = Field(default = None)
    country : str  | None  = Field(default = None)
    pincode : str  | None  = Field(default = None)
    latitude : float | None = Field(default  = None)
    longitude : float |  None = Field(default = None)
    

class User(SQLModel, table = True):
     id : int | None = Field(default = None, primary_key = True)
     name :  str | None = Field(default  =  None)
     email : str | None = Field(index = True, unique = True)
     phone : int | None = Field(default  =  None)
     address_id : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()
      

class Category(SQLModel, table = True):
    id : int | None = Field(default = None , primary_key = True)
    name : str | None = Field(default  = None)


class Subcategory(SQLModel, table = True ):
     id : int | None = Field(default = None,  primary_key  = True)
     name : str | None = Field(default  = None)
     category_id : int | None = Field(default = None, foreign_key = "category.id")
     category : Category | None = Relationship()


class Products(SQLModel, table = True):
     id : int | None = Field(default = None , primary_key = True)
     name : str | None = Field(default  = None)
     user_id : int | None = Field(default = None, foreign_key = "user.id")
     user : User | None = Relationship()
     category_id : int | None = Field(default = None, foreign_key = "category.id")
     category : Category | None  = Relationship()
     address_id : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()
     status : str | None = Field(default = None)


class Product_Image(SQLModel, table = True):
     id : int | None = Field(default = None , primary_key = True)
     name : str | None = Field(default  = None)
     products_id : int | None = Field(default = None, foreign_key = "prdoucts_id")
     products : Products | None = Relationship()
     url : bytes | None = Field(default =  None)
     Date : date | None = Field(default = None)

class Buyer(SQLModel, table = True):
     id : int | None = Field(default = None,  primary_key = True)
     name : str | None = Field(default = None)
     email : str | None = Field(index = True, unique = True)
     phone : str | None = Field(default = None)
     address_id : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()
class Seller(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key = True)
     name : str  | None  = Field(default = None)
     email : str | None = Field(index = True, unique = True)
     phone : str | None = Field(default = None)
     address_id : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()


class Order(SQLModel, Table = True):
     price : int | None = Field(default = None)
     status : str | None = Field(default = None)

class Message(SQLModel, table = True):
     id : int  | None = Field(default = None , primary_key = True)
     buyer_id : int  | None = Field(default = None, foreign_key = "buyer.id")
     buyer : Buyer | None = Relationship()
     seller_id : int | None = Field(default = None, foreign_key = "seller.id")
     seller : Seller | None = Relationship()
     products_id : int | None = Field(default = None, foreign_key = "prdoucts_id")
     products : Products | None = Relationship()
     message_date : date | None = Field(default = None)
     status : str | None = Field(default = None)
     

class  Review(SQLModel, table = True):
     id : int | None  = Field(default = None, primary_key = True)
     user_id : int | None = Field(default = None, foreign_key = "user.id")
     user : User | None = Relationship()
     review : int  | None = Field(default = None)

class Rating(SQLModel, table = True):
     id : int | None  = Field(default = None, primary_key = True)
     user_id : int | None = Field(default = None, foreign_key = "user.id")
     user : User | None = Relationship()
     rating : int  | None = Field(default = None)

class Payment(SQLModel, table = True):
     id : int | None  = Field(default = None, primary_key = True)
     refrence_id : int  | None = Field(default = None)
     user_id : int | None = Field(default = None, foreign_key = "user.id")
     user : User | None = Relationship()
     amount : int| None = Field(default =None)
     payment_Date : date| None = Field(default  = None)
     payment_Method :  date| None = Field(default  = None)
     status :  str | None = Field(default  = None)
     
