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

@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    data = WorkoutSchema(many=True, exclude=("workout_exercises",)).dump(workouts)
    return make_response(data, 200)


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response({"error": "Workout not found"}, 404)
    return make_response(WorkoutSchema().dump(workout), 200)


@app.route("/workouts", methods=["POST"])
def create_workout():
    try:
        clean = WorkoutSchema().load(request.get_json() or {})
    except ValidationError as e:
        return make_response({"errors": e.messages}, 422)

    try:
        workout = Workout(**clean)
        db.session.add(workout)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return make_response({"errors": [str(e)]}, 422)

    return make_response(WorkoutSchema().dump(workout), 201)


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response({"error": "Workout not found"}, 404)
    db.session.delete(workout)
    db.session.commit()
    return make_response("", 204)


@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"],
)
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)
    if not workout or not exercise:
        return make_response({"error": "Workout or exercise not found"}, 404)

    try:
        clean = WorkoutExerciseSchema().load(request.get_json() or {})
    except ValidationError as e:
        return make_response({"errors": e.messages}, 422)

    try:
        link = WorkoutExercise(workout_id=workout_id, exercise_id=exercise_id, **clean)
        db.session.add(link)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return make_response({"errors": [str(e)]}, 422)

    return make_response(WorkoutExerciseSchema().dump(link), 201)

if __name__ == "__main__":
    app.run(port=5555, debug=True)