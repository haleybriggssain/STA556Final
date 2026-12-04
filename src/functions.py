import pandas as pd


def clean_columns(data: pd.DataFrame, col: str, phrase:str, replacer:str) -> pd.DataFrame:
    """Simplify column value names or alter them.

    Parameters
    ---
    data: DataFrame
        dataset
    col: str
        column with values to be changed (in quotes "")
    phrase: str
        phrase in column values that will be replaced (in quotes "")
    replacer: str
        word/phrase that will replace 'phrase' (in quotes "")
    
    Returns
    ---
    dataframe
        dataframe with the replaced column values

    """
    newdata = data.copy()
    newdata[col] = data[col].str.replace(phrase, replacer, regex=False)
    return newdata