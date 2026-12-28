# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

from datetime import datetime

from dateutil.relativedelta import relativedelta

from utils.transformers import date_to_month_year

def generate_ipca_range(start_date:str, end_date:str) -> str:
    """"""
    
    ipca_pattern:int = int(start_date.replace("/", ""))
    ed_ipca_pattern:int = int(end_date.replace("/", ""))
    
    date_colector:str = str(ipca_pattern)
    
    manip_start_date:datetime = datetime.strptime(("01/" + date_to_month_year(start_date)), "%d/%m/%Y")
    manip_end_date:datetime = datetime.strptime(("01/" + date_to_month_year(end_date)), "%d/%m/%Y")
    delta = relativedelta(manip_end_date, manip_start_date)
    
    for y in range(0, delta.years * 12):
        if str(ipca_pattern)[-2::] == "12":
            ipca_pattern += 100
            ipca_pattern -= 12
        
        ipca_pattern += 1
        date_colector = f"{date_colector}|{ipca_pattern}"
    date_colector = f"{date_colector}|{ed_ipca_pattern}"
    
    return date_colector