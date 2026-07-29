from apiflask import APIFlask

app = APIFlask(__name__, title='Task Manager API')

@app.get("/")
def hello_world():
    return 'Hello2!'
