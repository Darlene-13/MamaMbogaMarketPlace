from fastapi import APIRouter

from app.api.v1.endpoints import auth, group_orders, orders, products, ussd, vendors

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(vendors.router)
api_router.include_router(products.router)
api_router.include_router(orders.router)
api_router.include_router(group_orders.router)
api_router.include_router(ussd.router)
