from fastapi import FastAPI

app = FastAPI(title="TalentHire API")

@app.get("/")
def root():
    return {"message": "TalentHire API is running"}
