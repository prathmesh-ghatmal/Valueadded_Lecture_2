from fastapi import FastAPI


app = FastAPI()

@app.get("/health")
def health_check():
    
    return {

        "status":"I am fine"
    }
            
    