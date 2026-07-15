import pytest
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from ..controllers import order_details, recipes, resources, sandwiches
from ..models import models


class UpdatePayload(BaseModel):
    amount: int | None = None
    price: float | None = None


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    models.Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    try:
        yield session
    finally:
        session.close()


def test_sandwich_crud(db):
    created = sandwiches.create(db, models.Sandwich(sandwich_name="Club", price=8.5))
    assert sandwiches.read_one(db, created.id).sandwich_name == "Club"
    assert len(sandwiches.read_all(db)) == 1
    assert float(sandwiches.update(db, created.id, UpdatePayload(price=9.25)).price) == 9.25
    created_id = created.id
    assert sandwiches.delete(db, created_id).status_code == 204
    assert sandwiches.read_one(db, created_id) is None


def test_resource_crud(db):
    created = resources.create(db, models.Resource(item="Bread", amount=10))
    assert resources.read_one(db, created.id).item == "Bread"
    assert len(resources.read_all(db)) == 1
    assert resources.update(db, created.id, UpdatePayload(amount=12)).amount == 12
    created_id = created.id
    assert resources.delete(db, created_id).status_code == 204
    assert resources.read_one(db, created_id) is None


def test_recipe_crud(db):
    sandwich = sandwiches.create(db, models.Sandwich(sandwich_name="BLT", price=7))
    resource = resources.create(db, models.Resource(item="Bacon", amount=20))
    created = recipes.create(
        db,
        models.Recipe(sandwich_id=sandwich.id, resource_id=resource.id, amount=2),
    )
    assert recipes.read_one(db, created.id).amount == 2
    assert len(recipes.read_all(db)) == 1
    assert recipes.update(db, created.id, UpdatePayload(amount=3)).amount == 3
    created_id = created.id
    assert recipes.delete(db, created_id).status_code == 204
    assert recipes.read_one(db, created_id) is None


def test_order_detail_crud(db):
    order = models.Order(customer_name="Pat", description="Lunch")
    db.add(order)
    db.commit()
    sandwich = sandwiches.create(db, models.Sandwich(sandwich_name="Veggie", price=6))
    created = order_details.create(
        db,
        models.OrderDetail(order_id=order.id, sandwich_id=sandwich.id, amount=1),
    )
    assert order_details.read_one(db, created.id).amount == 1
    assert len(order_details.read_all(db)) == 1
    assert order_details.update(db, created.id, UpdatePayload(amount=2)).amount == 2
    created_id = created.id
    assert order_details.delete(db, created_id).status_code == 204
    assert order_details.read_one(db, created_id) is None
