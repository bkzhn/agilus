"""Application"""

from flask import Flask, jsonify

from api.container import Container
from api.routes.v1 import v1_api
from api.exceptions.base import NotFoundError as AgilusNotFoundError



def create_container():
    """Create DI container."""

    container = Container()

    return container

def create_app(container: Container):
    app = Flask(__name__)
    app.container = container
    app.config.from_object('api.config.Config')

    app.register_blueprint(v1_api)

    return app


container = create_container()
app = create_app(container)

@app.route('/')
def index():
    """Index page."""
    return 'Agilus'


@app.route('/healthcheck')
def healthcheck():
    """Healthcheck endpoint."""
    return 'OK'

@app.errorhandler(AgilusNotFoundError)
def handle_not_found_error(error: AgilusNotFoundError):
    response = jsonify({
        "message": "Resource Not Found",
        "status_code": error.status_code
    })
    return response, error.status_code

