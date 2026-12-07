# STA556Final
STA 556 Final Project

Explore crime rates in South Korea 2014 by cleaning the data, creating columns to display the arrest rates of males and females, and exploring the difference between male and females arrests based on the type of crime.

## Description

The data comes from the KOrean Statistical Information Service (KOSIS) 'Crime and Safety' section (https://kosis.kr/eng/statisticsList/statisticsListIndex.do?menuId=M_01_01&vwcd=MT_ETITLE&parmTabId=M_01_01#content-group). It displays "Total Number of Crime Occurrence (Cases)", "Occurrence Rate (Number/ Hundred Thousand Persons)", "Number of Arrests (Cases)", "Arrest Rate (%)", "Number of Arrested suspects (In person)",	"Number of Arrested suspects-Male (In person)",	"Number of Arrested suspects-Female (In person)", "Number of Arrested suspects-Unknownness (Person)",	"Corporation (%)" as well as Crime Types and their corresponding categories, subcategories, and subsubcategories. 

## Getting Started

### Dependencies

* This project requires pandas, numpy, matplotlib, pathlib, and sys.

### Executing Program

Run the code in order of notebooks:
1. 01-clean-raw-data.ipynb
   * Explore the raw data by finding missing values, data types, and ensure that the columns are clear and correct
   * Correct the data types, changes the column names, and simplifies the values in the first column
   * Exports cleaned data
   * Utilizes clean_columns function from src/
2. 02-process-clean-data.ipynb
   * Process the cleaned data so that it is ready for analysis
   * Add two columns that display the arrest rate for males and females: "Male Arrest Rate(%)" and "Female Arrest Rate(%)"
   * Exports processed data
   * Utilizes percentage_column function from src/
3. 03-exploratory-analysis.ipynb
   * Create tables that display the Male Arrest Rate and Female Arrest Rate based on types of acts (Criminal Act, Special Acts), crime categories, crime subcategories, and crime subsubcategories
   * Create plots that show the Male Arrest Rate for each category of act (Criminal Act, Special Acts)
   * Create polished figure of the total number of arrested males and females for both acts (Criminal Act, Special Acts) and figure of the difference between total number of arrested males - total number of arrested females for both acts (Criminal Act, Special Acts).
   * Utilizes make_table function from src/
4. 04-permutation-test.ipynb
   * Use the processed data to run a permutation test with 10,000 permutations to test whether the total number of male arrests is greater than the total number of female arrests
   * H0: mu_males - mu_females = 0 ; Ha: mu_males - mu_females > 0
   * Display the permutation distribution against the observed difference
   * Find and interpret the p-value of the permutation test
