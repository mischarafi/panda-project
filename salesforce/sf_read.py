from generator.generator_utils import Case
from salesforce.sf_connection import get_sf_connection


def get_sf_cases() -> list[Case]:
    sf = get_sf_connection()
    query = """ 
            SELECT 
                case_id__c,
                client_last__c,
                client_first__c,
                matter_type__c,
                status__c
            from case__c
        """
    records = sf.query_all(query)["records"]
    return [
        Case(
            record["case_id__c"],
            record["client_last__c"],
            record["client_first__c"],
            record["matter_type__c"],
            record["status__c"],
        )
        for record in records
    ]
