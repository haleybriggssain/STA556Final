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


def percentage_column(data: pd.DataFrame, col1: str, col2: str, newcol: str) -> pd.DataFrame:
    """Create a percentage column.

        Parameters
        ---
        data: DataFrame
            dataset
        col1: str
            dividend column (in quotes "")
        col2: str
            divisor column (in quotes "")
        newcol: str
            new quotient column that is being created (in quotes "")
    
        Returns
        ---
        dataframe
            dataframe with the new column added

    """
    data[newcol] = (data[col1] / data[col2] * 100).round(1)
    return data


def make_table(data: pd.DataFrame, acttype: str, statcol: str, cat: str = None, sub:str = None) -> pd.DataFrame:
    """Make a table for an act type, category, sub category, or subcategory and their
    corresponding Male and Female arrest rates.

        Parameters
        ---
        data: DataFrame
            dataset with rows that correspond to the level of category
        acttype: str
            Act filter value
        statcol: str
            Column (cat, subcat, or subsubcat) that's rates will be displayed in table
        cat: str
            Cat filter value
            default = None
        sub: str
            Subcat filter value
            default = None
    
        Returns
        ---
        dataframe
            dataframe of the filtered values and the selected columns
    """
    mask = (data["ActType"] == acttype) & (data[statcol] != "All")
    if cat is not None:
        mask &= data["Cat"] == cat
    if sub is not None:
        mask &= data["Subcat"] == sub
    return data.loc[mask, [statcol, "Male Arrest Rate(%)", "Female Arrest Rate(%)"]]