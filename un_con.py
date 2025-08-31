import os

#METROS

def metros():

    while True:
        met1 = input("Ingrese la cantidad: ")
        print("\n--Unidad a convertir--")
        print("1- Pulgadas")
        print("2- Pies")
        print("3- Yardas")
        print("4- VOLVER AL MENU")
        op_m = input("Seleccione la unidad deseada: ")
        met = float(met1)

        if op_m == "1":
            metc = met * 39.37
            print(f"Sus {met} metros son {metc} Pulgadas")
            break
        elif op_m == "2":
            metc =met * 3.281
            print(f"Sus {met} metros son {metc} Pies")
            break
        elif op_m == "3":
            metc = met * 1.094
            print(f"Sus {met} metros son {metc} Yardas")
            break
        elif op_m == "4":
            print("Volviendo al menu")
            break

#PULGADAS
def pulgadas():
    while True:
        pulg1 = input("Ingrese la cantidad: ")
        print("\n--Unidad a convertir--")
        print("1- Metros")
        print("2- Pies")
        print("3- Yardas")
        print("4- VOLVER AL MENU")
        op_pu = input("Seleccione la unidad deseada: ")
        pulg = float(pulg1)

        if op_pu == "1":
            pulc = pulg * 0.0254
            print(f"Sus {pulg1} pulgadas son {pulc} metros.")
            break
        elif op_pu == "2":
            pulc = pulg / 12
            print(f"Sus {pulg1} pulgadas son {pulc} pies.")
            break
        elif op_pu == "3":
            pulc = pulg / 36
            print(f"Sus {pulg1} pulgadas son {pulc} yardas.")
            break
        elif op_pu == "4":
            print("Volviendo al menu")
            break

#PIES
def pies():
    while True:
        pies1 = input("Ingrese la cantidad: ")
        print("\n--Unidad a convertir--")
        print("1- Metros")
        print("2- Pulgadas")
        print("3- Yardas")
        print("4- VOLVER AL MENU")
        op_pie = input("Seleccione la unidad deseada: ")
        pies = float(pies1)

        if op_pie == "1":
            piesc = pies * 0.3048
            print(f"Sus {pies1} pies son {piesc} metros")
            break
        elif op_pie == "2":
            piesc = pies * 12
            print(f"Sus {pies1} pies son {piesc} pulgadas")
            break
        elif op_pie == "3":
            piesc = pies / 3
            print(f"Sus {pies1} pies son {piesc} yardas")
            break
        elif op_pie == "4":
            print("Volviendo al menu")
            break

#YARDAS
def yardas():
    while True:
        yard1 = input("Ingrese la cantidad: ")
        print("\n--Unidad a convertir--")
        print("1- Metros")
        print("2- Pulgadas")
        print("3- Pies")
        print("4- VOLVER AL MENU")
        op_yar = input("Seleccione la unidad deseada: ")
        yard = float(yard1)

        if op_yar == "1":
            yardc = yard * 0.9144
            print(f"Sus {yard1} yardas son {yardc} metros.")
            break
        elif op_yar == "2":
            yardc = yard *36
            print(f"Sus {yard1} yardas son {yardc} pulgadas.")
            break
        elif op_yar == "3":
            yardc = yard * 3
            print(f"Sus {yard1} yardas son {yardc} pies.")
            break
        elif op_yar == "4":
            print("Volviendo al menu")
            break


#MAIN MENU
def main():
    
    while True:
        print("\n----UNIDAD DE MEDIDA ACTUAL----")
        print("1- Metros")
        print("2- Pulgadas")
        print("3- Pies")
        print("4- Yardas")
        print("5- SALIR")
        
        opt = input("Opcion: ")

       
        if opt == "1":
            metros()
        elif opt == "2":
            pulgadas()
        elif opt == "3":
            pies()
        elif opt == "4":
            yardas()
        elif opt == "5":
            print("Saliendo")
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    main()