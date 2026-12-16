# Workout Tracker API

## Description

A Flask REST API backend for a workout tracking app used by personal trainers.
It tracks workouts and exercises, and lets a trainer add the same exercise to
many workouts with its own sets, reps, or duration. The project uses Flask,
Flask-SQLAlchemy, Flask-Migrate, and Marshmallow. Data is checked by table
constraints, model validations, and schema validations.

## Installation

1. Clone the repo and enter the folder:

   ```bash
   git clone <your-repo-url>
   cd workout-app
   ```

2. Install dependencies and activate the environment:

   ```bash
   pipenv install
   pipenv shell
   ```

3. Create the database:

   ```bash
   cd server
   export FLASK_APP=app.py
   flask db upgrade head
   ```

4. Seed the database with example data:

   ```bash
   python seed.py
   ```

## Running the App

From the `server` folder:

```bash
flask run -p 5555
```

or

```bash
python app.py
```

The API runs at http://localhost:5555.

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Show one workout with its exercises, reps, sets, and duration |
| POST | `/workouts` | Create a workout (`date`, `duration_minutes`, optional `notes`) |
| DELETE | `/workouts/<id>` | Delete a workout and its workout exercises |

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Show one exercise and the workouts it is in |
| POST | `/exercises` | Create an exercise (`name`, `category`, optional `equipment_needed`) |
| DELETE | `/exercises/<id>` | Delete an exercise and its workout exercises |

### Adding an exercise to a workout

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout with optional `reps`, `sets`, `duration_seconds` |

## Validations

- **Table constraints:** unique and required exercise names, duration above 0, reps and sets not negative
- **Model validations:** exercise name and category not empty, duration above 0, reps/sets/seconds not negative
- **Schema validations:** name and category length, duration at least 1, reps/sets/seconds at least 0

## Project Structure

```
server/
  app.py        # routes
  models.py     # Exercise, Workout, WorkoutExercise
  schemas.py    # Marshmallow schemas
  seed.py       # example data
  migrations/   # database migrations
Pipfile         # dependencies
```