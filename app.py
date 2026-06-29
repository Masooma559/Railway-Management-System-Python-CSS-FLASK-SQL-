from flask import Flask, render_template
from routes.auth_routes import auth
from routes.user_routes import user
from routes.admin_routes import admin
from routes.userdash_routes import userdash_routes
from routes.admindash_routes import admindash_routes 

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a secure key in production

# Register all blueprints
app.register_blueprint(auth)
app.register_blueprint(user)
app.register_blueprint(admin)
app.register_blueprint(userdash_routes)
app.register_blueprint(admindash_routes )
# Home page
@app.route('/')
def home():
    return render_template('home.html')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
