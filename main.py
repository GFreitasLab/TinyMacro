from pynput import mouse

def on_move(x, y):
    print(f'Pointer moved to {(x, y)}')

def on_click(x, y, button, pressed):
    print(f'{"Pressed" if pressed else "Released"} at {(x, y)}')
    if not pressed:
        # Retornar False para o ouvinte (listener) e encerra o script
        return False

def on_scroll(x, y, dx, dy):
    print(f'Scrolled {"down" if dy < 0 else "up"} at {(x, y)}')

if __name__ == "__main__":
    print("Ouvinte do mouse iniciado. Dê um clique duplo ou solte o clique para parar.")
    
    # O bloco 'with' inicia o ouvinte e garante que ele seja finalizado no fim
    with mouse.Listener(on_move=on_move, on_click=on_click, on_scroll=on_scroll) as listener:
        listener.join() # Segura o script rodando aqui até retornar False no clique
        
    print("Ouvinte finalizado.")
