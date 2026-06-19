from app import app
from models import db, Product

products = [
    {
        "name": "iPhone 14",
        "price": 69999,
        "image": "https://m.media-amazon.com/images/I/61cwywLZR-L._SX679_.jpg"
    },
    {
        "name": "HP Laptop 15",
        "price": 41999,
        "image": "https://m.media-amazon.com/images/I/71f5Eu5lJSL._SX679_.jpg"
    },
    {
        "name": "Boat Headphones",
        "price": 1499,
        "image": "https://m.media-amazon.com/images/I/61u1VALn6JL._SX679_.jpg"
    },
    {
        "name": "Smart Watch",
        "price": 1999,
        "image": "https://m.media-amazon.com/images/I/61y2VVWcGBL._SX679_.jpg"
    },
    {
        "name": "Nike Shoes",
        "price": 2999,
        "image": "https://m.media-amazon.com/images/I/61utX8kBDlL._UY695_.jpg"
    },
    {
        "name": "Safari Backpack",
        "price": 1299,
        "image": "https://m.media-amazon.com/images/I/81M+JcP1A8L._UY741_.jpg"
    },
    {
        "name": "RayBan Sunglasses",
        "price": 1999,
        "image": "https://m.media-amazon.com/images/I/51aXvjzcukL._UX679_.jpg"
    },
    {
        "name": "Perfume",
        "price": 5999,
        "image": "https://m.media-amazon.com/images/I/61J5J8J4xJL._SX679_.jpg"
    },
    {
        "name": "JBL Speaker",
        "price": 3999,
        "image": "https://m.media-amazon.com/images/I/71sBtM3Yi5L._SX679_.jpg"
    },
    {
        "name": "Canon DSLR",
        "price": 54999,
        "image": "https://m.media-amazon.com/images/I/914hFeTU2-L._SX679_.jpg"
    },
    {
        "name": "iPad 10th Gen",
        "price": 35999,
        "image": "https://m.media-amazon.com/images/I/61NGnpjoRDL._SX679_.jpg"
    },
    {
        "name": "Gaming Mouse",
        "price": 1799,
        "image": "https://m.media-amazon.com/images/I/61LtuGzXeaL._SX679_.jpg"
    },
    {
        "name": "Mechanical Keyboard",
        "price": 2499,
        "image": "https://m.media-amazon.com/images/I/71kr3WAj1FL._SX679_.jpg"
    },
    {
        "name": "Power Bank",
        "price": 1499,
        "image": "https://m.media-amazon.com/images/I/61xN7UBHnSL._SX679_.jpg"
    },
    {
        "name": "Philips Trimmer",
        "price": 999,
        "image": "https://m.media-amazon.com/images/I/61qMup4QwBL._SX679_.jpg"
    },
    {
        "name": "Puma T-Shirt",
        "price": 799,
        "image": "https://m.media-amazon.com/images/I/71A1+4M2N0L._UY741_.jpg"
    },
    {
        "name": "Levis Jeans",
        "price": 1499,
        "image": "https://m.media-amazon.com/images/I/71L4dD0n6KL._UY741_.jpg"
    },
    {
        "name": "Wall Clock",
        "price": 499,
        "image": "https://m.media-amazon.com/images/I/71B4+3x4P4L._SX679_.jpg"
    },
    {
        "name": "Water Bottle",
        "price": 399,
        "image": "https://m.media-amazon.com/images/I/61O4L0x4fHL._SX679_.jpg"
    },
    {
        "name": "Study Lamp",
        "price": 699,
        "image": "https://m.media-amazon.com/images/I/61A+o8yD6BL._SX679_.jpg"
    }
]

with app.app_context():

    for item in products:

        product = Product(
            name=item["name"],
            price=item["price"],
            image=item["image"]
        )

        db.session.add(product)

    db.session.commit()

print("20 Products Added Successfully!")