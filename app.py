from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_pet_adoption_secret_key' # Change this to a strong, random key

# In-memory list to store pets
# In a real app, this would be a database
pets_data = [
    {
        "id": 1,
        "name": "Buddy",
        "species": "Dog",
        "breed": "Golden Retriever",
        "age": 2,
        "gender": "Male",
        "description": "A very friendly and energetic dog, loves to play fetch. Great with kids and other pets.",
        "image": "dog1.jpg",
        "status": "Available" # Available, Adopted, Pending
    },
    {
        "id": 2,
        "name": "Whiskers",
        "species": "Cat",
        "breed": "Siamese",
        "age": 1,
        "gender": "Female",
        "description": "A quiet and affectionate cat, loves to cuddle. Prefers a calm environment.",
        "image": "cat1.jpg",
        "status": "Available"
    },
    {
        "id": 3,
        "name": "Rocky",
        "species": "Dog",
        "breed": "Bulldog",
        "age": 4,
        "gender": "Male",
        "description": "A charming and gentle giant. Loves naps and short walks. Needs a loving home.",
        "image": "dog2.jpg",
        "status": "Available"
    },
    {
        "id": 4,
        "name": "Shadow",
        "species": "Cat",
        "breed": "Maine Coon",
        "age": 3,
        "gender": "Male",
        "description": "A large and playful cat with a majestic mane. Enjoys exploring and chasing toys.",
        "image": "cat2.jpg",
        "status": "Available"
    }
]

# Simple counter for new pet IDs (not strictly needed for a fixed list, but good practice)
next_pet_id = len(pets_data) + 1 if pets_data else 1

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/pets')
def pet_list():
    status_filter = request.args.get('status', 'All').strip().title() # Default to 'All'
    
    filtered_pets = []
    if status_filter == 'All':
        filtered_pets = pets_data
    else:
        filtered_pets = [p for p in pets_data if p['status'] == status_filter]
    
    # Sort pets by status (Available first), then by name
    sorted_pets = sorted(filtered_pets, key=lambda x: (x['status'] != 'Available', x['name']))

    return render_template('pet_list.html', 
                           pets=sorted_pets, 
                           adoption_statuses=["All", "Available", "Adopted", "Pending"],
                           selected_status=status_filter)

@app.route('/pet/<int:pet_id>', methods=['GET', 'POST'])
def pet_detail(pet_id):
    pet = next((p for p in pets_data if p['id'] == pet_id), None)
    if not pet:
        flash('Pet not found!', 'danger')
        return redirect(url_for('pet_list'))

    if request.method == 'POST':
        # This is a dummy adoption form handling
        adopter_name = request.form.get('adopter_name').strip()
        adopter_email = request.form.get('adopter_email').strip()

        if not adopter_name or not adopter_email:
            flash("Please provide your name and email to apply.", 'danger')
            return render_template('pet_detail.html', pet=pet)
        
        if pet['status'] != 'Available':
            flash(f"{pet['name']} is no longer available for adoption.", 'warning')
            return render_template('pet_detail.html', pet=pet)

        # In a real app:
        # - Store adoption application in a database
        # - Send confirmation emails
        # - Change pet status to 'Pending' or 'Adopted'
        pet['status'] = 'Pending' # Update status for demonstration

        flash(f"Thank you, {adopter_name}! Your application for {pet['name']} has been submitted.", 'success')
        # Redirect to a success page with query param for adopted pet's name
        return redirect(url_for('adoption_success', pet_name=pet['name']))

    return render_template('pet_detail.html', pet=pet)

@app.route('/adoption_success')
def adoption_success():
    pet_name = request.args.get('pet_name', 'a pet')
    return render_template('adoption_success.html', pet_name=pet_name)

if __name__ == '__main__':
    app.run(debug=True, port=5013) # Using port 5013 for this project