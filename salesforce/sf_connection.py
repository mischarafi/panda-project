import os
from dotenv import load_dotenv
from simple_salesforce.api import Salesforce

load_dotenv()


def get_sf_connection() -> Salesforce: 
    return Salesforce(
        consumer_key=os.environ["SF_KEY"],
        consumer_secret=os.environ["SF_SECRET"],
        domain=os.environ["SF_DOMAIN"],
    )
