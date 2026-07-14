from models import Calculadora

def main():
    print("=== CALCULADORA === \n")
    
    # Object Create
    calc_basica = Calculadora()
    
    # Operaciones basicas
    print(f'5 + 3 = {calc_basica.sumar(5, 3)}')
    print(f'5 - 3 = {calc_basica.restar(5, 3)}')
    print(f'5 * 3 = {calc_basica.produto(5, 3)}')
    print(f'5 / 3 = {calc_basica.division(5, 3)}')
    
if __name__ == "__main__":
        main()