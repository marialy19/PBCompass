import pandas as pd

tours = pd.read_csv('concert_tours_by_women.csv')

tours = tours.drop(columns=['Peak', 'All Time Peak', 'Ref.']) # Deletando colunas desnecessárias

# Retirando caracteres especiais e convertendo dados de certas colunas para float
tours['Actual gross'] = tours['Actual gross'].str.replace('$', '')
tours['Actual gross'] = tours['Actual gross'].str.replace(',', '')
tours['Actual gross'] = tours['Actual gross'].str.replace('[b]', '')
tours['Actual gross'] = tours['Actual gross'].str.replace('[e]', '')
tours['Actual gross'] = tours['Actual gross'].astype(float)

tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].str.replace('$', '')
tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].str.replace(',', '')
tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].astype(float)

tours['Average gross'] = tours['Average gross'].str.replace('$', '')
tours['Average gross'] = tours['Average gross'].str.replace(',', '')
tours['Average gross'] = tours['Average gross'].astype(float)

tours['Tour title'] = tours['Tour title'].str.replace(' ‡[4][a]', '')
tours['Tour title'] = tours['Tour title'].str.replace(' †', '')
tours['Tour title'] = tours['Tour title'].str.replace(' ‡[21][a]', '')
tours['Tour title'] = tours['Tour title'].str.replace(' *', '')

# Deletando a coluna Year(s) e copiando seus dados para novas colunas
tours = tours.drop(columns=['Year(s)'])
tours.insert(7, 'Start year', [2023, 2023, 2008, 2018, 2018, 2012, 2008, 2023, 2016, 2015, 2013, 2009, 2014, 2002, 2006, 2013, 2012, 2015, 2016, 2013])
tours.insert(8, 'End year', [2024, 2023, 2009, 2019, 2018, 2012, 2009, 2024, 2016, 2015, 2014, 2011, 2015, 2005, 2006, 2014, 2013, 2016, 2017, 2014])

# Gerando csv
tours.to_csv('csv_limpo.csv', index=False)