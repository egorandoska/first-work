from actix_web import web
from handlers import index, login, register, logout, dashboard, create_app, edit_app, delete_app

def setup_routes(app):
    app.add_routes([
        web.get('/', index),
        web.get('/login', login),
        web.post('/login', login),
        web.get('/register', register),
        web.post('/register', register),
        web.get('/logout', logout),
        web.get('/dashboard', dashboard),
        web.get('/create_app', create_app),
        web.post('/create_app', create_app),
        web.get('/edit_app/{app_id}', edit_app),
        web.post('/edit_app/{app_id}', edit_app),
        web.get('/delete_app/{app_id}', delete_app),
    ])
