import tkinter as tk
from tkinter import messagebox
jugador = 'X'
game_over = False

def verificar_victoria():
    for i in range(3):
        if buttons[i][0]['text'] == buttons[i][1]['text'] == buttons[i][2]['text'] != '':
            return True
        if buttons[0][i]['text'] == buttons[1][i]['text'] == buttons[2][i]['text'] != '':
            return True
        if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != '':
                return True
        if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != '':
                    return True
    return False
        
def boton_click(fila, col):
      global jugador, game_over
      if buttons[fila][col]['text'] == '' and not game_over:
            buttons[fila][col]['text'] = jugador
            buttons[fila][col]['bg'] = '#37474F' if jugador == 'X' else '#455A64'
      if verificar_victoria():
            messagebox.showinfo("Tres en raya", f"¡Jugador {jugador} gana!")
            game_over = True
      elif all(buttons[fila][col]['text'] != '' for fila in range(3) for col in range(3)):
            messagebox.showinfo("Tres en raya", "¡Empate!")
            game_over = True
      else: 
            jugador = 'O' if jugador == 'X' else 'X'

def reset_juego():
    global jugador, game_over
    jugador = 'X'
    game_over = False
    for fila in range(3):
          buttons[fila][col]['text'] == ''
          buttons[fila][col]['bg'] = '#263238'


root = tk.Tk()
root.title("Tres en raya")
root.geometry("400x450")
root.configure(bg="#263238")
## root.resizable(False, False)
frame = tk.Frame(root, bg="#263238")
frame.place(relx=0.5, rely=0.5, anchor='center')
buttons = [[tk.Button(frame, text = '', font = "normal 20 bold", width=5, height=2, bg='#263238', fg='white',
            command=lambda fila=fila, col=col: boton_click(fila, col))
            for col in range(3)] for fila in range(3)]
for fila in range(3):
      for col in range(3):
            buttons[fila][col].grid(row=fila,column=col,padx=10,pady=10)


reset_button = tk.Button(root, text = 'Reiniciar', font='normal 15 bold', command=reset_juego,
                         bg='#546E7A', fg='white')
reset_button.place(relx=0.5, rely=0.9, anchor='center')
root.mainloop()


          


      

            

            