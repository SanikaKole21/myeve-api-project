
from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/")
def hello():
	return {"message": "Patients management system API"}

@app.get("/about")
def about():
	return {"message": "This is a patients management system API"}

@app.get("/view")
def view():
	try:
		with open("myeve/patients.json", "r") as f:
			data = json.load(f)
		return {"patients": data}
	except Exception as e:
		return {"error": str(e)}
	
