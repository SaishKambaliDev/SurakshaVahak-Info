from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from risk_detector import analyze_all_events

app = FastAPI()

# Enable CORS so the frontend can talk to the backend
app.add_middleware(CORSMiddleware, allow_origins=["*"])

@app.get("/analyze")
def get_analysis():
    # Returns the calculated risk for all sample events
    return analyze_all_events()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)