from datetime import date

from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    pushups = Exercise(name="Push-ups", category="chest", equipment_needed=False)
    pullups = Exercise(name="Pull-ups", category="back", equipment_needed=False)
    curl = Exercise(name="African curl", category="arms", equipment_needed=True)
    bench = Exercise(name="Bench press", category="chest", equipment_needed=True)
    db.session.add_all([pushups, pullups, curl, bench])

    upper = Workout(date=date(2026, 12, 10), duration_minutes=45, notes="Upper body day")
    arms = Workout(date=date(2026, 12, 12), duration_minutes=30, notes="Arms with dumbbells")
    chest = Workout(date=date(2026, 12, 14), duration_minutes=40, notes="Chest and back")
    db.session.add_all([upper, arms, chest])
    db.session.commit()

    db.session.add_all([
        WorkoutExercise(workout_id=upper.id, exercise_id=pushups.id, sets=3, reps=15),
        WorkoutExercise(workout_id=upper.id, exercise_id=pullups.id, sets=3, reps=8),
        WorkoutExercise(workout_id=arms.id, exercise_id=curl.id, sets=4, reps=12),
        WorkoutExercise(workout_id=arms.id, exercise_id=pushups.id, sets=2, duration_seconds=60),
        WorkoutExercise(workout_id=chest.id, exercise_id=bench.id, sets=4, reps=10),
        WorkoutExercise(workout_id=chest.id, exercise_id=pullups.id, sets=3, reps=6),
    ])
    db.session.commit()

    print("Seeded exercises, workouts, and workout exercises.")