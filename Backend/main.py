# from fastapi import FastAPI
# from database import Base ,engine 

# from routers.auth import router 
# import models.user
# import models.corpus
# import models.document
# import models.chunk
# import models.chat_session
# import models.chat_message 

# app = FastAPI()
# Base.metadata.create_all(bind=engine)
# app.include_router(router)












from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine

from routers.auth import router


app = FastAPI()

# -------------------------
# CORS CONFIGURATION
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -------------------------
# DB INIT
# -------------------------
Base.metadata.create_all(bind=engine)

# -------------------------
# ROUTES
# -------------------------
app.include_router(router)
