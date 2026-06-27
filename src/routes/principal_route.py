from fastapi import APIRouter, Request 

from src.template_engine import templates

route = APIRouter()

@route.get('/')
def principal(req: Request):
    return templates.TemplateResponse(req, 'principal_page.html')