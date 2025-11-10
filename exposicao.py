from typing import Any, Dict, List

class Produto():
    def __init__(self,
                 nome:str,
                 largura_cm:float,
                 profundidade_cm:float,
                 empilhamento: int
                 ):
        self.nome = nome
        self.largura_cm = largura_cm
        self.profundidade_cm = profundidade_cm
        self.empilhamento = empilhamento
        self.capacidade_calc = None
        
class Movel():
    def __init__(self,
                 tipo: str,
                 largura_cm: float,
                 profundidade_cm: float,
                 layers: int
                 ):
        self.tipo = tipo
        self.largura_cm = largura_cm
        self.profundidade_cm = profundidade_cm
        self.layers = layers    
    
class Mapeamento():
    def __init__(self,
                 lista_produto: List[Produto],
                 movel: Movel):
        
        self.lista_produto = lista_produto
        self.movel = movel
        self.mapeados: List[Dict[Movel, Produto]] = []
        
    def calcular_capacidade(self):
        
        area_movel = (self.movel.largura_cm * self.movel.profundidade_cm)
        
        for p in self.lista_produto:
            area_prod = p.largura_cm * p.profundidade_cm

            capacidade = area_movel / area_prod * self.movel.layers
            
            p.capacidade_calc = capacidade
            self.mapeados.append({self.movel : p})
            
            
    def mostrar_mapeados(self):
        for mp in self.mapeados:
            for m, p in mp.items():
                print(f'Móvel {m.tipo} | Produto: {p.nome:<10} | Capacidade: {p.capacidade_calc:.2f}')
                
                
if __name__ == '__main__':
    produtos_no_movel = []
    
    
    leite_caixinha = Produto(nome='leitetirol',
                         largura_cm=10,
                         profundidade_cm=6.5,
                         empilhamento=1,)
    
    suco_tang = Produto(nome='suco tang',
                        largura_cm=9,
                        profundidade_cm=1,
                        empilhamento=1,)
    
    
    mov_ilha = Movel(tipo='ilha',
                     largura_cm=100,
                     profundidade_cm=90,
                     layers=2)
    
    
    
    produtos_no_movel.append(leite_caixinha)
    produtos_no_movel.append(suco_tang)
    
    mapprod = Mapeamento(
        lista_produto=produtos_no_movel,
        movel=mov_ilha 
    )
    
    mapprod.calcular_capacidade()
    
    mapprod.mostrar_mapeados()