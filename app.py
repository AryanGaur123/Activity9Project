from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'
MOCK_LISTINGS = [
    {
        'id': 1,
        'title': 'Cozy Downtown Apartment',
        'price': 120,
        'location': 'Downtown',
        'image': 'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=400',
        'description': 'Beautiful apartment in the heart of downtown with modern amenities.',
        'host': 'John Doe',
        'rating': 4.8,
        'reviews': 124
    },
    {
        'id': 2,
        'title': 'Beachfront Villa',
        'price': 300,
        'location': 'Beach District',
        'image': 'https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=400',
        'description': 'Luxurious villa with stunning ocean views and private beach access.',
        'host': 'Sarah Smith',
        'rating': 4.9,
        'reviews': 89
    },
    {
        'id': 3,
        'title': 'Mountain Cabin Retreat',
        'price': 180,
        'location': 'Mountain View',
        'image': 'https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=400',
        'description': 'Peaceful cabin surrounded by nature, perfect for a quiet getaway.',
        'host': 'Mike Johnson',
        'rating': 4.7,
        'reviews': 156
    },
    {
        'id': 4,
        'title': 'Modern City Loft',
        'price': 200,
        'location': 'City Center',
        'image': 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=400',
        'description': 'Stylish loft with panoramic city views and contemporary design.',
        'host': 'Emma Wilson',
        'rating': 4.6,
        'reviews': 203
    }
]

@app.route('/')
def home():
    featured_listings = MOCK_LISTINGS[:3]
    return render_template('home.html', featured_listings=featured_listings)

@app.route('/listings')
def listings():
    return render_template('listings.html', listings=MOCK_LISTINGS)

@app.route('/listing/<int:listing_id>')
def listing_detail(listing_id):
    listing = next((l for l in MOCK_LISTINGS if l['id'] == listing_id), None)
    if not listing:
        flash('Listing not found', 'error')
        return redirect(url_for('listings'))
    return render_template('listing_detail.html', listing=listing)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username and password:
            session['user'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Please enter both username and password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out', 'info')
    return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        flash('Please log in to access your dashboard', 'error')
        return redirect(url_for('login'))
    
    user_listings = [listing for listing in MOCK_LISTINGS if listing['host'] == 'John Doe']
    return render_template('dashboard.html', user=session['user'], listings=user_listings)

if __name__ == '__main__':
    app.run(debug=True)
