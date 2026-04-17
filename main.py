from fastapi import FastAPI
import uvicorn
from mysite.api import bank, student, avocado, diabet, titanic

all_project = FastAPI()

all_project.include_router(bank.bank_router)
all_project.include_router(student.student_router)
all_project.include_router(avocado.avocado_router)
all_project.include_router(diabet.diabetes_router)
all_project.include_router(titanic.titanic_router)

if __name__ == '__main__':
    uvicorn.run(all_project, host='127.0.0.1', port=8000)