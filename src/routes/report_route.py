from fastapi import APIRouter, Request, Cookie 
from fastapi.responses import RedirectResponse
from typing import Annotated

from src.template_engine import templates
from src.services.search_service import SearchService

route = APIRouter()


@route.get('/report')
def report(req: Request, current_location: Annotated[str | None, Cookie()] = None):
    
    if not current_location:
        return RedirectResponse(req.url_for('search'))
    
    local_image = SearchService.image(current_location)[0]
    
    cxt = dict(local_image=local_image)
    return templates.TemplateResponse(req, 'report/reportpage.html', cxt)