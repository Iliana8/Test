from flask import Flask, jsonify, request
import os
import datetime


def create_app():
    app = Flask(__name__)

    app.config["APP_NAME"] = os.getenv("APP_NAME", "Cloud Lab 3")
    app.config["ENV_NAME"] = os.getenv("ENV_NAME", "local")

    @app.route("/")
    def index():
        return f"Hello from {app.config['APP_NAME']} ({app.config['ENV_NAME']})!"

    @app.route("/health")
    def health():
        return jsonify(
            status="ok",
            time=datetime.datetime.utcnow().isoformat() + "Z"
        )

    @app.route("/api/hello", methods=["GET"])
    def api_hello():
        name = request.args.get("name", "world")
        return jsonify(message=f"Hello, {name} from the cloud!")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5001")))
