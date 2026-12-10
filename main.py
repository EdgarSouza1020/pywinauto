'''imports'''
from pywinauto import Application
from pywinauto.keyboard import send_keys
from app import config
from app import automacao_flex


def main():
    automacao_flex.esperar(3)
    ### Aperta CTRL + D pra abrir tela de DOC
    send_keys("^d")
    automacao_flex.esperar(1)
    
    # Digita o código do DOC
    send_keys("6372")
    automacao_flex.esperar(1)
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    send_keys("{ENTER}")
    automacao_flex.esperar(10)
    
    # Dá ENTER na Unidade 002
    send_keys("{ENTER}")
    automacao_flex.esperar(1)
    
    #Preenche o número da unidade referente ao vale pallet
    #Usei loja 007 hardcoded mas o script precisa puxar do PDF do vale pallet
    send_keys("007")
    automacao_flex.esperar(2)
    
    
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
    # Usei hardcode 123456 apenas como placeholder
    send_keys("123456")
    automacao_flex.esperar(5)
    
    
    send_keys("{ENTER}")
    automacao_flex.esperar(5)
    
    
    
    
    
    
    
    
    
    
if __name__ == "__main__":
    main()
