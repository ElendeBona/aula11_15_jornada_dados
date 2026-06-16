import pandas as pd


class CsvProcessor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.df_filtrado = None

    def carregar_csv(self):
        self.df = pd.read_csv(self.file_path)
        return self

    def filtrar_por(self, coluna, atributo):
        return self.df[self.df[coluna] == atributo]

    def sub_filtro(self, coluna, atributo):
        return self.df_filtrado[self.df_filtrado[coluna] == atributo]


    



# substitua 'dados2.csv' pelo caminho do seu arquivo CSV
arquivo_csv = './exemplo2.csv'
filtro = 'estado'
limite = 'DF'  # estado que você quer filtrar

arquivo_CSV = CsvProcessor(arquivo_csv)
arquivo_CSV.carregar_csv()
print(arquivo_CSV.filtrar_por(filtro, limite))



##
    def filtrar_por(self, coluna, atributo):
        return self.df[self.df[coluna] == atributo]

    def sub_filtro(self, coluna, atributo):
        return self.df_filtrado[self.df_filtrado[coluna] == atributo]