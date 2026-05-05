from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from storage import save_url, get_original_url

app = FastAPI()

@app.post("/shorten")
def shorten(short_id: str, original_url: str):
    save_url(short_id, original_url)
    return {"message": "URL saved"}

@app.get("/{short_id}")
def redirect(short_id: str):
    url = get_original_url(short_id)

    if url:
        return{"orginal_url": url}
    return {"error": "Not found"}