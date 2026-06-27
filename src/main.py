from fastapi import FastAPI 
from fastapi.staticfiles import StaticFiles

import os 

from src.routes.principal_route import route as principal_router
from src.routes.transform_route import route as transform_router
from src.routes.report_route import route as report_router

app = FastAPI() 

app.mount("/static", StaticFiles(directory= os.path.join( os.path.dirname(os.path.abspath(__file__)),  'static') ), name="static")

app.include_router(principal_router)
app.include_router(transform_router)
app.include_router(report_router)