from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from .model import Address, User, Category, Subcategory, Products, Product_Image,  Message, Buyer, Seller, Order, Rating,  Review,  Payment
from .database import get_session

app = FastAPI()

@app.post("/Address/")
def create_Address(Address : Address, sesssion : Session = Depends(get_session)):
    sesssion.add(Address)
    sesssion.commit()
    sesssion.refresh(Address)
    return Address
@app.get("/Address/")
def get_Address(session : Session = Depends(get_session)):
    address = session.exec(select(Address)).all()
    return address
@app.delete("/Address/")
def delete_address(session : Session = Depends(get_session)):
    address = session.exec(select(Address)).all()
    for address in address:
        session.delete(address)
        session.commit()
    return {"details" : " address not found "}

@app.post("/User/")
def create_User(User : User, sesssion : Session = Depends(get_session)):
    sesssion.add(User)
    sesssion.commit()
    sesssion.refresh(User)
    return User
@app.get("/user/")
def get_user(session : Session = Depends(get_session)):
    user = session.exec(select(User)).all()
    return user


@app.delete("/user/")
def delete_user(session : Session = Depends(get_session)):
    user = session.exec(select(User)).all()
    for user in user:
        session.delete(user)
        session.commit()
    return {"details" : " user not found "}


@app.post("/Category/")
def create_Category(Category : Category, sesssion : Session = Depends(get_session)):
    sesssion.add(Category)
    sesssion.commit()
    sesssion.refresh(Category)
    return Category
@app.get("/Category/")
def get_Category(session : Session = Depends(get_session)):
    category = session.exec(select(Category)).all()
    return category
@app.delete("/Category/")
def delete_Category(session : Session = Depends(get_session)):
    category = session.exec(select(Category)).all()
    for category in category:
        session.delete(category)
        session.commit()
    return {"details" : " Category not found "}

@app.post("/Subcategory/")
def create_Subcategory(Subcategory : Subcategory, sesssion : Session = Depends(get_session)):
    sesssion.add(Subcategory)
    sesssion.commit()
    sesssion.refresh(Subcategory)
    return Subcategory
@app.get("/subCategory/")
def get_subCategory(session : Session = Depends(get_session)):
    subcategory = session.exec(select(Subcategory)).all()
    return subcategory
@app.delete("/subCategory/")
def delete_subCategory(session : Session = Depends(get_session)):
   subcategory = session.exec(select(Subcategory)).all()
   for subcategory in subcategory:
        session.delete(subcategory)
        session.commit()
   return {"details" : " subCategory not found "}

@app.post("/Products/")
def create_Products(Products : Products, sesssion : Session = Depends(get_session)):
    sesssion.add(Products)
    sesssion.commit()
    sesssion.refresh(Products)
    return Products
@app.get("/Products/")
def get_Products(session : Session = Depends(get_session)):
    products = session.exec(select(Products)).all()
    return products
@app.delete("/Products/")
def delete_Products(session : Session = Depends(get_session)):
   products = session.exec(select(Products)).all()
   for products in products:
        session.delete(products)
        session.commit()
   return {"details" : " Products not found "}



@app.post("/Product_Image/")
def create_Product_Image(product_Image : Product_Image, sesssion : Session = Depends(get_session)):
    sesssion.add(product_Image)
    sesssion.commit()
    sesssion.refresh(product_Image)
    return product_Image
@app.get("/Products_image/")
def get_Products_image(session : Session = Depends(get_session)):
    products_image = session.exec(select(products_image)).all()
    return products_image
@app.delete("/Products-image/")
def delete_Products_image(session : Session = Depends(get_session)):
   products_image = session.exec(select(Product_Image)).all()
   for products_image in products_image:
        session.delete(products_image)
        session.commit()
   return {"details" : " Products_image not found "}

@app.post("/Buyer/")
def create_Buyer(buyer : Buyer, sesssion : Session = Depends(get_session)):
    sesssion.add(buyer)
    sesssion.commit()
    sesssion.refresh(buyer)
    return buyer
