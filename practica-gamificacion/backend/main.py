

from fastapi import FastAPI, HTTPException, status

from endpoints.products_endpoints import ProductEndpoints
from endpoints.users_endpoints import UsersEndpoints;

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

products = {
    1 : { "id": 1, "name": "TV", "price": 10.0 },
    2 : { "id": 2, "name": "Laptop", "price": 1000.0 },
    3 : { "id": 3, "name": "Mouse", "price": 25.0 },
    4 : { "id": 4, "name": "Keyboard", "price": 50.0 },
    5: { "id": 5, "name": "Headphones", "price": 100.0 }
}

products_next_id = 6

users = {
    1 : { "id": 1, "username": "john_doe", "points" : 0, "wishlist" : []},
    2 : { "id": 2, "username": "jane_doe", "points" : 0, "wishlist" : []},
    3 : { "id": 3, "username": "alice", "points" : 0, "wishlist" : []},
}

CONST_POINTS_PER_WISHLIST_ITEM = 10
CONST_POINTS_PER_WISHLIST_ITEM_PURCHASED = 20

products_endpoints = ProductEndpoints(app, products, products_next_id, users, CONST_POINTS_PER_WISHLIST_ITEM)
user_endpoints = UsersEndpoints(app, products, products_next_id, users, CONST_POINTS_PER_WISHLIST_ITEM)


