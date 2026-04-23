import streamlit as st
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Product


def get_session() -> Session:
    return SessionLocal()


def load_products(category_filter: str | None = None) -> list[Product]:
    session = get_session()
    try:
        query = session.query(Product)

        if category_filter and category_filter != "all":
            query = query.filter(Product.category == category_filter)

        return query.order_by(Product.id).all()
    finally:
        session.close()


def compute_information_score_for_product(product: Product) -> int:
    attributes = product.get_attributes()
    score = 0

    if product.description and len(product.description) >= 80:
        score += 1

    if product.category == "electronics":
        if attributes.get("battery_life_hours") is not None:
            score += 1

    if product.category == "grocery":
        if attributes.get("is_gluten_free") is not None:
            score += 1
        if attributes.get("is_high_fiber") is not None:
            score += 1

    return score


def add_product(name, category, description, battery_life_hours, is_gluten_free, is_high_fiber):
    session = get_session()

    try:
        attributes = {}

        if category == "electronics":
            attributes["battery_life_hours"] = battery_life_hours

        if category == "grocery":
            attributes["is_gluten_free"] = is_gluten_free
            attributes["is_high_fiber"] = is_high_fiber

        product = Product(
            name=name,
            category=category,
            description=description,
        )

        product.set_attributes(attributes)

        product.information_score = compute_information_score_for_product(product)

        session.add(product)
        session.commit()

    finally:
        session.close()


def product_to_dict(product: Product) -> dict:
    return {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "description": product.description,
        "attributes": product.get_attributes(),
        "information_score": product.information_score,
        "created_at": product.created_at,
        "updated_at": product.updated_at,
    }


def main():
    st.set_page_config(page_title="Product Info Quality", layout="wide")

    st.title("Product Information Quality Dashboard")

    st.write("Analyze completeness of product information.")

    # Sidebar form
    st.sidebar.header("Add Product")

    with st.sidebar.form("form"):
        name = st.text_input("Name")
        category = st.selectbox("Category", ["electronics", "grocery"])
        description = st.text_area("Description")

        battery_input = st.text_input("Battery life (electronics only)")

        gluten = st.selectbox("Gluten free", ["N/A", "Yes", "No"])
        fiber = st.selectbox("High fiber", ["N/A", "Yes", "No"])

        submitted = st.form_submit_button("Add")

    if submitted:
        battery_value = None
        if battery_input.strip():
            try:
                battery_value = int(battery_input)
            except ValueError:
                st.error("Battery must be a number")
                return

        gluten_value = True if gluten == "Yes" else False if gluten == "No" else None
        fiber_value = True if fiber == "Yes" else False if fiber == "No" else None

        if not name or not description:
            st.error("Name and description required")
        else:
            add_product(
                name,
                category,
                description,
                battery_value,
                gluten_value,
                fiber_value,
            )
            st.success("Product added!")

    # Filters
    st.sidebar.header("Filters")

    category_filter = st.sidebar.selectbox(
        "Category", ["all", "electronics", "grocery"]
    )

    products = load_products(None if category_filter == "all" else category_filter)

    rows = [product_to_dict(p) for p in products]

    st.subheader("All Products")
    st.dataframe(rows)

    st.subheader("Flagged Products")
    flagged = [p for p in products if p.information_score < 2]
    flagged_rows = [product_to_dict(p) for p in flagged]

    st.dataframe(flagged_rows)


if __name__ == "__main__":
    main()