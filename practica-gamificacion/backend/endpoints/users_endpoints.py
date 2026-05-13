
from fastapi import HTTPException, status

class UsersEndpoints:
    def __init__(self, app, products, products_next_id, users, points_per_wishlist_item):
        self.app = app
        self.products = products
        self.products_next_id = products_next_id
        self.users = users
        self.points_per_wishlist_item = points_per_wishlist_item
        self.register_endpoints()

    def register_endpoints(self):

        @self.app.get("/users")
        def get_users():
            return list(self.users.values())

        @self.app.get("/users/{user_id}")
        def get_user(user_id: int):
            return self.users.get(user_id, {"error": "User not found"})
