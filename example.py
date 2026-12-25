import os
from logiover import RapidApiClient

# pip install --upgrade logiover
api = RapidApiClient(api_key=os.environ["RAPIDAPI_KEY"])

if __name__ == "__main__":
    fi = api.finland_company_prh("0112038-9")
    cz = api.czech_company_ares("00177041")
    print("Finland PRH:", fi.get("legal_name"), fi.get("eu_vat_number"))
    print("Czech ARES:", cz.get("legal_name"), cz.get("dic_vat_id"))
