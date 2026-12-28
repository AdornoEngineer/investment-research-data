# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

from pathlib import Path
from datetime import date

import requests
from requests import Response
from re import Match

from utils.validators import full_date_map, month_year_date_map
from utils.transformers import date_to_year_month, redefine_date_last_y
from utils.generators import generate_ipca_range
from exception.handler import ExceptionHandler
from context.context_manager import context_collector
from exception.error_codes import ErrorCodes

class Communicator:
    
    def __int__(self) -> None:
        pass
    
    def get_selic(self, start_date:str = None, end_date:str = None) -> bool:
        """
        Return the last year SELIC rate if no arguments are given.

        """
        
        start_date = redefine_date_last_y(start_date)
        end_date = redefine_date_last_y(end_date)
        input_dates:list = full_date_map(start_date, end_date)
            
        if input_dates:
            
            source_path:str = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=csv&dataInicial={input_dates[0]}&dataFinal={input_dates[1]}"
            #response:Response = requests.get(source_path, timeout=30)
            #Path("file.csv").write_bytes(response.content)
            return True
        
        return False
    
    def get_ipca(self, start_date:str = None, end_date:str = None) -> bool:
        
        start_date = redefine_date_last_y(start_date)
        end_date = redefine_date_last_y(end_date)
        input_dates:list = month_year_date_map(start_date, end_date)
        
        if input_dates:
            
            for pos, dat in enumerate(input_dates):
                result:str = date_to_year_month(dat)
                input_dates[pos] = result
            
            result:str = generate_ipca_range(input_dates[0], input_dates[1])
            
            #source_path:str = f"https://servicodados.ibge.gov.br/api/v3/agregados/1737/periodos/{result}/variaveis/63?localidades=N1[all]"
            #response:Response = requests.get(source_path)
            return True
        
        return False

    ###=====
    ### Functionality below under testing and without validation restuls.
    ###=====
    
    def get_exchange_rate(self, start_date:str = None, end_date:str = None) -> bool:
        start_date = redefine_date_last_y(start_date)
        end_date = redefine_date_last_y(end_date)
        input_dates:list = full_date_map(start_date, end_date)
        
        if input_dates:
                    
            source_path:str = f"https://olinda.bcnet.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial='01-01-2026'&@dataFinalCotacao='12-31-2026'&$format=json&$select=cotacaoCompra,cotacaoVenda,dataHoraCotacao"
            response:Response = requests.get(source_path, timeout=30)
            Path("file.csv").write_bytes(response.content)
            return True

    ##EXAMPLE URL: https://olinda.bcnet.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial='01-01-2026'&@dataFinalCotacao='12-31-2026'&$format=json&$select=cotacaoCompra,cotacaoVenda,dataHoraCotacao