from simple_salesforce.api import Salesforce
import pandas as pd
from salesforce.sf_connection import get_sf_connection


sf = get_sf_connection()

cases = pd.read_csv("data/cases.csv").head(5)
cases = pd.read_csv("data/cases.csv").head(5)

records = [
    {
        "Name": row.case_id,
        "case_id__c": row.case_id,
        "client_last__c": row.client_last,
        "client_first__c": row.client_first,
        "matter_type__c": row.matter_type,
        "status__c": row.status,
    }
    for row in cases.itertuples()
]

results = sf.bulk.case__c.upsert(records, "case_id__c")

for record, result in zip(records, results):
    print(record["case_id__c"], result["success"], result["errors"])