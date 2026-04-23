from faker import Faker
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Product

fake = Faker()


def compute_score(description, attributes, category):
    score = 0

    if description and len(description) >= 80:
        score += 1

    if category == "electronics":
        if attributes.get("battery_life_hours") is not None:
            score += 1

    if category == "grocery":
        if attributes.get("is_gluten_free") is not None:
            score += 1
        if attributes.get("is_high_fiber") is not None:
            score += 1

    return score


def seed_products():
    session = SessionLocal()

    session.query(Product).delete()

    products = []

    # ---------------- ELECTRONICS (10)
    for _ in range(10):
        attributes = {
            "battery_life_hours": fake.random_int(min=5, max=100)
        }

        barcode = fake.ean(length=13)
        price = fake.pricetag()

        product = Product(
            name=fake.word().capitalize() + " Smartwatch",
            category="electronics",
            description=fake.text(),
            barcode=barcode,
            price=price,
        )

        product.set_attributes(attributes)

        product.information_score = compute_score(
            product.description,
            attributes,
            product.category,
        )

        products.append(product)

    # ---------------- GROCERY (15)
    for _ in range(15):
        attributes = {
            "is_gluten_free": fake.boolean(),
            "is_high_fiber": fake.boolean(),
        }

        barcode = fake.ean(length=13)
        price = fake.pricetag()

        product = Product(
            name=fake.word().capitalize(),
            category="grocery",
            description=fake.text(),
            barcode=barcode,
            price=price,
        )

        product.set_attributes(attributes)

        product.information_score = compute_score(
            product.description,
            attributes,
            product.category,
        )

        products.append(product)

    session.add_all(products)
    session.commit()
    session.close()


if __name__ == "__main__":
    seed_products()