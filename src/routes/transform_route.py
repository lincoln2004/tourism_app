from fastapi import APIRouter, Request, Cookie
from fastapi.responses import RedirectResponse

from typing import Annotated

from src.template_engine import templates

from src.services.search_service import SearchService
from src.services.transform_service import TransformService
from src.services.location_service import LocationService
from src.services.description_service import describe_location

route = APIRouter()

@route.get('/search')
def search(req: Request):
    
    req.cookies.clear()
    
    return templates.TemplateResponse(req, 'search/searchpage.html')

@route.get('/description')
def describing(req: Request, search: str):
    
    req.cookies.clear()
    
    result = None
    
    if local := LocationService.clean_location(search):
        result = describe_location(local)
    
    if not result: return RedirectResponse(req.url_for('search'))
    
    temp = {
        "descricao": result,
        "nome": local
    }
    
    if not all(  list(temp.values()) ): RedirectResponse(req.url_for('search')) 
    
    cxt = dict(local=temp)
    
    res = templates.TemplateResponse(req, 'search/text_results.html', cxt)    
    res.set_cookie('current_location', temp.get('nome'), httponly=True, max_age=300)
    
    return res

@route.get('/stage2')
def spot_selection(req: Request, current_location: Annotated[str | None, Cookie()] = None):
    
    if not current_location:
        return RedirectResponse(req.url_for('search'))
    
    for _ in range(3):
        spots = LocationService.spots_radar(current_location)
        if spots: break 
        
    images = SearchService.image_bulk(spots)
    
    images = TransformService.parse_image_search(zip(spots,images))
    
    cxt = dict(images=images)
    return templates.TemplateResponse(req, 'search/spotpage.html', cxt)