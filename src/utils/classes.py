from datetime import datetime

from re import Match

from exception.handler import ExceptionHandler
from context.context_manager import context_collector
from exception.error_codes import ErrorCodes
from utils.transformers import date_to_standard
from utils.validators import validate_full_date_format, validate_month_date_format, validate_date_existence, validate_future_date, validate_date_greater_than, validate_max_range, validate_date_less_than_target

class DateMapping:
    """
    """
    
    _FULL_DATE_FORMAT:function = validate_full_date_format
    _MONTH_DATE_FORMAT:function = validate_month_date_format
    
    def __init__(self,) -> None:
        
        self.__date_format = None
        self.__bypass_max_range = False
        
        pass
    
    @property
    def date_format(self) -> function | None:
        return self.__date_format
    
    def TRUE_max_range_bypass(self) -> None:
        self.__bypass_max_range = True
        
    def FALSE_max_range_bypass(self) -> None:
        self.__bypass_max_range = False
          
    def to_full_date_format(self):
        self.__date_format = validate_full_date_format
        
    def to_month_date_format(self):
        self.__date_format = validate_month_date_format
    
    def date_mapping(self, start_date, end_date, dltt_date:datetime, mxr_y:int = 0, mxr_m:int = 0, mxr_d:int = 0) -> None:
        
        inputs = ["start_date", "end_date"]
        handler:ExceptionHandler = context_collector.get()
        flag:bool = False
        fd_date_flag:bool = False
        input_dates:list = [start_date, end_date]
        original_input_dates = []
        
        for pos, input_date in enumerate(input_dates): 
            if not isinstance(input_date, str):
                handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
                flag = True
                continue
    
            input_date = input_date.replace(" ", "")
            
            result: Match | None = self.date_format(input_date)
            if result is None:
                
                handler.set_error(ErrorCodes.INVALID_FORMAT, inputs[pos])
                flag = True
                continue
    
            input_date = date_to_standard(input_date)
            input_dates[pos] = input_date
            
            if self.date_format.__name__ == "validate_month_date_format":
                original_input_dates.append(input_date)
                input_date:str = "01/" + input_date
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
                
        if not self.__bypass_max_range:
            
            if not flag:
                result:bool = validate_max_range(input_dates[0], input_dates[1], max_y = mxr_y, max_m = mxr_m, max_d=mxr_d)
        
                if result:
                    handler.set_error(ErrorCodes.MAX_DATE)
                    flag = True
        
        if not flag:
            result:bool = validate_date_less_than_target(datetime.strptime(input_dates[0], "%d/%m/%Y"), dltt_date)
            
            if result:
                handler.set_error(ErrorCodes.DATE_LSTN)
                flag = True
                
        if not flag and not fd_date_flag:
            
            if not original_input_dates:
                
                return input_dates
            
            return original_input_dates
        
        return []