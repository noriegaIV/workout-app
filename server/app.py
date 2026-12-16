from flask import Flask, make_response, request
from flask_migrate import Migrate
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from models import db, Exercise, Workout, WorkoutExercise
from schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)
db.init_app(app)


@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    data = ExerciseSchema(many=True, exclude=("workouts",)).dump(exercises)
    return make_response(data, 200)


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response({"error": "Exercise not found"}, 404)
    return make_response(ExerciseSchema().dump(exercise), 200)


@app.route("/exercises", methods=["POST"])
def create_exercise():
    try:
        clean = ExerciseSchema().load(request.get_json() or {})
    except ValidationError as e:
        return make_response({"errors": e.messages}, 422)

    try:
        exercise = Exercise(**clean)
        db.session.add(exercise)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return make_response({"errors": [str(e)]}, 422)
    except IntegrityError:
        db.session.rollback()
        return make_response({"errors": ["Exercise name already exists"]}, 422)

    return make_response(ExerciseSchema(exclude=("workouts",)).dump(exercise), 201)


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response({"error": "Exercise not found"}, 404)
    db.session.delete(exercise)
    db.session.commit()
    return make_response("", 204)




if __name__ == "__main__":
    app.run(port=5555, debug=True)