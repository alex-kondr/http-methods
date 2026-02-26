from flask import Flask, redirect, render_template, url_for, request, jsonify


app = Flask(__name__)
PRODUCTS = []


@app.post("/products/")
def add_products():
    name = request.args.get("name")
    count = request.args.get("count")
    if name and count:
        product = dict(
            name=name,
            count=count
        )
        PRODUCTS.append(product)
        return jsonify(f"Товар {product} успішно додано!"), 201
    return "Не всі дані передано", 403


@app.get("/products/")
def get_products():
    return jsonify(PRODUCTS)


@app.get("/products/<int:index>/")
def get_product(index: int):
    if PRODUCTS and 0 <= index < len(PRODUCTS):
        return PRODUCTS[index]
    return f"товар з індексом {index} не знайдено", 404


if __name__ == "__main__":
    app.run()
