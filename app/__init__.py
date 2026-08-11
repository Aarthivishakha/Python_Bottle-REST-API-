"""Bottle application factory."""
from __future__ import with_statement

from bottle import Bottle, HTTPError, response

from app.api.routes import register_routes
from app.repositories.item_store import ItemStore
from app.services.item_service import ItemService


def create_app(store=None):
    application = Bottle()
    service = ItemService(store or ItemStore())
    register_routes(application, service)

    @application.error(400)
    @application.error(404)
    @application.error(405)
    @application.error(500)
    def json_error(error):
        response.content_type = "application/json"
        message = error.body if isinstance(error, HTTPError) else str(error)
        return {"error": {"status": error.status_code, "message": message}}

    return application
