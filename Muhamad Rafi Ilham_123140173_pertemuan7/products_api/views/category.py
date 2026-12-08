from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.category import CategoryService
from ..schemas.category import (
    CategorySchema,
    CategoryCreateSchema,
    CategoryUpdateSchema,
)


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    categories = CategoryService.get_all_categories(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    try:
        payload = request.json_body
        data = CategoryCreateSchema().load(payload)
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON']}})
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    existing = CategoryService.get_category_by_name(
        request.dbsession, data['name']
    )

    if existing:
        raise HTTPBadRequest(json={
            'errors': {'name': ['Category name already exists']}
        })

    category = CategoryService.create_category(request.dbsession, data)
    request.response.status = 201

    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    category_id = int(request.matchdict['id'])

    category = CategoryService.get_category_by_id(
        request.dbsession, category_id
    )

    if category is None:
        raise HTTPNotFound()

    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    category_id = int(request.matchdict['id'])

    category = CategoryService.get_category_by_id(
        request.dbsession, category_id
    )

    if category is None:
        raise HTTPNotFound()

    try:
        payload = request.json_body
        data = CategoryUpdateSchema().load(payload)
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON']}})
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if 'name' in data and data['name'] != category.name:
        existing = CategoryService.get_category_by_name(
            request.dbsession, data['name']
        )

        if existing:
            raise HTTPBadRequest(json={
                'errors': {'name': ['Category name already exists']}
            })

    category = CategoryService.update_category(
        request.dbsession, category, data
    )

    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    category_id = int(request.matchdict['id'])

    category = CategoryService.get_category_by_id(
        request.dbsession, category_id
    )

    if category is None:
        raise HTTPNotFound()

    if CategoryService.has_products(request.dbsession, category_id):
        raise HTTPBadRequest(json={
            'errors': {
                'category': ['Cannot delete category with existing products']
            }
        })

    CategoryService.delete_category(request.dbsession, category)

    return HTTPNoContent()