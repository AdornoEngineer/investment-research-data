# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

from datetime import datetime
from datetime import date
from dateutil.relativedelta import relativedelta

import re
from re import Match

from exception.handler import ExceptionHandler
from context.context_manager import context_collector
from exception.error_codes import ErrorCodes

def validate_full_date_format(input_date:str) -> Match:
    
    return re.fullmatch(r"[0-9]{2}[/\\|-][0-9]{2}[/\\|-][0-9]{4}", str(input_date))

def validate_month_date_format(input_date:str) -> Match:

    return re.fullmatch(r"[0-9]{2}[/\\|-][0-9]{4}", str(input_date))

def date_to_standard(input_date:str) -> str:
    
    result:str = re.sub(r"[\\|\-]", "/", input_date)
    
    return result

def validate_date_existence(input_date:str) -> bool:

    try:
        datetime.strptime(input_date, "%d/%m/%Y")
        return True
    except ValueError:
        return False
    
def validate_future_date(input_date:str) -> bool:
    
    target_date:datetime = datetime.strptime(datetime.now().strftime("%d/%m/%Y"), "%d/%m/%Y")
    input_date_cleared:datetime = datetime.strptime(input_date, "%d/%m/%Y")
    
    if input_date_cleared > target_date:
        return True
    return False       
    
def validate_date_greater_than(start_date:str, end_date:str) -> bool:
    
    f_start_date = datetime.strptime(start_date, "%d/%m/%Y")
    f_end_date = datetime.strptime(end_date, "%d/%m/%Y")
    
    return f_start_date > f_end_date

def validate_max_range(start_date:str, end_date:str, max_y:int = 10, max_m:int = 0, max_d: int = 0) -> bool:
    
    f_start_date = datetime.strptime(start_date, "%d/%m/%Y").date()
    f_end_date = datetime.strptime(end_date, "%d/%m/%Y").date()
    
    delta = relativedelta(f_end_date, f_start_date)
    
    if delta.years > max_y:
        return True
    elif delta.years == max_y and delta.months > max_m:
        return True
    elif delta.years == max_y and delta.months == max_m and delta.days > max_d:
        return True

    return False

def redefine_date_last_y(input_date:str) -> str:
    
    LAST_YEAR:str = str(date.today().year - 1)
    return input_date if input_date is not None else f"01/01/{LAST_YEAR}"

def full_date_map(start_date:str, end_date:str) -> list:
    """
    
    """
    inputs = ["start_date", "end_date"]
    handler:ExceptionHandler = context_collector.get()
    flag:bool = False
    fd_date_flag:bool = False
    input_dates:list = [start_date, end_date]
    
    for pos, input_date in enumerate(input_dates):
        
        if not isinstance(input_date, str):
            handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
            flag = True
            continue

        input_date = input_date.replace(" ", "")
        
        result: Match | None = validate_full_date_format(input_date)
        if result is None:
            
            handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
            flag = True
            continue

        input_date = date_to_standard(input_date)
        input_dates[pos] = input_date
        
        result: bool = validate_date_existence(input_date)
        if not result:
            handler.set_error(ErrorCodes.NONEXISTENT_DATE, inputs[pos])
            flag = True
            continue
        
        if not flag:
            result:bool = validate_future_date(input_date)
            if result:
                handler.set_error(ErrorCodes.FUTURE_DATE, inputs[pos])
                fd_date_flag = True

    if not flag:
        result:bool = validate_date_greater_than(*input_dates)
        
        if result:
            handler.set_error(ErrorCodes.DATE_GRTN)
            flag = True
            
    if not flag:
        result:bool = validate_max_range(input_dates[0], input_dates[1])
        
        if result:
            handler.set_error(ErrorCodes.MAX_DATE)
            flag = True
            
    if not flag and not fd_date_flag:
        return input_dates
    
    return []

def month_year_date_map(start_date:str, end_date:str) -> list:
    
    inputs = ["start_date", "end_date"]
    handler:ExceptionHandler = context_collector.get()
    flag:bool = False
    fd_date_flag:bool = False
    input_dates:list = [start_date, end_date]
    
    for pos, input_date in enumerate(input_dates):
        
        if not isinstance(input_date, str):
            handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
            flag = True
            continue
        
        input_date = input_date.replace(" ", "")
        
        result: Match | None = validate_month_date_format(input_date)
        if result is None:
            
            handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
            flag = True
            continue
        
        input_date = date_to_standard(input_date)
        input_dates[pos] = input_date
        
        print(input_dates)