from fastapi import FastAPI
from fastapi.params import Depends
from starlette.middleware.cors import CORSMiddleware

from role import role_router, role_service
app = FastAPI(dependencies=[Depends(role_service.check_user_role)])

origins = [
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(role_router.router)