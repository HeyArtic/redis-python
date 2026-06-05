from flask import Flask
from src.models.redis.settings.redis_connection import redis_connection
from src.models.sqlite.settings.connection_handler import connection_handler

connection_handler.connect()
redis_connection.connect()

app = Flask(__name__)

from src.main.routes.products_routes import products_routes
app.register_blueprint(products_routes)