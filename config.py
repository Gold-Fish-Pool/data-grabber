import os
from dotenv import load_dotenv

load_dotenv()

LANDSCAPES = {
    "dev": "https://sapit-services-dev-stork-infrastructure-monitoring-app-5937a716.cfapps.eu10-004.hana.ondemand.com/v2/Admin",
    "test": "https://sapit-services-test-penguin-infrastructure-monitoring-a31730fea.cfapps.eu10-004.hana.ondemand.com/v2/Admin",
    "prod": "https://sapit-services-prod-emu-infrastructure-monitoring-app-approuter.cfapps.eu10-004.hana.ondemand.com/v2/Admin",
}

ENTITIES = [
    "User",
    "RequestStatus",
    "RequestType",
    "ApproverStatus",
    "DefaultApprovers",
    "Approver",
    "Role",
    "System",
    "Request",
    "RequestActionLog",
    "SystemLog",
]

PAGE_SIZE = 1000


def get_base_url(landscape: str) -> str:
    if landscape not in LANDSCAPES:
        raise ValueError(f"Unknown landscape '{landscape}'. Choose from: {list(LANDSCAPES)}")
    return LANDSCAPES[landscape]


def get_headers() -> dict:
    cookie = os.getenv("COOKIE")
    if not cookie:
        raise EnvironmentError("COOKIE not set in .env")
    return {"Cookie": cookie, "Accept": "application/json"}
