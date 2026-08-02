from apiflask import APIFlask
from models import db
from pydantic import BaseModel, Field, EmailStr

app = APIFlask(__name__, title='Task Manager API')

# Config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///task_manager_api.db"

# Connect DB
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=9)

@app.get("/")
def welcome():
    return 'Welcome to Task Manager API'

@app.post("/login")
@app.input(LoginRequest)
def login(json_data: LoginRequest):
    print(repr(json_data))
    return 'Hello2!'
