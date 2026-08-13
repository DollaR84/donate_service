from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Request, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from application import interactors

router = APIRouter(route_class=DishkaRoute)


@router.get(
    "/",
    response_class=HTMLResponse,
)
async def list_donations_page(
    request: Request,
    getter: FromDishka[interactors.GetDonations],
    templates: FromDishka[Jinja2Templates],
) -> HTMLResponse:
    donations = await getter()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"donations": donations},
    )


@router.get(
    "/health",
    description="Method for check health api backend",
    status_code=status.HTTP_200_OK,
)
async def health_check() -> JSONResponse:
    status_code = status.HTTP_200_OK
    response = {"status": "OK"}

    return JSONResponse(content=response, status_code=status_code)
