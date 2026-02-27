import sys
from paquete_ejemplo_CabbaGG.operacionesMatematicas import suma

def main():
    args = sys.argv[1:]
    res = suma(int(args[0]), int(args[1]))
    print(f"La suma es: {res}")

if __name__ == '__main__':
    main()