import asyncio
from sqlalchemy import select
from app.db.session import SessionLocal
from app.modules.agency_models import Agency
from app.modules.destinations.models import Destination

async def seed():
    async with SessionLocal() as session:
        result = await session.execute(select(Agency).where(Agency.contact_email == "demo@traveldesk.local"))
        agency = result.scalar_one_or_none()
        if agency is None:
            agency = Agency(
                name="Demo Travel Agency", brand_name="Demo Tours",
                contact_email="demo@traveldesk.local", subscription_status="trial"
            )
            session.add(agency)
            await session.flush()
            session.add_all([
                Destination(agency_id=agency.id, name="Cox's Bazar", district="Cox's Bazar",
                            description="Sea beach tour package.", duration_days=3, base_price=8500),
                Destination(agency_id=agency.id, name="Sajek Valley", district="Rangamati",
                            description="Hill and cloud tour package.", duration_days=2, base_price=6500),
                Destination(agency_id=agency.id, name="Sylhet", district="Sylhet",
                            description="Tea garden and nature tour.", duration_days=2, base_price=5500),
            ])
        await session.commit()

if __name__ == "__main__":
    asyncio.run(seed())
