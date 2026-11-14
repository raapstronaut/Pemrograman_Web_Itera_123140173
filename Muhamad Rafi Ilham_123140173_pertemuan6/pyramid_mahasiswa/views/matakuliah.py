from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
)
from ..models import Matakuliah


def validasi_data(data):
    """Validasi data matakuliah"""
    required_fields = ['kode_mk', 'nama_mk', 'sks', 'semester']

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == '':
            return f'Field {field} wajib diisi!'

    for field in ['kode_mk', 'nama_mk']:
        if not isinstance(data[field], str) or not data[field].strip():
            return f'Field {field} harus berupa teks!'

    for field in ['sks', 'semester']:
        if type(data[field]) is not int or data[field] <= 0:
            return f'Field {field} harus berupa integer positif!'

    return None


# 1. READ ALL: Menampilkan daftar seluruh matakuliah
@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """View untuk mengambil semua data matakuliah"""
    dbsession = request.dbsession
    matakuliahs = dbsession.query(Matakuliah).order_by(
        Matakuliah.id.asc()
    ).all()
    return {'matakuliahs': [m.to_dict() for m in matakuliahs]}


# 2. READ ONE: Menampilkan detail matakuliah berdasarkan ID
@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """View untuk melihat detail satu matakuliah"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    return {'matakuliah': matakuliah.to_dict()}


# 3. CREATE: Menambahkan data matakuliah baru
@view_config(
    route_name='matakuliah_add', request_method='POST', renderer='json'
)
def matakuliah_add(request):
    """View untuk menambahkan matakuliah baru"""
    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(json_body={'error': 'Format JSON tidak valid'})

    if not isinstance(json_data, dict):
        return HTTPBadRequest(json_body={'error': 'Format data tidak valid'})

    # Validasi data matakuliah
    error = validasi_data(json_data)
    if error:
        return HTTPBadRequest(json_body={'error': error})

    dbsession = request.dbsession

    # Validasi kode matakuliah agar tidak duplikat
    if dbsession.query(Matakuliah).filter_by(
        kode_mk=json_data['kode_mk']
    ).first():
        return HTTPBadRequest(json_body={
            'error': 'Kode matakuliah sudah digunakan!'
        })

    matakuliah = Matakuliah(
        kode_mk=json_data['kode_mk'],
        nama_mk=json_data['nama_mk'],
        sks=json_data['sks'],
        semester=json_data['semester']
    )

    dbsession.add(matakuliah)
    dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# 4. UPDATE: Mengubah data matakuliah yang sudah ada
@view_config(
    route_name='matakuliah_update', request_method='PUT', renderer='json'
)
def matakuliah_update(request):
    """View untuk mengupdate data matakuliah berdasarkan ID"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(json_body={'error': 'Format JSON tidak valid'})

    if not isinstance(json_data, dict):
        return HTTPBadRequest(json_body={'error': 'Format data tidak valid'})

    # Menggabungkan data lama dengan data baru
    data = matakuliah.to_dict()
    data.update(json_data)

    # Validasi data sebelum melakukan perubahan
    error = validasi_data(data)
    if error:
        return HTTPBadRequest(json_body={'error': error})

    # Validasi kode matakuliah agar tidak duplikat
    if data['kode_mk'] != matakuliah.kode_mk:
        if dbsession.query(Matakuliah).filter_by(
            kode_mk=data['kode_mk']
        ).first():
            return HTTPBadRequest(json_body={
                'error': 'Kode matakuliah sudah digunakan!'
            })

    matakuliah.kode_mk = data['kode_mk']
    matakuliah.nama_mk = data['nama_mk']
    matakuliah.sks = data['sks']
    matakuliah.semester = data['semester']

    dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# 5. DELETE: Menghapus data matakuliah
@view_config(
    route_name='matakuliah_delete', request_method='DELETE', renderer='json'
)
def matakuliah_delete(request):
    """View untuk menghapus matakuliah berdasarkan ID"""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    dbsession.delete(matakuliah)

    return {
        'success': True,
        'message': f'Matakuliah dengan ID {matakuliah_id} berhasil dihapus'
    }