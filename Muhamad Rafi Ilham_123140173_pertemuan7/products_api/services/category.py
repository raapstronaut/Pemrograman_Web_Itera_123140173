from ..models.category import Category
from ..models.product import Product


class CategoryService:
    """Service layer untuk operasi kategori."""

    @staticmethod
    def get_all_categories(dbsession):
        return dbsession.query(Category).order_by(Category.id).all()

    @staticmethod
    def get_category_by_id(dbsession, category_id):
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name):
        return dbsession.query(Category).filter_by(name=name).first()

    @staticmethod
    def create_category(dbsession, data):
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category, data):
        for field, value in data.items():
            setattr(category, field, value)

        dbsession.flush()
        return category

    @staticmethod
    def has_products(dbsession, category_id):
        return dbsession.query(Product).filter_by(
            category_id=category_id
        ).first() is not None

    @staticmethod
    def delete_category(dbsession, category):
        dbsession.delete(category)
        dbsession.flush()