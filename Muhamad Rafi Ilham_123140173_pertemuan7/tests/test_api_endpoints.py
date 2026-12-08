def test_get_categories(testapp):
    """Menguji endpoint GET seluruh kategori."""
    response = testapp.get('/api/v1/categories')

    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_get_products(testapp):
    """Menguji endpoint GET seluruh produk."""
    response = testapp.get('/api/v1/products')

    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_invalid_category_name(testapp):
    """Menguji validasi nama kategori terlalu pendek."""
    payload = {
        'name': 'A',
        'description': 'Nama kategori tidak valid'
    }

    response = testapp.post_json(
        '/api/v1/categories',
        payload,
        status=400
    )

    assert response.status_code == 400
    assert 'name' in response.json['errors']