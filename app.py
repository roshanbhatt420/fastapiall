from fastapi  import FastAPI

app= FastAPI()

@app.get("/")
def hello():
    return {"hello":"hello message"}

@app.get("/about")
def about():
    return {"message":"Learning is great "}