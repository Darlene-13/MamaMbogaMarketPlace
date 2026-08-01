"""
Africa's Talking USSD callback. This is what lets a buyer without a
smartphone dial e.g. *384*7# and browse nearby vendors + place an order
entirely over USSD. AT calls this endpoint on every menu interaction with
the accumulated `text` of everything the user has typed so far, separated
by '*'.

This is a minimal, illustrative menu (view nearby vendors -> view their
top products -> confirm a simple order for product #1), with enough structure
to extend into a full ordering flow once product/vendor data is real.
"""
from fastapi import APIRouter, Depends, Form
from fastapi.responses import PlainTextResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.product import Product
from app.models.vendor import Vendor

router = APIRouter(prefix="/ussd", tags=["ussd"])

# In production, look up the buyer's approximate location from their phone
# number / a stored profile. For this starter we default to a fixed point
# (central Nairobi) so the menu has something real to show.
DEFAULT_LAT, DEFAULT_LNG = -1.2833, 36.8167


@router.post("", response_class=PlainTextResponse)
async def ussd_callback(
    sessionId: str = Form(...),  # noqa: N803 (AT's field names are camelCase)
    phoneNumber: str = Form(...),  # noqa: N803
    text: str = Form(default=""),
    db: AsyncSession = Depends(get_db),
):
    steps = text.split("*") if text else []

    # Step 0: root menu
    if text == "":
        return (
            "CON Karibu Sokoni\n"
            "1. Angalia wachuuzi karibu\n"
            "2. Order zangu\n"
            "3. Uza kwenye Sokoni"
        )

    # Step 1: list nearby vendors
    if steps[0] == "1" and len(steps) == 1:
        result = await db.execute(select(Vendor).where(Vendor.is_open == True).limit(5))  # noqa: E712
        vendor_list = result.scalars().all()
        if not vendor_list:
            return "END Samahani, hakuna wachuuzi wazi kwa sasa."

        lines = [f"{i + 1}. {v.business_name}" for i, v in enumerate(vendor_list)]
        return "CON Chagua muuzaji:\n" + "\n".join(lines)

    # Step 2: chosen a vendor, show their products
    if steps[0] == "1" and len(steps) == 2:
        result = await db.execute(select(Vendor).where(Vendor.is_open == True).limit(5))  # noqa: E712
        vendor_list = result.scalars().all()
        try:
            vendor = vendor_list[int(steps[1]) - 1]
        except (ValueError, IndexError):
            return "END Chaguo batili."

        prod_result = await db.execute(
            select(Product).where(Product.vendor_id == vendor.id, Product.is_active == True).limit(5)  # noqa: E712
        )
        prods = prod_result.scalars().all()
        if not prods:
            return "END Muuzaji huyu bado hana bidhaa."

        lines = [f"{i + 1}. {p.name} - KES {p.price_per_unit}/{p.unit.value}" for i, p in enumerate(prods)]
        return "CON Bidhaa za " + vendor.business_name + ":\n" + "\n".join(lines)

    # Step 3: chosen a product -> confirm a 1-unit order (simplified)
    if steps[0] == "1" and len(steps) == 3:
        return (
            "CON Umechagua kununua 1 unit.\n"
            "Malipo: M-Pesa\n"
            "1. Thibitisha order\n"
            "2. Ghairi"
        )

    if steps[0] == "1" and len(steps) == 4:
        if steps[3] == "1":
            # TODO: actually create the Order row + trigger mpesa_service.stk_push(...)
            return "END Order yako imepokelewa! Utapigiwa simu kuthibitisha malipo ya M-Pesa."
        return "END Order imeghairiwa."

    if steps[0] == "2":
        return "END Huduma ya kuangalia order zako inakuja hivi karibuni."

    if steps[0] == "3":
        return "END Tafadhali pakua app ya Sokoni au tembelea tovuti yetu kujisajili kama muuzaji."

    return "END Chaguo batili."
