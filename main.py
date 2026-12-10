'''imports'''
from pywinauto import Application
from pywinauto.keyboard import send_keys
from app import config
from app import automacao_flex


def main():
    automacao_flex.esperar(3)
    ### Aperta CTRL + D pra abrir tela de DOC
    print(f"Espera {automacao_flex.esperar} segundos e aperta CTRL + D")
    send_keys("^d")
    automacao_flex.esperar(1)
    
    # Digita o código do DOC
    print(f"Preenchendo documento 6372 e aperta ENTER 2 vezes")
    send_keys("6372")
    automacao_flex.esperar(1)
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    send_keys("{ENTER}")
    
    
    automacao_flex.esperar(5)
    print(f"Esperando {automacao_flex.esperar} segundos para carregar a tela")
    
    # Dá ENTER na Unidade 002
    send_keys("{ENTER}")
    print("Apertou ENTER na unidade 002")
    automacao_flex.esperar(1)
    
    
    #Preenche o número da unidade referente ao vale pallet
    #Usei loja 007 hardcoded mas o script precisa puxar do PDF do vale pallet
    print("Preenchendo a unidade que consta no VALE PALLET")
    send_keys("007")
    automacao_flex.esperar(2)
    print(f"Aguardando {automacao_flex.esperar} segundos")
    
    
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
        
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
            
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
        
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
                
   

    # Agora precisa preencher o cód. do produto
    # Também deve ser pego no PDF do Vale Pallet
    # Usei hardcode 1142399 apenas como placeholder
    print("Preenchendo código do produto")
    send_keys("1142399")
    automacao_flex.esperar(1)
    send_keys("{ENTER}")
    print(f"Aguardando {automacao_flex.esperar} segundos")
    automacao_flex.esperar(5)
    
    
    
    # Aqui precisa preencher a quantidade que consta no Vale Pallet
    # Usei 2 hardcoded como placeholder
    print("Preenchendo quantidade")
    send_keys("2")
    print(f"Esperando {automacao_flex.esperar} segundos")
    automacao_flex.esperar(2)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(2)
    
    send_keys("{ENTER}")
    automacao_flex.esperar(2)
        

        
  
    
   
    
    
    

    
    
    
    
if __name__ == "__main__":
    main()
