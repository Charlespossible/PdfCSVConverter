git clone https://github.com/yourusername/waec-processor.git
cd waec-processor
python -m venv .venv
source .venv/bin/activate    # on Windows: .\.venv\Scripts\activate
pip install -r requirements.txt

# Run the FastAPI server
uvicorn app.main:app --reload