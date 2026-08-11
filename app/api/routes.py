"""Health and item REST routes."""
from bottle import abort, request, response

from app.schemas.item import validate_item
from app.services.item_service import ItemNotFound


def register_routes(application, service):
    def item_or_404(item_id):
        try:
            return service.get(item_id)
        except ItemNotFound as error:
            abort(404, str(error))

    @application.get("/health")
    def health():
        return {"status": "ok", "service": "bottle-rest-api", "python": "2.6"}

    @application.get("/api/v1/items")
    def list_items():
        return {"items": service.list_all()}

    @application.post("/api/v1/items")
    def create_item():
        try:
            payload = validate_item(request.json)
        except ValueError as error:
            abort(400, str(error))
        response.status = 201
        return service.create(payload)

    @application.get("/api/v1/items/<item_id:int>")
    def get_item(item_id):
        return item_or_404(item_id)

    @application.put("/api/v1/items/<item_id:int>")
    def update_item(item_id):
        try:
            payload = validate_item(request.json)
            return service.update(item_id, payload)
        except ValueError as error:
            abort(400, str(error))
        except ItemNotFound as error:
            abort(404, str(error))

    @application.delete("/api/v1/items/<item_id:int>")
    def delete_item(item_id):
        try:
            service.delete(item_id)
        except ItemNotFound as error:
            abort(404, str(error))
        response.status = 204
        return ""
