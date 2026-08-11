from bottle import run

from app import create_app


if __name__ == "__main__":
    run(app=create_app(), host="127.0.0.1", port=8080, debug=True, reloader=False)
