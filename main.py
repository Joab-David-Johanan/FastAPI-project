from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"message": "Hello World!"}


@app.get("/about")
def about():
    return {
        "FastAPI": "It is a web framework that helps build applications quickly using python"
    }
