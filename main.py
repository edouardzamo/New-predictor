from fastapi import FastAPI, Request, Form
import joblib
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from data_module import data_dir
# from sklearn.preprocessing import  StandardScaler
import uvicorn
from data_module import data
import warnings
warnings.filterwarnings("ignore")

# scaler = StandardScaler()/
with open(data_dir, "rb") as f:
    model = joblib.load(f)

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/hello", response_class=HTMLResponse)
async def get_home(request : Request):
    return templates.TemplateResponse("index.html", {"request" : request})
@app.post("/home", response_class=HTMLResponse)
async def home(
        request : Request,
        age : int = Form(...),
        gender : str = Form(...),
        country : str = Form(...),
        income : float = Form(...)
):
    print("form receive")
    print(age, gender, country, income)
    try:

        dataset = {
            "Male" : 0,
            "Female" : 1
        }
        list_gender = dataset[gender]
        second_dataset = {
            "Canada" : 0,
            "Germany" : 1,
            "USA" : 2,
            "France" : 3,
            "UK" : 4
        }
        list_country = second_dataset[country]

        scaling = [[age, list_gender, list_country, income]]
        prediction = model.predict(scaling[0])[0]

        prediction_label = "Buy" if prediction == 1 else "Not approved"

    except ValueError as e:
        return templates.TemplateResponse("index.htmL", {
            "request" : request,
            "Value Error" : e
        })
    return templates.TemplateResponse("index.html", {
        "request": request,
        "value": prediction_label
    })

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port = 5000)