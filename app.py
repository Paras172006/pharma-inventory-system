import os
from flask import Flask, render_template, url_for, flash, redirect, request, abort
from flask_login import LoginManager, login_user, current_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Drug
from forms import RegistrationForm, LoginForm, DrugForm

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET')
basedir = os.path.abspath(os.path.dirname(__name__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'inventory.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Initialize database tables
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = generate_password_hash(form.password.data)
        user = User(username=form.username.data, password_hash=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created! You are now able to log in', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=False)
            next_page = request.args.get('next')
            flash('Login successful!', 'success')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Login Unsuccessful. Please check username and password', 'danger')
    return render_template('login.html', title='Login', form=form)

@app.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    drugs = Drug.query.order_by(Drug.date_added.desc()).all()
    return render_template('dashboard.html', title='Inventory Dashboard', drugs=drugs)

@app.route('/drug/new', methods=['GET', 'POST'])
@login_required
def new_drug():
    form = DrugForm()
    if form.validate_on_submit():
        drug = Drug(name=form.name.data, 
                    description=form.description.data, 
                    quantity=form.quantity.data, 
                    expiration_date=form.expiration_date.data)
        db.session.add(drug)
        db.session.commit()
        flash('Drug has been added to the inventory!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('drug_form.html', title='Add New Drug', form=form, legend='Add New Drug')

@app.route('/drug/<int:drug_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_drug(drug_id):
    drug = Drug.query.get_or_404(drug_id)
    form = DrugForm()
    if form.validate_on_submit():
        drug.name = form.name.data
        drug.description = form.description.data
        drug.quantity = form.quantity.data
        drug.expiration_date = form.expiration_date.data
        db.session.commit()
        flash('Drug details have been updated!', 'success')
        return redirect(url_for('dashboard'))
    elif request.method == 'GET':
        form.name.data = drug.name
        form.description.data = drug.description
        form.quantity.data = drug.quantity
        form.expiration_date.data = drug.expiration_date
    return render_template('drug_form.html', title='Edit Drug', form=form, legend='Edit Drug')

@app.route('/drug/<int:drug_id>/delete', methods=['POST'])
@login_required
def delete_drug(drug_id):
    drug = Drug.query.get_or_404(drug_id)
    db.session.delete(drug)
    db.session.commit()
    flash('Drug has been deleted!', 'success')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
