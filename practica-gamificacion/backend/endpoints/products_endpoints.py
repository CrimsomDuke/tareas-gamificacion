
from fastapi import HTTPException, status

class ProductEndpoints:
    def __init__(self, app, products, products_next_id, users, points_per_wishlist_item):
        self.app = app
        self.products = products
        self.products_next_id = products_next_id
        self.users = users
        self.points_per_wishlist_item = points_per_wishlist_item
        self.register_endpoints()

    def register_endpoints(self):

        @self.app.get("/products")
        def get_products():
            return list(self.products.values())

        @self.app.get("/products/{product_id}")
        def get_product(product_id: int):
            return self.products.get(product_id, {"error": "Product not found"}) 

        @self.app.post("/products")
        def create_product(product: dict):  
            global products_next_id
            product["id"] = self.products_next_id
            self.products[self.products_next_id] = product
            self.products_next_id += 1
            return product

        @self.app.put("/products/{product_id}")
        def update_product(product_id: int, updated_product: dict):
            if product_id not in self.products:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
            self.products[product_id].update(updated_product)
            return self.products[product_id]

        @self.app.delete("/products/{product_id}")
        def delete_product(product_id: int):
            if product_id not in self.products:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
            del self.products[product_id]
            return {"message": "Product deleted successfully"}
