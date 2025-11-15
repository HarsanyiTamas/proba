import tkinter as tk
import tkinter.messagebox as messagebox
import alma

def eletkor():
    result = messagebox.askquestion("Kérdés", "Elmúlt 18 éves?")
    if result == "yes":
        return True
    else:
        return False

def mentes():
    global vez
    global ker
    global os
    vez= vezentry.get()
    ker= kerentry.get()
    os= osszegentry.get()
    print(vez,ker,os)
    ablak1.destroy()





ablak1= tk.Tk()
ablak1.geometry("300x300")
ablak1.title("Alama")
vezetekn=tk.Label(ablak1,text="Vezetéknév",font=("Arial",15))
vezetekn.grid(row=2,column=0)
kereszn=tk.Label(ablak1,text="Keresztnév",font=("Arial",15))
kereszn.grid(row=3,column=0)
kezdoosszeg= tk.Label(ablak1,text="Kezdő összeg",font=("Arial",15))
kezdoosszeg.grid(row=4,column=0)

vezentry= tk.Entry(ablak1,width=15)
vezentry.grid(row=2,column=1)
kerentry= tk.Entry(ablak1,width=15)
kerentry.grid(row=3,column=1)
osszegentry= tk.Entry(ablak1,width=15)
osszegentry.grid(row=4,column=1)

keszgomb= tk.Button(ablak1,text="Keszgomb",font=("Arial",15),command=mentes)
keszgomb.grid(row=5,column=1)

ablak1.mainloop()

if(eletkor()==True):
    gepgyozelem = False

    jatekos = True
    oszto = False

    pakli = alma.pakliakcio(jatekos, oszto)


    def reset():
        takarit = pakli.torol()
        jhuzottlap.set(takarit)
        jatekosallas.set(takarit)
        mecsszitu.set(takarit)
        gephuzottlap.set(takarit)
        gepszam.set(takarit)


    def osztokor():

        oszto_info = pakli.osztojon()
        gephuzottlap.set(f"Húzott lap{oszto_info[2]}")
        gepszam.set(f"{oszto_info[1]}")

        if (gepgyozelem == True):
            mecsszitu.set("VESZTETTÉL")
        else:
            mecsszitu.set("Győztél")


    def huzas():

        jatekos_info = pakli.gombhuzas()
        jhuzottlap.set(f"A húzott szám{jatekos_info[0]}")
        jatekosallas.set(f"Eddig ennyi{jatekos_info[1]}")
        dontesseg = jatekos_info[2]
        if (dontesseg == 1):
            mecsszitu.set("VESZTETTÉL")
        elif (dontesseg == 2):
            mecsszitu.set("GYŐZELEM")

        return None


    ablak2 = tk.Tk()
    ablak2.geometry("750x750")
    ablak2.title("Játék")

    label1 = tk.Label(ablak2, text="Osztó", font=("Arial", 20)).place(x=375, y=0)

    jhuzottlap = tk.StringVar()
    jatekosallas = tk.StringVar()
    mecsszitu = tk.StringVar()
    gephuzottlap = tk.StringVar()
    gepszam = tk.StringVar()
    label2 = tk.Label(ablak2, textvariable=gephuzottlap).place(x=200, y=60)
    label3 = tk.Label(ablak2, textvariable=gepszam).place(x=500, y=60)
    label4 = tk.Label(ablak2, textvariable=mecsszitu).place(x=375, y=120)
    label5 = tk.Label(ablak2, textvariable=jatekosallas).place(x=200, y=220)
    label6 = tk.Label(ablak2, textvariable=jhuzottlap).place(x=500, y=220)
    label7 = tk.Label(ablak2, text="jatekos nev").place(x=375, y=240)
    label8 = tk.Label(ablak2, text="jatekos penz").place(x=375, y=280)

    button1 = tk.Button(ablak2, text="Huzok egy lapot", command=huzas).place(x=200, y=320)
    button2 = tk.Button(ablak2, text="az oszto jön", command=osztokor).place(x=500, y=320)
    button3 = tk.Button(ablak2, text="Kiszállok").place(x=375, y=360)
    button4 = tk.Button(ablak2, text="Új játék", command=reset, background="green").place(x=375, y=500)

    ablak2.mainloop()



