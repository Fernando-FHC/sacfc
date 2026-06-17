import sys
from menu import Aplicacao
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    aplicacao = Aplicacao()
    aplicacao.executar()
if __name__ == "__main__":
    main()