class Livro: # estete
    def __init__(self, titulo, autor, ano_publicacao, preco, quantidade_estoque=0):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.preco = preco
        self.quantidade_estoque = quantidade_estoque
        
    def exibir_dados(self):
        print (f"""titulo: {self.titulo}, 
        autor: {self.autor}, 
        ano de publicação: {self.ano_publicacao},
        preço: {self.preco}""")

    def vender(self, quantidade_vendas):
        if (quantidade_vendas <= self.quantidade_estoque):
            self.quantidade_estoque -= quantidade_vendas
            print(f"Venda realizada com sucesso! Nova quantidade de estoque: {self.quantidade_estoque}")
        else:
            print(f"Erro: Estoque insuficiente para realizar a venda.")
    
    def adicionar_estoque(self, quantidade_vendas):
        self.quantidade_estoque += quantidade_vendas
        print(f"{quantidade_vendas} unidades adicionais ao estoque")
        print(f"Novo total em estoque: {self.quantidade_estoque} unidades")

livro1 = Livro("Diário de um banana", "Abrahão", 1890, 999)
livro1.adicionar_estoque(10)
livro1.exibir_dados()
