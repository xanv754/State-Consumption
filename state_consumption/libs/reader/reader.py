import pandas as pd
from abc import ABC, abstractmethod
from state_consumption.constants import States


class Reader(ABC):
    """Class to read the data from the file."""
    _filename: str
    
    def __init__(self, filename: str):
        self._filename = filename

    def get_filename(self) -> str:
        """Get the filename."""
        return self._filename

    @staticmethod
    def _normalize_state_names(states: pd.Series) -> pd.Series:
        """Normalize state names and map Vargas to La Guaira before aggregation."""
        return states.str.strip().str.upper().replace(States.VARGAS, States.LA_GUAIRA)

    @abstractmethod
    def get_data(self) -> pd.DataFrame:
        """Read the data from the file."""
        pass

    @abstractmethod
    def check_reader(self) -> bool:
        """Check if the proccess to reader the data will be successful."""
        pass
