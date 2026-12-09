from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return{"message": "Hello World"}


@app.get("/about")
def about():
    return{"message": "My name is Santosh Bogati"}

@app.get("/student")
def student():
    return{"name": "Santosh Bogati",
           "faculty":"BIT",
           "address":"Swoyambhu",
           "LC":"LC00017004331",
           "Contact": 9860680723}