from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy import select, update, delete
from database import engine, loans
import io
import csv

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="supersecretkey")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

# ---------------- LOGIN PAGE ----------------
@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

# ---------------- LOGIN PROCESS ----------------
@app.post("/login")
async def login(request: Request,
                username: str = Form(...),
                password: str = Form(...)):

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        request.session["user"] = username
        return RedirectResponse("/dashboard", status_code=303)

    return templates.TemplateResponse("login.html",
        {"request": request, "error": "Invalid Credentials"})

# ---------------- LOGOUT ----------------
@app.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)

# ---------------- DASHBOARD ----------------
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):

    if "user" not in request.session:
        return RedirectResponse("/", status_code=303)

    with engine.connect() as conn:
        result = conn.execute(select(loans)).fetchall()

    risk_counts = {"Low": 0, "Medium": 0, "High": 0}
    for r in result:
        if r.risk in risk_counts:
            risk_counts[r.risk] += 1

    risk_data = [
        {"risk": "Low", "count": risk_counts["Low"]},
        {"risk": "Medium", "count": risk_counts["Medium"]},
        {"risk": "High", "count": risk_counts["High"]}
    ]

    monthly_data = [
        {"month": "Jan", "count": 2},
        {"month": "Feb", "count": 4},
        {"month": "Mar", "count": 3},
        {"month": "Apr", "count": 5},
        {"month": "May", "count": 6}
    ]

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "loans": result,
        "risk_data": risk_data,
        "monthly_data": monthly_data
    })

# ---------------- ADD LOAN ----------------
@app.post("/add-loan")
async def add_loan(
    income: float = Form(...),
    credit_score: float = Form(...),
    loan_amount: float = Form(...),
    dti: float = Form(...)
):

    probability = (loan_amount / income) + (dti / 100)

    if probability < 0.5:
        risk = "Low"
    elif probability < 1:
        risk = "Medium"
    else:
        risk = "High"

    with engine.connect() as conn:
        conn.execute(loans.insert().values(
            income=income,
            credit_score=credit_score,
            loan_amount=loan_amount,
            dti=dti,
            risk=risk,
            probability=round(probability, 2),
            status="Pending"
        ))
        conn.commit()

    return RedirectResponse("/dashboard", status_code=303)

# ---------------- UPDATE STATUS ----------------
@app.get("/update_status/{loan_id}/{action}")
async def update_status(loan_id: int, action: str):

    with engine.connect() as conn:
        conn.execute(
            update(loans)
            .where(loans.c.id == loan_id)
            .values(status=action)
        )
        conn.commit()

    return RedirectResponse("/dashboard", status_code=303)

# ---------------- DELETE ----------------
@app.get("/delete/{loan_id}")
async def delete_loan(loan_id: int):

    with engine.connect() as conn:
        conn.execute(delete(loans).where(loans.c.id == loan_id))
        conn.commit()

    return RedirectResponse("/dashboard", status_code=303)

# ---------------- EXPORT CSV ----------------
@app.get("/export")
async def export_csv():

    with engine.connect() as conn:
        result = conn.execute(select(loans)).fetchall()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Income", "Credit Score", "Loan Amount", "DTI", "Risk", "Probability", "Status"])

    for row in result:
        writer.writerow(row)

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=loan_data.csv"}
    )
