import re
from abc import ABCMeta, abstractmethod
import datetime

#from numpy.f2py.auxfuncs import throw_error

from service.base_service import BaseSparkService, BaseService

class TransformService(BaseSparkService):
    """
    Transform Super Class with some common functions for transformation job
    """

    def __int__(self):
        super().__init__()


    @abstractmethod
    def transform_dataframe(self, df, **kwargs):
        """
        This function should perform the necessary transformation for specific data source.
        @param df: Dataframe object of the data source
        @param kwargs: dynamic named arguments (keyworded variables). Can be passed in a dictionary.
        @return:
        """
        raise NotImplementedError


    def _parse_date_str(self, date_str):
        """
        Parse the string and convert to datetime object. It will check two formats '%Y%m%d' and '%Y-%m-%d'
        @date_str: Date in string type
        @return: Date in datetime object type
        """
        try:
            if re.match("\d{8}$", date_str):
                delivery_date_dt = datetime.datetime.strptime(date_str, '%Y%m%d')
            elif re.match("\d{4}-\d{2}-\d{2}$", date_str):
                delivery_date_dt = datetime.datetime.strptime(date_str, '%Y-%m-%d')
            else:
                raise ValueError("Incorrect data format or invalid date. Date format should be YYYYMMDD or YYYY-MM-DD")
        except ValueError:
            #raise ValueError("Incorrect data format or invalid date. Date format should be YYYYMMDD or YYYY-MM-DD")
            raise

        return delivery_date_dt
