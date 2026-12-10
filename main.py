from flask import Flask

from prediction_model.model_flask import blueprint as prediction_blueprint
from puzzle_selection.puzzle_selection import blueprint as puzzles_blueprint
from frontend.frontend import blueprint as frontend_blueprint


def create_app():
    app = Flask(__name__)
    app.register_blueprint(prediction_blueprint)
    app.register_blueprint(puzzles_blueprint)
    app.register_blueprint(frontend_blueprint)
    return app


app = create_app()

if __name__ == "__main__":
    app.run()
