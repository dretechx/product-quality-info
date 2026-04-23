import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import DBModelBase, Product


@pytest.fixture(scope="module")
def seeded_session():
    engine = create_engine("sqlite:///test.db")
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    yield db
    db.close()


def test_products_were_seeded(seeded_session):
    count = seeded_session.query(Product).count()
    assert count == 25, f"Expected 25 products, found {count}"


def test_both_categories_exist(seeded_session):
    electronics = seeded_session.query(Product).filter_by(category="electronics").count()
    grocery = seeded_session.query(Product).filter_by(category="grocery").count()

    assert electronics == 10
    assert grocery == 15


def test_all_products_have_barcode_and_price(seeded_session):
    missing = seeded_session.query(Product).filter(
        (Product.barcode.is_(None)) | (Product.price.is_(None))
    ).count()

    assert missing == 0, f"{missing} missing barcode or price"