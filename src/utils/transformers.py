# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

import re
from datetime import date

def redefine_date_last_y(input_date:None) -> str:
    
    LAST_YEAR:str = str(date.today().year - 1)
    return input_date if input_date is not None else f"01/01/{LAST_YEAR}"

def date_to_standard(input_date:str) -> str:
    """
    """
    
    result:str = re.sub(r"[\\|\-]", "/", input_date)
    return result

def date_to_year_month(input_date:str):
    """
    """
    
    altered_date:str = f"{input_date[3::]}/{input_date[0:2:]}"
    return altered_date

def date_to_month_year(input_date:str):
    altered_date:str = f"{input_date[-2:]}/{input_date[:4:]}"
    return altered_date