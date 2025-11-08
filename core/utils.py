def generate_training_program(profile):
    if profile.goal == 'Bulking':
        return "Weight training: Chest + Triceps (4 sets x 10 reps)\nCardio: 10 min warm-up"
    elif profile.goal == 'Cutting':
        return "HIIT: 20 min + Core workout\nLight weights: Full body (3 sets x 15 reps)"
    else:
        return "Moderate cardio: 30 min walk\nBodyweight exercises: Push-ups, squats, planks"

def generate_nutrition_plan(profile):
    if profile.goal == 'Bulking':
        return "High protein + carbs: Chicken, rice, eggs, oats, peanut butter"
    elif profile.goal == 'Cutting':
        return "Low carb, high protein: Fish, broccoli, eggs, almonds"
    else:
        return "Balanced meals: Fruits, vegetables, lean meat, whole grains"
