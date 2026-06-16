import pandas as pd
#A herança funciona como um mecanismo que permite criar uma nova classe (chamada de classe filha ou subclasse) a partir de uma classe existente (chamada de classe pai ou superclasse). A classe filha herda os atributos e métodos da classe pai, podendo também adicionar novos atributos e métodos ou modificar os existentes.
#por exemplomaqui a classe ETLProcess é a classe pai, e a classe ETLCSV é a classe filha que herda os métodos e processos da classe ETLProcess e implementa os métodos específicos para lidar com arquivos CSV. A classe ETLCSV pode usar os métodos definidos na classe ETLProcess, como executar_etl(), e também pode implementar seus próprios métodos para extrair, transformar e carregar dados de arquivos CSV.
#Varios desenvolvedores podem trabalhar com esse projeto, e cada um pode criar suas próprias classes filhas que herdam da classe pai, permitindo a reutilização de código e a organização do projeto de forma mais eficiente. 
#em Parquet Json outro data source #se henra o metodo e nao a 
class ETLProcess:
    def __init__(self, fonte_dados):
        self.fonte_dados = fonte_dados

    def extrair_dados(self):
        raise NotImplementedError("Método extrair_dados deve ser implementado nas classes filhas.")

    def transformar_dados(self, dados):
        raise NotImplementedError("Método transformar_dados deve ser implementado nas classes filhas.")

    def carregar_dados(self, dados_transformados):
        raise NotImplementedError("Método carregar_dados deve ser implementado nas classes filhas.")

    def executar_etl(self):
        dados_extraidos = self.extrair_dados()
        dados_transformados = self.transformar_dados(dados_extraidos)
        self.carregar_dados(dados_transformados)


class ETLCSV(ETLProcess):
    def extrair_dados(self):
        return pd.read_csv(self.fonte_dados)

    def transformar_dados(self, dados):
        # Exemplo simples de transformação: converter todas as letras em maiúsculas
        return dados.applymap(lambda x: x.upper() if isinstance(x, str) else x)

    def carregar_dados(self, dados_transformados):
        # Aqui você pode implementar a lógica para carregar os dados transformados para onde desejar
        print("Dados transformados:")
        print(dados_transformados)


# Exemplo de uso
if __name__ == "__main__":
    fonte_csv = 'dados.csv'  # Substitua 'dados.csv' pelo caminho do seu arquivo CSV
    etl_csv = ETLCSV(fonte_csv)
    etl_csv.executar_etl()