@app.get("/Buyer/")
def get_Buyer(session : Session = Depends(get_session)):
    buyer = session.exec(select(Buyer)).all()
    return buyer
@app.delete("/buyer/")
def delete_buyer(session : Session = Depends(get_session)):
   buyer = session.exec(select(buyer)).all()
   for buyer in buyer:
        session.delete(buyer)
        session.commit()
   return {"details" : " buyer not found "}

@app.post("/Seller/")
def create_Seller(Seller : Seller, sesssion : Session = Depends(get_session)):
    sesssion.add(Seller)
    sesssion.commit()
    sesssion.refresh(Seller)
    return Seller
@app.get("/seller/")
def get_seller(session : Session = Depends(get_session)):
    seller = session.exec(select(Seller)).all()
    return seller

@app.delete("/seller/")
def delete_seller(session : Session = Depends(get_session)):
   seller = session.exec(select(Seller)).all()
   for seller  in seller:
        session.delete(seller)
        session.commit()
   return {"details" : " seller not found "}

@app.post("/message/")
def create_message(message : Message, sesssion : Session = Depends(get_session)):
    sesssion.add(message)
    sesssion.commit()
    sesssion.refresh(message)
    return message
@app.get("/message/")
def get_message(session : Session = Depends(get_session)):
    message = session.exec(select(Message)).all()
    return message
@app.delete("/message/")
def delete_message(session : Session = Depends(get_session)):
   message = session.exec(select(Message)).all()
   for message  in message:
        session.delete(message)
        session.commit()
   return {"details" : " message not found "}

@app.post("/Order/")
def create_Order(order : Order, sesssion : Session = Depends(get_session)):
    sesssion.add(order)
    sesssion.commit()
    sesssion.refresh(order)
    return order
@app.get("/Order/")
def get_Order(session : Session = Depends(get_session)):
    order = session.exec(select(Order)).all()
    return order
@app.delete("/Order/")
def delete_Order(session : Session = Depends(get_session)):
   order = session.exec(select(Order)).all()
   for order in order:
        session.delete(order)
        session.commit()
   return {"details" : " Order not found "}

@app.post("/Rating/")
def create_Rating(rating : Rating, sesssion : Session = Depends(get_session)):
    sesssion.add(rating)
    sesssion.commit()
    sesssion.refresh(rating)
    return rating
@app.get("/Rating/")
def get_Rating(session : Session = Depends(get_session)):
    rating = session.exec(select(Rating)).all()
    return rating
@app.delete("/Rating/")
def delete_Rating(session : Session = Depends(get_session)):
   rating = session.exec(select(Rating)).all()
   for rating in rating:
        session.delete(rating)
        session.commit()
   return {"details" : "Rating not found "}
@app.post("/Review/")
def create_Review(review : Review, sesssion : Session = Depends(get_session)):
    sesssion.add(review)
    sesssion.commit()
    sesssion.refresh(review)
    return review

@app.get("/Review/")
def get_Review(session : Session = Depends(get_session)):
    review = session.exec(select(Review)).all()
    return review

@app.delete("/Review/")
def delete_Review(session : Session = Depends(get_session)):
   review = session.exec(select(Review)).all()
   for review in review:
        session.delete(review)
        session.commit()
   return {"details" : "Review not found "}
@app.post("/payment/")
def create_payment(payment : Payment, sesssion : Session = Depends(get_session)):
    sesssion.add(payment)
    sesssion.commit()
    sesssion.refresh(payment)
    return payment
@app.get("/payment/")
def get_payment(session : Session = Depends(get_session)):
    payment = session.exec(select(Payment)).all()
    return payment
def delete_payment(session : Session = Depends(get_session)):
   payment = session.exec(select(Payment)).all()
   for payment in payment:
        session.delete(payment)
        session.commit()
   return {"details" : "payment not found "}
