# calculator.py  (с изюминкой random)
import tkinter as tk
import random

class Calc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Калькулятор")
        self.geometry("270x360")          # чуть шире/выше из-за новых кнопок
        self.resizable(False, False)

        self.expr = ""
        self.text = tk.StringVar()

        # дисплей
        entry = tk.Entry(self, textvariable=self.text,
                         font=("Arial", 24), bd=10, relief="ridge",
                         justify="right", state="readonly", readonlybackground="white")
        entry.pack(fill="both", ipadx=8, ipady=8)

        # кнопки 5×4 (добавили строку)
        buttons = [
            ['7','8','9','/'],
            ['4','5','6','*'],
            ['1','2','3','-'],
            ['C','0','=','+'],
            ['RND','?','⌫', '']
        ]
        for r, row in enumerate(buttons):
            frm = tk.Frame(self)
            frm.pack(fill="both", expand=True)
            for sym in row:
                if sym == '':               # пустая ячейка
                    tk.Label(frm).pack(side="left", fill="both", expand=True)
                    continue
                tk.Button(frm, text=sym, font=("Arial", 16),
                          command=lambda s=sym: self.on_click(s),
                          bd=4).pack(side="left", fill="both", expand=True)

    # ---------- логика ----------
    def on_click(self, key):
        if key == 'C':
            self.expr = ""
            self.text.set("")
        elif key == '⌫':                    # стирание последнего символа
            self.expr = self.expr[:-1]
            self.text.set(self.expr)
        elif key == 'RND':                  # вставить случайное целое 0-999
            rnd = str(random.randint(0, 999))
            self.expr += rnd
            self.text.set(self.expr)
        elif key == '?':                    # фокус: заменить случайный знак
            if not self.expr:
                return
            ops = {'+','-','*','/'}
            # собираем позиции знаков
            idx_list = [i for i, ch in enumerate(self.expr) if ch in ops]
            if not idx_list:
                return
            pos = random.choice(idx_list)
            old = self.expr[pos]
            new = random.choice(list(ops - {old}))
            self.expr = self.expr[:pos] + new + self.expr[pos+1:]
            self.text.set(self.expr)
        elif key == '=':
            try:
                res = str(eval(self.expr))
                self.text.set(res)
                self.expr = res
            except Exception:
                self.text.set("Ошибка")
                self.expr = ""
        else:
            self.expr += str(key)
            self.text.set(self.expr)

if __name__ == "__main__":
    Calc().mainloop()
