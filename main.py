from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"message": "Hello World!"}


@app.get("/about")
def about():
    return {
        "FastAPI": (
            "It is a modern, high-performance Python web framework for building APIs quickly and efficiently, "
            "with automatic data validation and built-in interactive documentation."
        )
    }
