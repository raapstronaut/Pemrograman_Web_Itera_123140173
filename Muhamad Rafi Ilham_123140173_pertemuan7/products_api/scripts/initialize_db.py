
import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.product import Product
from ..models.category import Category


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(
            session_factory,
            transaction.manager
        )

        # 1. Seeding kategori
        seed_categories = [
            Category(
                name='Elektronik',
                description='Produk perangkat elektronik'
            ),
            Category(
                name='Aksesoris',
                description='Produk aksesoris dan perlengkapan'
            ),
        ]

        for item in seed_categories:
            if not dbsession.query(Category).filter_by(
                name=item.name
            ).first():
                dbsession.add(item)

        dbsession.flush()

        # 2. Mengambil kategori Elektronik
        elektronik = dbsession.query(Category).filter_by(
            name='Elektronik'
        ).first()

        # 3. Seeding produk awal
        seed_products = [
            Product(
                name='Laptop Premium',
                description='High performance laptop',
                price=1299.99,
                sku='LP1001',
                is_active=True,
                category_id=elektronik.id
            ),
            Product(
                name='Smartphone Pro',
                description='Latest model smartphone',
                price=899.99,
                sku='SP2002',
                is_active=True,
                category_id=elektronik.id
            ),
        ]

        for item in seed_products:
            existing = dbsession.query(Product).filter_by(
                sku=item.sku
            ).first()

            if existing is None:
                dbsession.add(item)
            elif existing.category_id is None:
                existing.category_id = elektronik.id

        # 4. Menghubungkan produk pengujian sebelumnya
        testing_product = dbsession.query(Product).filter_by(
            sku='NP1234'
        ).first()

        if testing_product and testing_product.category_id is None:
            testing_product.category_id = elektronik.id


if __name__ == '__main__':
    main()
