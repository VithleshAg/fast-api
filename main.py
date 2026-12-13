# def greet():
#     print("Hello, welcome to the program!")

# greet()

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
import database_models
from model import Product
from database import session, engine
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Replace with your frontend URL
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hello, welcome to the program!"

products = [
    Product(id=1, name="Product 1", price=10.99, description="This is product 1", quantity=5),
    Product(id=2, name="Product 2", price=19.99, description="This is product 2", quantity=3),
    Product(id=3, name="Product 3", price=5.99, description="This is product 3", quantity=10)
]


# @app.get("/products")
# def get_product():
#     return products

# @app.get("/product/{product_id}")
# def get_product_by_id(product_id: int):
#     for product in products:
#         if product.id == product_id:
#             return product
#     return {"message": "Product not found"}

# @app.post("/product")
# def add_product(product: Product):
#     products.append(product)
#     return product

# @app.put("/product")
# def update_product(product_id: int, updated_product: Product):
#     for index, product in enumerate(products):
#         if product.id == product_id:
#             products[index] = updated_product
#             return updated_product
#     return {"message": "Product not found"}

# @app.delete("/product")
# def delete_product(product_id: int):
#     for index, product in enumerate(products):
#         if product.id == product_id:
#             deleted_product = products.pop(index)
#             return deleted_product
#     return {"message": "Product not found"}

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()

init_db()

@app.get("/products")
def get_product(db: Session = Depends(get_db)):
    products = db.query(database_models.Product).all()
    return products

@app.get("/product/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product: 
        return product
    return {"message": "Product not found"}


@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    db_product = database_models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    return db_product

@app.put("/product/{product_id}")
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product:
        product.name = product.name
        product.price = product.price
        product.description = product.description
        product.quantity = product.quantity
        db.commit()
        return product
    return {"message": "Product not found"}

@app.delete("/product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product:
        db.delete(product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}