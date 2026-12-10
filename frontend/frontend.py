from flask import Blueprint, render_template_string
from pathlib import Path


blueprint = Blueprint("frontend", __name__)


@blueprint.get("/")
def getMain():
    with open(Path(__name__).parent / "frontend/index.html") as file:
        return render_template_string(file.read())
