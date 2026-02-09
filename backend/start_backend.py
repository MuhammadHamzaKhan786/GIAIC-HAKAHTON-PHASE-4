import sys
import os

# Add the app directory to the Python path so imports work correctly
sys.path.insert(0, '/app')

# Now run uvicorn directly on the main module
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)